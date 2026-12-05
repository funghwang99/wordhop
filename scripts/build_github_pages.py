"""Build WordHop with relative asset URLs for GitHub Pages project sites."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'dist'
OUTPUT = ROOT / '_site'
PREFIX = 'window.WQ_CATALOG = '


def relative_asset(value, folder):
    relative = value.removeprefix('/')
    path = PurePosixPath(relative)
    if path.is_absolute() or '..' in path.parts or not relative.startswith(folder + '/'):
        raise ValueError(f'Unexpected {folder} path: {value}')
    if not (SOURCE / relative).is_file():
        raise FileNotFoundError(relative)
    return relative


def gate_game_pages(catalog):
    books = {book['id']: book for book in catalog['books']}
    units = {unit['id']: unit for unit in catalog['units']}
    for page in (OUTPUT / 'games').glob('*.html'):
        destination = '../'
        match = re.search(r'-unit([0-9]+)\.html$', page.name)
        unit = units.get('bir-unit-' + match[1]) if match else None
        if unit:
            book = books[unit['bookId']]
            route = [book['trackId'], book.get('levelId'), book['id'], unit['id'], 'practice']
            destination += '#/' + '/'.join(part for part in route if part)
        guard = ('<script id="wordhop-game-entry">(() => {'
                 'try { if (window.parent !== window && window.parent.WordHopStudent?.current()) return; } catch {}'
                 'document.documentElement.style.visibility = "hidden";'
                 f'location.replace({json.dumps(destination)});'
                 '})();</script>')
        html, count = re.subn(r'<head>', '<head>' + guard, page.read_text(), count=1, flags=re.IGNORECASE)
        assert count == 1, page
        page.write_text(html)




# Compare the actual packaged recordings against acoustic signatures from the teacher's
# original MP3s. Duration alone does not establish that recordings are identical.
CAM12_AUDIO_REFERENCE = {
    "5-1": [500.429,"os0r0ssnprrD0km0j000ssenmn0Efr0ppqqrkookromplrspqio0p000000pumiolllsppormoonmpondoqXsnk0o000000i"],
    "5-2": [408.190,"tlSp0000000000q0qqepoqosorrolpnp0lpokoaohppmsrnoleoosrpnm0lo0000qirpspvrtmlmmkqqpoqtl00e00000000"],
    "5-3": [398.029,"pqpr000000mp0qrnlttrrsssvnqmstjjtnmqvvpqbqs0ki00000000q0toeqrsunqnqntutqqbwsmrswmrotcps000000000"],
    "5-4": [528.040,"on0000000000jppruriqgtqttjqrsmsqrnqssoqjsqro0rmsnqroqsoqqpnprpqqltqrpqsi0trrrqtrpqqqnm0S0000000o"],
    "6-1": [540.866,"q0mppr000pq000000rmfdqh0oZp0imcbolnnmnmpknklqoknqiqpom0q000000qondoslmgphqZsngpmqomllhilro00000n"],
    "6-2": [469.291,"or0n0000000n0pipnom0ph0lojhooqpBmpookiloogllqpkfltn00000qnnnrXlnlkrqpkrrn8nopnopmlpo1NNlp0000003"],
    "6-3": [430.630,"rqfo00000000qfnmmfrstrplmnosmphjprkllpdpomrnmmmmpZnooln0p000000q0pelqlmmnmqopfmokoikmmqp00000000"],
    "6-4": [516.990,"q0n000000000pskoqopqoojmsqrpnprrpqprootrmqp0koIko0qoqqonrniqqoq0pntqoqplrjlqrrhooldqnj000000000o"],
    "7-1": [546.927,"drm0shorocM00sr0000mlbnnrpnnoqksirLrqrcnopqkondnrppkl0q00000m0lorppiqqrqlqpdrmqpgnpqnjlY0k00000o"],
    "7-2": [435.175,"qip00000000p0qoornprmodonojpqolpoosqYdpklnpmokprqonpspmprppnpn0pV000qirpqrrUpmok0VntPhpq00000000"],
    "7-3": [509.546,"rrq000000p0qjopnqnmklmorsrqlrmrppimnpqhqqpomprqp0r000000pkkolionrprprpmhqmqkqqiqpgjonrn00000000j"],
    "7-4": [490.868,"qrs0000000000r0konlnoo0konqllknmlspmoprflnDlorlognlU0sngpmmkqY2mmkmqeomnonlrniookmloo0k000000qmT"],
    "8-1": [478.460,"rmpNiGp000spr000000qrnksplnj0sm0gslkqknqghkpjeigtjoqndkntlijnMm0000p0tbpqVliflshkkjiqljrk000000c"],
    "8-2": [369.294,"srjo0000000nr0lrtqrorrnopqpkpolRnpp0paropnno0sp00000000q0pqpphoqlpFqqq0lpnspqrqlsres00g0000000o0"],
    "8-3": [465.007,"lip0000q0qrqsqkprpppqrmrpmsrorrqospqtm0q0000000mqrkqntnnqornnqopsuttsrporroupnssrurtgr0hl0000008"],
    "8-4": [474.202,"on00000000000nutqpnotoppnqmntnqmopsvpjqntmoor0ppsoporqs0rposontsppnsorprrmnnpl4orqrtpnq000000nrE"],
}

def verify_cam12_audio(root):
    import array
    import math
    import subprocess
    chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
    result = {}
    for key, (duration, signature) in CAM12_AUDIO_REFERENCE.items():
        t, sec = key.split('-')
        target = OUTPUT / root / 'audio' / f'test-{t}-section-{sec}.m4a'
        try:
            pcm = array.array('h', subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(target),'-ac','1','-ar','4000','-f','s16le','-'], timeout=45))
            n = len(pcm)
            actual_duration = n / 4000
            expected = [chars.index(x) for x in signature]
            assert len(expected) == 96
            samples = []
            for i in range(96):
                center = round(n*(i+1)/97)
                p = pcm[max(0,center-1600):center+1600]
                rms = math.sqrt(sum(x*x for x in p)/max(1,len(p)))
                samples.append(max(0,min(63,round(20*math.log10(max(1,rms))-20))))
            xmean = sum(expected)/96
            ymean = sum(samples)/96
            denom = math.sqrt(sum((x-xmean)**2 for x in expected)*sum((y-ymean)**2 for y in samples))
            corr = sum((x-xmean)*(y-ymean) for x,y in zip(expected,samples))/denom if denom else 0
            ok = abs(actual_duration-duration) < 0.75 and corr >= 0.92
            result[key] = {'matched': ok, 'duration': round(actual_duration,3), 'correlation': round(corr,4)}
        except Exception as err:
            result[key] = {'matched': False, 'reason': str(err)[:200]}
        print('Cam12 acoustic check '+key+': '+json.dumps(result[key]), flush=True)
    with (OUTPUT / 'cambridge12-review.js').open('a',encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_CAMBRIDGE12_AUDIO_MATCH='+json.dumps(result,separators=(',',':'))+';\n')
    print(f"Cam12 acoustic matches: {sum(1 for item in result.values() if item['matched'])}/16 recordings", flush=True)

def activate_cambridge_media(catalog):
    """Add source pages and listening audio only after both verified archive uploads exist."""
    bundles = [
        ROOT / 'cambridge_21_media_tests_5_6.zip',
        ROOT / 'cambridge_21_media_tests_7_8.zip',
    ]
    present = [p.is_file() for p in bundles]
    if not all(present):
        if any(present):
            print('Cambridge media incomplete: upload BOTH Cambridge media ZIPs to the repository root')
        else:
            print('Cambridge media pending: 2 media bundles still need upload')
        return

    root = 'media/cambridge-ielts-academic-21'
    expected = {
        *(f'{root}/pages/page-{n:03d}.webp' for n in range(10, 95)),
        *(f'{root}/audio/test-{t}-section-{s}.m4a' for t in range(5, 9) for s in range(1, 5)),
    }
    seen = set()
    for bundle in bundles:
        with zipfile.ZipFile(bundle) as archive:
            entries = set(archive.namelist())
            manifest = json.loads(archive.read('cambridge_media_manifest.json'))
            hashes = manifest['paths']
            if entries != set(hashes) | {'cambridge_media_manifest.json'}:
                raise ValueError('Cambridge media ZIP file list does not match its manifest: ' + bundle.name)
            if manifest.get('bundle') != bundle.name:
                raise ValueError('Unexpected Cambridge media bundle name')
            for path, digest in hashes.items():
                if path not in expected or path in seen:
                    raise ValueError('Unexpected or duplicate Cambridge media file: ' + path)
                if not re.fullmatch(r'media/cambridge-ielts-academic-21/(pages/page-\d{3}\.webp|audio/test-[5-8]-section-[1-4]\.m4a)', path):
                    raise ValueError('Invalid Cambridge media path: ' + path)
                contents = archive.read(path)
                if hashlib.sha256(contents).hexdigest() != digest:
                    raise ValueError('Media integrity mismatch for ' + path)
                target = OUTPUT / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(contents)
                seen.add(path)
    if seen != expected:
        raise ValueError(f'Cambridge media missing {len(expected-seen)} required assets')
    volume = next(v for v in catalog.get('volumes', []) if v['id'] == 'cambridge-ielts-academic-21')
    volume['mediaRoot'] = root
    for exam in volume['tests']:
        test = int(exam['id'].split('-')[-1])
        exam['audio'] = [f'{root}/audio/test-{test}-section-{n}.m4a' for n in range(1, 5)]
    verify_cam12_audio(root)
    print('Published Cambridge IELTS: 85 original source page images and 16 audio tracks')





def activate_trainer_exam_audio():
    """Publish only SHA-256 verified Exam Practice recordings from uploaded ZIPs."""
    manifest = json.loads((SOURCE / 'trainer/audio-manifest.json').read_text())
    if manifest['book'] != 'trainer' or manifest['mode'] != 'exam':
        raise ValueError('Trainer audio manifest is not Exam Practice')
    expected = {item['src']: item for item in manifest['tracks']}
    if len(expected) != 24 or len({item['track'] for item in expected.values()}) != 24:
        raise ValueError('Expected 24 distinct Listening Exam Practice recordings')
    if any(item['skill'] != 'listening' for item in expected.values()):
        raise ValueError('Only actual exam Listening recordings may be published')
    prohibited = set(manifest['excludedTrainingTracks'])
    if len(prohibited) != 33 or any(item['track'] in prohibited for item in expected.values()):
        raise ValueError('Guided Training audio cannot be published')
    count = 0
    for bundle in manifest['bundles']:
        archive_path = ROOT / bundle['file']
        if not archive_path.is_file():
            print('Trainer audio pending: ' + bundle['file'])
            continue
        subset = {name: item for name, item in expected.items() if item['test'] in bundle['tests']}
        with zipfile.ZipFile(archive_path) as archive:
            package = json.loads(archive.read('trainer-audio-package.json'))
            members = set(archive.namelist())
            if package.get('package') != archive_path.name or package.get('book') != 'trainer' or package.get('mode') != 'exam':
                raise ValueError('Invalid Trainer audio package identity')
            if set(package.get('files', {})) != set(subset) or members != set(subset) | {'trainer-audio-package.json'}:
                raise ValueError('Missing/extra Trainer audio files: ' + archive_path.name)
            if set(package.get('tracks', [])) != {item['track'] for item in subset.values()}:
                raise ValueError('Unlisted or Training source track: ' + archive_path.name)
            for rel, digest in package['files'].items():
                if not re.fullmatch(r'audio/trainer/test-[1-6]/listening-part-[1-4][.]mp3', rel):
                    raise ValueError('Unexpected Trainer audio path: ' + rel)
                blob = archive.read(rel)
                if hashlib.sha256(blob).hexdigest() != digest:
                    raise ValueError('Corrupted Trainer audio file: ' + rel)
                dest = OUTPUT / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(blob)
                count += 1
        print('Published verified Trainer Exam Practice bundle: ' + archive_path.name)
    print(f'Published {count}/24 Trainer Exam Practice Listening audio tracks; 33 Training files excluded')



def activate_cambridge13_media(catalog):
    """Deploy only fully verified media for all four Cambridge IELTS 13 tests."""
    root = 'media/cambridge-ielts-academic-13'
    archives = [ROOT / f'cambridge_13_media_test_{n}.zip' for n in range(1, 5)]
    missing = [p.name for p in archives if not p.is_file()]
    if missing:
        print('Cambridge IELTS Academic 13 media pending: ' + ', '.join(missing))
        return
    expected = {
        *(f'{root}/pages/page-{n:03d}.webp' for n in range(10, 97)),
        *(f'{root}/audio/test-{t}-section-{sec}.mp3' for t in range(1, 5) for sec in range(1, 5))
    }
    seen = set()
    for i, archive_path in enumerate(archives, 1):
        with zipfile.ZipFile(archive_path) as archive:
            manifest = json.loads(archive.read('cambridge_media_manifest.json'))
            files = manifest['paths']
            if manifest.get('bundle') != archive_path.name or manifest.get('source') != 'Cambridge IELTS Academic 13':
                raise ValueError('Wrong Cambridge 13 media archive identity: ' + archive_path.name)
            if set(archive.namelist()) != set(files) | {'cambridge_media_manifest.json'}:
                raise ValueError('Missing or unexpected Cambridge 13 files in ' + archive_path.name)
            start = 10+(i-1)*22
            stop = 96 if i == 4 else start+21
            subset = {
                *(f'{root}/pages/page-{n:03d}.webp' for n in range(start, stop+1)),
                *(f'{root}/audio/test-{i}-section-{sec}.mp3' for sec in range(1, 5))
            }
            if set(files) != subset:
                raise ValueError('Cambridge 13 test '+str(i)+' media does not match expected source pages and audio')
            for rel, sha in files.items():
                payload = archive.read(rel)
                if hashlib.sha256(payload).hexdigest() != sha:
                    raise ValueError('Corrupted Cambridge IELTS 13 media: ' + rel)
                dest = OUTPUT / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(payload)
                seen.add(rel)
    if seen != expected:
        raise ValueError('Cambridge 13 media asset coverage incomplete')
    volume = next(v for v in catalog['volumes'] if v['id'] == 'cambridge-ielts-academic-13')
    volume['mediaRoot'] = root
    for exam in volume['tests']:
        number = int(exam['id'].split('-')[1])
        exam['audio'] = [f'{root}/audio/test-{number}-section-{section}.mp3' for section in range(1, 5)]
    print('Published Cambridge IELTS Academic 13: 87 original book pages and 16 audio tracks')




def activate_cambridge14_media(catalog):
    """Publish original Cambridge IELTS 14 pages and recordings after all four verified ZIPs are uploaded."""
    prefix = 'media/cambridge-ielts-academic-14'
    archives = [ROOT / f'cambridge_14_media_test_{n}.zip' for n in range(1, 5)]
    missing = [p.name for p in archives if not p.is_file()]
    if missing:
        print('Cambridge IELTS Academic 14 media pending: ' + ', '.join(missing))
        return
    page_ranges = {1:(10,31), 2:(32,52), 3:(53,74), 4:(75,96)}
    expected = {
        *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(10, 97)),
        *(f'{prefix}/audio/test-{t}-section-{sec}.mp3' for t in range(1, 5) for sec in range(1, 5)),
    }
    seen = set()
    for test, archive_path in enumerate(archives, 1):
        with zipfile.ZipFile(archive_path) as archive:
            if archive.testzip() is not None:
                raise ValueError('Corrupted ZIP: '+archive_path.name)
            manifest = json.loads(archive.read('cambridge_media_manifest.json'))
            files = manifest['paths']
            lo,hi = page_ranges[test]
            subset = {
                *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(lo, hi+1)),
                *(f'{prefix}/audio/test-{test}-section-{sec}.mp3' for sec in range(1,5)),
            }
            if manifest.get('bundle') != archive_path.name or manifest.get('source') != 'Cambridge IELTS Academic 14' or manifest.get('test') != test or manifest.get('printedPages') != [lo,hi]:
                raise ValueError('Invalid Cambridge 14 package identity: '+archive_path.name)
            if set(files) != subset or set(archive.namelist()) != subset | {'cambridge_media_manifest.json'}:
                raise ValueError('Missing or unexpected Cambridge 14 pages/audio in: '+archive_path.name)
            for rel, expected_hash in files.items():
                if rel in seen or rel not in expected:
                    raise ValueError('Unexpected or repeated Cambridge 14 media path: '+rel)
                payload = archive.read(rel)
                if hashlib.sha256(payload).hexdigest() != expected_hash:
                    raise ValueError('Cambridge IELTS 14 media checksum mismatch: '+rel)
                dest = OUTPUT / rel
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(payload)
                seen.add(rel)
    if seen != expected:
        raise ValueError('Cambridge IELTS 14 media asset coverage incomplete')
    volume = next(v for v in catalog['volumes'] if v['id'] == 'cambridge-ielts-academic-14')
    volume['mediaRoot'] = prefix
    for exam in volume['tests']:
        test = int(exam['id'].split('-')[1])
        exam['audio'] = [f'{prefix}/audio/test-{test}-section-{section}.mp3' for section in range(1, 5)]
    print('Published Cambridge IELTS Academic 14: 87 book page images and all 16 original audio tracks')




def activate_cambridge15_media(catalog):
    """Publish Cam 15 media only if all four teacher-provided ZIPs match their SHA256 manifests."""
    root = 'media/cambridge-ielts-academic-15'
    archives = [ROOT / f'cambridge_15_media_test_{test}.zip' for test in range(1,5)]
    absent = [archive.name for archive in archives if not archive.exists()]
    if absent:
        print('Cambridge IELTS Academic 15 media pending: ' + ', '.join(absent))
        return
    printed_ranges = {1:(10,30),2:(31,51),3:(52,73),4:(74,95)}
    expected = {
        *(f'{root}/pages/page-{page:03d}.webp' for page in range(10,96)),
        *(f'{root}/audio/test-{test}-section-{section}.m4a' for test in range(1,5) for section in range(1,5))
    }
    seen = set()
    for test, path in enumerate(archives,1):
        with zipfile.ZipFile(path) as bundle:
            bad = bundle.testzip()
            if bad:
                raise ValueError('Cambridge IELTS 15 ZIP integrity error: ' + bad)
            manifest = json.loads(bundle.read('cambridge_media_manifest.json'))
            lo,hi = printed_ranges[test]
            subset = {
                *(f'{root}/pages/page-{n:03d}.webp' for n in range(lo,hi+1)),
                *(f'{root}/audio/test-{test}-section-{section}.m4a' for section in range(1,5))
            }
            files = manifest['paths']
            if (manifest.get('bundle') != path.name or manifest.get('source') != 'Cambridge IELTS Academic 15'
                or manifest.get('test') != test or manifest.get('printedPages') != [lo,hi]):
                raise ValueError('Wrong Cambridge IELTS 15 package identity: ' + path.name)
            if set(files) != subset or set(bundle.namelist()) != subset | {'cambridge_media_manifest.json'}:
                raise ValueError('Cambridge IELTS 15 files do not match the test source pages: ' + path.name)
            for rel, expected_digest in files.items():
                if rel in seen or rel not in expected:
                    raise ValueError('Unexpected/duplicated Cambridge IELTS 15 media: ' + rel)
                payload = bundle.read(rel)
                if hashlib.sha256(payload).hexdigest() != expected_digest:
                    raise ValueError('Cambridge IELTS 15 media checksum mismatch: ' + rel)
                out = OUTPUT / rel
                out.parent.mkdir(parents=True,exist_ok=True)
                out.write_bytes(payload)
                seen.add(rel)
    if seen != expected:
        raise ValueError('Cambridge IELTS 15 missing original pages or audio files')
    volume = next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-15')
    volume['mediaRoot'] = root
    for test in volume['tests']:
        n = int(test['id'].split('-')[1])
        test['audio'] = [f'{root}/audio/test-{n}-section-{s}.m4a' for s in range(1,5)]
    print('Published Cambridge IELTS Academic 15: 86 source pages and 16 audio sections')



def activate_cambridge16_media(catalog):
    """Include Cambridge 16 source pages and audio after all four signed manifests validate."""
    prefix = 'media/cambridge-ielts-academic-16'
    bundles = [ROOT / f'cambridge_16_media_test_{n}.zip' for n in range(1,5)]
    missing = [p.name for p in bundles if not p.is_file()]
    if missing:
        print('Cambridge IELTS Academic 16 media pending: ' + ', '.join(missing))
        return
    printed_ranges = {1:(10,31),2:(32,54),3:(55,75),4:(76,97)}
    all_expected = {
        *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(10,98)),
        *(f'{prefix}/audio/test-{n}-section-{s}.m4a' for n in range(1,5) for s in range(1,5))
    }
    seen = set()
    for test, bundle_path in enumerate(bundles,1):
        with zipfile.ZipFile(bundle_path) as z:
            if z.testzip() is not None:
                raise ValueError('Corrupted Cambridge 16 ZIP: ' + bundle_path.name)
            manifest = json.loads(z.read('cambridge_media_manifest.json'))
            lo, hi = printed_ranges[test]
            expected = {
                *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(lo,hi+1)),
                *(f'{prefix}/audio/test-{test}-section-{s}.m4a' for s in range(1,5))
            }
            hashes = manifest['paths']
            if (manifest.get('bundle') != bundle_path.name or
                manifest.get('source') != 'Cambridge IELTS Academic 16' or
                manifest.get('test') != test or
                manifest.get('printedPages') != [lo,hi]):
                raise ValueError('Wrong Cambridge 16 package metadata: ' + bundle_path.name)
            if set(hashes) != expected or set(z.namelist()) != expected | {'cambridge_media_manifest.json'}:
                raise ValueError('Missing or unexpected Cambridge 16 media assets in: ' + bundle_path.name)
            for rel, sha in hashes.items():
                if rel in seen or rel not in all_expected:
                    raise ValueError('Invalid or repeated Cambridge 16 path: ' + rel)
                payload = z.read(rel)
                if hashlib.sha256(payload).hexdigest() != sha:
                    raise ValueError('Cambridge 16 media integrity mismatch: ' + rel)
                out = OUTPUT / rel
                out.parent.mkdir(parents=True,exist_ok=True)
                out.write_bytes(payload)
                seen.add(rel)
    if seen != all_expected:
        raise ValueError('Cambridge 16 media completeness check failed')
    book = next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-16')
    book['mediaRoot'] = prefix
    for exam in book['tests']:
        n = int(exam['id'].split('-')[1])
        exam['audio'] = [f'{prefix}/audio/test-{n}-section-{s}.m4a' for s in range(1,5)]
    print('Published Cambridge IELTS Academic 16: 88 original book pages and all 16 listening sections')



def activate_cambridge17_media(catalog):
    """Publish verified Cam 17 media from the original ZIPs or smaller split Test 4 bundles."""
    prefix = 'media/cambridge-ielts-academic-17'
    first_three = [ROOT / f'cambridge_17_media_test_{t}.zip' for t in (1,2,3)]
    full_test4 = ROOT / 'cambridge_17_media_test_4.zip'
    small_test4 = [
        ROOT / 'cambridge_17_media_test_4_pages.zip',
        ROOT / 'cambridge_17_media_test_4_audio_1_2.zip',
        ROOT / 'cambridge_17_media_test_4_audio_3_4.zip',
    ]
    if not all(p.is_file() for p in first_three):
        print('Cambridge 17 media pending: missing one or more Test 1–3 bundles')
        return
    if full_test4.is_file():
        parts = [(p,t,None) for t,p in enumerate(first_three,1)] + [(full_test4,4,None)]
    elif all(p.is_file() for p in small_test4):
        parts = [(p,t,None) for t,p in enumerate(first_three,1)] + [
            (small_test4[0],4,'pages'),
            (small_test4[1],4,'audio_1_2'),
            (small_test4[2],4,'audio_3_4'),
        ]
    else:
        print('Cambridge 17 Test 4 media pending: upload the full ZIP or ALL THREE smaller ZIPs')
        return

    pages = {f'{prefix}/pages/page-{p:03d}.webp' for p in range(10,96)}
    audio = {f'{prefix}/audio/test-{t}-section-{sec}.mp3'
             for t in range(1,5) for sec in range(1,5)}
    all_expected = pages | audio
    printed_ranges = {1:(10,30), 2:(31,52), 3:(53,74), 4:(75,95)}
    seen = set()
    for archive_path,test,group in parts:
        lo,hi = printed_ranges[test]
        if group == 'pages':
            expected = {f'{prefix}/pages/page-{p:03d}.webp' for p in range(lo,hi+1)}
        elif group in ('audio_1_2','audio_3_4'):
            sections = (1,2) if group == 'audio_1_2' else (3,4)
            expected = {f'{prefix}/audio/test-4-section-{sec}.mp3' for sec in sections}
        else:
            expected = {f'{prefix}/pages/page-{p:03d}.webp' for p in range(lo,hi+1)}
            expected |= {f'{prefix}/audio/test-{test}-section-{sec}.mp3' for sec in range(1,5)}

        with zipfile.ZipFile(archive_path) as archive:
            if archive.testzip() is not None:
                raise ValueError('Corrupted Cambridge 17 media package: '+archive_path.name)
            manifest = json.loads(archive.read('cambridge_media_manifest.json'))
            file_hashes = manifest['paths']
            if (manifest.get('bundle') != archive_path.name or
                manifest.get('source') != 'Cambridge IELTS Academic 17' or
                manifest.get('test') != test):
                raise ValueError('Cambridge 17 media manifest identity mismatch: '+archive_path.name)
            if group is None:
                if manifest.get('printedPages') != [lo,hi] or manifest.get('completeAudio') is not True:
                    raise ValueError('Incomplete original Cambridge 17 media package: '+archive_path.name)
            else:
                if manifest.get('splitPart') != group:
                    raise ValueError('Incorrect split-package label: '+archive_path.name)
                if group == 'pages' and manifest.get('printedPages') != [lo,hi]:
                    raise ValueError('Incorrect scanned page range in '+archive_path.name)
                if group != 'pages' and manifest.get('audioSections') != list(sections):
                    raise ValueError('Incorrect audio sections in '+archive_path.name)
            if set(file_hashes) != expected or set(archive.namelist()) != expected | {'cambridge_media_manifest.json'}:
                raise ValueError('Missing/extra Cam 17 pages or recordings: '+archive_path.name)
            for name,digest in file_hashes.items():
                if name in seen or name not in all_expected:
                    raise ValueError('Duplicate or unexpected Cambridge 17 media: '+name)
                content = archive.read(name)
                if hashlib.sha256(content).hexdigest() != digest:
                    raise ValueError('Cambridge 17 media checksum mismatch: '+name)
                destination = OUTPUT / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(content)
                seen.add(name)
    if seen != all_expected:
        raise ValueError('Cambridge 17 requires exactly 86 source pages and 16 Listening recordings')

    book = next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-17')
    book['mediaRoot'] = prefix
    for exam in book['tests']:
        test = int(exam['id'].split('-')[1])
        exam['audio'] = [f'{prefix}/audio/test-{test}-section-{sec}.mp3' for sec in range(1,5)]
    print('Published Cambridge IELTS Academic 17: 86 pages and all 16 recordings.')


def activate_cambridge18_media(catalog):
    """Publish the supplied Cambridge IELTS 18 practice pages and Listening tracks after SHA-256 checks."""
    prefix = 'media/cambridge-ielts-academic-18'
    bundles = [ROOT / f'cambridge_18_media_test_{t}.zip' for t in range(1, 5)]
    absent = [p.name for p in bundles if not p.is_file()]
    if absent:
        print('Cambridge IELTS Academic 18 media pending: ' + ', '.join(absent))
        return

    printed_ranges = {1:(10,31), 2:(32,54), 3:(55,77), 4:(78,98)}
    expected_all = {
        *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(10,99)),
        *(f'{prefix}/audio/test-{t}-section-{section}.mp3' for t in range(1,5) for section in range(1,5)),
    }
    seen = set()
    for test, bundle_path in enumerate(bundles, 1):
        lo, hi = printed_ranges[test]
        expected = {
            *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(lo,hi+1)),
            *(f'{prefix}/audio/test-{test}-section-{section}.mp3' for section in range(1,5)),
        }
        with zipfile.ZipFile(bundle_path) as z:
            if z.testzip() is not None:
                raise ValueError('Cambridge 18 corrupted ZIP archive: ' + bundle_path.name)
            manifest = json.loads(z.read('cambridge_media_manifest.json'))
            hashes = manifest['paths']
            if (manifest.get('bundle') != bundle_path.name or
                manifest.get('source') != 'Cambridge IELTS Academic 18' or
                manifest.get('test') != test or
                manifest.get('printedPages') != [lo,hi] or
                manifest.get('completeAudio') is not True):
                raise ValueError('Wrong Cambridge 18 archive or incorrect test/part identity: ' + bundle_path.name)
            if set(hashes) != expected or set(z.namelist()) != expected | {'cambridge_media_manifest.json'}:
                raise ValueError('Incomplete Cambridge 18 pages/audio package: ' + bundle_path.name)
            for rel, digest in hashes.items():
                if rel in seen or rel not in expected_all:
                    raise ValueError('Unexpected or duplicated Cambridge 18 source file: ' + rel)
                data = z.read(rel)
                if hashlib.sha256(data).hexdigest() != digest:
                    raise ValueError('Cambridge 18 SHA-256 media checksum mismatch: ' + rel)
                dest = OUTPUT / rel
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
                seen.add(rel)
    if seen != expected_all:
        raise ValueError('Cambridge 18 requires exactly 89 original pages and 16 complete MP3 recordings')
    volume = next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-18')
    volume['mediaRoot'] = prefix
    for exam in volume['tests']:
        t = int(exam['id'].split('-')[-1])
        exam['audio'] = [f'{prefix}/audio/test-{t}-section-{s}.mp3' for s in range(1,5)]
    print('Published Cambridge IELTS Academic 18: 89 original pages and all 16 Listening sections')




def activate_cambridge19_media(catalog):
    """Publish Cam 19's four verified media ZIPs, 89 printed book pages and 16 Listening parts."""
    prefix = 'media/cambridge-ielts-academic-19'
    packages = [ROOT / f'cambridge_19_media_test_{test}.zip' for test in range(1,5)]
    absent = [p.name for p in packages if not p.is_file()]
    if absent:
        print('Cambridge IELTS Academic 19 media pending: ' + ', '.join(absent))
        return
    pages_by_test = {1:(10,32),2:(33,54),3:(55,77),4:(78,98)}
    all_expected = {
        *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(10,99)),
        *(f'{prefix}/audio/test-{test}-section-{section}.mp3'
          for test in range(1,5) for section in range(1,5)),
    }
    seen=set()
    for test, bundle_path in enumerate(packages,1):
        lo,hi=pages_by_test[test]
        subset = {
            *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(lo,hi+1)),
            *(f'{prefix}/audio/test-{test}-section-{section}.mp3' for section in range(1,5)),
        }
        with zipfile.ZipFile(bundle_path) as z:
            if z.testzip() is not None:
                raise ValueError('Corrupt Cambridge 19 ZIP archive: ' + bundle_path.name)
            manifest=json.loads(z.read('cambridge_media_manifest.json'))
            hashes=manifest['paths']
            if (manifest.get('bundle')!=bundle_path.name or
                manifest.get('source')!='Cambridge IELTS Academic 19' or
                manifest.get('test')!=test or
                manifest.get('printedPages')!=[lo,hi] or
                manifest.get('completeAudio') is not True):
                raise ValueError('Wrong Cambridge 19 media package identity: '+bundle_path.name)
            if set(hashes)!=subset or set(z.namelist())!=subset | {'cambridge_media_manifest.json'}:
                raise ValueError('Cambridge IELTS 19 has missing/extra pages or audio in '+bundle_path.name)
            for rel,sha in hashes.items():
                if rel in seen or rel not in all_expected:
                    raise ValueError('Unexpected/duplicate Cambridge 19 media path: '+rel)
                payload=z.read(rel)
                if hashlib.sha256(payload).hexdigest()!=sha:
                    raise ValueError('Cambridge IELTS 19 media SHA-256 mismatch: '+rel)
                target=OUTPUT/rel
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(payload)
                seen.add(rel)
    if seen!=all_expected:
        raise ValueError('Cambridge IELTS 19 requires exactly 89 source pages and 16 complete audio tracks')
    book=next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-19')
    book['mediaRoot']=prefix
    for exam in book['tests']:
        n=int(exam['id'].split('-')[-1])
        exam['audio']=[f'{prefix}/audio/test-{n}-section-{part}.mp3' for part in range(1,5)]
    print('Published Cambridge IELTS Academic 19: all 89 original book pages and 16 Listening sections')




