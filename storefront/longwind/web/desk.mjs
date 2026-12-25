/* Longwind · an offline glTF reader. All files are local to this folder. */
import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
const {parts,displays}=window.Longwind
const list=displays.concat(parts)
const $=id=>document.getElementById(id),txt=(id,value)=>{$(id).textContent=value}
const el=(tag,cl='',value='')=>{const e=document.createElement(tag);if(cl)e.className=cl;if(value)e.textContent=value;return e}
const pressed=(node,on)=>node.setAttribute('aria-pressed',String(!!on))
const num=n=>n.toLocaleString('en-US')
const met=x=>Number(x.toFixed(3))+''
const stage=document.querySelector('.stage'),pane=$('canvaspane'),canvas=$('webgl')
const modes=['local','all','moving','cut']
const mobile=()=>matchMedia('(max-width:735px)').matches
const reduced=()=>matchMedia('(prefers-reduced-motion:reduce)').matches
let mode='local',level=0,pick=null,turn=0,interrupt=false,busy=false,roofOff=false,playing=false,clock=0,td=0
let renderer,controls,world,camera,sky,key,rim,ground,root,mixer,base,span,blocked=false
let fitted=null,animReq=0,visible=true
const keyOf=p=>p.id+'-'+level
const group=p=>displays.find(r=>r.region===p.region)
const endpoint={ground:'Ground or shelf top',joint:'Rail entry',railhead:'Top of rail',hang:'Under a hook'}
const stepTime=t=>{
 clock=t
 $('time').value=Math.round(t*24)
 $('duration').value=t.toFixed(2)+' / 8 s'
 if(mixer)mixer.setTime(t)
}
function stopPlay(on){
 playing=!!on&&!!mixer
 const btn=$('motion')
 pressed(btn,playing)
 btn.querySelector('span').textContent=playing?'Pause':'Play'
 btn.querySelector('path').setAttribute('d',playing?'M8 5v14m8-14v14':'M7 4v16l13-8z')
 btn.title=(playing?'Pause':'Play')+' the eight-second loop'
 td=0
 demand()
}
function demand(){
 if(!animReq&&visible&&!document.hidden&&renderer&&root&&!blocked)animReq=requestAnimationFrame(frame)
}
function frame(now){
 animReq=0
 if(!visible||!renderer||!root||document.hidden||blocked)return
 if(playing&&mixer){
  stepTime((clock+(td?Math.min(.12,(now-td)/1000):0))%8)
  td=now
 }
 renderer.render(world,camera)
 if(playing)demand()
}
function init(){
 if(renderer||blocked)return
 if(!window.DecompressionStream||!canvas.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true})){
  blocked=true;return
 }
 renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
 renderer.setPixelRatio(Math.min(2,devicePixelRatio||1));renderer.setClearColor(0xfffef8,0)
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
 world=new T.Scene();camera=new T.OrthographicCamera(-1,1,1,-1,.001,200)
 controls=new OrbitControls(camera,canvas)
 controls.enableDamping=false;controls.maxPolarAngle=Math.PI-.001;controls.panSpeed=.72;controls.zoomSpeed=.92
 controls.minZoom=.34;controls.maxZoom=20;controls.screenSpacePanning=true
 controls.addEventListener('change',()=>{if(ground)ground.visible=camera.position.y>ground.position.y;demand()})
 sky=new T.HemisphereLight(0xfff9ee,0xe4d9c9,2.19)
 key=new T.DirectionalLight(0xffefd4,2.36)
 rim=new T.DirectionalLight(0xf2fbff,1.14);rim.position.set(4.2,6.9,-5.9)
 key.castShadow=true
 const res=Math.min(renderer.capabilities.maxTextureSize,2048)
 key.shadow.mapSize.set(res,res);key.shadow.bias=-.00022;key.shadow.radius=2
 ground=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShadowMaterial({opacity:.138,transparent:true,depthWrite:false}))
 ground.rotation.x=-Math.PI/2;ground.receiveShadow=true
 world.add(key,sky,rim,key.target,ground)
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();blocked=true;interrupt=true;fallback('The graphics context stopped. Reload to retry.');complete(false)})
 canvas.addEventListener('keydown',e=>{
  const a=e.key
  if(!['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','+','-','=','Home'].includes(a))return
  e.preventDefault()
  if(a==='Home'){fit();return}
  if(a==='+'||a==='='||a==='-'){
   camera.zoom=T.MathUtils.clamp(camera.zoom*(a==='-'?1/1.18:1.18),.34,20);camera.updateProjectionMatrix()
  }else{
   const p=new T.Spherical().setFromVector3(camera.position.clone().sub(controls.target))
   if(a==='ArrowUp')p.phi-=.12
   if(a==='ArrowDown')p.phi+=.12
   if(a==='ArrowRight')p.theta+=.18
   if(a==='ArrowLeft')p.theta-=.18
   camera.position.setFromSpherical(p.makeSafe()).add(controls.target)
  }
  controls.update();demand()
 })
}
function discard(obj){
 if(!obj)return
 const geo=new Set(),mat=new Set()
 obj.traverse(o=>{if(o.isMesh){geo.add(o.geometry);for(const m of [o.material].flat())mat.add(m)}})
 geo.forEach(g=>g.dispose());mat.forEach(m=>m.dispose())
}
function empty(){
 if(!root)return
 if(mixer){mixer.stopAllAction();mixer.uncacheRoot(root);mixer=null}
 world.remove(root);discard(root);root=null
}
function sizes(){
 const w=Math.max(1,pane.clientWidth),h=Math.max(1,pane.clientHeight),h0=Math.max(1,h-38)
 return {w,h,h0}
}
function resize(){
 if(!renderer||!root||!fitted||blocked)return
 const {w,h,h0}=sizes()
 renderer.setSize(w,h,false)
 const units=Math.max(fitted.w/w,fitted.h/h0)*1.10
 // An optical centre leaves room for the buttons on the lower edge.
 const top=units*h0*.5
 Object.assign(camera,{left:-units*w/2,right:units*w/2,top,bottom:top-units*h,near:.0001,far:span*9+2})
 camera.updateProjectionMatrix()
 controls.update();demand()
}
function fit(){
 if(!root||!renderer||blocked)return
 const display=pick.base==='display'
 const yaw=display?[.436,.47,.49,.5,.387][displays.indexOf(pick)]:(pick.base==='joint'?.672:.55)
 const alt=display?.496:pick.base==='joint'?.676:.403
 const delta=new T.Vector3(Math.sin(yaw)*Math.cos(alt),Math.sin(alt),Math.cos(yaw)*Math.cos(alt))
 camera.zoom=1
 camera.position.copy(base).addScaledVector(delta,span*2.55)
 camera.lookAt(base);camera.updateMatrixWorld(true)
 const v=new T.Vector3(),m=new T.Matrix4(),box=new T.Box3()
 root.updateMatrixWorld(true)
 root.traverse(o=>{
  if(!o.isMesh)return
  const p=o.geometry.attributes.position
  m.multiplyMatrices(camera.matrixWorldInverse,o.matrixWorld)
  for(let i=0;i<p.count;i++)box.expandByPoint(v.fromBufferAttribute(p,i).applyMatrix4(m))
 })
 const centre=box.getCenter(v).applyMatrix4(camera.matrixWorld)
 controls.target.copy(centre)
 camera.position.copy(centre).addScaledVector(delta,span*2.55)
 const s=box.getSize(new T.Vector3())
 fitted={w:s.x,h:s.y}
 resize()
}
function setRoof(){
 const btn=$('roof')
 let ct=0
 root.traverse(o=>{if(o.userData?.name?.endsWith(' | Roof')){o.visible=!roofOff;ct++}})
 if(ct!==pick.roofs)throw Error('Roof count does not match this model')
 btn.hidden=!ct
 pressed(btn,roofOff)
 btn.querySelector('span').textContent=roofOff?'Replace roof'+(ct>1?'s':''):'Lift roof'+(ct>1?'s':'')
 demand()
}
function attach(g,keep,wasPlaying){
 empty()
 root=g.scene;world.add(root)
 let tris=0
 root.traverse(o=>{
  if(!o.isMesh)return
  tris+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3
  o.castShadow=o.receiveShadow=!o.material.transparent
 })
 if(tris!==pick.levels[level].triangles||world.children.filter(o=>o.isGroup).length!==1)throw Error('Geometry does not match this catalogue entry')
 root.updateMatrixWorld(true)
 const box=new T.Box3().setFromObject(root,true),sz=box.getSize(new T.Vector3())
 base=box.getCenter(new T.Vector3());span=sz.length()
 if(!span||!Number.isFinite(span))throw Error('Missing geometry')
 const rad=span*.596
 key.position.copy(base).addScaledVector(new T.Vector3(-.73,1.65,.94),span)
 key.target.position.copy(base);key.target.updateMatrixWorld(true)
 Object.assign(key.shadow.camera,{left:-rad,right:rad,top:rad,bottom:-rad,near:span*.01,far:span*4})
 key.shadow.camera.updateProjectionMatrix()
 key.shadow.normalBias=span*.00034
 ground.scale.setScalar(span*4);ground.position.copy(base);ground.position.y=box.min.y-span*.00035
 ground.visible=!keep||camera.position.y>ground.position.y
 setRoof()
 if(g.animations.length){
  mixer=new T.AnimationMixer(root)
  mixer.clipAction(g.animations[0]).play()
  stepTime(keep?clock:0)
 }
 if(!!mixer!==Boolean(pick.actions.length))throw Error('Motion does not match the index')
 $('motion').hidden=!mixer
 $('scrub').hidden=!mixer
 $('modeltools').hidden=false
 if(!keep||!fitted)fit()
 else resize()
 $('still').hidden=true;canvas.hidden=false;$('notice').hidden=true
 $('how').textContent='Drag to orbit · Scroll to zoom'
 stopPlay(keep?wasPlaying:false);demand()
}
const scripts=new Map()
window.LWData=Object.create(null)
function readModel(code){
 if(scripts.has(code))return scripts.get(code)
 const p=new Promise((resolve,reject)=>{
  const s=document.createElement('script')
  s.async=true;s.src='Guide/Data/'+code+'.js'
  s.onload=()=>{
   const text=window.LWData[code];delete window.LWData[code];s.remove()
   if(!text){reject(Error('Data unavailable'));return}
   ;(async()=>{
    const raw=atob(text),arr=new Uint8Array(raw.length)
    for(let i=0;i<raw.length;i++)arr[i]=raw.charCodeAt(i)
    const buf=await new Response(new Blob([arr]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
    resolve(buf)
   })().catch(reject)
  }
  s.onerror=()=>{s.remove();reject(Error('Data unavailable'))}
  document.head.append(s)
 }).finally(()=>scripts.delete(code))
 scripts.set(code,p);return p
}
function fallback(msg){
 empty()
 $('still').hidden=false;canvas.hidden=true
 $('notice').className='alt';$('notice').hidden=false;txt('notice',msg)
 $('modeltools').hidden=true;$('scrub').hidden=true
 txt('how','Still image · Near')
}
function complete(good){
 stage.dataset.model=keyOf(pick)
 stage.dataset.state=good?'ready':'still'
 stage.setAttribute('aria-busy','false')
 busy=false
}
async function view(keep=false){
 const serial=++turn
 const code=keyOf(pick),wasPlaying=playing
 stopPlay(false);busy=true;interrupt=false
 stage.setAttribute('aria-busy','true');stage.dataset.state='opening'
 $('still').src='Guide/Pictures/'+pick.id+'.webp';$('still').alt=pick.name+' · Near studio render'
 $('still').hidden=false;canvas.hidden=true;$('modeltools').hidden=true
 $('notice').className='';$('notice').hidden=false;txt('notice','Opening '+pick.name+'…')
 if(!keep){roofOff=false;clock=0;fitted=null}
 $('scrub').hidden=!pick.actions.length
 try{
  init()
  if(blocked)throw Error('Unavailable')
  const data=await readModel(code)
  if(serial!==turn||interrupt)return
  if(data.byteLength!==pick.levels[level].bytes)throw Error('The local model is incomplete')
  const g=await new GLTFLoader().parseAsync(data,'')
  if(serial!==turn||interrupt){discard(g.scene);return}
  attach(g,keep,wasPlaying)
  complete(true)
 }catch(e){
  if(!blocked)console.warn("Viewer",String(e))
  if(serial!==turn||interrupt)return
  fallback(blocked?'Still preview. Use a WebGL 2 browser with gzip support for 3D.':'Still preview. Keep the Guide folder next to START.html.')
  complete(false)
 }
}
function modelCard(p,isDisplay){
 const b=el('button',isDisplay?'station':'part')
 b.type='button';b.dataset.id=p.id
 const pic=el('img');pic.alt='';pic.src='Guide/Pictures/'+p.id+'.webp'
 if(!isDisplay)pic.loading='lazy'
 b.append(pic)
 if(isDisplay){
  const label=el('span'),n='0'+p.id[1]
  label.append(el('i','',n),document.createTextNode(p.region));b.append(label)
  b.title='Open the complete '+p.name+' display'
  b.onclick=()=>{mode='local';$('search').value='';select(p,true)}
 }else{
  b.append(el('span','pill',p.id),el('span','partname',p.name))
  pressed(b,p===pick)
  b.onclick=()=>{if($('sheet').open)$('sheet').close();select(p);if(mobile())stage.scrollIntoView({block:'start',behavior:reduced()?'instant':'smooth'})}
 }
 return b
}
function fillGrid(){
 const q=$('search').value.trim().toLowerCase()
 const grid=$('grid'),hits=parts.filter(p=>{
  if(mode==='local'&&p.region!==pick.region)return false
  if(mode==='moving'&&!p.actions.length)return false
  if(mode==='cut'&&!p.roofs)return false
  if(!q)return true
  if(/^#?\d{1,3}$/.test(q))return Number(q.replace('#',''))===+p.id
  return q.split(/\s+/).every(k=>(p.id+' '+p.name+' '+p.region+' '+p.actions.join(' ')).toLowerCase().includes(k))
 })
 for(const id of modes)pressed($(id),mode===id)
 txt('count',hits.length+' / 100')
 const els=hits.map(p=>modelCard(p,false))
 if(!els.length){
  const empty=el('div','empty','No parts here. Try another name or number. '),btn=el('button','','Show all 100')
  btn.onclick=()=>{mode='all';$('search').value='';fillGrid();$('search').focus()}
  empty.append(btn);els.push(empty)
 }
 grid.replaceChildren(...els);grid.scrollTop=0
}
function locationLine(p){
 if(p.base==='display')return p.size.map(met).join(' × ')+' m board · '+(p.id==='D5'?'20 rail parts + larch':'20 numbered parts')+' · '+(p.actions.length?p.actions.length+(p.actions.length===1?' moving part':' moving parts'):'Static scene')
 if(p.base==='joint'){
  if(p.id==='084')return 'Entry at 0, 0 · Exit at 6, 6 m · Turn +90°'
  if(p.id==='098')return 'Entry faces +X · Broken end has no exit'
  return 'Rail entry at 0, 0 · Exit at 3, 0 m'+(p.id==='083'?' · Allow 1.47 m below':'')
 }
 if(p.base==='hang')return 'Base at 0 m · Hook centre at 1.221 m'
 if(p.base==='railhead')return 'Place the origin 0.15 m above the track base.'
 if(p.id==='070')return 'Leave 2.44 m free in front of the gate (−Y).'
 const modes=[endpoint[p.base]]
 if(p.actions.length)modes.push('8 s loop')
 if(p.roofs)modes.push('Separate roof')
 return modes.join(' · ')
}
function indicate(){
 const scene=group(pick),d=pick===scene,item=pick.levels[level]
 $('route').querySelectorAll('button').forEach(b=>b.setAttribute('aria-current',String(b.dataset.id===scene.id)))
 $('grid').querySelectorAll('button[data-id]').forEach(b=>pressed(b,b.dataset.id===pick.id))
 $('levels').querySelectorAll('button').forEach(b=>pressed(b,+b.dataset.lod===level))
 txt('name',pick.name)
 txt('tag',d?'Stop 0'+scene.id[1]+' / Complete scene':pick.id+' / '+pick.region)
 txt('story',pick.description);txt('anchor',locationLine(pick))
 const size=d?'':item.bounds[0].map((x,i)=>met(item.bounds[1][i]-x)).join(' × ')+' m · '
 txt('spec',size+num(item.triangles)+' tris')
 txt('path',item.url)
 $('save').href=item.url;$('save').download=item.url.split('/').pop()
 $('save').title='Save '+item.detail+' · '+num(item.bytes)+' bytes'
 $('blend').href='Blender/'+(d?scene.file:'Longwind-Library')+'.blend'
 txt('blend',d?'Save Blender scene':'Save Blender library')
 $('scene').querySelector('span').textContent=d?'See all 20 together':'View '+scene.name+' scene'
 $('scene').querySelector('path').setAttribute('d',d?'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z':'m4 12 8-8 8 8m-14 1v7h12v-7M3 20h18')
 $('scene').title=d?'Open the part sheet for '+scene.name:'Return to the complete scene'
}
function select(p,refresh=false,keep=false){
 const prev=pick;pick=p
 if(!keep&&p===prev&&!busy&&stage.dataset.state==='ready'){fit();if(refresh)fillGrid();return}
 if(refresh||!prev||(mode==='local'&&prev.region!==pick.region))fillGrid()
 indicate()
 const to='#'+pick.id+(level?'-'+level:'')
 if(location.hash!==to)try{history.replaceState(null,'',to)}catch{}
 view(keep)
}
function fromHash(){
 const [id,l]=location.hash.slice(1).split('-')
 const p=list.find(f=>f.id===id)||displays[4]
 level=l==='1'||l==='2'?+l:0
 mode='local';$('search').value=''
 select(p,true,p===pick)
}
for(const d of displays)$('route').append(modelCard(d,true))
for(const id of modes)$(id).onclick=()=>{mode=id;$('search').value='';fillGrid()}
$('grid').addEventListener('keydown',e=>{
 if(!['ArrowUp','ArrowDown','ArrowRight','ArrowLeft'].includes(e.key))return
 const cards=Array.from($('grid').querySelectorAll('.part')),i=cards.indexOf(e.target)
 if(i<0)return
 const cols=getComputedStyle($('grid')).gridTemplateColumns.split(' ').length
 const j=i+({ArrowUp:-cols,ArrowDown:cols,ArrowLeft:-1,ArrowRight:1})[e.key]
 if(cards[j]){e.preventDefault();cards[j].focus()}
})
$('search').oninput=()=>{mode='all';fillGrid()}
$('close').onclick=()=>$('sheet').close()
$('sheet').addEventListener('click',e=>{
 if(e.target!==$('sheet'))return
 const r=e.target.getBoundingClientRect()
 if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('sheet').close()
})
$('scene').onclick=()=>{
 if(pick===group(pick)){
  txt('sheetTitle',pick.region+' · 20 parts')
  $('sheetGrid').replaceChildren(...parts.filter(p=>p.region===pick.region).map(p=>modelCard(p,false)))
  $('sheet').showModal();$('sheet').scrollTop=0;return
 }
 mode='local';$('search').value='';select(group(pick),true);if(mobile())stage.scrollIntoView({block:'start'})}
$('levels').querySelectorAll('button').forEach(b=>b.onclick=()=>{
 if(+b.dataset.lod===level)return
 level=+b.dataset.lod;select(pick,false,true)
})
$('roof').onclick=()=>{if(!root||busy)return;roofOff=!roofOff;setRoof()}
$('reset').onclick=fit
$('motion').onclick=()=>{if(mixer&&!busy)stopPlay(!playing)}
$('time').oninput=e=>{if(!mixer||busy)return;stopPlay(false);stepTime(+e.target.value/24);demand()}
window.addEventListener('hashchange',fromHash)
window.addEventListener('resize',resize)
if('ResizeObserver'in window)new ResizeObserver(()=>resize()).observe(pane)
if('IntersectionObserver'in window)new IntersectionObserver(e=>{visible=e[0].isIntersecting;td=0;demand()}).observe(pane)
document.addEventListener('visibilitychange',()=>{td=0;demand()})
fromHash()
