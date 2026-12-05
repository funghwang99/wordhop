"""Derive bounded keyword replay candidates from the actual published recordings.
No synthetic speech, proportional timing, or inferred gaps are used.
"""
import hashlib
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.bil-keywords'
OUTPUT = CACHE / 'published.json'
MODEL = 'base.en'
VERSION = '4'

def tokens(text):
    text = unicodedata.normalize('NFKC', text).lower()
    text = re.sub(r'(?<=\d),(?=\d{3}(?:\D|$))', '', text)
    return re.findall(r"\d+(?:[.:]\d+)?(?:st|nd|rd|th)?|[a-z]+", text)

def forms(answer, track, label):
    from num2words import num2words
    answer = str(answer).strip()
    if answer in ('✓', '×'):
        answer = label.split('·')[-1].strip()
    if track == 50 or (track in (1, 60, 64, 67, 82) and len(answer) == 1):
        # Letters in speech cannot reliably be distinguished from ordinary words.
        return []
    if track == 1 and len(answer.split()) > 2:
        return []
    result = {tuple(tokens(answer))}
    if track == 2 and re.fullmatch(r'[A-Z]{2,}', answer):
        result.add(tuple(answer.lower()))
    if re.fullmatch(r'\d[\d ]+', answer) and ' ' in answer:
        digits = answer.replace(' ', '')
        result.add(tuple(tokens(digits)))
        result.add(tuple(num2words(int(c)) for c in digits))
    if re.fullmatch(r'\d+(?:\.\d+)?', answer):
        result.add(tuple(tokens(num2words(float(answer) if '.' in answer else int(answer), lang='en'))))
        result.add(tuple(t for t in tokens(num2words(float(answer) if '.' in answer else int(answer), lang='en')) if t != 'and'))
    if re.fullmatch(r'\d+(st|nd|rd|th)', answer):
        result.add(tuple(tokens(num2words(int(answer[:-2]), to='ordinal', lang='en'))))
    if re.fullmatch(r'£\d+(?:\.\d+)?', answer):
        value = answer[1:]
        pounds, _, pence = value.partition('.')
        pence = pence.ljust(2, '0')[:2]
        amount = tokens(num2words(int(pounds))) + ['pound' if pounds == '1' else 'pounds']
        if int(pence or 0):
            tail = tokens(num2words(int(pence)))
            result.update({tuple(amount+tail), tuple(amount+['and']+tail), tuple(amount+tail+['pence']), tuple(amount+['and']+tail+['pence'])})
        else:
            result.add(tuple(amount))
    if re.fullmatch(r'\d+p', answer):
        result.add(tuple(tokens(num2words(int(answer[:-1])))+['pence']))
    # Numeric times often appear as digits in ASR; support the spoken form too.
    if re.fullmatch(r'\d{1,2}:\d{2}', answer):
        h, m = map(int, answer.split(':'))
        if m == 0:
            result.add(tuple(tokens(num2words(h))+['o','clock']))
        elif m >= 10:
            result.add(tuple(tokens(num2words(h))+tokens(num2words(m))))
        if m == 30:
            result.add(tuple(['half','past']+tokens(num2words(h))))
        if m == 15:
            result.add(tuple(['quarter','past']+tokens(num2words(h))))
        if m == 45:
            result.add(tuple(['quarter','to']+tokens(num2words(h+1 if h != 12 else 1))))
    return sorted((r for r in result if r and not (len(r)==1 and len(r[0])==1)), key=lambda a: (-len(a), a))

def match(words, alternatives, duration):
    candidates = []
    for pattern in alternatives:
        length = len(pattern)
        for i in range(len(words)-length+1):
            chunk = words[i:i+length]
            if tuple(w[0] for w in chunk) != pattern:
                continue
            if min(w[3] for w in chunk) < .45 or chunk[-1][2]-chunk[0][1] > 15:
                continue
            if any(b[1]-a[2] > 1.6 for a,b in zip(chunk,chunk[1:])):
                continue
            start, end = max(0, chunk[0][1]-.30), min(duration, chunk[-1][2]+.35)
            if 0 <= start < end <= duration and end-start <= 16:
                candidates.append((length, min(w[3] for w in chunk), start, end))
    if not candidates:
        return None
    # Prefer the longest exact lexical match; use confidence, not an estimated location.
    _, _, start, end = max(candidates, key=lambda c:(c[0],c[1],-c[2]))
    return [round(start,2),round(end,2)]