def activate_cambridge20_media(catalog):
    """Publish authentic Cambridge 20 pages first; add Listening audio only when real tracks arrive."""
    prefix = 'media/cambridge-ielts-academic-20'
    page_archives = [ROOT / f'cambridge_20_pages_test_{t}.zip' for t in range(1,5)]
    missing = [p.name for p in page_archives if not p.is_file()]
    if missing:
        print('Cambridge IELTS Academic 20 book pages pending: ' + ', '.join(missing))
        return
    expected_ranges = {1:(1,19),2:(20,39),3:(39,58),4:(59,78)}
    expected_pages = {f'{prefix}/pages/page-{p:03d}.webp' for p in range(1,79)}
    seen = {}
    for t, archive_path in enumerate(page_archives,1):
        lo,hi = expected_ranges[t]
        expected = {f'{prefix}/pages/page-{p:03d}.webp' for p in range(lo,hi+1)}
        with zipfile.ZipFile(archive_path) as archive:
            if archive.testzip() is not None:
                raise ValueError('Corrupt Cambridge 20 pages ZIP: '+archive_path.name)
            manifest = json.loads(archive.read('cambridge_media_manifest.json'))
            paths = manifest['paths']
            if (manifest.get('source')!='Cambridge IELTS Academic 20' or
                manifest.get('bundle')!=archive_path.name or
                manifest.get('test')!=t or
                manifest.get('printedPages')!=[lo,hi] or
                manifest.get('audioIncluded') is not False):
                raise ValueError('Incorrect Cambridge 20 page package manifest: '+archive_path.name)
            if set(paths)!=expected or set(archive.namelist())!=expected|{'cambridge_media_manifest.json'}:
                raise ValueError('Unexpected Cambridge 20 page files: '+archive_path.name)
            for path,sha in paths.items():
                data = archive.read(path)
                if hashlib.sha256(data).hexdigest()!=sha:
                    raise ValueError('Incorrect Cambridge 20 page checksum: '+path)
                if path in seen:
                    # Printed page 39 is shared between Test 2 Speaking and Test 3 Listening.
                    if path!=f'{prefix}/pages/page-039.webp' or seen[path]!=sha:
                        raise ValueError('Conflicting Cambridge 20 source page: '+path)
                    continue
                target=OUTPUT/path
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(data)
                seen[path]=sha
    if set(seen)!=expected_pages:
        raise ValueError('Cambridge IELTS 20 requires 78 unique original page scans')

    book=next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-20')
    book['mediaRoot']=prefix
    available=0
    for exam in book['tests']:
        t=int(exam['id'].split('-')[-1])
        audio_bundle=ROOT/f'cambridge_20_audio_test_{t}.zip'
        exam['audio']=[None,None,None,None]
        if not audio_bundle.is_file():
            continue
        expected={f'{prefix}/audio/test-{t}-section-{section}.mp3' for section in range(1,5)}
        with zipfile.ZipFile(audio_bundle) as archive:
            if archive.testzip() is not None:
                raise ValueError('Corrupted Cambridge 20 audio ZIP: '+audio_bundle.name)
            manifest=json.loads(archive.read('cambridge_media_manifest.json'))
            paths=manifest['paths']
            if (manifest.get('source')!='Cambridge IELTS Academic 20' or
                manifest.get('bundle')!=audio_bundle.name or
                manifest.get('test')!=t or
                manifest.get('completeAudio') is not True or
                set(paths)!=expected or
                set(archive.namelist())!=expected|{'cambridge_media_manifest.json'}):
                raise ValueError('Invalid Cambridge 20 audio manifest: '+audio_bundle.name)
            for path,sha in paths.items():
                payload=archive.read(path)
                if hashlib.sha256(payload).hexdigest()!=sha:
                    raise ValueError('Cambridge 20 audio checksum mismatch: '+path)
                if len(payload)<10000:
                    raise ValueError('Cambridge 20 audio too short: '+path)
                dest=OUTPUT/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(payload)
        exam['audio']=[f'{prefix}/audio/test-{t}-section-{section}.mp3' for section in range(1,5)]
        available+=4
    print(f'Published Cambridge IELTS Academic 20: 78 original printed pages and {available}/16 real Listening recordings.')



