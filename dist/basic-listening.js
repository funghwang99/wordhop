(function(){
'use strict';
const base='#/ielts/ielts-35-40/basic-ielts-listening';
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

const units2=[
 [12,1,0,'Cardinal numbers · Listen and repeat',1,[]],
 [13,1,1,'Reading the numbers',1,[]],
 [14,1,2,'Number dictation',1,[list('Write the numbers','14|17|21|24|26|35|49|55|98|42|66|73|88|57')]],
 [15,1,3,'Ticking the numbers you hear',2,[group('Write ✓ (correct) or × (incorrect)','Row 1 · 5|Row 1 · 53|Row 1 · 99|Row 2 · 14|Row 2 · 27|Row 2 · 62|Row 3 · 36|Row 3 · 11|Row 3 · 74|Row 4 · 52|Row 4 · 96|Row 4 · 50|Row 5 · 19|Row 5 · 88|Row 5 · 12|Row 6 · 27|Row 6 · 45|Row 6 · 33|Row 7 · 78|Row 7 · 77|Row 7 · 49','✓|×|✓|×|✓|×|✓|✓|✓|✓|×|×|✓|✓|✓|×|×|×|✓|✓|✓')]],
 [16,1,4,'Which number is it?',1,[list('Number not in the recording','78')]],
 [17,1,5,'Number practice',1,[list('Write the numbers','46|13|26|40|29|18|43|38|12|87')]],
 [18,1,6,'Discriminating between teens and tens',1,[list('Choose the correct number','15|30|14|16|70|19|80|5062|1340|40')]],
 [19,1,7,'Reading the numbers',1,[]],
 [20,1,8,'Number dictation',1,[list('Write the numbers','314|207|145|213|478|523|196|629|229|155|816|960')]],
 [21,1,9,'Circulation of British newspapers',1,[group('Circulation','The Observer|The Independent|The Guardian|Financial Times|Sunday Express|Daily Express|The Sun|Daily Mirror','495483|275447|400856|296634|1544404|1358246|4101988|2496076')]],
 [22,1,10,'Airports in the Southeast of Britain',1,[group('Heathrow','Miles|Km|Passengers per year','20|33|28000000'),group('Gatwick','Miles|Km|Passengers per year','30|50|10000000')]],
 [23,1,11,'Practical problem-solving',1,[group('Write the result','2|3|4|5|6|7|8|9|10|11|12','79|335|545|120|280|4|9|£82|£154.90|£97.73|£331.13')]],
 [24,2,0,'Ordinal numbers · Notes',1,[]],
 [25,2,1,'Reading the ordinal numbers',1,[]],
 [26,2,2,'Ordinal number dictation',1,[list('Write the numbers in words','fourth|first|fifth|third|ninth|seventh|eighteenth|fortieth|fiftieth|ninetieth|twentieth|thirty-second|forty-fourth|fifty-third|one hundredth')]],
 [27,2,3,'Practice with ordinals',1,[list('Choose the ordinal','6th|1st|27th|25th|23rd|3rd|15th|45th|50th|26th')]],
 [28,3,0,'Decimal fractions · Notes',1,[]],
 [29,3,1,"Traffic at Britain's main airports",1,[group('1990 (millions)','Glasgow|Birmingham|Edinburgh|Newcastle|Bristol','3.9|3.5|2.005|1.006|0.008'),group('1993 (millions)','Glasgow|Birmingham|Edinburgh|Newcastle|Bristol','5.2|4.2|2.009|2.001|1.001')]],
 [30,3,2,'Household expenditure',1,[group('1983 (%)','Food|Alcoholic drink|Tobacco|Housing|Recreation, entertainment and education|Other goods and services','15.1|7.1|3.3|15.1|9.2|13.5'),group('1993 (%)','Food|Alcoholic drink|Tobacco|Housing|Recreation, entertainment and education|Other goods and services','11.4|6|2.7|15.4|10.1|19.4')]],
 [31,3,3,'Migration',1,[group('Emigration from Britain','Total number|Other EU countries (%)|Australia, Canada or New Zealand (%)|United States (%)|Commonwealth countries (%)|Middle East (%)|South Africa (%)','227000|25|19|16|13|6|2'),group('Immigration to Britain','Total number|Other EU countries (%)|Australia, Canada or New Zealand (%)|United States (%)|Commonwealth countries (%)|Middle East (%)|South Africa (%)','215900|32|16|8|22|3|3')]],
 [32,3,4,'Interview about the earthquake',1,[group('Local schools prepared? (%)',"Don't know|Yes|No",'32|28|40'),group('Emergency kit at home? (%)','Not sure|Yes|No','4|32|64')]],
 [33,3,5,'British trade',1,[group('Exports (%)','European Union|Other Western Europe|North America|Other developed countries','53|8|14|4'),group('Imports (%)','European Union|Other Western Europe|North America|Other developed countries','50|12|13|7')]],
 [34,4,1,'How much is this?',1,[group('Prices','CD player|Bicycle|TV|Camera|Radio|Binoculars','£120|£90|£269|£199|£49|£69')]],
 [35,4,2,'How much does this cost?',1,[list('Write the prices','£25|£18.50|£30|£40|£90.50|£335|50p|£125|£17.40|60p')]],
 [36,4,3,'Living in London (1)',1,[group('Transport','Bus fare (minimum)|Underground fare (minimum)|Taxi fare (minimum)|Coach fare','40p|50p|£2|£1.20')]],
 [37,4,4,'Living in London (2)',1,[group('Living','Rent for one room|Rent for a one-bedroom flat|Local telephone call|Posting a letter|Bottle of beer|Large washing machine|Small washing machine|Tumble drier|Washing powder','£40|£200|50p|40p|£1.50|£2.50|£1.80|£1.50|£2.40')]],
 [38,4,5,'Living in London (3)',1,[group('Clothes','Shirt|Jacket|Jeans|Running shoes|Warm coat|Light raincoat|Skirt|Day dress','£12|£45|£25|£35|£50|£39|£23|£49')]],
 [39,5,1,'Can you tell me the time?',2,[list('Write the times','2:45|1:30|3:40|9:00|7:20|4:35|5:30|10:10|2:30|11:40|18:30|19:40|5:10|7:20|9:30|8:10')]],
 [40,5,2,'What time does the next train arrive?',1,[list('Choose the time','14:40|12:15|16:13|22:30|18:40')]],
 [41,5,3,'Daily schedules',2,[group('Complete the timetable','Get up — time|7:00–9:00 — activity|Study at school — time|Work again — time|7:30 — activity|Do homework — time|9:30–11:30 — activity|Go to bed — time','6:00|Work|9:30–4:00|5:00–7:00|Have supper|8:00–9:30|Watch TV|11:30')]],
 [42,5,4,"Mike, Susan, and Ellen's day",1,[group('Mike','Job|Gets up at|Gets home at|Goes to bed at','Bank manager|7 am|6 pm|11 pm'),group('Ellen','Job|Gets up at|Gets home at|Goes to bed at','Flight attendant|5 am|9 pm|10 pm'),group('Susan','Job|Gets up at|Gets home at|Goes to bed at','Newspaper reporter|8 am|8 pm|1 am')]],
 [43,6,1,'Inquiry',1,[group('Complete the conversations','1 · Phone|2 · Phone|3 · Phone|3 · Name|4 · Phone|4 · Name|5 · Phone|5 · Name','745 5757|723 9861|8230 3541|Miss Green|6231 7799|Peter White|6401 6589|Sally Smith')]],
 [44,6,2,'Making an appointment',2,[group('Dialogue 1','Name|Day|Time|Phone','Richard Priest|next Monday|10:15|421 7896'),group('Dialogue 2','Name|Day|Time|Phone','Rita Harper|Friday|2:40|563 2860'),group('Dialogue 3','Name|Day|Time|Phone','David Bell|Tuesday|3:30|859 7783')]],
 [45,6,3,'Telephone message (1)',1,[group('Message to Ms. Proctor','From|Day|Time|Room|Call back|Phone','Mr Kale|Tuesday|9:30|214|this afternoon|541 3099')]],
 [46,6,4,'Telephone message (2)',1,[group('Message','To|From|Event|Day|Address|Call back|Phone','Wendy|Sandy Paris|party|Sunday night|Flat 4, 45 Church Road|this evening|361 3759')]],
 [47,6,5,'Telephone message (3)',1,[group('Message','Professor|From|Meeting day|Meeting status|Call back|Phone','White|Kim Grey|Friday|cancelled|this afternoon|545 3250')]],
 [48,7,1,'Days and months',1,[]],
 [49,7,2,'Accommodation',2,[group('Conversation 1','Type of room|Room number|Floor|Cost','single|309|3rd|£14.50'),group('Conversation 2','Type of room|Room number|Floor|Cost','double|135|1st|£25'),group('Conversation 3','Type of room|Room number|Floor|Cost','triple|205|2nd|£30')]],
 [50,7,3,'When does school start?',2,[list('Choose A, B or C','A|C|A|A|A|C|B|B|A|A|C|B')]],
 [51,7,4,'Great names in British history',1,[group('Birth','Henry VIII|Queen Elizabeth I|William Shakespeare|Queen Victoria|Sir Winston Churchill','1491|1533|1564|1819|1874'),group('Death','Henry VIII|Queen Elizabeth I|William Shakespeare|Queen Victoria|Sir Winston Churchill','1547|1603|1616|1901|1965')]],
 [52,7,5,'Find the difference',3,[list("Valentine's Day · write the changed or omitted words from the printed text",'15th|many|been'),list('Easter Eggs','Americans|opened and|a lot of|many'),list("New Year's Eve",'Many|just|bars|many|a yearly'),list('Pancake Day','fifty|actually|Thursday|They|Many|along'),list('Christmas','important|a lot of|Very often|in|Many|brightly|often'),list('Halloween','much|witches and|potatoes|may|the|shirts|However|door')]]
].map(([track,part,number,title,pages,groups])=>({track,part,number,title,pages,groups:groups.length?groups:[{title:'Listen and repeat',fields:[]}]}));
const partNames2=['Cardinals','Ordinals','Decimal Fractions','Money','Time','The Telephone','Dates'];


const numbered=(title,start,answers)=>group(title,answers.split('|').map((_,i)=>String(i+start)).join('|'),answers);
const units3=[
 ex('Health problems',1,[list('Questions 1–7','cold|stuffed up|vitamin C|liquids|back home|chicken soup|cup')]),
 ex('In a camera shop',1,[list('Questions 1–7','cheap|easy|automatic|lens|45 pounds|colour|yellow')]),
 ex('In the restaurant',2,[group('Wife — write the ordered item','Starter|Main course|Vegetable|Dessert|Drink','apple juice|roast beef|carrots|fruit salad|wine'),group('Husband — write the ordered item','Starter|Main course|Vegetable|Dessert|Drink','chicken soup|salmon|peas|chocolate cake|wine')]),
 ex('At the reception desk in a hotel',1,[{title:'Booking details',fields:[f("Customer’s name",'Mr. Collins',['Collins','Mr Collins']),f('When to book','three days ago',['3 days ago']),f('Type of room','single',['single room']),f('Room number','405'),f('Floor','fourth',['4th','4']),f('Day to come','Monday'),f('Day to leave','Friday'),f('Requirement','to wake him up at 7:10 in the morning',['wake him up at 7:10 in the morning','wake up at 7:10','7:10 am','wake-up call at 7:10 am'])]}]),
 ex('Christmas activities',1,[group('Complete the notes','1|2|3|4|5a|5b|6|7a|7b|8','week or two|giving of presents|at the bottom|Christmas morning|end of|the chimney|big turkey dinner|delivers|the Commonwealth|watch football')]),
 ex('Trip to Stonehenge',1,[list('Questions 1–8','host|remains|4000|original|stars and planets|some|sun and moon|calendar')]),
 ex('Marriage',1,[list('Questions 1–8','Korean|younger|20|get married|to work|stay at home|67%|57%')]),
 ex('University campus',1,[group('Write the map letter','1 · Administration Building|2 · Bookstore|3 · Tennis Club|4 · Computer Centre|5 · Cafeteria','A|C|H|I|E')]),
 ex('Music in New Orleans',2,[list('Questions 1–12','Music|jazz|African American|relaxed beat|white musicians|spread|1930s and 1940s|swing|very old musicians|four and a half hours|special requests|money')]),
 ex('Talking to a landlady',1,[{title:'Write × / not allowed, or the condition (posters are the example)',fields:[f('Smoke','not allowed',['×','x','no']),f('Cook in the kitchen',"only before 7 o’clock in the evening",["before 7 o’clock in the evening","before 7 pm","yes but only before 7 o'clock in the evening"]),f('Pets','not allowed',['×','x','no']),f('Watch TV',"not after midnight",["don’t have it on after midnight","yes but don't have it on after midnight","don't have it on after midnight","before midnight"]),f('Have friends to visit','only 2 or 3 friends',['only two or three friends','2 or 3 friends','yes but only 2 or 3 friends']),f('Have a bath','except between 6 and 7 in the evening',['except between 6 and 7 pm','not between 6 and 7 pm','yes except between 6 and 7 in the evening'])]}]),
 ex('The news',1,[{title:'Question 1 · Select three headlines',fields:[{label:'Choose A–G',answers:['C E G'],choices:'A B C D E F G'.split(' ')}]},numbered('Questions 2–14',2,'10:54 a.m.|6.8|southeast|250|serious|buildings|pictures|minimal|green light|60|final exam|20 million U.S.|a week')]),
 ex('Some interesting places to go',2,[numbered('Questions 1–3 · Choose A–D',1,'C|B|D'),numbered('Questions 4–12',4,'night life|well known|disappointed|bigger|Soho|17th|countries|theatres|thirty')]),
 ex('Trip to Belfast',2,[list('Questions 1–13','youngest|400000|village|engineering|shipbuilding|fatal|art gallery|City Hall|concert|9000|warship|rare plants|local')]),
 ex('TV and radio',2,[group('Complete the notes','1|2|3|4|5|6|7a|7b|8a|8b|9|10|11|12a|12b','BBC|IBA|BBC|Pop|Light|Classical music|News|drama|two|BBC 2|the regional|15-20|specialised|very high|worry about')]),
 ex('Sports',1,[list('Questions 1–10','sailing|rowing|Walking|rock climbing|horse riding|cricket|tennis|Outdoors|swimming|ice skating'),numbered('Questions 11–16 · T or F',11,'F|F|T|F|F|T')])
].map((e,i)=>({...e,track:i+53,number:i+1}));


const units4=[
ex('How to grow chives',1,[group('What you need','1|2|3','potting soil|chive seeds|a hole'),group('What to do','4a|4b|5a|5b|6|7a|7b|8a|8b|9|10a|10b|10c|11a|11b|11c|11d','the pot|garden|water|in the pot|10 to 15|a little|lightly|sunny|dry out|two|3 inches|one third of|keep|outside|early spring|perennials|come up')]),
ex('Who invented popcorn?',1,[list('Complete the notes','Indians|thousands of|headdresses|religious|popcorn|Thanksgiving|1621|1930s|a long way|theatres|85 per cent of')]),
ex('Lobsters',1,[list('Complete the notes','alive|voices|heats up|pressure|red|blue-green|yellow|protein')]),
ex('Jumping off the Golden Gate Bridge',1,[list('Complete the notes','Golden Gate Bridge|850|17 people|based on|number of|official|evidence|popular|intentions|a low|91|140|17')]),
ex('Where do ants go in winter?',1,[list('Complete the notes','move deep|collected|all summer|top soil|frozen|varies|a few|40 feet|10 million|12 or more|tennis court|out of the nests|gathering')]),
ex('How crossword puzzles are created',2,[list('Complete the listening notes','1913|Magic|arranged|standard|bestseller|challenge|theme|long words|harder|several days'),{title:'Additional printed crossword · unscored',fields:[]}]),
ex('Koala',1,[list('Complete the notes','two and a half|ears|tail|blue-grey|leaves|sharp|fingers|toe|surprising|pouch|back|attractions')]),
ex('Stamp collecting',2,[list('Complete the notes','all ages|two million|one-cent|1856|exist|50000|a few|cents|a rich|own|a story|a means of|important events|enjoying|all kinds of|everything|specialise')]),
ex('Get the right food to stay slim',1,[group('Second row','Colour|In calories|Food item 1|Food item 2|Food item 3|Food item 4|What you should do','Yellow|Medium|liver|eggs|milk|cheese|Be careful and not eat too much'),group('Third row','Colour|In calories|Food item 1|Food item 2|Food item 3|What you should do','Green|Low|vegetables|seafood|yogurt|Go ahead and eat a lot')]),
ex('Our body systems',2,[group('Question 1','1a|1b|1c|1d|1e|1f|1g','shape|support|protect|brain|lungs and heart|food|spinal cord'),group('Question 2','2a|2b|2c','backbone|bones|neck'),group('Question 3','3a|3b|3c','broken|formed|join'),group('Question 4','4a|4b|4c|4d','X-ray|inside|X-ray|ribs'),group('Question 5','5a|5b|5c|5d','600|skin|food|blood'),group('Question 6','6a|6b|6c','the brain|muscle|controls'),group('Question 7','7a|7b|7c|7d','without|brain|controls|sends out')]),
ex('Inventor of the telephone (1)',2,[list('Complete the notes','1847|deaf people|their lips|became|own school|sound|send|changes')]),
ex('Inventor of the telephone (2)',1,[list('Complete the notes','1875|Bell’s voice|message|Later that same|took place|Cambridge|1877|twenty-one|47000|Europe|gifts|1922|silent')]),
ex('Inventors of the airplane (1)',2,[list('Complete the notes','1867|four years|printing|bicycle|a glider|flight|answered|balance|a pair of|four|built|a success')]),
ex('Inventors of the airplane (2)',1,[list('Complete the notes','controls|tail|power|moved|smooth ride|flights|852|airplane|forty-five|first airplane|seventy-seven|forgotten')]),
ex('Invention of the telegraph (1)',2,[list('Questions 1–3 · Choose A–D','A|B|C'),numbered('Questions 4–14',4,'developed|might|wire|recorded|speed|drawn up|his idea|painter|new|five|instrument')]),
ex('Invention of the telegraph (2)',2,[group('Complete the notes','1|2a|2b|3a|3b|3c|4a|4b|5a|5b|6a|6b|6c','a toy|Congress|laughed at|European|use|anything|$30,000|forty|underground|poles|clearly|12|believe in')])
].map((e,i)=>({...e,track:i+68,number:i+1}));

const variants={'the united states':['USA','US','United States','the USA'],'usa':['United States','US','the United States'],'freshman':['college student'],'department store':['store','a department store'],'concert':['concerts','a concert'],'at weekends':['on weekends','weekends'],'3 hours':['three hours'],'two':['2'],'twice a week':['two times a week','2 times a week'],'once or twice a week':['1 or 2 times a week'],'swimming football':['football swimming','swimming and football','football and swimming'],'efl teacher':['English teacher'],'shopping':['go shopping'],'fast food restaurant':['a fast food restaurant'],'university':['a university'],'next monday 9 am 11 am':['next Monday 9 to 11','next Monday 9 am to 11 am','next Monday from 9 to 11','next Monday 9-11 am']};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm=s=>String(s??'').normalize('NFKC').toLowerCase().replace(/[.,]/g,'').replace(/[’']/g,'').replace(/[\s–—-]+/g,' ').trim();
const two=n=>String(n).padStart(2,'0');
function matches(q,v){if(q.manual||!String(v||'').trim())return false;const raw=String(v).trim();const expected=q.answers[0];if(expected==='T'||expected==='F')return (expected==='T'?['t','true']:['f','false']).includes(raw.toLowerCase());if(q.answers.slice(1).some(a=>norm(a).replace(/[’']/g,'')===norm(raw).replace(/[’']/g,'')))return true;if(/^\d+(\.\d+)?%$/.test(expected)&&/^\d+(\.\d+)?%?$/.test(raw))return Number(expected.slice(0,-1))===Number(raw.replace('%',''));if(expected==='✓'||expected==='×')return (expected==='✓'?['✓','✔','yes','correct','true','v']:['×','x','no','incorrect','false','✗']).includes(raw.toLowerCase());if(/^[\d, ]+$/.test(expected)&&/^[\d, ]+$/.test(raw))return expected.replace(/[ ,]/g,'')===raw.replace(/[ ,]/g,'');if(/^\d+(\.\d+)?$/.test(expected)&&/^\d+(\.\d+)?%?$/.test(raw))return Number(expected)===Number(raw.replace('%',''));if(/^£\d+(\.\d+)?$/.test(expected)){const money=raw.replace(/^£/,'').replace(/\s*pounds?$/i,'');if(/^\d+(\.\d+)?$/.test(money))return Number(money)===Number(expected.slice(1));}if(/^\d+p$/.test(expected)){if(raw.toLowerCase()===expected||raw.toLowerCase()===expected.replace('p',' p')||/^£\d+(\.\d+)?$/.test(raw)&&Math.abs(Number(raw.slice(1))*100-Number(expected.slice(0,-1)))<.001)return true;}if(/^\d+(\.\d+)?$/.test(expected)&&/^\d+(\.\d+)? million$/i.test(raw))return Number(expected)===Number(raw.split(' ')[0])*1e6;if(/^\d+(?:\.\d+)?$/.test(expected)&&raw.includes('.'))return false;if(q.choices)return [...new Set(v.split(' ').filter(Boolean))].sort().join(' ')===q.answers[0].split(' ').sort().join(' ');if(/^\d+(\.\d+)?$/.test(expected))return false;const a=norm(q.answers[0]),b=norm(v);return [a,...(variants[a]||[]).map(norm)].includes(b)||(/^[a-z]+$/.test(a)&&b.replace(/ /g,'')===a)||b==='a '+a||b==='an '+a;}
const memory=new Map();
function load(k){if(memory.has(k))return memory.get(k);try{return JSON.parse(localStorage.getItem(k))||{values:{},checked:false,cues:{}};}catch{return {values:{},checked:false,cues:{}};}}
function save(k,s){memory.set(k,s);try{localStorage.setItem(k,JSON.stringify(s));}catch{}}
let cleanup=()=>{};
function stop(){cleanup();cleanup=()=>{};}
function render({container,hash,header,studentId,mediaReady}){
 stop();
 const parts=String(hash||'').slice(base.length).split('/').filter(Boolean);
 const unit=parts[0]==='unit-4'?4:parts[0]==='unit-3'?3:parts[0]==='unit-2'?2:1;
 if(!['unit-1','unit-2','unit-3','unit-4'].includes(parts[0])){container.innerHTML=header+'<div class="page-heading"><h1>Basic IELTS Listening</h1><p>IELTS 3.5–4.0 · Unit practice</p></div><div class="cards"><a class="nav-card compact" href="'+base+'/unit-1/exercise-1" data-nav="'+base+'/unit-1/exercise-1"><h2>Unit 1 · Names and Places</h2><p>11 exercises · Alphabet, names, places and introductions</p></a><a class="nav-card compact" href="'+base+'/unit-2/exercise-12" data-nav="'+base+'/unit-2/exercise-12"><h2>Unit 2 · Numbers</h2><p>7 parts · 41 audio tracks</p></a><a class="nav-card compact" href="'+base+'/unit-3/exercise-53" data-nav="'+base+'/unit-3/exercise-53"><h2>Unit 3 · Survival English</h2><p>15 exercises · Everyday conversations and talks</p></a><a class="nav-card compact" href="'+base+'/unit-4/exercise-68" data-nav="'+base+'/unit-4/exercise-68"><h2>Unit 4 · Popular Science</h2><p>16 exercises · Scientific and historical topics</p></a></div>';return;}
 const first=unit===4?68:unit===3?53:unit===2?12:1,last=unit===4?83:unit===3?67:unit===2?52:11,unitTitle=unit===4?'Unit 4 · Popular Science':unit===3?'Unit 3 · Survival English':unit===2?'Unit 2 · Numbers':'Unit 1 · Names and Places',media='media/basic-ielts-listening/unit-'+unit+'/';
 if(unit===2)mediaReady=window.WORDHOP_BASIC_LISTENING_UNIT2_MEDIA===true;
 if(unit===3)mediaReady=window.WORDHOP_BASIC_LISTENING_UNIT3_MEDIA===true;
 if(unit===4)mediaReady=window.WORDHOP_BASIC_LISTENING_UNIT4_MEDIA===true;
 let n=Number((parts[1]||'exercise-'+first).replace('exercise-',''));if(!Number.isInteger(n)||n<first||n>last)n=first;
 const x=unit===4?units4[n-68]:unit===3?units3[n-53]:unit===2?units2[n-12]:exercises[n-1],id=two(n),k='wordhop.bil.v1.'+encodeURIComponent(studentId||'guest')+'.'+unit+'.'+n;
 let state=load(k);state.values=state.values||{};state.cues=state.cues||{};
 const fields=x.groups.flatMap((g,i)=>g.fields.map((q,j)=>({...q,id:i+'-'+j})));
 const source=window.WORDHOP_BASIC_LISTENING_KEYWORDS?.[String(n)];
 function keywordCue(fid){const a=source?.cues?.[fid];return Array.isArray(a)&&a.length===2&&a.every(Number.isFinite)&&a[0]>=0&&a[1]>a[0]&&a[1]-a[0]<=16&&a[1]<=source.duration?a:null;}
 const tabs=unit>=3?'<div class="bil-tabrow"><strong>'+esc(unit===4?'Popular Science':'Survival English')+'</strong><nav class="bil-tabs">'+(unit===4?units4:units3).map(e=>'<a class="btn '+(e.track===n?'btn-primary':'')+'" href="'+base+'/unit-'+unit+'/exercise-'+e.track+'" data-nav="'+base+'/unit-'+unit+'/exercise-'+e.track+'" '+(e.track===n?'aria-current="page"':'')+' title="'+esc(e.title)+'">Exercise '+e.number+'</a>').join('')+'</nav></div>':unit===2?partNames2.map((name,i)=>'<div class="bil-tabrow"><strong>Part '+(i+1)+' · '+esc(name)+'</strong><nav class="bil-tabs">'+units2.filter(e=>e.part===i+1).map(e=>'<a class="btn '+(e.track===n?'btn-primary':'')+'" href="'+base+'/unit-2/exercise-'+e.track+'" data-nav="'+base+'/unit-2/exercise-'+e.track+'" '+(e.track===n?'aria-current="page"':'')+' title="'+esc(e.title)+'">'+(e.number?'Exercise '+e.number:'Notes · '+e.track)+'</a>').join('')+'</nav></div>').join(''):[1,2].map(part=>'<div class="bil-tabrow"><strong>Part '+part+' · '+(part===1?'The Letters of the Alphabet':'Getting to Know Each Other')+'</strong><nav class="bil-tabs">'+exercises.map((e,i)=>(part===1?i<3:i>=3)?'<a class="btn '+(i+1===n?'btn-primary':'')+'" href="'+base+'/unit-1/exercise-'+(i+1)+'" data-nav="'+base+'/unit-1/exercise-'+(i+1)+'" '+(i+1===n?'aria-current="page"':'')+' title="'+esc(e.title)+'">Exercise '+(part===1?i+1:i-2)+'</a>':'').join('')+'</nav></div>').join('');
 const groups=x.groups.map((g,i)=>'<section class="bil-group"><h3>'+esc(g.title)+'</h3>'+(!g.fields.length?'<p>This task is not scored.</p>':g.fields.map((q,j)=>{
 const fid=i+'-'+j,v=state.values[fid]||'',checked=state.checked;
 const answer=checked&&q.manual?'<p class="notice">Teacher review required: source key is not legible enough for automatic marking.</p>':checked?'<div class="bil-feedback '+(matches(q,v)?'bil-good':'bil-bad')+'"><strong>'+esc(matches(q,v)?'Correct':'Answer: '+q.answers[0])+'</strong><div class="bil-key-actions"><button type="button" class="btn" data-bil-speak="'+fid+'">Pronounce keyword</button>'+'<button type="button" class="btn" data-bil-replay="'+fid+'" '+(mediaReady&&keywordCue(fid)?'':'disabled')+'>Replay keyword (original)</button>'+(mediaReady&&keywordCue(fid)?'<small>Automatic audio match</small>':'<small>Original keyword timestamp unavailable</small>')+'</div></div>':'';
 return '<div class="bil-field">'+(q.choices?'<fieldset><legend>'+esc(q.label)+'</legend><div class="bil-letters">'+q.choices.map(c=>'<label><input type="checkbox" data-bil-field="'+fid+'" value="'+c+'" '+(v.split(' ').includes(c)?'checked':'')+' '+(checked?'disabled':'')+'> '+c+'</label>').join('')+'</div></fieldset>':'<label><span>'+esc(q.label)+'</span><input data-bil-field="'+fid+'" value="'+esc(v)+'" autocomplete="off" spellcheck="false" '+(checked?'readonly':'')+'></label>')+answer+'</div>';
 }).join(''))+'</section>').join('');
 const scored=fields.filter(q=>!q.manual),score=scored.filter(q=>matches(q,state.values[q.id])).length;
 container.innerHTML=header+'<div class="unit-heading"><div><h1>'+unitTitle+'</h1><p>Basic IELTS Listening · IELTS 3.5–4.0</p></div><a class="btn" href="'+base+'" data-nav="'+base+'">Back to units</a></div><div class="bil-tabbar">'+tabs+'</div><div class="bil-title"><div><p>Track '+id+' · '+(unit>=3?'Exercise '+x.number:'Part '+(unit===2?x.part:n<=3?1:2)+' / '+(unit===2?(x.number?'Exercise '+x.number:'Notes'):'Exercise '+(n<=3?n:n-3)))+'</p><h2>'+esc(x.title)+'</h2></div>'+(mediaReady?'<a class="btn" target="_blank" rel="noopener" href="'+media+'exercise-'+id+'.pdf">Open PDF</a>':'')+'</div>'+(mediaReady?'<audio id="bil-audio" controls preload="none" src="'+media+'track-'+id+'.mp3"></audio>':'<p class="notice">Original PDF and audio media are awaiting upload.</p>')+'<div class="bil-split"><section class="bil-pane"><h3>Original exercise</h3>'+(mediaReady?Array.from({length:x.pages},(_,i)=>'<img loading="lazy" src="'+media+'exercise-'+id+'-'+(i+1)+'.webp" alt="Original exercise, page '+(i+1)+'">').join(''):'<p>The source pages will appear when the media package is published.</p>')+'</section><section class="bil-pane"><h3>Answer sheet</h3><form id="bil-form">'+groups+'<p id="bil-status" role="status">'+(state.checked?'Score: '+score+' / '+scored.length+(n===1?' · Task C counts as one set.':''):'')+'</p><div class="bil-key-actions"><button class="btn btn-primary" type="submit" '+(state.checked||!fields.length?'disabled':'')+'>Check answers</button><button class="btn" type="button" id="bil-reset">Try again</button></div></form></section></div>';
 const form=container.querySelector('#bil-form'),audio=container.querySelector('#bil-audio'),status=container.querySelector('#bil-status');let timer=null,clipEnd=null,generation=0,disposed=false;
 function cancelClip(){if(timer!==null)clearInterval(timer);timer=null;clipEnd=null;}
 function pauseClip(){generation++;cancelClip();if(audio)audio.pause();}
 cleanup=()=>{disposed=true;pauseClip();if(window.speechSynthesis)window.speechSynthesis.cancel();};
 const rerender=()=>render({container,hash,header,studentId,mediaReady});
 form.addEventListener('input',event=>{const t=event.target,fid=t.dataset.bilField;if(!fid||state.checked)return;state.values[fid]=t.type==='checkbox'?[...form.querySelectorAll('[data-bil-field="'+fid+'"]:checked')].map(a=>a.value).join(' '):t.value;save(k,state);});
 form.addEventListener('submit',event=>{event.preventDefault();if(!state.checked){state.checked=true;save(k,state);rerender();}});
 form.addEventListener('click',async event=>{
 const t=event.target.closest('button');if(!t)return;
 if(t.id==='bil-reset'){state={values:{},checked:false,cues:state.cues};save(k,state);rerender();return;}
 const fid=t.dataset.bilSpeak||t.dataset.bilReplay;if(!fid||!state.checked)return;const q=fields.find(q=>q.id===fid);if(!q)return;
 if(t.dataset.bilSpeak){pauseClip();if(!window.speechSynthesis||!window.SpeechSynthesisUtterance){status.textContent='Speech synthesis is unavailable.';return;}window.speechSynthesis.cancel();const word=q.answers[0],utterance=new SpeechSynthesisUtterance(q.choices||n===2?word.replace(/\s/g,'').split('').join(', '):word);utterance.lang='en-GB';window.speechSynthesis.speak(utterance);return;}
 if(!audio)return;
 if(t.dataset.bilReplay){
   const a=keywordCue(fid);if(!a){status.textContent='No reliable original audio match yet.';return;}
   pauseClip();if(window.speechSynthesis)window.speechSynthesis.cancel();
   const token=++generation;
   try{
     audio.currentTime=a[0];clipEnd=a[1];await audio.play();
     if(token!==generation||disposed)return;
     status.textContent='Playing original keyword · '+a[0].toFixed(1)+'–'+a[1].toFixed(1)+'s (automatic match)';
     timer=setInterval(()=>{if(audio.currentTime>=a[1])pauseClip();},30);
   }catch{if(token===generation){pauseClip();status.textContent='Could not replay the original audio.';}}
 }
 });
 if(audio){audio.addEventListener('ended',cancelClip);audio.addEventListener('pause',()=>{if(audio.paused)cancelClip();});}
}
window.WordHopBasicListening={render,stop,exercises,units2,units3,units4,matches};
})();