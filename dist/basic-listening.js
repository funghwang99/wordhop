(function(){
'use strict';
const base='#/ielts/ielts-35-40/basic-ielts-listening',media='media/basic-ielts-listening/unit-1/';
const f=(label,answer,extra=[])=>({label,answers:[answer,...extra]});
const group=(title,labels,answers)=>({title,fields:labels.split('|').map((l,i)=>f(l,answers.split('|')[i]))});
const list=(title,answers)=>group(title,answers.split('|').map((_,i)=>String(i+1)).join('|'),answers);
const ex=(title,pages,groups)=>({title,pages,groups});
const places='Edinburgh|Newcastle|Liverpool|Glasgow|Cardiff|London|Manchester University|Belfast|Nottingham University|Cambridge University';
const names='Kevin Smith|Sue Jenkins|Peter White|Sally Green|Richard Lee|Mary Snow|Steve Hansen|James Smith|Linda|Chris';
const exercises=[
ex('Identifying the letters of the alphabet',1,[{title:'Task A · Listen and repeat',fields:[]},list('Task B · Write the letters','P|I|F|H|J|K|O|M|R|L|W|T|U|X|S|A|B|E'),{title:'Task C · Circle the letters',fields:[{label:'Select every letter you hear',answers:['F G P H V J W N U R A B Y'],choices:'B P E D G K F M X I A H N Z V C J L O W R T U Y S'.split(' ')}]}]),
ex('Common abbreviations',1,[list('Write the abbreviations','BBC|SOS|WHO|TUC|ECM|SDP|ECE|EEC|IBA|LEA')]),
ex('Names of places',1,[list('Write the place names','Edinburgh|Glasgow|Aberdeen|Dundee|Cardiff|Swansea|Newport|Belfast|Manchester|Leeds|Sheffield|Leicester|Liverpool|Birmingham|Nottingham|Coventry|Bristol|Bradford|London|Brighton')]),
ex('What is his name?',1,[group('Complete the conversations','1 · Last name|2 · First name|2 · Last name|3 · First name|3 · Last name|4 · First name|5 · Friend’s name|5 · Country','Miller|Maria|Tanaka|Sarah|Green|Elena|Paulo|Brazil')]),
ex('Where are they from?',2,[group('Task A · Map',places,names),group('Task B · Complete the sentences',places.split('|').map((v,i)=>(i+1)+' · '+v).join('|'),names)]),
ex('What is your subject?',1,[group('Liz','Where from|Subject','Finland|Computer science'),group('Chris','Where from|Subject','The United States|Engineering'),group('Paulo','Where from|Subject','Japan|English')]),
ex('Introducing yourself',3,[group('Person 1','Name|Occupation|Where from|Sport|How often','Erica|Freshman|Leeds|Swimming|Once or twice a week'),group('Person 2','Name|Occupation|Where from|Likes|Workplace|Where at weekends','Marti Cheen|Salesman|York|Music|Department store|Concert'),group('Person 3','Name|Occupation|How often works|Plans to go|When','Tim Russell|College student|At weekends|Europe|This summer'),group('Person 4','Name|Occupation|Workplace|Plans to go|Hours on Sundays','Linda|High school student|Fast-food restaurant|University|3 hours'),group('Person 5','Name|Occupation|Where from|After work','Rita|Receptionist|Bristol|Shopping'),group('Person 6','Name|Occupation|Where from|Likes|Number of children','Chris|Bank manager|Leeds|Rock music|Two'),group('Person 7','Name|Occupation|Where from|Workplace|Likes|Favourite','Sue|EFL teacher|Manchester|London International School|Drama|Hamlet'),group('Person 8','Name|Where from|Occupation|Workplace|Likes|Kinds of sport|How often','Richard Lee|Birmingham|Doctor|General Hospital|Sports|Swimming, football|Twice a week')]),
ex('Are you from Australia?',1,[group('Rich','Country|Subject','USA|Social Science'),group('Maria','Country|Subject','New Zealand|Chemistry')]),
ex('What is your last name?',1,[group('Linda','Last name|Country|Subject','Mandel|Brazil|Business'),group('Joseph','Last name|Country|Subject','Block|Finland|Engineering'),group('Maclain','First name|Country|Subject','Elena|Mexico|English')]),
ex('The maps of some countries',2,[group('Task A · Map','Japan|Mexico|Germany|Italy|France','Su Hee|Charlie Smith|Shirley Maclain|Emilio Beatty|Marti White'),group('Task B · Ms. Hee','First name|Country|Nationality','Su|Japan|Japanese'),group('Task B · Mr. Smith','First name|Country|Nationality','Charlie|Mexico|Mexican'),group('Task B · Person 3','Surname|First name|Country|Language|When to use the computer','Maclain|Shirley|Germany|German|Next Monday 9 am–11 am'),group('Task B · Person 4','Last name|First name|Country|Nationality','Beatty|Emilio|Italy|Italian'),group('Task B · Person 5','Last name|First name|Country|Language','White|Marti|France|French')]),
ex('This sounds interesting',1,[group('Ann','Where from|Subject','Canada|Biology'),group('Shirley','Where from|Subject','Edinburgh|Engineering'),group('Linda','Where from|Subject','Leeds|Arts')])
];
const variants={'the united states':['USA','US','United States','the USA'],'usa':['United States','US','the United States'],'freshman':['college student'],'department store':['store','a department store'],'concert':['concerts','a concert'],'at weekends':['on weekends','weekends'],'3 hours':['three hours'],'two':['2'],'twice a week':['two times a week','2 times a week'],'once or twice a week':['1 or 2 times a week'],'swimming football':['football swimming','swimming and football','football and swimming'],'efl teacher':['English teacher'],'shopping':['go shopping'],'fast food restaurant':['a fast food restaurant'],'university':['a university'],'next monday 9 am 11 am':['next Monday 9 to 11','next Monday 9 am to 11 am','next Monday from 9 to 11','next Monday 9-11 am']};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm=s=>String(s??'').normalize('NFKC').toLowerCase().replace(/[.,]/g,'').replace(/[\s–—-]+/g,' ').trim();
const two=n=>String(n).padStart(2,'0');
function matches(q,v){if(!String(v||'').trim())return false;if(q.choices)return [...new Set(v.split(' ').filter(Boolean))].sort().join(' ')===q.answers[0].split(' ').sort().join(' ');const a=norm(q.answers[0]),b=norm(v);return [a,...(variants[a]||[]).map(norm)].includes(b)||(/^[a-z]+$/.test(a)&&b.replace(/ /g,'')===a)||b==='a '+a||b==='an '+a;}
const memory=new Map();
function load(k){if(memory.has(k))return memory.get(k);try{return JSON.parse(localStorage.getItem(k))||{values:{},checked:false,cues:{}};}catch{return {values:{},checked:false,cues:{}};}}
function save(k,s){memory.set(k,s);try{localStorage.setItem(k,JSON.stringify(s));}catch{}}
let cleanup=()=>{};
function stop(){cleanup();cleanup=()=>{};}
function render({container,hash,header,studentId,mediaReady}){
 stop();
 const parts=String(hash||'').slice(base.length).split('/').filter(Boolean);
 if(parts[0]!=='unit-1'){container.innerHTML=header+'<div class="page-heading"><h1>Basic IELTS Listening</h1><p>IELTS 3.5–4.0 · Unit practice</p></div><div class="cards"><a class="nav-card compact" href="'+base+'/unit-1/exercise-1" data-nav="'+base+'/unit-1/exercise-1"><h2>Unit 1 · Names and Places</h2><p>11 exercises · Alphabet, names, places and introductions</p></a></div>';return;}
 let n=Number((parts[1]||'exercise-1').replace('exercise-',''));if(!Number.isInteger(n)||n<1||n>11)n=1;
 const x=exercises[n-1],id=two(n),k='wordhop.bil.v1.'+encodeURIComponent(studentId||'guest')+'.1.'+n;
 let state=load(k);state.values=state.values||{};state.cues=state.cues||{};
 const fields=x.groups.flatMap((g,i)=>g.fields.map((q,j)=>({...q,id:i+'-'+j})));
 const tabs=[1,2].map(part=>'<div class="bil-tabrow"><strong>Part '+part+' · '+(part===1?'The Letters of the Alphabet':'Getting to Know Each Other')+'</strong><nav class="bil-tabs">'+exercises.map((e,i)=>(part===1?i<3:i>=3)?'<a class="btn '+(i+1===n?'btn-primary':'')+'" href="'+base+'/unit-1/exercise-'+(i+1)+'" data-nav="'+base+'/unit-1/exercise-'+(i+1)+'" '+(i+1===n?'aria-current="page"':'')+' title="'+esc(e.title)+'">Exercise '+(part===1?i+1:i-2)+'</a>':'').join('')+'</nav></div>').join('');
 const groups=x.groups.map((g,i)=>'<section class="bil-group"><h3>'+esc(g.title)+'</h3>'+(!g.fields.length?'<p>Listen and repeat. This task is not scored.</p>':g.fields.map((q,j)=>{
 const fid=i+'-'+j,v=state.values[fid]||'',checked=state.checked;
 const answer=checked?'<div class="bil-feedback '+(matches(q,v)?'bil-good':'bil-bad')+'"><strong>'+esc(matches(q,v)?'Correct':'Answer: '+q.answers[0])+'</strong><div class="bil-key-actions"><button type="button" class="btn" data-bil-speak="'+fid+'">Pronounce keyword</button>'+(mediaReady?'<button type="button" class="btn" data-bil-replay="'+fid+'" '+(state.cues[fid]?'':'disabled')+'>Replay keyword (original)</button><button type="button" class="text-button" data-bil-mark="'+fid+'">Set clip</button>':'')+'</div></div>':'';
 return '<div class="bil-field">'+(q.choices?'<fieldset><legend>'+esc(q.label)+'</legend><div class="bil-letters">'+q.choices.map(c=>'<label><input type="checkbox" data-bil-field="'+fid+'" value="'+c+'" '+(v.split(' ').includes(c)?'checked':'')+' '+(checked?'disabled':'')+'> '+c+'</label>').join('')+'</div></fieldset>':'<label><span>'+esc(q.label)+'</span><input data-bil-field="'+fid+'" value="'+esc(v)+'" autocomplete="off" spellcheck="false" '+(checked?'readonly':'')+'></label>')+answer+'</div>';
 }).join(''))+'</section>').join('');
 const score=fields.filter(q=>matches(q,state.values[q.id])).length;
 container.innerHTML=header+'<div class="unit-heading"><div><h1>Unit 1 · Names and Places</h1><p>Basic IELTS Listening · IELTS 3.5–4.0</p></div><a class="btn" href="'+base+'" data-nav="'+base+'">Back to units</a></div><div class="bil-tabbar">'+tabs+'</div><div class="bil-title"><div><p>Track '+id+' · Part '+(n<=3?1:2)+' / Exercise '+(n<=3?n:n-3)+'</p><h2>'+esc(x.title)+'</h2></div>'+(mediaReady?'<a class="btn" target="_blank" rel="noopener" href="'+media+'exercise-'+id+'.pdf">Open PDF</a>':'')+'</div>'+(mediaReady?'<audio id="bil-audio" controls preload="none" src="'+media+'track-'+id+'.mp3"></audio>':'<p class="notice">Original PDF and audio media are awaiting upload.</p>')+'<div class="bil-split"><section class="bil-pane"><h3>Original exercise</h3>'+(mediaReady?Array.from({length:x.pages},(_,i)=>'<img loading="lazy" src="'+media+'exercise-'+id+'-'+(i+1)+'.webp" alt="Original exercise, page '+(i+1)+'">').join(''):'<p>The source pages will appear when the media package is published.</p>')+'</section><section class="bil-pane"><h3>Answer sheet</h3><form id="bil-form">'+groups+'<p id="bil-status" role="status">'+(state.checked?'Score: '+score+' / '+fields.length+(n===1?' · Task C counts as one set.':''):'')+'</p><div class="bil-key-actions"><button class="btn btn-primary" type="submit" '+(state.checked?'disabled':'')+'>Check answers</button><button class="btn" type="button" id="bil-reset">Try again</button></div></form></section></div>';
 const form=container.querySelector('#bil-form'),audio=container.querySelector('#bil-audio'),status=container.querySelector('#bil-status');let timer=null,clipEnd=null;
 function cancelClip(){if(timer!==null)clearInterval(timer);timer=null;clipEnd=null;}
 function pauseClip(){cancelClip();if(audio)audio.pause();}
 cleanup=()=>{pauseClip();if(window.speechSynthesis)window.speechSynthesis.cancel();};
 const rerender=()=>render({container,hash,header,studentId,mediaReady});
 form.addEventListener('input',event=>{const t=event.target,fid=t.dataset.bilField;if(!fid||state.checked)return;state.values[fid]=t.type==='checkbox'?[...form.querySelectorAll('[data-bil-field="'+fid+'"]:checked')].map(a=>a.value).join(' '):t.value;save(k,state);});
 form.addEventListener('submit',event=>{event.preventDefault();if(!state.checked){state.checked=true;save(k,state);rerender();}});
 form.addEventListener('click',async event=>{
 const t=event.target.closest('button');if(!t)return;
 if(t.id==='bil-reset'){state={values:{},checked:false,cues:state.cues};save(k,state);rerender();return;}
 const fid=t.dataset.bilSpeak||t.dataset.bilReplay||t.dataset.bilMark;if(!fid||!state.checked)return;const q=fields.find(q=>q.id===fid);if(!q)return;
 if(t.dataset.bilSpeak){pauseClip();if(!window.speechSynthesis||!window.SpeechSynthesisUtterance){status.textContent='Speech synthesis is unavailable.';return;}window.speechSynthesis.cancel();const word=q.answers[0],utterance=new SpeechSynthesisUtterance(q.choices||n===2?word.replace(/\s/g,'').split('').join(', '):word);utterance.lang='en-GB';window.speechSynthesis.speak(utterance);return;}
 if(!audio)return;
 if(t.dataset.bilMark){pauseClip();const old=state.cues[fid]||[Math.max(0,audio.currentTime-2),audio.currentTime+2];const input=window.prompt('Set original keyword clip: start,end in seconds (use the audio player to find the word).',old.join(','));if(input===null)return;const a=input.split(',').map(Number);if(a.length!==2||!a.every(Number.isFinite)||a[0]<0||a[1]<=a[0]||a[1]-a[0]>25||(Number.isFinite(audio.duration)&&a[1]>audio.duration)){status.textContent='Enter a valid clip, at most 25 seconds.';return;}state.cues[fid]=a;save(k,state);t.parentElement.querySelector('[data-bil-replay]').disabled=false;status.textContent='Original audio clip saved on this device.';return;}
 if(t.dataset.bilReplay){const a=state.cues[fid];if(!a)return;pauseClip();if(window.speechSynthesis)window.speechSynthesis.cancel();try{audio.currentTime=a[0];clipEnd=a[1];await audio.play();timer=setInterval(()=>{if(audio.currentTime>=clipEnd)pauseClip();},40);}catch{pauseClip();status.textContent='Could not replay the original audio.';}}
 });
 if(audio){audio.addEventListener('ended',cancelClip);audio.addEventListener('pause',cancelClip);}
}
window.WordHopBasicListening={render,stop,exercises,matches};
})();