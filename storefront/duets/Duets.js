// SPDX-License-Identifier: GPL-3.0-or-later
// Local rehearsal room. No network requests, saved sessions or analytics.
'use strict';
(()=>{
const shelf=globalThis.LocalCast||null;
const el=id=>document.getElementById(id),videos=shelf?[]:[el('va'),el('vb')],cast=[el('a'),el('b')];
const two=n=>String(n).padStart(2,'0'),three=n=>String(n).padStart(3,'0'),wrap=Duet.ring;
const clamp=(value,lo,hi)=>Math.min(hi,Math.max(lo,value));
const actors=new Map(),fingerprints=new Map(Ensemble.map(r=>[r.sha256,r.number]));
const entry=(parent,value,text)=>{const o=new Option(text,String(value));parent.append(o);return o};
const group=(parent,label)=>{let g=document.createElement('optgroup');g.label=label;parent.append(g);return g};
const role=n=>Ensemble[n-1],field=key=>Number(el(key).value);
let left=13,right=45,delay=32,angle=24,extra=0,take=0;
let place=0,tempo=1,playing=false,stageMode=false,stageView=null,stageIssue='',epoch=0,playToken=0;
let candidate=null,changing=0,assemblyTimer=0,busy=false,ready=false,importMessage='',badFiles=false,filmIssue=false;
let lastLabel=-1,selectedClip=['',''];
const text=(id,s)=>el(id).textContent=s;
const pressed=(id,yes)=>el(id).setAttribute('aria-pressed',String(yes));
const codes=()=>[three(left),three(right),delay>0?'+'+delay:String(delay),angle,extra].join('/');
const keyTime=(r,wait=0)=>wrap(r.frame-1+wait);
function buildMenu(){
  for(const [i,t]of Scenes.entries())entry(el('scene'),i,two(i+1)+'  ·  '+t.title);
  entry(el('scene'),-1,'Your pairing').disabled=true;
  for(const s of cast){
    let section;
    for(const r of Ensemble){
      if((r.number-1)%10===0)section=group(s,r.team);
      entry(section,r.number,three(r.number)+'  '+r.job+'  ·  '+r.person);
    }
  }
  for(const id of ['A','B']){
    let parent=group(el('focus'),id==='A'?'A · Left artist':'B · Right artist');
    for(const [key,what]of [['grip','Carried object'],['L','Left hand'],['R','Right hand'],['knees','Knees'],['feet','Footwork'],['face','Face']])
      entry(parent,(id==='A'?'0':'1')+'-'+key,id+' · '+what);
  }
  for(let i=0;i<=80;i++)entry(el('extra'),i,i+' cm');
}
function staticView(note){
  if(!shelf)return;
  setPlay(false);text('wait',note);
  for(const id of ['play','back','forward','speed','scrub','cuea','cueb'])el(id).disabled=true;
}
function message(s,warning=false){text('status',s);el('status').classList.toggle('warning',warning)}
function placeLabels(){
  const f=wrap(Math.floor(place+.0001));
  if(f===lastLabel)return;
  lastLabel=f;el('scrub').value=f+1;text('counter',two(f+1)+' / 96');
}
function filmAt(side,seconds){
  return ((seconds-(side?delay/24:0))%4+4)%4;
}
function setMedia(){
  if(stageMode){if(stageView&&candidate)stageView.pose(0,wrap(place)/24);return}
  for(const [i,v]of videos.entries()){
    if(v.readyState<1)continue;
    const target=filmAt(i,(Math.floor(wrap(place))+.12)/24);
    if(Math.abs(v.currentTime-target)>.0005)v.currentTime=target;
  }
}
function setPlay(value){
  const token=++playToken;
  playing=value;
  epoch=performance.now()-wrap(place)/24/tempo*1000;
  text('play',value?'Pause':'Play');
  videos.forEach(v=>v.pause());
  if(!value)return;
  if(stageMode)return;
  if(!ready||filmIssue)return;
  for(const v of videos)v.playbackRate=tempo;
  Promise.all(videos.map(v=>v.play())).catch(()=>{
    if(token===playToken){playing=false;videos.forEach(v=>v.pause());text('play','Play')}
  });
}
function seek(frame,run=false){
  setPlay(false);place=wrap(Math.round(frame));placeLabels();setMedia();if(run)setPlay(true);
}
function tick(now){
  if(playing){
    if(stageMode){
      if(stageView&&candidate){place=wrap((now-epoch)*.024*tempo);stageView.pose(0,place/24)}
    }else if(ready&&!filmIssue&&!videos[0].seeking){
      const t=videos[0].currentTime||0;
      place=wrap(t*24);
      const goal=filmAt(1,t),e=videos[1].currentTime-goal;
      if(!videos[1].seeking&&Math.abs(e-4*Math.round(e/4))>1.22/24)videos[1].currentTime=goal;
    }
    placeLabels();
  }
  requestAnimationFrame(tick);
}
function playable(){
  if(filmIssue||ready||videos.some((v,i)=>v.readyState<2||!v.currentSrc.endsWith(selectedClip[i]+'.mp4')))return;
  ready=true;el('strips').setAttribute('aria-busy','false');
  if(stageMode)return;
  setMedia();if(playing)setPlay(true);
}
function setStrips(){
  ready=false;filmIssue=false;el('strips').setAttribute('aria-busy','true');
  if(shelf){
    shelf.card(take,left,right);
    for(const id of ['play','back','forward','speed','scrub','cuea','cueb'])el(id).disabled=false;
    text('wait','Setting up the pair…');return;
  }
  text('wait','Opening the two clips…');
  for(const [i,n]of [left,right].entries()){
    const v=videos[i],key='Shift-'+two(1+Math.floor((n-1)/5));
    v.style.left=(-100*((n-1)%5))+'%';v.setAttribute('aria-label',role(n).job+' · '+role(n).moment);
    if(selectedClip[i]!==key||v.error){
      selectedClip[i]=key;v.poster='../Clips/'+key+'.jpg';v.src='../Clips/'+key+'.mp4';v.load();
    }
  }
  playable();
}
function mode(wantStage){
  if(wantStage&&!(stageView&&candidate))return;
  const run=playing;setPlay(false);
  stageMode=wantStage;
  el('strips').hidden=stageMode;el('stage').hidden=el('camera').hidden=!stageMode;
  pressed('films',!stageMode);pressed('model',stageMode);
  text('mode',stageMode?'Drag to orbit · Scroll to zoom':'Original camera angles');
  setMedia();
  if(shelf){
    if(!stageMode&&stageIssue)text('wait',stageIssue);
    text('mode',stageMode?'Drag to orbit · Scroll to zoom':'Studio still');
  }
  if(run&&(stageMode||!filmIssue))setPlay(true);
}
function timing(){
  el('delay').value=delay;
  text('offset',delay===0?'Together':Math.abs(delay)+' fr '+(delay>0?'later':'earlier')+' · '+(Math.abs(delay)/24).toFixed(2)+' s');
  el('earlier').disabled=delay<=-36;el('later').disabled=delay>=36;
  const diff=role(left).frame-role(right).frame;
  el('match').disabled=Math.abs(diff)>36;el('match').title=Math.abs(diff)>36?'These cues are more than 36 frames apart.':'Line up the two marked poses.';
  for(const [i,id]of ['a','b'].entries()){
    const r=role(i?right:left),x=keyTime(r,i?delay:0);
    text('cue'+id,(i?'B':'A')+' · '+r.moment+' · '+two(x+1));
    el('m'+id).style.left=(x/95*100)+'%';
  }
  el('code').value=codes();text('notice','');
  const stage=Duet.layout(role(left),role(right),angle,extra);
  text('space',(stage.mm/1000).toFixed(2)+' m between roots, including reach and props.');
}
function stories(){
  const a=role(left),b=role(right);
  take=Scenes.findIndex(t=>t.left===left&&t.right===right);
  const t=Scenes[take];
  el('scene').value=take;
  text('title',t?t.title:a.person+' and '+b.person);
  text('story',t?t.story:'Try one person’s pause against the other’s movement. Move B earlier or later to change who leads.');
  if(!shelf)el('return').href='../Index.html?actor='+left;
  for(const [i,id]of ['a','b'].entries()){
    const r=i?b:a;
    const s=cast[i];s.value=r.number;for(const opt of s.options)opt.disabled=Number(opt.value)===(i?left:right);
    text('name'+id,(i?'B':'A')+'  ·  '+r.person);
    text('story'+id,r.person+'  ·  '+r.job);text('line'+id,r.moment);text('note'+id,r.note);
    el('focus').querySelectorAll('optgroup')[i].label=(i?'B':'A')+' · '+r.person;
  }
  el('angle').value=angle;el('extra').value=extra;
  timing();
}
function needs(){
  if(shelf)return;
  el('forget').disabled=busy||!actors.size;
  el('needs').replaceChildren();
  for(const n of [left,right]){
    const li=document.createElement('li');li.textContent=role(n).model.split('/').at(-1);
    if(actors.has(n))li.className='ready';el('needs').append(li);
  }
}
function drawState(){
  if(shelf){
    if(stageIssue)message(stageIssue,true);
    else if(candidate)message('Ready · Two rigs, one 4-second loop.');
    return;
  }
  const reminders=[];
  if(importMessage)reminders.push(importMessage);
  if(actors.size)reminders.push(actors.size+' of 100 loaded.');
  else if(!importMessage)reminders.push('You can watch the film strips without files.');
  if(stageIssue)reminders.push(stageIssue);
  else if(candidate)reminders.push('Pair ready.');
  message(reminders.join(' '),badFiles||!!stageIssue);
}
function prepare(automatic=false,defer=false){
  const request=++changing;
  clearTimeout(assemblyTimer);
  candidate=null;el('save').disabled=el('model').disabled=true;needs();
  if(!actors.has(left)||!actors.has(right)){
    if(shelf){
      if(stageMode)mode(false);
      message('Reading the local models…');
      const pair=[left,right];
      Promise.all(pair.map(n=>shelf.read(n))).then(data=>{
        if(request!==changing)return;
        actors.clear();data.forEach((b,i)=>actors.set(pair[i],b));prepare(true);
      }).catch(e=>{
        if(request!==changing)return;
        const hint='Open a complete, extracted copy in a current desktop browser. The included GLBs and Blender scenes work independently.';
        message(hint,true);staticView(hint);
      });
      return;
    }
    if(stageMode)mode(false);
    if(!busy)drawState();
    return;
  }
  function rebuild(){
    if(request!==changing||busy)return;
    try{
      const result=Duet.assemble(role(left),role(right),actors.get(left),actors.get(right),delay,angle,extra);
      candidate=result;el('save').disabled=false;
      if(!stageIssue){
        try{
          if(!stageView)stageView=PairView(el('gl'),el('rig'));
          const model=Duet.read(result.bytes);model.stage=result.stage;
          stageView.load(model);stageView.pose(0,place/24);
          el('model').disabled=false;
          if(automatic||stageMode||shelf)mode(true);
        }catch(e){
          stageIssue='3D preview is unavailable. You can still save the GLB.';mode(false);if(shelf)setPlay(false);
        }
      }
      drawState();
      if(shelf&&stageIssue)staticView(stageIssue);
    }catch(e){candidate=null;mode(false);message(e.message,true)}
  }
  if(defer)assemblyTimer=setTimeout(rebuild,85);else rebuild();
}
function put(pair,at=0,run=playing,view3=stageMode){
  setPlay(false);
  left=pair.left;right=pair.right;delay=pair.delay;angle=pair.angle;extra=pair.extra;
  place=wrap(Math.round(at));lastLabel=-1;
  stories();setStrips();
  if(stageView){stageView.home();el('focus').value='all'}
  prepare(view3);placeLabels();setMedia();
  if(run&&(stageMode||!filmIssue)&&!(shelf&&stageIssue))setPlay(true);
}
function setDelay(next){
  const run=playing;setPlay(false);delay=clamp(Math.round(next),-36,36);
  timing();prepare(false,true);setMedia();if(run)setPlay(true);
}
function chooseArtist(){
  const a=field('a'),b=field('b');
  if(a===b){stories();return}
  put({left:a,right:b,delay,angle,extra},place);
}
function code(){
  const match=/^(\d{1,3})\/(\d{1,3})\/([+-]?\d{1,2})\/(\d{1,2})\/(\d{1,2})$/.exec(el('code').value.trim());
  if(match){
    const [a,b,d,t,g]=match.slice(1).map(Number);
    if(a!==b&&a>=1&&b>=1&&a<=100&&b<=100&&Math.abs(d)<=36&&[0,24,48].includes(t)&&g<=80){
      put({left:a,right:b,delay:d,angle:t,extra:g});text('notice','Cue restored.');return;
    }
  }
  text('notice','Try 013/045/+32/24/0. Choose two different people.');
}
async function load(fileList){
  if(!fileList.length||busy)return;
  if(!globalThis.crypto?.subtle){message('This browser cannot verify the models offline. Use a current desktop browser with Web Crypto.',true);return}
  busy=true;const selected=[...fileList];
  el('browse').disabled=true;el('forget').disabled=true;el('save').disabled=true;
  let bad=0,duplicate=0,read=0;
  const before=actors.size;
  try{
    for(const file of selected){
      message('Checking '+(++read)+' of '+selected.length+'…');
      try{
        if(file.size>2000000||file.size<1000||!file.name.toLowerCase().endsWith('.glb')){bad++;continue}
        const bytes=await file.arrayBuffer();
        const digest=await crypto.subtle.digest('SHA-256',bytes);
        const hex=Array.from(new Uint8Array(digest),n=>n.toString(16).padStart(2,'0')).join('');
        const id=fingerprints.get(hex);
        if(!id){bad++;continue}
        if(actors.has(id)){duplicate++;continue}
        actors.set(id,bytes);
      }catch{bad++}
    }
  }finally{
    busy=false;el('browse').disabled=false;el('files').value='';badFiles=!!bad;
    importMessage=(bad?bad+' skipped. Use original 1.0.0 character GLBs. ':'')+(duplicate?duplicate+' already loaded.':'');
    prepare(actors.size>before||stageMode);
  }
}
function save(){
  if(!candidate||busy)return;
  const u=URL.createObjectURL(new Blob([candidate.bytes],{type:'model/gltf-binary'}));
  const a=document.createElement('a');a.download=candidate.name;a.href=u;
  document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(u),60000);
  message('Prepared '+candidate.name+' for download.');
}
function forget(){
  setPlay(false);actors.clear();importMessage='';badFiles=false;
  el('files').value='';if(stageMode)mode(false);if(stageView)stageView.clear();
  candidate=null;prepare();seek(0);
}
function press(){if(shelf&&!stageMode)return;if(playing)seek(Math.floor(place));else setPlay(true)}
function wire(){
  for(const v of videos){
    v.addEventListener('loadeddata',playable);v.addEventListener('canplay',playable);
    v.addEventListener('error',()=>{
      filmIssue=true;ready=false;el('strips').setAttribute('aria-busy','true');
      text('wait','Keep the Clips folder beside Duets and use a browser with H.264 playback.');
      if(!stageMode)setPlay(false);
    });
  }
  for(const s of cast)s.onchange=chooseArtist;
  el('scene').onchange=()=>put(Scenes[field('scene')]);
  el('next').onclick=()=>put(Scenes[(take+1)%Scenes.length]);
  el('prev').onclick=()=>put(Scenes[((take<0?0:take)+Scenes.length-1)%Scenes.length]);
  el('swap').onclick=()=>put({left:right,right:left,delay:-delay,angle,extra},Math.floor(place)-delay);
  el('delay').oninput=()=>setDelay(field('delay'));
  el('earlier').onclick=()=>setDelay(delay-1);el('later').onclick=()=>setDelay(delay+1);
  el('sync').onclick=()=>setDelay(0);el('match').onclick=()=>setDelay(role(left).frame-role(right).frame);
  el('angle').onchange=el('extra').onchange=()=>{angle=field('angle');extra=field('extra');el('focus').value='all';timing();prepare()};
  el('cuea').onclick=()=>seek(keyTime(role(left)));el('cueb').onclick=()=>seek(keyTime(role(right),delay));
  el('scrub').oninput=()=>seek(field('scrub')-1);
  el('play').onclick=press;
  el('back').onclick=()=>seek(Math.floor(place)-1);el('forward').onclick=()=>seek(Math.floor(place)+1);
  el('speed').onchange=()=>{tempo=field('speed');if(playing)setPlay(true)};
  el('films').onclick=()=>mode(false);el('model').onclick=()=>mode(true);
  el('reset').onclick=()=>{stageView.home();el('focus').value='all'};
  el('front').onclick=()=>stageView.angle(0);
  el('spin').onclick=()=>stageView.angle(Math.PI);
  el('skeleton').onclick=()=>{let on=el('skeleton').getAttribute('aria-pressed')!=='true';pressed('skeleton',on);stageView.rig(on)};
  el('focus').onchange=()=>stageView.focusAt(el('focus').value);
  if(!shelf){
    el('browse').onclick=()=>el('files').click();
    el('files').onchange=()=>load(el('files').files);
    el('forget').onclick=forget;
  }else{
    shelf.init(i=>{put(Scenes[i],0,!matchMedia('(prefers-reduced-motion: reduce)').matches);el('title').scrollIntoView({block:'start'})});
  }
  el('save').onclick=save;
  el('use').onclick=code;el('code').onkeydown=e=>{if(e.key==='Enter')code()};
  el('gl').addEventListener('webglcontextlost',()=>{stageIssue='3D preview stopped. Reopen to restore it. You can still save.';mode(false);el('model').disabled=true;drawState();staticView(stageIssue)});
  document.addEventListener('keydown',e=>{
    if(e.altKey||e.metaKey||e.ctrlKey||shelf&&!stageMode||/^(INPUT|SELECT|CANVAS|SUMMARY)$/.test(e.target.tagName))return;
    if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();press()}
    if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();seek(Math.floor(place)+(e.key==='ArrowLeft'?-1:1))}
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)seek(Math.floor(place))});
}
buildMenu();wire();
const chosen=Number(new URLSearchParams(location.search).get('left'));
let first=Scenes[0];
if(Number.isInteger(chosen)&&chosen>=1&&chosen<=100){
  first=Scenes.find(t=>t.left===chosen);
  if(!first){
    const other=Scenes.find(t=>t.right===chosen);
    first={left:chosen,right:other?other.left:45,delay:other?-other.delay:10,angle:other?other.angle:24,extra:other?other.extra:0};
  }
}
if(shelf&&location.search){
  const s=Number(new URLSearchParams(location.search).get('scene'));
  if(Number.isInteger(s)&&s>=1&&s<=Scenes.length)first=Scenes[s-1];
}
put(first,0,!matchMedia('(prefers-reduced-motion: reduce)').matches,false);
requestAnimationFrame(tick);
})();

