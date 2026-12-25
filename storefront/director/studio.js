/* SPDX-License-Identifier: GPL-3.0-or-later
   Artwork and cast data are covered separately by LICENCE.txt. */
'use strict';
(()=>{
const people=__ROLES__;
const pairings=__PAIRS__;
const el=id=>document.getElementById(id),put=(id,s)=>el(id).textContent=s;
const two=n=>String(n).padStart(2,'0'),three=n=>String(n).padStart(3,'0');
const href=(id,path)=>el(id).setAttribute('href',path);
const movies=[
 ['One More Turn','One-More-Turn/Film/One-More-Turn.mp4','Media/On-the-landing.jpg','One-More-Turn/START.html','Switch camera angles ↗','A kitten turns the wheel twice. A firefighter imitates the cat. A teacher balances a tray of blocks. Sound effects, no dialogue.','A kitten spins a paddle wheel. A firefighter lifts one boot. Watch who copies whom.'],
 ['Duck Crossing','Town-at-Work/Guide/Duck-Crossing.mp4','Town-at-Work/Guide/Vignette.jpg','Town-at-Work/Duck-Crossing.blend','Open the Blender scene ↗','A parent duck and three ducklings pass four people. No sound.','Four people stop for a family of ducks. The baker still has a tray of hot bread to look after.'],
 ['All 100','Town-at-Work-All-100.mp4','Media/All-100.jpg','In-Motion/Index.html','Browse individual takes ↗','Twenty groups of five people play their full four-second performances. No sound.','A familiar chalk square. A forgotten key. A puppet with its own ideas. See all 100 in 80 seconds.'],
 ['16 duets','Town-at-Work-16-Duets.mp4','Media/Duets.jpg','#pairs','Choose one duet ↓','Sixteen pairs with original sound effects and instrumental cues. On the right, a timeline shows one mark per performer. There is no dialogue.','The crossing guard stops for a pocket train. One set of keys sends a doctor back to the door. Watch sixteen pairs find a rhythm.']
];
const movie=el('projector'),clip=el('take'),scene=el('sceneFilm'),films=[...document.querySelectorAll('[data-film]')];
let film=0,who=1,which=1,loaded=0,command=0;
// Fast dragging can issue another seek while a previous seek still has readyState 1.
const pending=new WeakMap();
function stopLoad(v){const finish=pending.get(v);if(finish)finish()}
function metadata(v){
 stopLoad(v);
 if(v.readyState>=1)return Promise.resolve();
 if(v.error)return Promise.reject(new Error('Media unavailable'));
 return new Promise((resolve,reject)=>{
   const ac=new AbortController();
   function end(bad){pending.delete(v);ac.abort();bad?reject(new Error('Media unavailable')):resolve()}
   pending.set(v,()=>end(false));
   v.addEventListener('loadedmetadata',()=>end(false),{signal:ac.signal});
   v.addEventListener('error',()=>end(true),{signal:ac.signal});
 });
}
function cover(){
 movie.controls=false;scene.controls=false;el('filmTools').hidden=false;
 el('toggleMovie').hidden=true;el('startMovie').hidden=false;
 el('muteMovie').hidden=film===1||film===2;
 el('filmRange').value=0;put('filmTime','0:00');
 el('startMovie').setAttribute('aria-label','Play '+movies[film][0]);
}
cover();
el('startMovie').onclick=async()=>{
 try{const focused=document.activeElement===el('startMovie');await movie.play();if(focused&&!movie.paused)el('toggleMovie').focus({preventScroll:true})}
 catch(e){if(e.name!=='AbortError'){el('startMovie').hidden=true;el('filmError').hidden=false;movie.controls=true}}
};
function displayTime(){
 const sec=Math.floor(movie.currentTime||0);
 el('filmRange').value=movie.currentTime||0;put('filmTime',Math.floor(sec/60)+':'+two(sec%60));
}
movie.addEventListener('loadedmetadata',()=>{el('filmRange').max=String(movie.duration);displayTime()});
movie.addEventListener('timeupdate',displayTime);
movie.addEventListener('pause',()=>put('toggleMovie','Play'));
el('filmRange').oninput=e=>{
 if(movie.readyState<1)return;
 movie.pause();movie.currentTime=Math.min(movie.duration-.015,Number(e.target.value));
 el('startMovie').hidden=false;el('toggleMovie').hidden=true;displayTime();
};
el('toggleMovie').onclick=movie.onclick=()=>movie.paused?el('startMovie').onclick():movie.pause();
for(const [v,id]of [[movie,'muteMovie'],[scene,'muteScene']]){
 el(id).onclick=()=>{v.muted=!v.muted;put(id,v.muted?'Unmute':'Mute')};
 v.addEventListener('volumechange',()=>put(id,v.muted?'Unmute':'Mute'));
}
function screen(n){
 if(n===film)return;
 movie.pause();currentScene++;stopLoad(scene);scene.pause();stopTake();
 film=n;
 const [title,src,poster,url,link,note,line]=movies[n];
 movie.poster=poster;movie.src=src;movie.setAttribute('aria-label',title);
 el('filmError').hidden=true;
 href('directFilm',src);href('filmPage',url);put('filmPage',link);put('noteFilm',note);
 document.querySelector('.lead').textContent=line;
 films.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n)));
 cover();movie.load();
}
films.forEach((b,i)=>b.onclick=()=>screen(i));
movie.addEventListener('play',()=>{el('startMovie').hidden=true;el('toggleMovie').hidden=false;put('toggleMovie','Pause');currentScene++;stopLoad(scene);scene.pause();stopTake()});
movie.addEventListener('ended',()=>{movie.currentTime=0;cover()});
movie.addEventListener('error',()=>el('filmError').hidden=false);
function stopTake(){
 command++;stopLoad(clip);
 clip.pause();put('play','Play take');
 el('screen').setAttribute('aria-busy','false');
}
function issue(message){
 stopTake();clip.hidden=true;el('face').hidden=false;
 put('clipStatus',message);loaded=0;
}
async function take(cue){
 if(!cue&&!clip.paused){stopTake();return}
 movie.pause();currentScene++;stopLoad(scene);scene.pause();
 const p=people[who-1],reel=1+Math.floor((who-1)/5),id=++command;
 put('clipStatus','');
 el('screen').setAttribute('aria-busy','true');
 if(loaded!==reel){
   loaded=reel;
   clip.src='In-Motion/Clips/Shift-'+two(reel)+'.mp4';clip.load();
 }
 try{
   if(clip.readyState<1)await metadata(clip);
   if(command!==id)return;
   if(cue){
     clip.pause();clip.currentTime=(p.frame-1+.15)/24;
     put('play','Play take');
   }else{
     if(clip.hidden)clip.currentTime=0;
     await clip.play();
     if(command!==id)return;
     put('play','Pause');
   }
   el('screen').setAttribute('aria-busy','false');el('face').hidden=true;clip.hidden=false;
 }catch(e){
   if(command===id)issue('Check the Clips folder and H.264 playback in this browser.');
 }
}
function selectActor(n){
 who=(n-1+people.length)%people.length+1;
 const p=people[who-1];
 stopTake();clip.hidden=true;clip.style.left=-100*((who-1)%5)+'%';
 el('face').hidden=false;el('face').src='Town-at-Work/'+p.icon;
 el('face').alt=p.person+' with '+p.kit.toLowerCase();
 clip.setAttribute('aria-label',p.person+' · '+p.moment);
 el('actor').value=String(who);
 put('number',three(who)+' · '+p.person+' / '+p.job);
 put('clipStatus','');put('moment',p.moment);put('story',p.note);put('kit',p.kit+' · '+p.team);
 put('cue','Cue · '+p.frame);
 el('cue').setAttribute('aria-label','Show frame '+p.frame);
 href('solo','In-Motion/Index.html?actor='+who);href('partner','Duets/START.html?scene='+p.duet);
 put('partner','Play with '+p.partner+' ↗');put('casting','Duet '+two(p.duet)+' · '+p.sceneTitle);
 for(const [id,key]of [['actorFile','model'],['propFile','prop'],['teamFile','filename'],['actionFile','motion_file']])href(id,'Town-at-Work/'+p[key]);
 for(const b of el('ideas').children)b.setAttribute('aria-pressed',String(Number(b.value)===who));
}
let currentScene=0,sceneProgress=0;
function dial(f){
 el('frame').value=f;
 el('tickNow').style.left=((f-1)*100/95)+'%';
 put('time',two(f)+' / 96');
}
function syncScene(){dial(Math.min(96,1+Math.floor(24*scene.currentTime+.0005)))}
function animateScene(){
 syncScene();
 if(!scene.paused)sceneProgress=requestAnimationFrame(animateScene);
}
function showPoster(){
 currentScene++;stopLoad(scene);scene.pause();el('sceneToggle').hidden=true;el('startScene').hidden=false;el('shot').hidden=false;scene.hidden=true;dial(1);
}
async function showScene(frame,resume=false){
 const queue=++currentScene;
 movie.pause();stopTake();scene.pause();put('sceneMessage','');
 const file=el('movieFile').getAttribute('href');
 const switched=file!==scene.getAttribute('src')||scene.error;
 if(switched){scene.src=file;scene.load()}
 try{
   if(frame)dial(frame);
   if(scene.readyState<1)await metadata(scene);
   if(queue!==currentScene)return;
   scene.playbackRate=Number(el('tempo').value);
   if(frame){
     scene.currentTime=(frame-1+.15)/24;dial(frame);
   }else{
     if(!resume||scene.ended)scene.currentTime=0;
     await scene.play();
     if(queue!==currentScene)return;
   }
   const focused=document.activeElement===el('startScene');
   scene.hidden=false;el('shot').hidden=true;el('startScene').hidden=true;el('sceneToggle').hidden=false;
   put('sceneToggle',scene.paused?'Play':'Pause');
   if(focused)el('sceneToggle').focus({preventScroll:true});
 }catch(e){
   if(queue!==currentScene)return;
   showPoster();put('sceneMessage','Open the scene MP4 in a player with H.264 support.');
 }
}
scene.addEventListener('pause',()=>{cancelAnimationFrame(sceneProgress);put('sceneToggle','Play');if(!scene.hidden)syncScene()});
scene.addEventListener('play',()=>{movie.pause();stopTake();cancelAnimationFrame(sceneProgress);animateScene()});
scene.addEventListener('seeked',()=>{if(!scene.hidden)syncScene()});
scene.addEventListener('ended',()=>{dial(96);put('sceneToggle','Play')});
el('frame').oninput=e=>showScene(Number(e.target.value));
el('tempo').onchange=e=>scene.playbackRate=Number(e.target.value);
el('sceneToggle').onclick=scene.onclick=()=>scene.paused?showScene(undefined,true):scene.pause();
el('shot').onclick=()=>showScene();
el('startScene').onclick=el('again').onclick=()=>showScene();
function selectScene(n){
 showPoster();put('sceneMessage','');
 which=(n-1+pairings.length)%pairings.length+1;
 const s=pairings[which-1],a=people[s.left-1],b=people[s.right-1];
 const cueB=(b.frame-1+s.delay+96)%96+1,url='Duets/START.html?scene='+which;
 el('duet').value=String(which);
 el('shot').src=s.still;el('shot').alt=a.person+' and '+b.person+' · '+s.title;
 put('partners',three(s.left)+' · '+a.person+'  +  '+three(s.right)+' · '+b.person);
 put('name',s.title);put('dialogue',s.story);
 put('times',(which===1?'Spoon':a.person)+' on '+a.frame+'   ·   '+(which===1?'Heel':b.person)+' on '+cueB);
 href('rehearse',url);href('shotLink',s.still);href('pairFile','Duets/'+s.name);
 href('movieFile','In-Motion/Scenes/Scene-'+two(which)+'.mp4');
 href('audioFile','In-Motion/Sound/Scene-'+two(which)+'.wav');
 scene.setAttribute('aria-label',s.title);el('startScene').setAttribute('aria-label','Play '+s.title);
 for(const [letter,frame,person]of [['A',a.frame,a.person],['B',cueB,b.person]]){
   el('tick'+letter).style.left=((frame-1)*100/95)+'%';
   const btn=el('point'+letter);btn.textContent=letter+' · '+frame;
   btn.setAttribute('aria-label','Show '+person+' at frame '+frame);btn.onclick=()=>showScene(frame);
 }
 el('code').value=[three(s.left),three(s.right),(s.delay>0?'+':'')+s.delay,s.angle,s.extra].join('/');
 put('copied','');
}
for(const team of new Set(people.map(r=>r.team))){
 const g=document.createElement('optgroup');g.label=team;
 for(const r of people.filter(r=>r.team===team))g.append(new Option(three(r.number)+' · '+r.person+' / '+r.job,r.number));
 el('actor').append(g);
}
for(const n of [7,48,83,100]){
 const actor=people[n-1],b=document.createElement('button'),pic=document.createElement('img'),span=document.createElement('span'),small=document.createElement('small');
 pic.src='Town-at-Work/'+actor.icon;pic.alt='';b.value=n;
 span.textContent=actor.moment;small.textContent=actor.person+' · '+actor.job;
 span.append(small);b.append(pic,span);
 b.onclick=()=>{selectActor(n);if(matchMedia('(max-width:1080px)').matches)el('cast').scrollIntoView();take(false)};
 el('ideas').append(b);
}
pairings.forEach((s,i)=>el('duet').add(new Option(two(i+1)+' · '+s.title,i+1)));
el('actor').onchange=e=>selectActor(Number(e.target.value));el('duet').onchange=e=>selectScene(Number(e.target.value));
el('back').onclick=()=>selectActor(who-1);el('next').onclick=()=>selectActor(who+1);
el('before').onclick=()=>selectScene(which-1);el('after').onclick=()=>selectScene(which+1);
el('play').onclick=()=>take(false);el('cue').onclick=()=>take(true);
el('code').onclick=e=>e.target.select();
el('copy').onclick=async()=>{
 const code=el('code'),value=code.value;
 let message='Timing code copied.';
 try{await navigator.clipboard.writeText(value)}
 catch(e){code.focus();code.select();message='The code is selected. Use Ctrl+C or ⌘C to copy.'}
 if(code.value===value)put('copied',message);
};
const params=new URLSearchParams(location.search);
function initial(key,limit){
 const n=Number(params.get(key));return Number.isInteger(n)&&n>0&&n<=limit?n:1;
}
selectActor(initial('actor',100));selectScene(initial('scene',16));
function pause(){stopTake();movie.pause();currentScene++;stopLoad(scene);scene.pause()}
window.addEventListener('pagehide',pause);
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});
})();