def activate_cambridge21_2026_media(catalog):
    """Publish 2026 Cambridge IELTS Academic 21 without altering Cam 12's legacy media paths."""
    prefix='media/cambridge-ielts-academic-21-2026'
    archives=[ROOT/f'cambridge_21_media_test_{t}.zip' for t in range(1,5)]
    missing=[p.name for p in archives if not p.is_file()]
    if missing:
        print('Cambridge IELTS Academic 21 media pending: '+', '.join(missing))
        return
    printed={1:(10,31),2:(32,53),3:(54,74),4:(75,96)}
    all_expected={
        *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(10,97)),
        *(f'{prefix}/audio/test-{t}-section-{sec}.mp3' for t in range(1,5) for sec in range(1,5))
    }
    found=set()
    for test,archive_path in enumerate(archives,1):
        lo,hi=printed[test]
        expected={
            *(f'{prefix}/pages/page-{n:03d}.webp' for n in range(lo,hi+1)),
            *(f'{prefix}/audio/test-{test}-section-{sec}.mp3' for sec in range(1,5))
        }
        with zipfile.ZipFile(archive_path) as z:
            corrupted=z.testzip()
            if corrupted:
                raise ValueError('Corrupt Cambridge 21 media archive: '+corrupted)
            manifest=json.loads(z.read('cambridge_media_manifest.json'))
            paths=manifest['paths']
            if (manifest.get('bundle')!=archive_path.name or
                manifest.get('source')!='Cambridge IELTS Academic 21' or
                manifest.get('test')!=test or
                manifest.get('printedPages')!=[lo,hi] or
                manifest.get('completeAudio') is not True):
                raise ValueError('Wrong Cambridge IELTS 21 package metadata: '+archive_path.name)
            if set(paths)!=expected or set(z.namelist())!=expected | {'cambridge_media_manifest.json'}:
                raise ValueError('Cambridge IELTS 21 ZIP has incorrect book pages or audio: '+archive_path.name)
            for path,digest in paths.items():
                if path in found or path not in all_expected:
                    raise ValueError('Repeated/unexpected Cambridge IELTS 21 file: '+path)
                payload=z.read(path)
                if hashlib.sha256(payload).hexdigest()!=digest:
                    raise ValueError('Cambridge IELTS 21 source checksum mismatch: '+path)
                dest=OUTPUT/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(payload)
                found.add(path)
    if found!=all_expected:
        raise ValueError('Cambridge IELTS 21 requires 87 scanned pages and 16 Listening sections')
    volume=next(v for v in catalog['volumes'] if v['id']=='cambridge-ielts-academic-21-2026')
    volume['mediaRoot']=prefix
    for exam in volume['tests']:
        t=int(exam['id'].split('-')[1])
        exam['audio']=[f'{prefix}/audio/test-{t}-section-{sec}.mp3' for sec in range(1,5)]
    print('Published Cambridge IELTS Academic 21 (2026): 87 original pages, all 16 Listening sections')


