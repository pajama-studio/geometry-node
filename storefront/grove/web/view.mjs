import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {levels} from './pack.mjs'
export class Garden {
 constructor(canvas){
  this.canvas=canvas
  this.renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:'low-power'})
  const r=this.renderer
  r.setPixelRatio(Math.min(2,window.devicePixelRatio||1))
  r.shadowMap.enabled=true
  r.shadowMap.type=T.PCFSoftShadowMap
  r.toneMapping=T.ACESFilmicToneMapping
  r.toneMappingExposure=1.043
  this.scene=new T.Scene()
  const cam=this.camera=new T.OrthographicCamera(-4,4,4,-4,.05,180)
  cam.position.set(5.6,4,13.5)
  const orbit=this.orbit=new OrbitControls(cam,canvas)
  orbit.enablePan=false
  orbit.enableDamping=false
  orbit.maxPolarAngle=1.77
  orbit.minPolarAngle=.042
  orbit.minZoom=.46
  orbit.maxZoom=7
  orbit.rotateSpeed=.79;orbit.zoomSpeed=.8
  orbit.addEventListener('change',()=>this.request())
  const sun=this.sun=new T.DirectionalLight(0xffe5c7,2.365)
  sun.castShadow=true
  sun.shadow.mapSize.set(1536,1536)
  sun.shadow.camera.near=.5
  sun.shadow.camera.far=100
  sun.shadow.bias=-.00037
  sun.shadow.normalBias=.008
  this.scene.add(sun,sun.target)
  this.scene.add(new T.HemisphereLight(0xfff7e9,0xe9c9a9,1.209))
  const rim=new T.DirectionalLight(0xfffae4,1.38)
  rim.position.set(3.9,4,-7)
  this.scene.add(rim)
  this.ground=new T.Mesh(new T.PlaneGeometry(275,275),new T.ShadowMaterial({opacity:.136,color:0x594320}))
  this.ground.rotation.x=-Math.PI/2
  this.ground.position.y=-.001
  this.ground.receiveShadow=true
  this.scene.add(this.ground)
  this.slots=[0,1,2].map(()=>new T.Mesh())
  this.slots.forEach(m=>{m.castShadow=true;m.receiveShadow=true;this.scene.add(m)})
  this.bend={value:0};this.time={value:0};this.origin={value:1}
  const wind=s=>{
   s.uniforms.groveTime=this.time
   s.uniforms.groveFlow=this.bend
   s.uniforms.groveHeight=this.origin
   s.vertexShader='attribute vec2 flex;uniform float groveTime;uniform float groveFlow;uniform float groveHeight;\n'+s.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    float phase=groveTime*.7853981634+position.x*.36;
    float reach=groveFlow*(.2*flex.y+.8*pow(clamp(position.y/groveHeight,0.,1.),2.));
    float tip=sin(phase*3.)*.031;
    float move=.118*sin(phase)+tip;
    transformed+=reach*vec3(move,.38*tip,.422*move);
   `)
  }
  const bark=this.bark=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.86,metalness:0})
  const depth=this.depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide})
  bark.onBeforeCompile=wind;depth.onBeforeCompile=wind
  this.slots.forEach(m=>{m.material=bark;m.customDepthMaterial=depth})
  this.seen=true
  new ResizeObserver(()=>this.size()).observe(canvas)
  if('IntersectionObserver' in window)new IntersectionObserver(([e])=>{this.seen=e.isIntersecting;this.request()}).observe(canvas)
  document.addEventListener('visibilitychange',()=>this.request())
  canvas.addEventListener('keydown',e=>{
   const key=e.key,v=cam.position.clone().sub(orbit.target),s=new T.Spherical().setFromVector3(v)
   if(key==='ArrowRight'||key==='ArrowLeft')s.theta+=(key==='ArrowRight'?.16:-.16)
   else if(key==='ArrowUp'||key==='ArrowDown')s.phi=T.MathUtils.clamp(s.phi+(key==='ArrowUp'?-.145:.145),.065,1.74)
   else if(['-','=','+'].includes(key))cam.zoom=T.MathUtils.clamp(cam.zoom*(key==='-'?.8:1.25),orbit.minZoom,orbit.maxZoom)
   else return
   e.preventDefault()
   cam.position.copy(v.setFromSpherical(s)).add(orbit.target)
   cam.updateProjectionMatrix()
   orbit.update();this.request()
  })
  this.size()
 }
 size(){
  const w=this.canvas.clientWidth,h=this.canvas.clientHeight
  if(!w||!h)return
  this.ratio=w/h
  this.renderer.setSize(w,h,false)
  if(this.model)this.align(false)
  this.request()
 }
 request(){
  if(this.frame||!this.seen||document.hidden)return
  this.frame=requestAnimationFrame(t=>{
   this.frame=0
   if(!this.model)return
   if(this.bend.value&&this.last&&t-this.last<30){this.request();return}
   this.last=t
   this.time.value=(t/1000)%8
   // A separate screen-aligned offset keeps the three levels apart while orbiting.
   const delta=new T.Vector3(1,0,0).applyQuaternion(this.camera.quaternion)
   this.slots.forEach((m,k)=>m.position.copy(delta).multiplyScalar(this.trio?(1-k)*this.step:0))
   this.renderer.render(this.scene,this.camera)
   if(this.bend.value)this.request()
  })
 }
 clear(){
  this.model=null
  for(const slot of this.slots)slot.geometry?.dispose()
 }
 set(data,spec,state,reset=true){
  this.clear();this.model=data
  this.height=spec.h*state.height/100
  this.width=spec.d*state.spread/100
  this.origin.value=this.height
  const maps={
   position:new T.BufferAttribute(data.position,3),
   normal:new T.BufferAttribute(data.normal,3),
   color:new T.BufferAttribute(data.color,4,true),
   flex:new T.BufferAttribute(data.flex,2)
  }
  this.slots.forEach((m,l)=>{
   const g=new T.BufferGeometry()
   for(let name in maps)g.setAttribute(name,maps[name])
   g.setIndex(new T.BufferAttribute(data.ix[l],1));g.computeBoundingSphere()
   m.geometry=g;m.name=levels[l]
  })
  this.show(state.level,state.compare,state.wind,reset)
 }
 show(level,compare,wind,reset=false){
  this.trio=compare;this.bend.value=wind?.875:0
  this.slots.forEach((m,k)=>m.visible=compare||k===level)
  this.align(reset)
 }
 align(reset){
  if(!this.model)return
  const cam=this.camera,c=this.orbit,h=this.height,w=this.width,aspect=this.ratio||1
  // International specimen dimensions remain comparable within a three-up plate.
  const target=new T.Vector3(0,h*.493,0)
  const delta=cam.position.clone().sub(c.target)
  this.step=1.184*w
  const frame=Math.max(h*1.18+w*.091,(this.trio?w*3.7:w*1.316)/aspect)
  cam.left=-frame*aspect/2;cam.right=-cam.left;cam.top=frame/2;cam.bottom=-cam.top
  c.target.copy(target)
  if(reset){
   cam.position.set(6,3.38,15).add(target);cam.zoom=1
  }else cam.position.copy(delta).add(target)
  cam.updateProjectionMatrix();c.update()
  const d=Math.max(h,w)*(this.trio?2.75:1.48)
  const sun=this.sun
  sun.position.set(-7.2,21.2,6.8).normalize().multiplyScalar(33).add(target)
  sun.target.position.copy(target)
  const sc=sun.shadow.camera
  sc.top=d;sc.bottom=-d;sc.left=-d;sc.right=d;sc.updateProjectionMatrix()
  this.request()
 }
 fit(){this.align(true)}
}
