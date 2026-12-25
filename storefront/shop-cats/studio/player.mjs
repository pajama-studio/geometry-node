import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {mugAt,sculpt,parseGLB} from './parts.mjs'
const V=(x,y,z)=>new T.Vector3(x,y,z)
const modelLoader=new GLTFLoader()
const load=bytes=>modelLoader.parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'')
export function mount(el,tea,invalidate) {
 const renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:true})
 renderer.setClearColor(0,0);renderer.outputColorSpace=T.SRGBColorSpace
 renderer.toneMapping=T.NeutralToneMapping;renderer.toneMappingExposure=1.012
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
 renderer.domElement.setAttribute('aria-hidden','true')
 el.appendChild(renderer.domElement)
 const world=new T.Scene(),camera=new T.OrthographicCamera(-.6,.6,.4,-.4,.012,12)
 const controls=new OrbitControls(camera,renderer.domElement)
 controls.enablePan=false;controls.enableDamping=true;controls.dampingFactor=.119
 controls.minZoom=.58;controls.maxZoom=3.8;controls.rotateSpeed=.78;controls.zoomSpeed=.86
 controls.minPolarAngle=.16;controls.maxPolarAngle=Math.PI*.95
 controls.addEventListener('change',invalidate)
 const key=new T.DirectionalLight(0xffedd6,2.37)
 key.position.set(-.72,2.61,1.13);key.shadow.mapSize.set(1024,1024);key.shadow.radius=6.4
 key.castShadow=true;key.shadow.bias=-.00019;key.shadow.normalBias=.00063
 Object.assign(key.shadow.camera,{left:-.75,right:.75,top:.78,bottom:-.71,near:.1,far:6.3})
 key.shadow.camera.updateProjectionMatrix()
 const bounce=new T.DirectionalLight(0xfff4de,1.8)
 bounce.position.set(1,.858,-.86)
 const fill=new T.DirectionalLight(0xe7ebff,.55)
 fill.position.set(.99,.27,1.08)
 const hemisphere=new T.HemisphereLight(0xfffbf3,0xf5d8bf,1.61)
 world.add(hemisphere,key,bounce,fill)
 const plane=new T.Mesh(new T.PlaneGeometry(5,5),new T.ShadowMaterial({color:0x442116,transparent:true,opacity:.128,depthWrite:false}))
 plane.rotation.x=-Math.PI/2;plane.position.y=-.00017;plane.receiveShadow=true;world.add(plane)
 const shade=document.createElement('canvas');shade.width=shade.height=96
 const cc=shade.getContext('2d'),r=cc.createRadialGradient(48,48,0,48,48,47.5)
 r.addColorStop(0,'rgba(66,35,22,.6)');r.addColorStop(.53,'rgba(66,35,22,.21)');r.addColorStop(1,'rgba(66,35,22,0)')
 cc.fillStyle=r;cc.fillRect(0,0,96,96)
 const shadowMap=new T.CanvasTexture(shade)
 shadowMap.colorSpace=T.SRGBColorSpace
 const contact=Array.from({length:6},(_,i)=>{
   const mesh=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:shadowMap,transparent:true,depthWrite:false}))
   mesh.rotation.x=-Math.PI/2;mesh.position.y=.00001;world.add(mesh);return mesh
 })
 let bundle,actor,clips,cat,mixer,action,cup,index=0,parts=[],fur,info,seconds=0,enabled=false,innerW=2,innerH=2
 let epoch=0;const tmp=new T.Vector3(),footNames=['ForePaw.L','ForePaw.R','HindPaw.L','HindPaw.R']
 let feet=[]
 const pos=V(0,.237,-.01)
 
 function prepare(mesh){
   if(!mesh.isMesh)return
   mesh.frustumCulled=false;mesh.castShadow=true;mesh.receiveShadow=true
   if(mesh.material.map?.image)mesh.material.map.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy())
 }
 const ready=load(tea).then(g=>{cup=g.scene;cup.traverse(prepare);world.add(cup);cup.visible=false})
 function dispose(a){
   if(!a)return
   const disposed=new Set()
   a.traverse(m=>{
      if(m.isSkinnedMesh&&m.skeleton&&!disposed.has(m.skeleton)){disposed.add(m.skeleton);m.skeleton.dispose()}
      if(m.isMesh){m.geometry.dispose();m.material.dispose()}
   })
   world.remove(a)
 }
 function rest(keep=false){
   if(!bundle)return
   const [x,z]=index===0?[1.11,.534]:index===5?[.75,.327]:[.84,.339]
   controls.target.copy(pos)
   if(!keep){camera.zoom=1;camera.position.copy(pos).add(V(x*info.side,z,1).normalize().multiplyScalar(3.19))}
   controls.update();size()
 }
 function size(){
   if(!actor)return
   innerW=Math.max(el.clientWidth,1);innerH=Math.max(el.clientHeight,1)
   const ratio=innerW/innerH,compact=innerW<=620
   const d=cat.stature
   const span=Math.max( .768*(.18+.82*d)*(compact?1.06:1),(.902*Math.max(cat.length,.86))/ratio)
   const extra=innerW<680?.083:innerW<806?.031:0
   const horizontal=innerW>740?.045:0
   camera.left=(-.5-horizontal)*span*ratio;camera.right=(.5-horizontal)*span*ratio
   camera.top=(.5+extra)*span;camera.bottom=(-.5+extra)*span
   camera.updateProjectionMatrix()
   renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2,2180/innerW))
   renderer.setSize(innerW,innerH,false);invalidate()
 }
 function setMotion(i,t=0){
   if(!actor)return
   if(action)action.stop()
   index=i
   const clip=clips.find(c=>c.name===window.studio.moves[i][0])
   if(!clip)throw Error('Missing action.')
   action=mixer.clipAction(clip);action.reset().setLoop(T.LoopOnce,1);action.clampWhenFinished=true
   action.play();action.paused=true
   cup.visible=(i===0)
   time(t);invalidate()
 }
 function time(t){
   if(!action)return
   seconds=t;action.time=t;action.enabled=true;mixer.update(0)
   if(index===0)cup.position.fromArray(mugAt(info.cup,t))
   actor.updateMatrixWorld(true)
   updateShadows()
 }
 function updateShadows(){
   const above=camera.position.y>.025
   plane.visible=above
   for(let i=0;i<4;i++){
    const foot=feet[i],m=contact[i];m.visible=above&&!!foot
    if(!m.visible)continue
    foot.getWorldPosition(tmp);tmp.lerp(foot.children.find(n=>n.isBone)?.getWorldPosition(new T.Vector3())||tmp,.2)
    m.position.x=tmp.x;m.position.z=tmp.z+.018*cat.length
    m.scale.set(.122,.14,1);m.material.opacity=.496*Math.max(0,1-(tmp.y-.032*cat.stature)*11)
   }
   contact[4].visible=above&&cup.visible
   if(contact[4].visible){
     contact[4].position.set(cup.position.x,.00001,cup.position.z);contact[4].scale.set(.168*cat.length,.155*cat.length,1)
     contact[4].material.opacity=.595
   }
   contact[5].visible=above
   contact[5].position.set(0,.00002,index===5?-.031:0);contact[5].scale.set(.45*cat.length,.643*cat.length,1)
   contact[5].material.opacity=index===5?.31:.177
 }
 function change(look) {
   for(const o of parts){
    let g=o.mesh.geometry,p=g.attributes.position,n=g.attributes.normal
    p.array.set(o.start);n.array.set(o.norm)
    sculpt(o.name,p.array,n.array,info,look)
    p.needsUpdate=true;n.needsUpdate=true;g.computeBoundingBox();g.computeBoundingSphere()
   }
   invalidate()
 }
 async function install(bytes,meta,features,canvas,i=0,t=0) {
   let sig=++epoch
   let [g]=await Promise.all([load(bytes),ready])
   if(sig!==epoch){dispose(g.scene);return}
   if(mixer){mixer.stopAllAction();mixer.uncacheRoot(actor)}
   if(actor){dispose(actor);fur?.dispose()}
   bundle=g;actor=g.scene;clips=g.animations;cat=meta;info=features
   const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace;tex.flipY=false
   tex.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy())
   fur=tex;parts=[]
   const oldTextures=new Set()
   actor.traverse(m=>{
     prepare(m)
     if(!m.isMesh)return
     const pos=m.geometry.attributes.position,norm=m.geometry.attributes.normal
     if(m.material.map&&m.material.map!==tex)oldTextures.add(m.material.map)
     m.material.map=tex;m.material.needsUpdate=true
     parts.push({name:m.userData.Part||m.name,mesh:m,start:pos.array.slice(),norm:norm.array.slice()})
   })
   for(const old of oldTextures){old.dispose();old.image?.close?.()}
   let bones=parts[0].mesh.skeleton?.bones||[]
   feet=footNames.map(n=>bones.find(b=>b.name===n.replaceAll('.','')||b.name===n))
   cup.scale.set(info.cup.sx,info.cup.sz,Math.abs(info.cup.sx))
   world.add(actor);mixer=new T.AnimationMixer(actor)
   pos.set(0,.238*(.22+.78*cat.stature),.012*cat.length)
   setMotion(i,t);rest();enabled=true;render()
 }
 function render(){
   if(!enabled)return
   controls.update();updateShadows();renderer.render(world,camera)
 }
 async function picture(){
   
   plane.visible=false;contact.forEach(c=>c.visible=false)
   renderer.setPixelRatio(1)
   const w=2048
   renderer.setSize(w,Math.round(w*innerH/innerW),false);renderer.render(world,camera)
   const blob=await new Promise(resolve=>renderer.domElement.toBlob(resolve,'image/png'))
   size();render();return blob
 }
 new ResizeObserver(size).observe(el)
 el.addEventListener('keydown',e=>{
   if(!['ArrowLeft','ArrowRight','ArrowDown','ArrowUp','Home','-','+','='].includes(e.key))return
   e.preventDefault()
   if(e.key==='Home')return rest()
   if(['-','+','='].includes(e.key)){
     camera.zoom=Math.min(3.8,Math.max(.58,camera.zoom*(e.key==='-'?.9:1.11)));camera.updateProjectionMatrix()
   }else{
    const t=new T.Spherical().setFromVector3(camera.position.clone().sub(controls.target))
    if(e.key==='ArrowLeft'||e.key==='ArrowRight')t.theta+=e.key==='ArrowLeft'?-.153:.153
    else t.phi=T.MathUtils.clamp(t.phi+(e.key==='ArrowUp'?-.117:.117),.16,Math.PI*.95)
    camera.position.copy(controls.target).add(new T.Vector3().setFromSpherical(t))
   }
   controls.update();invalidate()
 })
 return {install,time,change,render,rest,picture,setMotion,repaint(){if(fur)fur.needsUpdate=true;invalidate()}}
}