def verify_cambridge_study_audio(catalog):
    """Enable study replay cues only for exact audio files analyzed for this book."""
    marker = 'window.WORDHOP_CAMBRIDGE_STUDY='
    study = json.loads((SOURCE / 'cambridge-study.js').read_text().split(marker, 1)[1].strip().removesuffix(';'))
    matches = {}
    for code, data in study.items():
        if not data.get('audioSha256'):
            continue
        book, test = code.split('-')
        volume_id = 'cambridge-ielts-academic-' + book + ('-2026' if book == '21' else '')
        volume = next((v for v in catalog['volumes'] if v['id'] == volume_id), None)
        exam = next((e for e in volume['tests'] if e['id'] == 'test-' + test), None) if volume else None
        audio = exam.get('audio', []) if exam else []
        for section, sha in data['audioSha256'].items():
            index = int(section) - 1
            rel = audio[index] if index < len(audio) else None
            target = OUTPUT / rel if isinstance(rel, str) else None
            ok = bool(target and target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == sha)
            key = code + '-' + section
            matches[key] = {'matched': ok}
            print('Cambridge study audio ' + key + ': ' + ('exact SHA256 match' if ok else 'NOT MATCHED'), flush=True)
    with (OUTPUT / 'cambridge12-review.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_CAMBRIDGE_STUDY_AUDIO_MATCH=' + json.dumps(matches, separators=(',', ':')) + ';\n')


