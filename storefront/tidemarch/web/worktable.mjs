import * as T from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {finish,unpack,stats} from './mesh.mjs';

const find=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)], by=id=>document.getElementById(id);
const ui = Object.fromEntries(all('[id]').map(o=>[o.id,o]));
const {parts,archive,paints,sources,examples}=window.harbour;
const pretty=n=>Number(n).toLocaleString('en-US');
const digits=n=>String(n).padStart(3,'0');
let apart=false;
let key='Tidemarch',paint=0,angle='hero',serial=0,seconds=0,playing=false,clip='Tread',raw=null,download=null,editHistory=[],frameDirty=true,request=null,previous=null;
const partByName=new Map(parts.map(p=>[p.name,p]));
const groups=all('.checks input');
const layers=()=>Object.fromEntries(groups.map(e=>[e.value,e.checked]));
const glbPath=id=>partByName.get(id)?.path||('GLB/'+id+'.glb');
const baseline={shops:true,green:true,signal:true,freight:true};
const sceneInfo={
 'Great-Light':'Build the keeper’s tower from 001–006. Watch turns the brass reflector inside the lantern.',
 'Tide-Drive':'The small pinion turns twice for each revolution of the tide wheel. Both shafts sit on a single frame.',
 'Short-Pier':'Seven placements using six different parts. The two trestles support a narrow gangway at the landing.',
 'Tidemarch':'Four beacons and a shopping street on six walking legs. Leave the camera on Detail to watch the gears.',
 'Tidemarch-Travel':'A lighter town with grouped walls, a simpler finish and fewer small props. Both clips are intact.',
 'Tidemarch-Parked':'A single static mesh with all six feet down and the shop windows in place.',
 'Walker':'One working leg. Follow the brass turntable as the sole lands, then watch the piston retract.',
 'Low-Water-Wharf':'A pier at low tide. Find the little lamp foundry, the spare valve and the gull above the bell.'
};
const anchors={
 'Great-Light':[[0,17.088,0],[7,4,14],16],
 'Tide-Drive':[[1.6,3.4,0],[3.41,8.2,4.3],5.91],
 'Short-Pier':[[0,1.12,2.6],[-3.55,2.5,3.75],5.8],
 'Tidemarch':[[12.5,10.3,16.5],[10,-2,19],15],
 'Tidemarch-Travel':[[12.5,10.3,16.5],[10,-2,19],15],
 'Tidemarch-Parked':[[12.5,10.3,16.5],[10,-2,19],15],
 'Low-Water-Wharf':[[2.6,2.7,-2.7],[4,3,8],10],
 'Walker':[[8,6.6,0],[5,3,13],13]
};
const builtIn=()=>partByName.has(key);
let visibleError=null;
function announce(msg){ui.toast.textContent=msg;ui.toast.hidden=false;clearTimeout(announce.timeout);announce.timeout=setTimeout(()=>ui.toast.hidden=true,2900)}
function svg(id){return '<svg aria-hidden="true"><use href="#i-'+id+'"/></svg>'}
function changeSection(){
 const name=['guide','parts','worktable'].includes(location.hash.slice(1))?location.hash.slice(1):'worktable';
 if(!location.hash||name!==location.hash.slice(1))history.replaceState(null,'','#'+name);
 for(const id of ['worktable','parts','guide'])ui[id].hidden=(id!==name);
 for(const el of all('nav a')){if(el.hash==='#'+name)el.setAttribute('aria-current','page');else el.removeAttribute('aria-current')}
 document.title=({guide:'Field guide',parts:'Parts',worktable:'Worktable'})[name]+' · Tidemarch';
 if(name==='worktable'){
  window.scrollTo(0,0);
  if(!serial)prepare(true);else if(width()>0)resize();
  update();
 }else window.scrollTo(0,name==='parts'?lastScroll:0);
}
let lastScroll=0;
window.addEventListener('scroll',()=>{if(!ui.parts.hidden)lastScroll=scrollY},{passive:true});
window.addEventListener('hashchange',changeSection);
function library(){
 const families=new Set(parts.map(p=>p.group));
 for(const s of families)ui.family.add(new Option(s,s));
 const tiles=parts.map(p=>{
  const box=document.createElement('article');box.className='tile';
  const btn=document.createElement('button');btn.title=p.use;btn.setAttribute('aria-label','Open '+p.title+' on the worktable');
  btn.innerHTML='<span class="mono">'+digits(p.id)+'</span><img loading="lazy" alt="" src="Guide/Parts/'+digits(p.id)+'.webp" width="256" height="256"><b>'+p.title+'</b><small>'+p.group+'</small>';
  btn.addEventListener('click',()=>{lastScroll=scrollY;choose(p.name);location.hash='worktable'});
  const a=document.createElement('a');a.className='download';a.href=p.path;a.download=p.name+'.glb';a.innerHTML=svg('down');a.title='Save original '+digits(p.id)+' GLB';a.setAttribute('aria-label',a.title);
  box.append(btn,a);ui.tiles.append(box);
  return [box,p.group,([digits(p.id),p.group,p.title,p.use,p.pivot].join(' ')).toLowerCase()]
 });
 function filter(){
  const needles=ui.search.value.trim().toLowerCase().split(/\s+/);
  let count=0;
  for(const [box,group,t] of tiles){box.hidden=!((!ui.family.value||ui.family.value===group)&&needles.every(n=>t.includes(n)));if(!box.hidden)count++}
  ui.count.textContent=count+' / 100';ui.empty.hidden=!!count;lastScroll=0
 }
 ui.search.addEventListener('input',filter);ui.family.addEventListener('change',filter);
 ui.clear.onclick=()=>{ui.search.value='';ui.family.value='';filter();ui.search.focus()};
}
const host=ui.stage, stage=new T.Scene(), camera=new T.OrthographicCamera(-8,8,8,-8,.001,1800);
let renderer,ctrl,shade,light,sky,shadow,unit,mixer,actions={},action=null,span=84,focus=new T.Vector3(),maxdim=74,viewDir=new T.Vector3(),savedView=null;
function width(){return host.clientWidth}
function setup(){
 try{
  if(!('DecompressionStream' in window))throw Error('DecompressionStream required');
  renderer=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});
  renderer.setPixelRatio(Math.min(1.8,devicePixelRatio));
  renderer.setClearColor(0x000000,0);
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
  renderer.toneMapping=T.NoToneMapping;renderer.outputColorSpace=T.SRGBColorSpace;
  renderer.domElement.setAttribute('aria-label','3D preview. Drag to orbit and scroll to zoom. Use the view buttons to reset.');
  host.prepend(renderer.domElement);
  ctrl=new OrbitControls(camera,renderer.domElement);
  ctrl.enableDamping=false;ctrl.minZoom=.4;ctrl.maxZoom=20;ctrl.panSpeed=.88;ctrl.zoomSpeed=.86;
  ctrl.addEventListener('change',()=>{frameDirty=true;update()});
  ctrl.addEventListener('start',()=>all('[data-angle]').forEach(a=>a.setAttribute('aria-pressed','false')));
  stage.add(new T.HemisphereLight(0xfff8ea,0xe7daca,1.87));
  light=new T.DirectionalLight(0xffefcf,2.34);light.castShadow=true;
  light.shadow.mapSize.set(2048,2048);light.shadow.bias=-.00014;light.shadow.radius=2.6;
  stage.add(light,light.target);
  sky=new T.DirectionalLight(0xe0eeff,1.11);sky.position.set(3,4,-4);stage.add(sky);
  shadow=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShadowMaterial({opacity:.17,transparent:true,depthWrite:false}));shadow.rotation.x=-Math.PI/2;shadow.receiveShadow=true;stage.add(shadow);
  new ResizeObserver(()=>{if(width()>0)resize()}).observe(host);
  renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();fail('Graphics memory is unavailable. Reopen START.html to try again.')});
 }catch(e){fail('Live 3D needs WebGL 2 and a current browser. Original GLBs and the field guide are available.') }
}
function fail(message){
 visibleError=message;ui.fallback.hidden=false;ui.placeholder.hidden=true;
 ui.fallback.querySelector('p').textContent=message;
 ui.diagram.hidden=true;ui.how.hidden=true;ui.angles.hidden=true;ui.frame.hidden=true;ui.paint.hidden=true;ui.options.hidden=true;
 ui.undo.disabled=ui.reset.disabled=true;
 if(renderer)renderer.domElement.hidden=true;
}
function redraw(){frameDirty=true;update()}
function resize(){
 if(!renderer||visibleError||width()===0)return;
 const w=width(),h=host.clientHeight;
 renderer.setSize(w,h);
 let aspect=w/h;
 const displayW=Math.max(span,span*aspect*.82),displayH=displayW/aspect;
 camera.left=-displayW/2;camera.right=displayW/2;
 camera.top=displayH/2;camera.bottom=-displayH/2;
 camera.updateProjectionMatrix();
 redraw();
}
function orient(a='hero'){
 angle=a;
 all('[data-angle]').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.angle===angle)));
 if(!unit||!ctrl)return;
 const part=builtIn();const city=key.startsWith('Tidemarch');
 const selected=a==='detail'&&anchors[key];
 let aim=focus.clone();
 viewDir.set(...(city?[51,33,69]:key==='Walker'?[9,6,26]:[4.7,4.2,9.2]));
 if(key==='Great-Light')viewDir.set(4,2,17);
 if(key==='Tide-Drive')viewDir.set(4.4,12.4,10.2);
 if(key==='Short-Pier')viewDir.set(-9,8.2,14);
 if(a==='front')viewDir.set(0,.022,1);
 if(a==='top')viewDir.set(0,1,.00001);
 if(selected){aim.set(...selected[0]);viewDir.set(...selected[1]);
  if(apart)aim.y+=key==='Great-Light'?10.5:key==='Tide-Drive'?2.2:.32;
 }
 else if(a==='detail')viewDir.set(-4.1,1.6,6.5);
 if(a==='detail'&&!part)span=selected[2];
 else if(city)span=(a==='top'?107:a==='front'?88:85);
 else if(key==='Great-Light')span=(a==='top'?15.5:(apart?53.5:35.3));
 else if(key==='Tide-Drive')span=(apart?13.2:10.4);
 else if(key==='Short-Pier')span=13.6;
 else if(key==='Walker')span=22.6;
 else if(key==='Low-Water-Wharf')span=20.8;
 else span=maxdim*(a==='detail'?.84:(a==='top'||a==='front')?1.42:1.72);
 camera.near=Math.max(.0001,maxdim*.0004);camera.far=maxdim*15;
 camera.position.copy(aim).addScaledVector(viewDir.normalize(),maxdim*4.5);
 ctrl.target.copy(aim);camera.zoom=1;camera.lookAt(aim);ctrl.update();resize();
}
function pause(run){
 playing=!!(run&&action);
 ui.play.innerHTML=svg(playing?'pause':'play');
 ui.play.setAttribute('aria-label',playing?'Pause':'Play');
 previous=null;redraw()
}
function tick(t){
 request=null;
 if(document.hidden||ui.worktable.hidden||!unit||!renderer||visibleError)return;
 if(playing&&action){
  let dt=previous!==null?Math.min(.25,(t-previous)/1000):0;previous=t;
  seconds=(seconds+dt*Number(ui.speed.value))%4;
  setpose();frameDirty=true
 }
 if(frameDirty){renderer.render(stage,camera);frameDirty=false}
 if(playing)update()
}
function update(){if(request===null&&!ui.worktable.hidden&&!document.hidden)request=requestAnimationFrame(tick)}
function setpose(){
 if(!action)return;
 action.time=Math.min(4,seconds);action.paused=true;mixer.update(0);
 ui.scrub.value=Math.round(seconds*24);ui.timing.textContent=seconds.toFixed(2)+' / 4 s';
 ui.scrub.setAttribute('aria-valuetext',seconds.toFixed(2)+' seconds')
}
function setclip(name,run=false,time=0){
 if(mixer)mixer.stopAllAction();
 clip=name;action=actions[clip]||null;seconds=time;
 ui.clip.value=name;
 if(action){action.setLoop(T.LoopOnce,1);action.clampWhenFinished=true;action.reset().play();setpose()}
 else{ui.scrub.value=0;ui.timing.textContent='Still'}
 [ui.play,ui.scrub,ui.speed].forEach(e=>e.disabled=!action);
 ui.clip.disabled=Object.keys(actions).length===0;
 ui.staticTip.hidden=!ui.clip.disabled;
 [ui.play,ui.scrub,ui.speed,ui.timing,ui.clip].forEach(e=>e.hidden=ui.clip.disabled);
 pause(run)
}
function fresh(view,move,time,selected){
 const was=unit;
 if(mixer){mixer.stopAllAction();mixer.uncacheRoot(unit)}
 if(was){stage.remove(was);const geometries=new Set(),materials=new Set();was.traverse(obj=>{if(obj.isMesh){geometries.add(obj.geometry);[obj.material].flat().forEach(m=>materials.add(m))}});geometries.forEach(g=>g.dispose());materials.forEach(m=>m.dispose())}
 unit=view.scene;
 unit.traverse(o=>{if(o.isMesh){o.castShadow=!o.material.transparent;o.receiveShadow=!o.material.transparent}});
 stage.add(unit);
 const box=new T.Box3().setFromObject(unit,true),size=box.getSize(new T.Vector3());box.getCenter(focus);
 maxdim=Math.max(...size.toArray());if(key.startsWith('Tidemarch'))focus.set(0,19.2,0);
 if(key==='Walker')focus.set(5.01,6.17,0);
 if(key==='Low-Water-Wharf')focus.set(0,3.55,-1.26);
 light.position.copy(focus).addScaledVector(new T.Vector3(-.84,1.56,1.1),maxdim);
 light.target.position.copy(focus);
 Object.assign(light.shadow.camera,{left:-maxdim*.79,right:maxdim*.79,top:maxdim*.79,bottom:-maxdim*.79,near:maxdim*.09,far:maxdim*5});
 light.shadow.camera.updateProjectionMatrix();light.shadow.normalBias=maxdim*.00145;
 shadow.position.set(focus.x,box.min.y-maxdim*.00023,focus.z);shadow.scale.setScalar(maxdim*4.55);
 mixer=new T.AnimationMixer(unit);actions={};ui.clip.replaceChildren();
 for(const a of view.animations){actions[a.name]=mixer.clipAction(a);ui.clip.add(new Option(a.name,a.name))}
 ui.clip.add(new Option('Still','Still'));
 if(!selected)angle='hero';
 setclip(selected&&Array.from(ui.clip.options).some(o=>o.value===clip)?clip:view.animations[0]?.name||'Still',move,time);
 if(!selected)orient('hero');
 else if(examples[key])orient(angle);
 else redraw()
}
const sourceCache=new Map();
async function original(k){
 if(sourceCache.has(k))return sourceCache.get(k);
 const r=await unpack(archive[k]);
 if(sourceCache.size>4)sourceCache.delete(sourceCache.keys().next().value);
 sourceCache.set(k,r);return r
}
function state(){return {paint,layers:layers(),apart}}
function apply(s){apart=!!s.apart;paint=s.paint;groups.forEach(o=>o.checked=s.layers[o.value])}
function remember(s){if(editHistory.length>29)editHistory.shift();editHistory.push(s)}
function uiRefresh(){
 const part=partByName.get(key),customisable=key==='Tidemarch';
 ui.chosen.textContent=part?part.group+' · '+digits(part.id):'Scene';
 ui.model.value=key;ui.neighbours.hidden=!part;
 ui.intro.textContent=part?part.use:sceneInfo[key];
 ui.options.hidden=!customisable||!!visibleError;
 ui.specs.hidden=customisable||!!examples[key];
 ui.diagram.hidden=!examples[key]||!!visibleError;
 ui.joined.setAttribute('aria-pressed',String(!apart));ui.apart.setAttribute('aria-pressed',String(apart));
 ui.paintName.textContent=paints[paint].name;
 all('#chips button').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===paint)));
 ui.undo.disabled=!editHistory.length;
 if(!customisable){
  const src=part||sources[key];
  ui.size.textContent=src.max.map((x,i)=>Math.round((x-src.min[i])*1000)/1000).join(' × ')+' m';
  ui.pivot.textContent=src.pivot;
 }
 ui.prev.disabled=part?.id===1;ui.next.disabled=part?.id===100;
 ui.layersNum.textContent=groups.filter(g=>g.checked).length+' / 4';
}
async function prepare(resetCamera=false){
 const token=++serial,id=key;
 const resume=resetCamera?!matchMedia('(prefers-reduced-motion: reduce)').matches:playing;
 const now=resetCamera?0:seconds;
 uiRefresh();pause(false);
 ui.export.disabled=ui.scrub.disabled=ui.speed.disabled=ui.clip.disabled=ui.play.disabled=true;
 ui.placeholder.hidden=!!unit||!!visibleError;
 if(visibleError){ui.export.disabled=false;ui.result.textContent='Original GLB file from the download.';return}
 try{
  const freshBytes=await original(id);if(token!==serial)return;
  const edited=id==='Tidemarch'&&groups.some(b=>!b.checked);
  const changed=finish(freshBytes,paints[paint].map,edited?layers():null,apart?examples[id]:null);
  const current=changed.bytes;
  const meta=stats(current);
  const view=await new GLTFLoader().parseAsync(current.slice(0),'');
  if(token!==serial){view.scene.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.dispose()}});return}
  raw=freshBytes;download=current;
  ui.meshStats.textContent=pretty(meta.tris)+' triangles';
  ui.paintHelp.hidden=paint===0||changed.painted>0;
  ui.result.textContent=(apart?'Saves the separated diagram. Choose Fitted to assemble it.':meta.clips.length===2?'Both clips are included. Speed and camera are preview settings.':meta.clips.length===1?meta.clips[0]+' is included at its original speed.':'Static model with the selected finish.')+' '+(download.byteLength>=1048576?(download.byteLength/1048576).toFixed(2)+' MiB':Math.ceil(download.byteLength/1024)+' KiB');
  fresh(view,resume,now,!resetCamera);
  if(!resetCamera&&edited)announce(meta.units+' deck placements included');
  ui.export.disabled=false;ui.placeholder.hidden=true;
 }catch(e){
  if(token!==serial)return;
  console.error(e);fail('This preview could not open. Keep the Guide folder beside START.html and use a current browser.');
  ui.export.disabled=false;ui.result.textContent='Save the original, unmodified GLB.'
 }
}
function choose(name){
 ui.toast.hidden=true;clearTimeout(announce.timeout);key=name;editHistory=[];apply({paint:0,layers:baseline});ui.speed.value='1';
 prepare(true)
}
function save(){
 const a=document.createElement('a');let url;
 if(visibleError){a.href=glbPath(key);a.download=key+'.glb'}
 else{
  let suffix='';
  if(download!==raw)suffix=(apart?'-Separated':'')+'-'+paints[paint].name.replaceAll(' ','-')+(key==='Tidemarch'&&groups.some(g=>!g.checked)?'-'+groups.map(g=>+g.checked).join(''):'');
  a.download=key+suffix+'.glb';url=URL.createObjectURL(new Blob([download],{type:'model/gltf-binary'}));a.href=url;
 }
 a.hidden=true;document.body.appendChild(a);a.click();a.remove();
 if(url)setTimeout(()=>URL.revokeObjectURL(url),30000);
 announce('Saving '+a.download)
}
function wire(){
 const group=document.createElement('optgroup');group.label='Parts';ui.model.append(group);
 for(const p of parts)group.append(new Option(digits(p.id)+' '+p.title,p.name));
 for(const a of all('[data-load]'))a.addEventListener('click',()=>choose(a.dataset.load));
 ui.model.onchange=()=>choose(ui.model.value);
 ui.prev.onclick=()=>{const p=parts[partByName.get(key).id-2];if(p)choose(p.name)};
 ui.next.onclick=()=>{const p=parts[partByName.get(key).id];if(p)choose(p.name)};
 for(const [i,p] of paints.entries()){
  const b=document.createElement('button');b.title=p.name;b.setAttribute('aria-label',p.name);
  for(const rgb of p.chip){const chip=document.createElement('span');chip.style.backgroundColor='#'+rgb;b.append(chip)}
  b.onclick=()=>{if(paint!==i){remember(state());paint=i;prepare()}};
  ui.chips.append(b)
 }
 groups.forEach(o=>o.onchange=()=>{const s=state();s.layers[o.value]=!o.checked;remember(s);prepare()});
 [ui.joined,ui.apart].forEach((b,i)=>b.onclick=()=>{if(apart!==!!i){remember(state());apart=!!i;prepare()}});
 ui.reset.onclick=()=>{if(apart||paint||groups.some(g=>!g.checked)){remember(state());apply({paint:0,layers:baseline});prepare()}};
 ui.undo.onclick=()=>{if(editHistory.length){apply(editHistory.pop());prepare()}};
 all('[data-angle]').forEach(b=>b.onclick=()=>orient(b.dataset.angle));
 ui.frame.onclick=()=>orient('hero');
 ui.clip.onchange=()=>setclip(ui.clip.value,true,0);
 ui.play.onclick=()=>{if(!playing&&seconds>=3.999)seconds=0;pause(!playing)};
 ui.scrub.oninput=()=>{if(!action||ui.scrub.disabled)return;pause(false);seconds=Number(ui.scrub.value)/24;setpose();redraw()};
 ui.export.onclick=save;
 document.addEventListener('visibilitychange',()=>{previous=null;update()});
 window.addEventListener('keydown',e=>{
  if(ui.worktable.hidden||e.altKey||e.metaKey||e.ctrlKey||/INPUT|SELECT|BUTTON|A/.test(e.target.tagName))return;
  if(e.code==='Space'&&!ui.play.disabled){e.preventDefault();ui.play.click()}
  if(e.code==='KeyF')ui.frame.click()
 });
}
library();wire();setup();changeSection();
