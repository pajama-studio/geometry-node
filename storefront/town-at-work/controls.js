// SPDX-License-Identifier: GPL-3.0-or-later
// Everything stays on this device. Only original GLBs matching the local index can be read.
'use strict';
(()=>{
 const by=id=>document.getElementById(id),cast=TownIndex.roles,bank=new Map(),available=()=>cast.filter(x=>bank.has(x.number));
 const pad=n=>String(n).padStart(3,'0'),card=n=>cast[n-1];
 const note=(s,ok=false)=>{by('loadnote').textContent=s;by('loadnote').classList.toggle('ready',ok)};
 const warning=s=>{by('warning').textContent=s;by('warning').hidden=!s};
 const fields=[['face','Face & skin','person'],['hair','Hair & headwear','hair'],['coat','Coat & sleeve colours','uniform'],['lower','Trouser & shoe colours','swatch'],['tool','Equipment','kit']];
 let state,history=[],built=null,view=null,clip=0,t=0,running=false,stamp,updating=false,dragLevel=0;
 function showError(e){warning(e.message||String(e))}
 try{view=TownView(by('canvas'),by('bones'))}catch(e){showError(e)}
 by('canvas').addEventListener('webglcontextlost',()=>{stop();warning('The 3D preview paused. Save your GLB and reload this page to restore the view.')});
 function list(){
   const find=by('search').value.trim().toLowerCase(),group=by('group').value,people=by('people');
   people.replaceChildren();const all=available();let matches=0;
   for(const a of all){
     if(group&&group!==a.team)continue;
     if(find&&![a.person,a.code,a.job,a.kit,a.moment,a.team].some(q=>q.toLowerCase().includes(find)))continue;
     const b=document.createElement('button'),img=document.createElement('img'),label=document.createElement('span');
     b.type='button';b.className='actor';b.dataset.number=a.number;b.setAttribute('aria-pressed',a.number===state?.number);
     img.src='../'+a.icon;img.alt='';img.loading='lazy';
     let title=document.createElement('b'),sub=document.createElement('small');
     title.textContent=a.job;sub.textContent=pad(a.number)+' · '+a.person;
     label.append(title,sub);b.append(img,label);people.append(b);
     b.onclick=()=>choose(a.number);matches++;
   }
   if(!matches){const p=document.createElement('p');p.className='empty';p.textContent='No matches in this selection. Try another word or open more character files.';people.appendChild(p)}
   by('count').textContent=(find||group?matches+' shown':all.length+' of 100');
 }
 function filters(){
   const g=by('group'),before=g.value;
   g.replaceChildren(new Option('All teams',''));
   for(const team of new Set(available().map(x=>x.team)))g.add(new Option(team,team));
   if([...g.options].some(x=>x.value===before))g.value=before;
   list(); 
 }
 function options(){
   const a=card(state.number);
   for(const [field,,attr] of fields){
     const control=by(field);
     control.replaceChildren(new Option('Original · '+a[attr],0));
     if(field==='tool')control.add(new Option('Remove equipment',-1));
     for(const r of available()){
       if(r.number===a.number||field==='tool'&&r.fit!==a.fit)continue;
       control.add(new Option(pad(r.number)+' · '+r[attr]+' / '+r.job,r.number));
     }
     control.value=state[field];control.disabled=control.options.length===1;
   }
 }
 function empty(n){return {number:n,face:0,hair:0,coat:0,lower:0,tool:0}}
 function remember(){history.push({...state});if(history.length>40)history.shift()}
 function refresh(){
   const a=card(state.number);
   by('export').disabled=true;built=null;
   try{
     built=TownCast.build(TownIndex,bank,state);
     by('export').disabled=false;
     if(view){view.load(built);warning('')}
   }catch(e){showError(e)}
   by('restore').disabled=!history.length;by('mix').disabled=bank.size<2;
   by('name').textContent=card(state.face||state.number).person;
   by('job').textContent=pad(a.number)+' · '+a.job;
   by('grip').textContent=a.fit==='B'?'Two-handed carry':a.grip+' · '+a.hand;
   by('help').textContent=(state.tool===-1?'Empty hands retain the original grip.':card(state.tool||state.number).kit+'. The list matches this grip.')+' Check the fit during both clips.';
   for(const [field]of fields){by(field).value=state[field];by(field).title=by(field).selectedOptions[0]?.textContent||''}
   updateClip();
 }
 function choose(n){
   if(!bank.has(n))return;
   stop();history=[];state=empty(n);clip=0;t=(card(n).frame-1)/24;
   options();refresh();
   document.querySelectorAll('.actor').forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.number)===n));
   if(!updating&&matchMedia('(max-width:929px)').matches)by('stage').scrollIntoView({block:'start'});
 }
 const end=()=>clip===1?32:clip===0?96:1;
 function draw(){
   view?.pose(clip,t);
   const n=Math.min(end(),Math.floor(t*24+.00001)+1);
   by('time').value=n;by('counter').textContent=n+' / '+end();
 }
 function updateClip(){
   const a=card(state.number),msg=by('cue');
   msg.replaceChildren();
   const b=document.createElement('strong');
   b.textContent=clip===0?a.moment:clip===1?'A walk in place':'Rest pose';
   msg.append(b,document.createTextNode('  ·  '+(clip===0?a.note:clip===1?'Travel '+a.stride_m.toFixed(3)+' m along local +Z in glTF or −Y in Blender over 32 frames at 24 fps.':'Use this unanimated pose to check the fit. Your GLB always includes both clips.')));
   for(const [i,id]of ['moment','walk','still'].entries())by(id).setAttribute('aria-pressed',clip===[0,1,-1][i]);
   by('time').max=end();by('time').disabled=clip===-1;
   by('play').disabled=clip===-1||!view;by('speed').disabled=clip===-1;draw();
 }
 let loopID=0;
 function loop(now){
   if(!running)return;
   const dt=Number.isFinite(stamp)?Math.max(0,Math.min(.24,(now-stamp)/1000)):0;
   stamp=now;t=(t+dt*Number(by('speed').value))%(end()/24);
   draw();loopID=requestAnimationFrame(loop);
 }
 function toggle(v){
   cancelAnimationFrame(loopID);running=v;stamp=null;
   by('play').setAttribute('aria-label',v?'Pause':'Play');
   by('symbol').setAttribute('d',v?'M5 3h4v16H5zM13 3h4v16h-4z':'M6 3v16l13-8Z');
   if(running)loopID=requestAnimationFrame(loop);
 }
 function stop(){toggle(false)}
 for(const [i,id]of ['moment','walk','still'].entries())by(id).onclick=()=>{
   if(!state)return;stop();clip=[0,1,-1][i];t=0;updateClip();if(clip!==-1&&view)toggle(true);
 };
 by('play').onclick=()=>toggle(!running);
 by('time').oninput=()=>{if(state){stop();t=(by('time').valueAsNumber-1)/24;draw()}};
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
 for(const [field,label]of fields){
   const row=document.createElement('label'),select=document.createElement('select');
   row.textContent=label;select.id=field;select.disabled=true;
   row.append(select);by('choices').append(row);
   select.onchange=()=>{remember();state[field]=Number(select.value);refresh()};
 }
 by('mix').onclick=()=>{
   if(!state)return;remember();
   for(const [key]of fields){
     const choices=Array.from(by(key).options,o=>Number(o.value)).filter(n=>n>0&&n!==state[key]);
     state[key]=choices.length?choices[Math.floor(Math.random()*choices.length)]:0;
   }
   refresh();
 };
 by('reset').onclick=()=>{if(state){remember();state=empty(state.number);refresh()}};
 by('restore').onclick=()=>{if(history.length){state=history.pop();refresh()}};
 by('export').onclick=()=>{
   if(!built)return;
   const file=[state.number,...fields.map(([key])=>state[key]===-1?0:state[key]||state.number)].map(pad).join('-');
   const a=document.createElement('a');a.download='Town-'+file+'.glb';
   a.href=URL.createObjectURL(new Blob([built.buffer],{type:'model/gltf-binary'}));document.body.append(a);a.click();a.remove();
   setTimeout(()=>URL.revokeObjectURL(a.href),60000);
 };
 function resetView(){view?.home();document.querySelector('.name').classList.remove('detail');by('subject').value='all';by('angle').value='0.158'}
 by('canvas').onpointermove=e=>{if(e.buttons===1&&!e.shiftKey)by('angle').value='0.158'};by('canvas').ondblclick=resetView;by('home').onclick=resetView;
 by('plus').onclick=()=>view?.magnify(1.25);by('minus').onclick=()=>view?.magnify(.8);
 by('angle').onchange=e=>view?.angle(Number(e.target.value));
 by('subject').onchange=e=>{view?.focusAt(e.target.value);document.querySelector('.name').classList.toggle('detail',e.target.value!=='all')};
 by('rig').onclick=e=>{const val=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',val);view?.rig(val)};
 by('search').oninput=list;by('group').onchange=list;
 by('pick').onclick=()=>by('load').click();
 by('load').onchange=async e=>{const files=Array.from(e.target.files);e.target.value='';await add(files,false)};
 const showDrop=e=>{if(e.dataTransfer.types.includes('Files')){e.preventDefault();by('drop').hidden=false}};
 window.addEventListener('dragenter',e=>{dragLevel++;showDrop(e)});
 window.addEventListener('dragleave',()=>{dragLevel=Math.max(0,dragLevel-1);if(!dragLevel)by('drop').hidden=true});
 window.addEventListener('dragover',showDrop);
 window.addEventListener('drop',e=>{e.preventDefault();dragLevel=0;by('drop').hidden=true;add(Array.from(e.dataTransfer.files),false)});
 async function sample(id){
   let buf=Uint8Array.from(atob(TownSamples[id]),c=>c.charCodeAt(0));
   return new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 }
 async function add(files,first){
   if(updating||files.length===0)return;
   updating=true;stop();by('pick').disabled=true;let bad=0,read=0,last='';
   try{
     if(!crypto?.subtle?.digest)throw Error('Use a modern desktop browser that supports SHA-256 on local files.');
     for(const f of files){
       try{
         let role=first?card(Number(f)):cast.find(a=>a.code+'.glb'===f.name);
         if(!role||!first&&f.size>3500000)throw Error('Choose originals from Characters.');
         let data=await (first?sample(f):f.arrayBuffer());
         let hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),x=>x.toString(16).padStart(2,'0')).join('');
         if(hash!==role.sha256)throw Error('Choose unmodified GLBs from Characters.');
         bank.set(role.number,TownCast.read(data));
       }catch(e){bad++;last=e.message}
       read++;if(!first&&read%5===0)note('Opening '+read+' of '+files.length+'…');
     }
     filterAndLoad();
     if(bad)note(bad+' skipped. '+(first?'Open the original GLBs in Characters to begin.':last));
     else if(bank.size===100)note('All 100 original characters are loaded. Files stay on your device.',true);
     else note('For all 100, select the GLBs inside Characters or drag them here. Files stay on your device.');
   }catch(e){note(e.message)}finally{updating=false;by('pick').disabled=false}
 }
 function filterAndLoad(){
   by('search').value='';by('group').value='';filters();
   if(state){options();refresh();return}
   if(bank.size)choose(bank.has(11)?11:available()[0].number);
 }
 by('pick').disabled=by('mix').disabled=true;add(Object.keys(TownSamples),true);
})();