def compact_cambridge_study():
    """Keep the editable source formatted; publish an equivalent compact payload."""
    path = OUTPUT / 'cambridge-study.js'
    prefix = 'window.WORDHOP_CAMBRIDGE_STUDY='
    source = path.read_text(encoding='utf-8')
    before, payload = source.split(prefix, 1)
    study = json.loads(payload.strip().removesuffix(';'))
    compact = json.dumps(study, ensure_ascii=False, separators=(',', ':'))
    if json.loads(compact) != study:
        raise ValueError('Cambridge study data changed during compaction')
    published = before + prefix + compact + ';\n'
    path.write_text(published, encoding='utf-8')
    print(f'Cambridge study payload: {len(source.encode("utf-8")):,} -> {len(published.encode("utf-8")):,} bytes')


def publish_basic_listening_media():
    """Publish the cropped exercise images/PDFs and matching recordings, if uploaded."""
    archive = ROOT / 'basic_ielts_listening_unit_1_media.zip'
    if not archive.is_file():
        print('Basic IELTS Listening Unit 1: media archive not uploaded')
        return
    prefix = 'media/basic-ielts-listening/unit-1/'
    counts = [1, 1, 1, 1, 2, 1, 3, 1, 1, 2, 1]
    names = set()
    for n, count in enumerate(counts, 1):
        code = f'{n:02d}'
        names.update({f'exercise-{code}.pdf', f'track-{code}.mp3'})
        names.update(f'exercise-{code}-{p}.webp' for p in range(1, count + 1))
    with zipfile.ZipFile(archive) as package:
        manifest = json.loads(package.read('manifest.json'))
        if set(manifest) != names:
            raise ValueError('Basic IELTS Listening media manifest does not match Unit 1')
        if set(package.namelist()) != {prefix + name for name in names} | {'manifest.json'}:
            raise ValueError('Unexpected files in Basic IELTS Listening archive')
        for name in sorted(names):
            payload = package.read(prefix + name)
            if hashlib.sha256(payload).hexdigest() != manifest[name]:
                raise ValueError('Corrupted Basic IELTS Listening file: ' + name)
            target = OUTPUT / prefix / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
    with (OUTPUT / 'basic-listening.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_BASIC_LISTENING_MEDIA=true;\n')
    print(f'Published Basic IELTS Listening Unit 1: {len(names)} verified media files')