def read_fields():
    code = """const fs=require('fs'),vm=require('vm');let c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync('dist/basic-listening.js','utf8'),c);let m=c.window.WordHopBasicListening;console.log(JSON.stringify([...m.exercises.map((e,i)=>({...e,track:i+1})),...m.units2,...m.units3,...m.units4].map(e=>({track:e.track,fields:e.groups.flatMap((g,i)=>g.fields.map((q,j)=>({id:i+'-'+j,...q})))}))));"""
    return json.loads(subprocess.check_output(['node','-e',code],cwd=ROOT,text=True))

def decode_waveform(data):
    """Convert the exact source MP3 bytes to mono 16 kHz float32 PCM."""
    import numpy as np
    pcm = subprocess.run(
        ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', 'pipe:0',
         '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', 'pipe:1'],
        input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
        timeout=180
    ).stdout
    if not pcm or len(pcm) % 4:
        raise ValueError('FFmpeg did not return valid float32 audio')
    waveform = np.frombuffer(pcm, dtype='<f4').astype(np.float32, copy=True)
    if not np.isfinite(waveform).all():
        raise ValueError('Non-finite samples in decoded audio')
    return waveform

def main():
    from faster_whisper import WhisperModel
    CACHE.mkdir(exist_ok=True)
    fields = read_fields()
    model = None
    result = {}
    packages = [ROOT/'basic_ielts_listening_unit_1_media.zip'] + sorted(ROOT.glob('basic_ielts_listening_unit_2_*.zip')) + [ROOT/'basic_ielts_listening_unit_3_media.zip', ROOT/'basic_ielts_listening_unit_4_media.zip']
    for archive in packages:
        if not archive.is_file():
            continue
        with ZipFile(archive) as z:
            manifest = json.loads(z.read('manifest.json'))
            for entry in fields:
                track=entry['track']
                if not entry['fields']:
                    continue
                name=f'track-{track:02d}.mp3'
                if name not in manifest:
                    continue
                prefix=f'media/basic-ielts-listening/unit-{1 if track<=11 else 2 if track<=52 else 3 if track<=67 else 4}/'
                data=z.read(prefix+name)
                sha=hashlib.sha256(data).hexdigest()
                if sha!=manifest[name]:
                    raise ValueError(f'Audio hash mismatch for track {track}')
                key=hashlib.sha256((VERSION+MODEL+sha+json.dumps(entry,sort_keys=True)).encode()).hexdigest()
                cache=CACHE/f'{track:02d}-{key}.json'
                if cache.exists():
                    result[str(track)]=json.loads(cache.read_text())
                    continue
                if model is None:
                    model=WhisperModel(MODEL,device='cpu',compute_type='int8',cpu_threads=4)
                # Decode with the FFmpeg executable installed by Pages CI.
                # Passing a float32 waveform bypasses faster-whisper's incompatible
                # PyAV av.open(metadata_errors=...) file decoder entirely.
                audio = decode_waveform(data)
                segments, info = model.transcribe(audio, language='en',
                    word_timestamps=True, beam_size=3,
                    condition_on_previous_text=False, vad_filter=True)
                words = []
                for segment in segments:
                    for word in segment.words or []:
                        for token in tokens(word.word):
                            words.append((token,float(word.start),float(word.end),float(word.probability)))
                duration = len(audio) / 16000
                cues={}
                for field in entry['fields']:
                    if field.get('manual') or field.get('choices'):
                        continue
                    alternatives=[]
                    for answer in field['answers']:
                        alternatives.extend(forms(answer,track,field['label']))
                    cue=match(words,alternatives,duration)
                    if cue:
                        cues[field['id']]=cue
                record={'sha256':sha,'duration':round(duration,3),'source':'automatic lexical match; not manually verified','cues':cues}
                cache.write_text(json.dumps(record,separators=(',',':')))
                result[str(track)]=record
                print(f'Track {track:02d}: {len(cues)}/{len(entry["fields"])} keyword matches',flush=True)
    OUTPUT.write_text(json.dumps(result,separators=(',',':')))
    print(f'Original audio replay: {sum(len(t["cues"]) for t in result.values())} automatically matched fields',flush=True)

if __name__=='__main__':
    main()
