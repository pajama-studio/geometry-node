import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const vector=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),pi=Math.PI;
function dispose(root){
 const objects=new Set();
 root?.traverse(o=>{
  if(o.geometry)objects.add(o.geometry);
  if(o.material){objects.add(o.material);if(o.material.map)objects.add(o.material.map)}
 });
 for(const o of objects){if(o.isTexture&&o.image?.close)o.image.close();o.dispose()}
}
export class Turntable{
 constructor(div){
  const renderer=this.renderer=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
  this.div=div;
  renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
  renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.NoToneMapping;
  const scene=this.scene=new T.Scene();
  const camera=this.camera=new T.OrthographicCamera(-1,1,1,-1,.015,24);
  camera.position.set(0,0,3.6);scene.add(camera);
  const controls=this.controls=new OrbitControls(camera,renderer.domElement);
  controls.minZoom=.55;controls.maxZoom=7;controls.enablePan=false;
  controls.enableDamping=false;controls.rotateSpeed=.82;
  controls.addEventListener('change',()=>this.draw());
  const box=new RoomEnvironment(),pm=new T.PMREMGenerator(renderer);
  this.env=pm.fromScene(box,.035);scene.environment=this.env.texture;
  scene.environmentIntensity=.34;pm.dispose();box.dispose();
  const key=new T.DirectionalLight(0xfff3da,1.69);
  key.position.set(-1.35,1.27,4.3);key.castShadow=true;
  key.shadow.mapSize.set(2048,2048);key.shadow.normalBias=.00042;key.shadow.bias=-.000022;
  Object.assign(key.shadow.camera,{left:-.86,right:.86,top:.86,bottom:-.86,near:.12,far:7});
  key.shadow.camera.updateProjectionMatrix();
  scene.add(key,key.target);
  const fill=new T.DirectionalLight(0xf1fcff,.64);fill.position.set(2,-1,2);
  const rim=new T.DirectionalLight(0xffffff,1.45);rim.position.set(-1,3,-3.5);
  scene.add(fill,rim,new T.HemisphereLight(0xfff6e9,0xffefec,1.09));
  const shadow=this.shadow=new T.Mesh(new T.PlaneGeometry(7,7),new T.ShadowMaterial({color:0x121212,opacity:.125,depthWrite:false}));
  shadow.receiveShadow=true;scene.add(shadow);
  const stage=this.stage=new T.Group();scene.add(stage);
  this.mode='print';this.spin=false;this.tick=0;this.last=0;this.version=0;
  this.loader=new GLTFLoader();
  div.prepend(renderer.domElement);renderer.domElement.setAttribute('aria-label','Interactive skateboard. Drag to orbit and scroll to zoom.');
  this.resize=new ResizeObserver(()=>this.fit(true));this.resize.observe(div);
 }
 async set(bytes,record){
  const seq=++this.version,res=await this.loader.parseAsync(bytes,'');
  if(this.version!==seq){dispose(res.scene);return}
  if(this.root){this.stage.remove(this.root);dispose(this.root)}
  this.root=res.scene;this.record=record;this.stage.add(this.root);
  this.parts=[];this.materials=new Map();
  this.root.traverse(o=>{
   if(o.userData.Part)this.parts.push({name:o.userData.Part,o,p:o.position.clone(),q:o.quaternion.clone(),spin:o.userData.Spin||0});
   if(o.isMesh){
    o.castShadow=true;o.receiveShadow=true;
    const key=o.material.name.replace(/^BW \| /,'');
    if(!this.materials.has(key))this.materials.set(key,new Set());
    this.materials.get(key).add(o.material);
   }
  });
  this.tick=0;this.last=0;this.fit();
 }
 colour(key,code){
  this.materials.get(key)?.forEach(m=>m.color.set('#'+code));this.draw();
 }
 position(mode){this.mode=mode;this.fit()}
 fit(resizing=false){
  if(!this.root)return;
  let width=this.div.clientWidth,height=this.div.clientHeight;
  if(!width||!height)return;
  if(resizing&&width===this.width&&height===this.height)return;
  const stage=this.stage,camera=this.camera,mode=this.mode;
  this.width=width;this.height=height;this.renderer.setSize(width,height,false);
  const z=mode==='parts',near=mode==='detail',upright=mode==='grip',side=mode==='edge';
  for(const {o,p,name} of this.parts){
   o.position.copy(p);
   if(z){
    if(name.includes('wheel')){o.position.x+=Math.sign(p.x)*.118;o.position.y-=.147}
    if(name.includes('bolts'))o.position.y+=.124;
    if(name.includes('truck'))o.position.y-=.147;
    if(name==='Guards')o.position.y-=.052;
    if(name==='Bindings')o.position.y+=.135;
    if(name==='Drive housings')o.position.y-=.091;
   }
  }
  stage.position.set(0,0,0);
  const aspect=width/height;
  if(side)stage.rotation.set(-.056,-pi/2,0,'XYZ');
  else if(z)stage.rotation.set(.37,-1.09,-.01,'XYZ');
  else if(near)stage.rotation.set(-pi*.5+.65,-.315,pi+.18,'ZXY');
  else{
   const angle=Math.max(.08,Math.min(1.33,Math.atan(aspect*.9)+(aspect>1?.025:-.07)));
   stage.rotation.set(0,0,(upright?0:pi)-angle,'XYZ');
   stage.rotateX((upright?1:-1)*pi/2);stage.rotateY(upright?.225:.277);stage.rotateX(.128);
  }
  stage.updateWorldMatrix(true,true);
  const box=new T.Box3().setFromObject(stage,true);
  const region=new T.Box3();
  if(near){
   for(const {o,name} of this.parts)if(name.startsWith('Front'))region.expandByObject(o,true);
  }else region.copy(box);
  const mid=region.getCenter(vector()),size=region.getSize(vector());
  stage.position.copy(mid).negate();
  this.shadow.position.z=box.min.z-mid.z-.003;
  this.shadow.visible=!(z||near||side);
  const span=Math.max(size.x,size.y*aspect)*(near?1.19:z?1.19:1.135);
  camera.position.set(0,0,3.6);camera.up.set(0,1,0);
  this.controls.target.set(0,0,0);camera.zoom=1;camera.lookAt(this.controls.target);
  camera.left=-span/2;camera.right=span/2;camera.top=span/2/aspect;camera.bottom=-camera.top;
  camera.updateProjectionMatrix();this.controls.update();this.draw();
 }
 zoom(delta){this.camera.zoom=T.MathUtils.clamp(this.camera.zoom*delta,.55,7);this.camera.updateProjectionMatrix();this.draw()}
 play(value){
  this.spin=value;cancelAnimationFrame(this.loop);this.last=0;
  if(!value){this.parts?.forEach(({o,q})=>o.quaternion.copy(q));this.tick=0;this.draw();return}
  const run=now=>{
   if(!this.spin)return;
   if(this.parts&&!document.hidden&&this.div.clientWidth){
    if(this.last)this.tick+=Math.min(.082,(now-this.last)/1000)*.19;
    for(const {o,q,spin} of this.parts)if(spin)o.quaternion.copy(q).multiply(new T.Quaternion().setFromAxisAngle(vector(1,0,0),-this.tick*2000/this.record.dia*spin));
    this.draw();
   }
   this.last=now;this.loop=requestAnimationFrame(run);
  };
  this.loop=requestAnimationFrame(run);
 }
 draw(){if(this.root)this.renderer.render(this.scene,this.camera)}
 reset(){this.play(false);this.fit()}
}