def publish_basic_listening_unit2():
    """Verify all Unit 2 archives before making the exercises available."""
    parts = [(12, 25), (26, 39), (40, 52)]
    archives = [(start, end, ROOT / f'basic_ielts_listening_unit_2_{start}_{end}.zip')
                for start, end in parts]
    if not all(path.is_file() for _, _, path in archives):
        print('Basic IELTS Listening Unit 2: waiting for all three media archives')
        return
    prefix = 'media/basic-ielts-listening/unit-2/'
    counts = [1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,2,1,1,2,1,1,1,1,2,2,1,3]
    for start, end, archive in archives:
        names = set()
        for track in range(start, end + 1):
            code = f'{track:02d}'
            names.update({f'exercise-{code}.pdf', f'track-{code}.mp3'})
            names.update(f'exercise-{code}-{i}.webp' for i in range(1, counts[track - 12] + 1))
        with zipfile.ZipFile(archive) as package:
            manifest = json.loads(package.read('manifest.json'))
            if set(manifest) != names or set(package.namelist()) != {prefix + name for name in names} | {'manifest.json'}:
                raise ValueError(f'Unit 2 media archive has unexpected entries: {archive.name}')
            for name in sorted(names):
                payload = package.read(prefix + name)
                if hashlib.sha256(payload).hexdigest() != manifest[name]:
                    raise ValueError('Corrupted Unit 2 media: ' + name)
                target = OUTPUT / prefix / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(payload)
    with (OUTPUT / 'basic-listening.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_BASIC_LISTENING_UNIT2_MEDIA=true;\n')
    print('Published Basic IELTS Listening Unit 2: 41 audio tracks, 41 PDFs, 49 exercise images')


