import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {combine,decode,plan,lightPlan,recut} from './merge.cjs';

import * as tray from './tray.cjs';
const book=window.PAJAMA,catalog=book.items,ref=new Map(catalog.map(r=>[r.id,r]));
const by=id=>document.getElementById(id),seq=v=>String(v).padStart(3,'0'),show=(el,yes=true)=>by(el).hidden=!yes,txt=(id,s)=>by(id).textContent=s,pressed=(el,v)=>el.setAttribute('aria-pressed',String(v));
const win=book.id==='LW01',label=book.name.replace(/\s+/g,'-'),stage=by('stage');
const start=book.first||1;
const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const insert=(p,tag,text,cls)=>{const it=document.createElement(tag);if(text!=null)it.textContent=text;if(cls)it.className=cls;p.appendChild(it);return it};
const defaults=()=>({pack:book.id,version:1,ids:[start],columns:1,hour:19,lights:100,active:100,level:0,stagger:true,...(win?{}:{cycle:6,phase:0,reverse:false})});
let state=defaults(),slot=0,wall=false,opened=false,playing=true,cursor=2.5,rate=1,period=6,renderToken=0,toastTimer,drawRefresh,storeTimer,exportBytes,camera,controls,renderer,scene,group,mixer,lights,dirty=true,animPending=false,goodState=null;
let lastLayout=book.examples[0]?{...defaults(),...book.examples[0].opt,ids:book.examples[0].ids.slice()}:null;
function toast(message,duration=0){
 clearTimeout(toastTimer);txt('status',message);show('status',!!message);
 if(duration)toastTimer=setTimeout(()=>show('status',false),duration);
}
function fail(err){show('status',false);show('error');txt('error',String(err?.message||err));}
function saveAs(name,body,mime='application/octet-stream'){
 let url=URL.createObjectURL(body instanceof Blob?body:new Blob([body],{type:mime}));
 const a=insert(document.body,'a');a.href=url;a.download=name;a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),45000)
}
window.storyFiles={};
let req=new Map(),buffers=new Map();
async function media(id,level){
 let key=seq(id)+'-'+level;
 if(buffers.has(key)){
  let data=buffers.get(key);buffers.delete(key);buffers.set(key,data);return data
 }
 if(req.has(key))return req.get(key);
 const p=(async()=>{
  const script=document.createElement('script');
  script.src='Tool/Data/'+key+'.js';
  let loaded=new Promise((yes,no)=>{script.onload=yes;script.onerror=()=>no(new Error("Missing preview for "+key+". Extract the complete ZIP to a folder first."))});
  document.head.appendChild(script);
  try{
   await loaded;
   if(!window.DecompressionStream)throw Error('Use a current browser with gzip support or open the individual models in Models.');
   let raw=window.storyFiles[key];if(typeof raw!=='string')throw Error('Could not read preview '+key);
   let str=atob(raw),arr=new Uint8Array(str.length);
   for(let i=0;i<arr.length;i++)arr[i]=str.charCodeAt(i);
   let buf=new Uint8Array(await new Response(new Blob([arr]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
   if(buf.length!==(id==='Pool'?book.pool.bytes:ref.get(id).files[level].bytes))throw Error('Incomplete model '+key);
   while(buffers.size>=19)buffers.delete(buffers.keys().next().value);
   buffers.set(key,buf);return buf
  }finally{script.remove();delete window.storyFiles[key];req.delete(key)}
 })();
 req.set(key,p);return p
}
function renderCards(){
 let query=by('search').value.trim().toLowerCase(),groupIndex=Number(by('group').value),shown=0;
 let root=by('library');root.replaceChildren();
 for(let info of catalog){
  const name=seq(info.id),text=[name,info.title,info.story,book.groups[info.group]].join(' ').toLowerCase();
  if(groupIndex>=0&&info.group!==groupIndex||!query.split(' ').every(t=>text.includes(t)))continue;
  const card=insert(root,'button',null,'tile');card.dataset.id=info.id;card.title=info.story;
  const img=insert(card,'img');img.alt='';img.src='Guide/Thumbs/'+name+'.jpg';img.loading='lazy';img.width=210;
  insert(card,'span',name,'number');insert(card,'span',info.title,'text');
  card.onclick=()=>{state.ids[slot]=info.id;by('example').value='-1';if(state.beds){state.beds[slot].hidden=false;by('pattern').value='-1'}refresh(!wall&&!state.beds,true);};
  shown++;
 }
 if(!shown)insert(root,'p','Nothing matches. Clear the search or try another collection.','empty small');
 root.scrollTop=0;txt('counter',shown+' / '+catalog.length);
 current();
}
function current(){
 const id=state.ids[slot],info=ref.get(id);
 for(let card of by('library').children)if(card.dataset.id)pressed(card,Number(card.dataset.id)===id);
 txt('groupName',seq(id)+'  /  '+book.groups[info.group].toUpperCase());
 txt('headline',info.title);txt('story',info.story);
 const el=by('original');el.href=info.files[state.level].path;el.download=info.files[state.level].path.split('/').pop();
 txt('original','Original '+seq(id)+' GLB');
}
function sync(){
 current();const ct=state.ids.length;
 const p=plan(state.ids,state);
 if(win){
  pressed(by('single'),!wall);pressed(by('wall'),wall);pressed(by('cutaway'),opened);
  show('slots',wall);show('staggerRow',wall);
  by('columns').value=state.columns;by('rows').value=ct/state.columns;
  by('stagger').checked=state.stagger;
  for(let key of ['hour','lights','active'])by(key).value=state[key];
  txt('hourLabel',('0'+state.hour).slice(-2)+':00');
  for(let [k,flag] of [['lights','lit'],['active','active']]){
   let on=p.filter(e=>e[flag]).length;
   txt(k+'Label',ct===1?on?'On':'Off':on+' / '+ct);
   by(k).step=ct===1?100:1;by(k).value=state[k]
  }
  let g=by('slotgrid');g.replaceChildren();
  g.style.gridTemplateColumns='repeat('+state.columns+',1fr)';
  if(wall)for(let j=0;j<ct;j++){
   let n=ct-state.columns*(Math.floor(j/state.columns)+1)+(j%state.columns);
   const btn=insert(g,'button',null,(n===slot?'active ':'')+(p[n].lit?'lit':''));
   insert(btn,'small');insert(btn,'span',seq(p[n].id));pressed(btn,n===slot);
   btn.title='Slot '+(n+1)+' · '+ref.get(p[n].id).title;btn.setAttribute('aria-label',btn.title);
   btn.onclick=()=>{slot=n;sync();by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'});}
  }
 }
 if(!win){
  const s=localTiming();by('cycle').value=state.cycle;by('phase').value=s.phase;
  by('reverse').checked=s.reverse;
  if(!state.beds)for(let k of ['phase','reverse'])by(k).disabled=false;
  txt('cycleLabel',state.cycle.toFixed(1)+' s');txt('phaseLabel',s.phase+' / 48');
 }
 txt('detail','LOD '+state.level);
 for(let btn of by('levels').children){pressed(btn,Number(btn.dataset.level)===state.level);btn.hidden=Number(btn.dataset.level)>=book.levels}
 txt('stats',ct+' '+(ct>1?'models':'model')+'  ·  '+state.ids.reduce((n,i)=>n+ref.get(i).files[state.level].triangles,0).toLocaleString('en-US')+' triangles');
 txt('download',wall?'Export wall GLB':'Export GLB');if(book.pool)syncPool();
}
let rigging=false,lines=null;
function removeRig(){
 show('spot',false);
 if(lines){
  lines.children.forEach(o=>{o.material.map?.dispose();o.material.dispose()});
  lines.removeFromParent();lines.dispose();lines=null
 }
}
function swing(){
 removeRig();pressed(by('rig'),rigging);dirty=true;
 if(!rigging||!group)return;
 lines=new T.SkeletonHelper(group);
 lines.setColors(new T.Color(0x6f3db4),new T.Color(0x8e58db));lines.frustumCulled=false;lines.renderOrder=22;
 const paper=document.createElement('canvas');paper.width=paper.height=64;
 const ctx=paper.getContext('2d');ctx.fillStyle='#121212';ctx.beginPath();ctx.arc(32,32,31,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#c4db22';ctx.beginPath();ctx.arc(32,32,20,0,Math.PI*2);ctx.fill();
 const map=new T.CanvasTexture(paper);map.colorSpace=T.SRGBColorSpace;
 const dots=new T.Points(lines.geometry,new T.PointsMaterial({size:state.beds?5.2:8.6,sizeAttenuation:false,map,toneMapped:false,transparent:true,depthWrite:false,depthTest:false}));
 dots.frustumCulled=false;dots.renderOrder=23;lines.add(dots);scene.add(lines);
 txt('spot',lines.bones.length+' joints · Point at a joint for its name');show('spot')
}
function jointName(e){
 if(!lines||!camera||!renderer)return;
 const box=renderer.domElement.getBoundingClientRect(),point=new T.Vector3();
 let best=14,word='';
 for(const node of lines.bones){
  point.setFromMatrixPosition(node.matrixWorld).project(camera);
  const d=Math.hypot((1+point.x)*box.width/2+box.left-e.clientX,(1-point.y)*box.height/2+box.top-e.clientY);
  if(d<best&&point.z>-1&&point.z<1){
   best=d;word=node.userData.name||node.name
  }
 }
 txt('spot',word||lines.bones.length+' joints · Point at a joint for its name')
}
function dispose(root){
 if(!root)return;
 const mats=new Set(),textures=new Set(),geometries=new Set();
 root.traverse(o=>{
  if(o.isLight)o.dispose?.();if(o.isSkinnedMesh)o.skeleton?.dispose();
  if(o.geometry)geometries.add(o.geometry);
  if(o.material)for(let m of Array.isArray(o.material)?o.material:[o.material])mats.add(m)
 });
 for(let m of mats){for(let t of Object.values(m))if(t&&t.isTexture)textures.add(t);m.dispose()}
 for(let m of textures){m.source?.data?.close?.();m.dispose()}
 for(let g of geometries)g.dispose();
 root.removeFromParent();
}
function cut(){
 if(!group)return;
 group.traverse(o=>{
  if(/(?:^|_)(Brickwork|Casement|Glass|Drapery)$/.test(o.name))o.visible=!opened
 });
 dirty=true;pressed(by('cutaway'),opened)
}
function sky(){
 const h=win?state.hour:13;
 const day=win?Math.max(0,Math.sin(Math.PI*(h-5)/15)):1;
 scene.background=new T.Color(win?0x162439:0xe8e5da).lerp(new T.Color(0xe9e6dc),day**2.75);
 lights.hemi.intensity=win?.41+1.31*day:1.93;
 lights.hemi.color.set(win?0xc1d7ed:0xf5f9ff);lights.hemi.groundColor.set(win?0xdcae94:0xe1ba92);
 lights.key.intensity=win?0:2.32;lights.fill.intensity=win?0:.88;
 renderer.toneMappingExposure=win?1.25:1.07;
}
function focus(){
 if(!group)return;
 group.updateMatrixWorld(true);
 let box=new T.Box3().setFromObject(group,true);
 const span=ref.get(state.ids[slot]).files[state.level].sweep;
 if(!state.beds&&span)box.set(new T.Vector3(...span[0]),new T.Vector3(...span[1]));
 const sz=box.getSize(new T.Vector3()),c=box.getCenter(new T.Vector3());
 let v=new T.Vector3(...(book.view||[.42,.34,1])).normalize();
 let offset=0,half;
 if(win){
  let count=state.ids.length;c.set((state.columns-1)*1.5,(count/state.columns)*1.5,-.29);
  half=Math.max((3*count/state.columns)*.5,3*state.columns*.5/camera.aspect);
  v.set(opened?.31:.053,opened?.13:.046,1).normalize();offset=.77;
 }else if(state.beds){
  v.set(.027,.891,1).normalize();
  half=Math.max(.45*(sz.y+sz.z*.78),.522*sz.x/camera.aspect);offset=.461*sz.z;
 }else{
  half=Math.max(.5*(sz.y+sz.z*.52),.5*(sz.x+sz.z*.42)/camera.aspect);
  offset=.369*Math.max(sz.z,sz.y);
 }
 const distance=(half/Math.tan(camera.fov*Math.PI/360))*1.094+offset;
 camera.position.copy(c).addScaledVector(v,distance);camera.near=Math.max(.001,distance/1000);camera.far=distance*60;
 camera.updateProjectionMatrix();
 controls.target.copy(c);controls.minDistance=distance*.084;controls.maxDistance=distance*7.5;controls.update();dirty=true
}
function tick(t){
 cursor=t;
 if(mixer){mixer.setTime(cursor);dirty=true}
 by('time').value=cursor;txt('clock',cursor.toFixed(2)+' s');
}
function play(enabled){
 playing=!!enabled;txt('play',playing?'Pause':'Play')
}
function loop(now){
 if(loop.previous==null)loop.previous=now;
 const dt=Math.min(.066,(now-loop.previous)*.001);loop.previous=now;
 if(!document.hidden&&playing&&mixer&&!animPending)tick((cursor+dt*rate)%period);
 if(dirty&&renderer){renderer.render(scene,camera);dirty=false}
 requestAnimationFrame(loop);
}
function boot(){
 renderer=new T.WebGLRenderer({antialias:true,alpha:false,preserveDrawingBuffer:true,powerPreference:'default'});
 renderer.setPixelRatio(Math.min(2,window.devicePixelRatio||1));
 renderer.toneMapping=T.ACESFilmicToneMapping;renderer.outputColorSpace=T.SRGBColorSpace;
 stage.prepend(renderer.domElement);
 scene=new T.Scene();camera=new T.PerspectiveCamera(30,1,.01,200);
 controls=new OrbitControls(camera,renderer.domElement);
 controls.enableDamping=false;controls.addEventListener('change',()=>dirty=true);
 lights={hemi:new T.HemisphereLight(),key:new T.DirectionalLight(0xffebcd,2.3),fill:new T.DirectionalLight(0xc5d7fa,.78)};
 if(book.pool){
  renderer.shadowMap.type=T.PCFShadowMap;
  const lamp=lights.key;lamp.shadow.mapSize.set(1024,1024);
  Object.assign(lamp.shadow.camera,{left:-2.61,right:2.61,top:2.61,bottom:-2.61,near:1.4,far:12});lamp.shadow.camera.updateProjectionMatrix();
  lamp.shadow.bias=-.00041;lamp.shadow.normalBias=.0056;lamp.shadow.intensity=.63;
 }
 lights.key.position.set(-3,5,4);lights.fill.position.set(3,3,-2);scene.add(...Object.values(lights));
 let onSize=()=>{
  const w=stage.clientWidth,h=stage.clientHeight;if(w<4||h<4)return;
  renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();focus();dirty=true;
 };
 new ResizeObserver(onSize).observe(stage);onSize();
 renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();fail(Error('Graphics paused. Reload the page to start the viewer again.'))});
 requestAnimationFrame(loop)
}
async function refresh(fit=false,announce=false){
 clearTimeout(drawRefresh);let token=++renderToken;
 show('error',false);sync();by('download').disabled=true;by('saveImage').disabled=true;animPending=true;
 if(announce)toast('Opening the scene');
 let bytes,base;
 try{
  if(state.beds)bytes=await poolBytes(state);
  else{
  const exportPlan=plan(state.ids,state);
  let list=await Promise.all(exportPlan.map(async info=>({...info,data:await media(info.id,state.level)})));
  if(token!==renderToken)return;
  bytes=win?combine(list,{hour:state.hour,name:wall?'WindowWall':('Window'+seq(state.ids[0])),clip:'AfterDark'}):recut(list[0].data,state);
  }
  const data=bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength);
  const gltf=await new GLTFLoader().parseAsync(data,'');
  if(token!==renderToken){dispose(gltf.scene);return}
  if(mixer){mixer.stopAllAction();mixer.uncacheRoot(group);mixer=null}
  dispose(group);group=gltf.scene;scene.add(group);
  if(book.pool){renderer.shadowMap.enabled=!!state.beds;lights.key.castShadow=!!state.beds}
  group.traverse(o=>{
   if(o.isMesh){
    o.frustumCulled=false;
    if(state.beds){o.castShadow=true;o.receiveShadow=true}
    for(let m of Array.isArray(o.material)?o.material:[o.material]){
     if(m.transparent){m.depthWrite=false;m.side=T.FrontSide}
    }
   }
   if(o.isPointLight&&o.name.endsWith('RoomLight')){
    o.intensity*=.91;
    const bounce=new T.PointLight(0xffc981,.831,1.8,2);
    const parent=o.parent;bounce.position.set(0,1.91,-.484);
    parent.userData.needsBounce=bounce;
   }
  });
  const bounceList=[];group.traverse(o=>{if(o.userData.needsBounce)bounceList.push(o)});
  for(let o of bounceList){o.add(o.userData.needsBounce);delete o.userData.needsBounce}
  sky();if(win)cut();
  if(fit||!goodState)focus();if(book.id==='LW06')swing();
  if(gltf.animations.length){
   mixer=new T.AnimationMixer(group);
   const a=gltf.animations[0];period=a.duration;mixer.clipAction(a).play();
  }else{period=ref.get(state.ids[slot]).files[state.level].seconds||6;mixer=null}
  for(let el of ['play','time','speed'])by(el).disabled=!mixer;
  by('time').max=period;
  if(!mixer)txt('play','Still');else play(playing);
  tick(mixer?cursor%period:0);dirty=true;animPending=false;exportBytes=bytes;goodState=JSON.parse(JSON.stringify(state));
  by('download').disabled=false;by('saveImage').disabled=false;toast('');
 }catch(err){if(token===renderToken){animPending=false;fail(err)}}
}
function updateSlider(key){
 (state.beds&&key!=='cycle'?localTiming():state)[key]=Number(by(key).value);by('example').value='-1';sync();clearTimeout(drawRefresh);
 ++renderToken;by('download').disabled=true;drawRefresh=setTimeout(()=>refresh(),104)
}
function selectWall(on){
 if(wall===on)return;
 if(wall){lastLayout={...state,ids:[...state.ids]};state={...state,columns:1,ids:[state.ids[slot]],lights:100,active:100};}
 else{
  let id=state.ids[0];state={...lastLayout,ids:lastLayout.ids.slice()};state.ids[0]=id;
 }
 slot=0;wall=on;opened=false;by('example').value='-1';refresh(true,true)
}
function resizeWall(){
 const cols=+by('columns').value,rows=+by('rows').value,count=cols*rows;
 state.columns=cols;state.ids=state.ids.slice(0,count);
 for(let r of catalog)if(state.ids.length<count&&!state.ids.includes(r.id))state.ids.push(r.id);
 slot=Math.min(slot,count-1);by('example').value='-1';refresh(true,true);
}
function validate(s){
 if(!s||s.pack!==book.id||s.version!==1||!Array.isArray(s.ids)||!s.ids.length||s.ids.length>(win?12:book.pool&&s.beds?6:1)||!s.ids.every(id=>ref.has(id)))throw Error('Choose a valid '+book.name+' layout JSON. Your current selection is unchanged.');
 for(let [k,max,min] of [['hour',23,0],['lights',100,0],['active',100,0],['columns',4,1],['level',book.levels-1,0]]){
  if(!Number.isInteger(s[k])||s[k]<min||s[k]>max)throw Error('Layout has an invalid '+k+' setting.')
 }
 if(typeof s.stagger!=='boolean'||s.ids.length%s.columns!==0||(!s.beds&&s.ids.length/s.columns>3))throw Error('The slot dimensions are invalid.');
 if(!win&&(!Number.isInteger(s.phase)||s.phase<0||s.phase>47||!Number.isInteger(s.cycle*2)||typeof s.cycle!=='number'||s.cycle<2||s.cycle>18||typeof s.reverse!=='boolean'))throw Error('Choose a valid timing recipe. Your selection is unchanged.');
 const clean=defaults();for(let k in clean)clean[k]=s[k];
 if(book.pool&&s.beds)clean.beds=tray.check(s);
 return clean
}
function restore(s){
 state=validate(s);slot=0;wall=win&&state.ids.length>1;opened=false;by('pattern').value=-1;refresh(true,true)
}
function heading(){
 for(let [i,g] of book.groups.entries())by('group').add(new Option(g,String(i)));
 for(let [j,ex]of book.examples.entries())by('example').add(new Option(ex.title,String(j)));
 for(let id of ['windowControls','modes','cutaway'])show(id,win);
 show('examplesSection',win&&book.examples.length>0);show('extra',!win);show('lodSection',book.levels>1);
 if(!win){
  txt('adjustTitle','Motion editor');txt('placementLink','Placement & reuse');txt('demoLink','Explore '+book.examples.length+' example scenes');txt('directions','Drag to orbit, Shift-drag to pan and scroll to zoom. Play the embedded action or move the timeline.');
  txt('download','Export GLB');by('search').placeholder='Find an item or number';txt('save','Save timing');txt('load','Load timing')
 }
}
function bind(){
 by('group').onchange=renderCards;by('search').oninput=renderCards;
 by('play').onclick=()=>play(!playing);
 by('time').oninput=()=>{play(false);tick(Number(by('time').value))};
 by('speed').onchange=()=>rate=Number(by('speed').value);
 by('single').onclick=()=>selectWall(false);by('wall').onclick=()=>selectWall(true);
 by('cutaway').onclick=()=>{opened=!opened;cut();focus()};
 by('fit').onclick=focus;
 if(book.id==='LW06'){
  show('rig');by('rig').onclick=()=>{rigging=!rigging;swing()};
  stage.addEventListener('pointermove',jointName);stage.addEventListener('pointerdown',jointName);
  stage.addEventListener('pointerleave',()=>{if(lines)txt('spot',lines.bones.length+' joints · Point at a joint for its name')})
 }
 by('reset').onclick=()=>{poolSession=null;rigging=false;by('example').value='-1';by('group').value='-1';by('search').value='';by('speed').value='1';rate=1;cursor=2.5;play(true);lastLayout=book.examples[0]?{...defaults(),...book.examples[0].opt,ids:book.examples[0].ids.slice()}:null;restore(defaults());renderCards()};
 if(!win){
  for(let key of ['cycle','phase'])by(key).oninput=()=>{if(key==='phase'){play(false);cursor=0}updateSlider(key)};
  by('reverse').onchange=()=>{localTiming().reverse=by('reverse').checked;refresh()};
 }
 for(let k of ['columns','rows'])by(k).onchange=resizeWall;
 by('stagger').onchange=()=>{state.stagger=by('stagger').checked;by('example').value='-1';refresh()};
 for(let key of ['hour','lights','active'])by(key).oninput=()=>updateSlider(key);
 for(let btn of by('levels').children)btn.onclick=()=>{state.level=Number(btn.dataset.level);by('example').value=-1;refresh(false,true)};
 by('shuffle').onclick=()=>{
  let filtered=Array.from(by('library').querySelectorAll('[data-id]')).map(it=>+it.dataset.id);
  if(!filtered.length){toast('Clear the search to shuffle.',2400);return}
  const ids=[];let remaining=[];
  while(ids.length<state.ids.length){
   if(!remaining.length)remaining=filtered.slice();
   ids.push(remaining.splice(Math.floor(Math.random()*remaining.length),1)[0])
  }
  state.ids=ids;by('example').value='-1';refresh(false,true);
 };
 by('example').onchange=()=>{
  let ex=book.examples[+by('example').value];if(!ex)return;
  restore({...defaults(),...ex.opt,ids:ex.ids.slice()})
 };
 by('save').onclick=()=>saveAs(label+(state.beds?'-pool.json':win?'-layout.json':'-timing.json'),JSON.stringify(state,null,2),'application/json');
 by('load').onclick=()=>by('loadfile').click();
 by('loadfile').onchange=async ev=>{
  try{let f=ev.target.files[0];if(!f)return;if(f.size>65536)throw Error('Choose a small JSON layout.');let s=JSON.parse(await f.text());restore(s);by('example').value=-1}
  catch(e){toast(e instanceof SyntaxError?'Choose a JSON layout. Your selection is unchanged.':e.message,4500)}
  ev.target.value=''
 };
 by('saveImage').onclick=()=>{
  renderer.render(scene,camera);
  renderer.domElement.toBlob(img=>{if(img)saveAs(label+'-view.png',img);else toast('Could not create the image.',2800)},'image/png')
 };
 by('download').onclick=()=>{
  if(exportBytes&&!by('download').disabled){
   let name=state.beds?label+'-Pool':wall?label+'-'+state.columns+'x'+state.ids.length/state.columns:label+'-'+seq(state.ids[slot]);
   saveAs(name+(book.levels>1?'-LOD'+state.level:'')+'.glb',exportBytes,'model/gltf-binary')
  }
 };
}
let poolSession=null;
const localTiming=()=>state.beds?state.beds[slot]:state;
function poolFrom(i){
 return {...defaults(),...tray.initial(i),level:state.level,cycle:state.cycle}
}
function switchPool(enabled){
 if(!!state.beds===enabled)return;
 if(enabled){state=poolSession||poolFrom(0);slot=0}
 else{
  poolSession=state;
  const {phase,reverse}=localTiming();
  state={...defaults(),ids:[state.ids[slot]],cycle:state.cycle,phase,reverse,level:state.level};slot=0
 }
 refresh(true,true)
}
function selectBed(i){
 slot=i;sync();
 by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'})
}
function syncPool(){
 const yes=!!state.beds;
 pressed(by('single'),!yes);pressed(by('wall'),yes);show('poolControls',yes);
 txt('adjustTitle',yes?'Tide pool':'Motion editor');
 txt('save',yes?'Save pool':'Save timing');txt('load',yes?'Load pool':'Load timing');
 txt('cycleTitle',yes?'All loops':'Loop length');
 if(!yes){const f=ref.get(state.ids[0]).files[state.level];if(f.joints)txt('stats',f.joints+' joints  ·  '+f.triangles.toLocaleString('en-US')+' triangles');return}
 const r=localTiming();let grid=by('beds');
 const match=tray.presets.findIndex((p,i)=>{
  if(!state.ids.every((id,j)=>id===p.ids[j]))return false;
  const base=tray.initial(i).beds;
  return state.beds.every((bed,j)=>Object.keys(base[j]).every(k=>base[j][k]===bed[k]))
 });
 by('pattern').value=String(match);
 if(!grid.children.length)for(let [i,coords]of tray.rows.entries()){
  let b=insert(grid,'button');b.type='button';b.onclick=()=>selectBed(i);
  insert(b,'img').alt='';insert(b,'span')
 }
 state.beds.forEach((bed,i)=>{
  const b=grid.children[i],id=state.ids[i],img=b.firstChild,q=seq(id);
  let src='Guide/Thumbs/'+q+'.jpg';if(img.getAttribute('src')!==src)img.src=src;
  img.hidden=bed.hidden;b.lastChild.textContent=bed.hidden?'Add':q;b.classList.toggle('active',i===slot);
  b.title='Place '+(i+1)+' · '+(bed.hidden?'empty · ':'')+ref.get(id).title;
  b.setAttribute('aria-label',b.title);pressed(b,i===slot)
 });
 txt('poolPlace',slot+1);txt('hideBed',r.hidden?'Put back':'Remove');
 by('hideBed').disabled=!r.hidden&&state.beds.filter(t=>!t.hidden).length===1;
 for(let k of ['turn','percent','phase','reverse'])by(k).disabled=r.hidden;
 by('turn').value=r.turn;txt('turnLabel',r.turn+'°');by('percent').value=r.percent;
 txt('percentLabel',r.percent+'%');
 if(tray.repeat){by('laps').value=String(r.repeat);by('laps').disabled=r.hidden}
 const seen=state.ids.filter((_,i)=>!state.beds[i].hidden);
 txt('stats',seen.length+' in pool  ·  '+seen.reduce((v,id)=>v+ref.get(id).files[state.level].triangles,book.pool.triangles).toLocaleString('en-US')+' triangles');
 txt('download','Export pool GLB')
}
function chooseByRay(ev){
 const pt=renderer.domElement.getBoundingClientRect();
 const ray=new T.Raycaster();
 ray.setFromCamera(new T.Vector2(2*(ev.clientX-pt.left)/pt.width-1,1-2*(ev.clientY-pt.top)/pt.height),camera);
 const hit=ray.intersectObject(group,true)[0];
 let p=hit?.object;
 while(p&&!p.userData?.slot)p=p.parent;
 let occurrence=p?.userData?.slot;
 if(occurrence&&p?.userData?.id!=='Base'){
  let i=state.beds.map((s,k)=>s.hidden?-1:k).filter(k=>k>=0)[occurrence-1];
  if(i!=null)selectBed(i)
 }
}
async function poolBytes(s){
 let plan=tray.prepare(s,ref);
 let pieces=await Promise.all(plan.filter(p=>!p.hidden).map(async p=>{
  const {phase,reverse,repeat=1,...place}=p;
  return {...place,data:recut(await media(p.id,s.level),{cycle:s.cycle,phase,reverse,repeat})}
 }));
 pieces.push({id:'Base',active:false,data:await media('Pool',0)});
 return combine(pieces,{name:'TidePool',clip:'Current'})
}
function bindPool(){
 show('modes');txt('single','One model');txt('wall','Build a pool');
 by('single').onclick=()=>switchPool(false);by('wall').onclick=()=>switchPool(true);
 by('pattern').add(new Option('My pool','-1'));
 tray.presets.forEach(({title},i)=>by('pattern').add(new Option(title,String(i))));
 by('pattern').onchange=()=>{let i=+by('pattern').value;if(i<0)return;state=poolFrom(i);slot=0;refresh(true,true)};
 by('hideBed').onclick=()=>{let item=localTiming();item.hidden=!item.hidden;by('pattern').value='-1';refresh()};
 if(tray.repeat){show('lapsRow');by('laps').onchange=()=>{localTiming().repeat=Number(by('laps').value);by('pattern').value='-1';refresh()}}
 for(let k of ['turn','percent'])by(k).oninput=()=>updateSlider(k);
 let down;
 stage.addEventListener('pointerdown',e=>{down=e});
 stage.addEventListener('pointerup',e=>{
  if(down&&renderer&&group&&state.beds&&!animPending&&e.button===0&&Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY)<4)chooseByRay(e);
  down=null
 })
}


try{heading();renderCards();bind();if(book.pool)bindPool();boot();refresh(true,true)}
catch(e){fail(Error('The live viewer needs WebGL 2. You can open an original file directly or use the field guide. '+e.message))}