def publish_basic_listening_unit3():
    archive = ROOT / 'basic_ielts_listening_unit_3_media.zip'
    if not archive.is_file():
        print('Basic IELTS Listening Unit 3: waiting for media archive')
        return
    prefix = 'media/basic-ielts-listening/unit-3/'
    counts = [1,1,2,1,1,1,1,1,2,1,1,2,2,2,1]
    names = set()
    for track, count in zip(range(53,68), counts):
        names.update({f'track-{track}.mp3', f'exercise-{track}.pdf'})
        names.update(f'exercise-{track}-{i}.webp' for i in range(1,count+1))
    with zipfile.ZipFile(archive) as package:
        manifest = json.loads(package.read('manifest.json'))
        if set(manifest) != names or set(package.namelist()) != {prefix + name for name in names} | {'manifest.json'}:
            raise ValueError('Unit 3 media archive contains unexpected entries')
        for name in sorted(names):
            payload = package.read(prefix + name)
            if hashlib.sha256(payload).hexdigest() != manifest[name]:
                raise ValueError('Corrupted Unit 3 media: ' + name)
            target = OUTPUT / prefix / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
    with (OUTPUT / 'basic-listening.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_BASIC_LISTENING_UNIT3_MEDIA=true;\n')
    print('Published Basic IELTS Listening Unit 3: 15 audio tracks, 15 PDFs, 20 exercise images')


def publish_basic_listening_unit4():
    archive = ROOT / 'basic_ielts_listening_unit_4_media.zip'
    if not archive.is_file():
        print('Basic IELTS Listening Unit 4: waiting for media archive')
        return
    prefix = 'media/basic-ielts-listening/unit-4/'
    counts = [1,1,1,1,1,2,1,2,1,2,2,1,2,1,2,2]
    names = set()
    for track, count in zip(range(68,84), counts):
        names.update({f'track-{track}.mp3', f'exercise-{track}.pdf'})
        names.update(f'exercise-{track}-{i}.webp' for i in range(1,count+1))
    with zipfile.ZipFile(archive) as package:
        manifest = json.loads(package.read('manifest.json'))
        if set(manifest) != names or set(package.namelist()) != {prefix + name for name in names} | {'manifest.json'}:
            raise ValueError('Unit 4 media archive contains unexpected entries')
        for name in sorted(names):
            payload = package.read(prefix + name)
            if hashlib.sha256(payload).hexdigest() != manifest[name]:
                raise ValueError('Corrupted Unit 4 media: ' + name)
            target = OUTPUT / prefix / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
    with (OUTPUT / 'basic-listening.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_BASIC_LISTENING_UNIT4_MEDIA=true;\n')
    print('Published Basic IELTS Listening Unit 4: 16 audio tracks, 16 PDFs, 23 exercise images')


def publish_basic_listening_keywords():
    """Only expose cues against identical audio bytes in the published site."""
    path = ROOT / '.bil-keywords/published.json'
    if not path.is_file():
        print('Basic Listening keyword timestamps not generated')
        return
    data = json.loads(path.read_text())
    verified = {}
    for track, item in data.items():
        n = int(track)
        if not 1 <= n <= 83:
            continue
        audio = OUTPUT / f'media/basic-ielts-listening/unit-{1 if n<=11 else 2 if n<=52 else 3 if n<=67 else 4}/track-{n:02d}.mp3'
        if not audio.is_file() or hashlib.sha256(audio.read_bytes()).hexdigest() != item['sha256']:
            continue
        duration = item['duration']
        cues = {k: v for k, v in item['cues'].items()
                if re.fullmatch(r'\d+-\d+', k) and isinstance(v, list) and len(v)==2
                and all(isinstance(x, (int,float)) for x in v)
                and 0 <= v[0] < v[1] <= duration and v[1]-v[0] <= 16}
        verified[track] = {**item, 'cues': cues}
    with (OUTPUT / 'basic-listening.js').open('a', encoding='utf-8') as out:
        out.write('\nwindow.WORDHOP_BASIC_LISTENING_KEYWORDS=' + json.dumps(verified, separators=(',', ':')) + ';\n')
    print(f'Published {sum(len(x["cues"]) for x in verified.values())} original-audio keyword timestamps')


def build():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    # Publish Trainer Exam Practice; original audio is added only when verified.
    shutil.copytree(SOURCE, OUTPUT)
    publish_basic_listening_media()
    publish_basic_listening_unit2()
    publish_basic_listening_unit3()
    publish_basic_listening_unit4()
    publish_basic_listening_keywords()
    # The user-provided source images are packaged as one small GitHub web upload.
    # Extract only the verified Trainer page scans, not the original PDF or training pages.
    trainer_archive = ROOT / 'trainer-original-page-images.zip'
    if trainer_archive.exists():
        manifest = json.loads((SOURCE / 'trainer/exam-pages.json').read_text())
        paths = {page['image'] for test in manifest['tests']
                 for parts in test['skills'].values() for part in parts
                 for page in part['pages']}
        if len(paths) != 114:
            raise ValueError('Expected 114 unique Trainer exam images')
        with zipfile.ZipFile(trainer_archive) as package:
            source_manifest = json.loads(package.read('dist/trainer/exam-pages.json'))
            expected = {page['image']: page['sha256'] for test in source_manifest['tests']
                        for parts in test['skills'].values() for part in parts
                        for page in part['pages']}
            if set(expected) != paths:
                raise ValueError('Trainer image package does not match the exam manifest')
            for rel in sorted(paths):
                if not re.fullmatch(r'assets/(reading|writing|listening|speaking)/trainer-t[1-6]-[a-z]+-p[1-6]-page[12]\.webp', rel):
                    raise ValueError('Invalid Trainer asset path: ' + rel)
                content = package.read('dist/' + rel)
                if hashlib.sha256(content).hexdigest() != expected[rel]:
                    raise ValueError('Corrupted Trainer image: ' + rel)
                target = OUTPUT / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
        print('Published 114 verified original Trainer exam page images')
    else:
        print('Trainer exam pages not published: upload trainer-original-page-images.zip')
    catalog = json.loads((SOURCE / 'data.js').read_text().removeprefix(PREFIX).strip().removesuffix(';'))
    activate_cambridge_media(catalog)
    activate_cambridge13_media(catalog)
    activate_cambridge14_media(catalog)
    activate_cambridge15_media(catalog)
    activate_cambridge16_media(catalog)
    activate_cambridge17_media(catalog)
    activate_cambridge18_media(catalog)
    activate_cambridge19_media(catalog)
    activate_cambridge20_media(catalog)
    activate_cambridge21_2026_media(catalog)
    verify_cambridge_study_audio(catalog)
    compact_cambridge_study()
    activate_trainer_exam_audio()
    retained_files = set()
    word_count = 0
    for unit in catalog['units']:
        source_path = relative_asset(unit['dataFile'], 'units')
        data = json.loads((SOURCE / source_path).read_text())
        assert data['id'] == unit['id']
        # Preserve reviewed teaching sources, but publish only curated CEFR B1+ words
        # for PET. This removes A1/A2 cards from the actual GitHub Pages JSON,
        # not merely from the Flashcards screen.
        if unit['bookId'] in {'simply-pet', 'authentic-1', 'trainer'}:
            selected_ids = set(unit['wordIds'])
            assert len(selected_ids) == unit['wordCount']
            data['words'] = [word for word in data['words'] if word['id'] in selected_ids]
        assert len(data['words']) == unit['wordCount']
        assert [word['id'] for word in data['words']] == unit['wordIds']
        for word in data['words']:
            if word.get('image'):
                word['image'] = relative_asset(word['image'], 'assets')
        content = (json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n').encode()
        filename = unit['id'] + '.' + hashlib.sha256(content).hexdigest()[:12] + '.json'
        (OUTPUT / 'units' / filename).write_bytes(content)
        retained_files.add(filename)
        unit['dataFile'] = 'units/' + filename
        word_count += len(data['words'])
    for file in (OUTPUT / 'units').glob('*.json'):
        if file.name not in retained_files:
            file.unlink()
    (OUTPUT / 'data.js').write_text(PREFIX + json.dumps(catalog, ensure_ascii=False, separators=(',', ':')) + ';\n')
    gate_game_pages(catalog)
    index = (OUTPUT / 'index.html').read_text()
    for asset in ['data.js', 'app.js', 'reading.js', 'listening.js', 'student.js', 'writing.js', 'styles.css', 'flappy.js', 'flappy.css', 'trainer.js', 'trainer.css', 'cambridge.js', 'cambridge12-vocabulary.js', 'cambridge12-review.js', 'cambridge-study.js', 'cambridge-keys.js', 'cambridge13-keys.js', 'cambridge14-keys.js', 'cambridge15-keys.js', 'cambridge16-keys.js', 'cambridge17-keys.js', 'cambridge18-keys.js', 'cambridge19-keys.js', 'cambridge20-keys.js', 'cambridge21-keys.js', 'cambridge.css', 'basic-listening.js', 'basic-listening.css']:
        version = hashlib.sha256((OUTPUT / asset).read_bytes()).hexdigest()[:12]
        # Match the complete attribute value, not a suffix of another asset name.
        pattern = r'((?:src|href)=["\'])' + re.escape(asset) + r'\?v=[^"\s<>]+'
        index, count = re.subn(pattern, lambda match: match.group(1) + asset + '?v=' + version, index)
        if count != 1:
            raise ValueError(f'Expected exactly one versioned reference for {asset}; found {count}')
    (OUTPUT / 'index.html').write_text(index)
    (OUTPUT / '.nojekyll').touch()
    print(f'Built {len(catalog["books"])} books, {len(catalog["units"])} units/tests and {word_count} words in {OUTPUT}')


if __name__ == '__main__':
    build()
