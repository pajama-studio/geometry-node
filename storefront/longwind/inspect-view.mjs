import * as T from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:false})
renderer.setClearColor(0xf4f3ed)
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFShadowMap
const world=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,.1,60)
const hemi=new T.HemisphereLight(0xfff7e8,0xe4dace,2.03),light=new T.DirectionalLight(0xffefd1,2.29),rim=new T.DirectionalLight(0xeafaff,1.14)
rim.position.set(3,7,-6);world.add(hemi,light,rim)
light.castShadow=true;light.shadow.mapSize.set(1536,1536)
light.shadow.bias=-.00032
const ground=new T.Mesh(new T.PlaneGeometry(400,400),new T.ShadowMaterial({opacity:.12}))
ground.rotation.x=-Math.PI/2
ground.receiveShadow=true
world.add(ground)
const locked=new Map()
let g=null,root,animation
window.draw=async (data,opt)=>{
 if(data){
  if(root){
    world.remove(root);root.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.dispose()}})
  }
  let raw=Uint8Array.from(atob(data),c=>c.charCodeAt(0))
  g=await new GLTFLoader().parseAsync(raw.buffer,'')
  root=g.scene
  root.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=!o.material.transparent})
  world.add(root)
  animation=null
  if(g.animations.length){animation=new T.AnimationMixer(root);animation.clipAction(g.animations[0]).play()}
 }
 const {w=512,h=512,yaw=.562,alt=.406,at=0,roof=true,flip=false,padding=1.14}=opt
 if(animation)animation.setTime(at)
 renderer.setSize(w,h)
 renderer.shadowMap.enabled=opt.lit!==false;ground.visible=false
 renderer.setClearColor(opt.paper??0xf4f3ed)
 const box=new T.Box3()
 root.traverse(o=>{
    if(o.userData?.name?.endsWith(' | Roof'))o.visible=roof
 })
 root.updateMatrixWorld(true)
 root.traverseVisible(o=>{if(o.isMesh){o.geometry.computeBoundingBox();box.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld))}})
 let centre=box.getCenter(new T.Vector3()),depth=box.getSize(new T.Vector3()).length()
 const dir=new T.Vector3(Math.sin(yaw)*Math.cos(alt),Math.sin(alt),Math.cos(yaw)*Math.cos(alt))
 cam.position.copy(centre).addScaledVector(dir,depth*2.5)
 cam.lookAt(centre); cam.updateMatrixWorld(true)
 const v=new T.Vector3(),mat=new T.Matrix4(),screen=new T.Box3()
 root.traverseVisible(o=>{
    if(!o.isMesh)return
    mat.multiplyMatrices(cam.matrixWorldInverse,o.matrixWorld)
    let p=o.geometry.attributes.position
    for(let i=0;i<p.count;i++)screen.expandByPoint(v.fromBufferAttribute(p,i).applyMatrix4(mat))
 })
 const c=screen.getCenter(new T.Vector3()),size=screen.getSize(new T.Vector3()),r=padding*Math.max(size.x,size.y*w/h)*.5
 Object.assign(cam,{left:c.x-r,right:c.x+r,top:c.y+r*h/w,bottom:c.y-r*h/w,near:.01,far:depth*8+1})
 // Lock the full camera and light rig across versions of a given asset.
 if(opt.frame){
  const f=locked.get(opt.frame)
  if(f){cam.copy(f.cam);centre.copy(f.centre);depth=f.depth;box.copy(f.box)}
  else locked.set(opt.frame,{cam:cam.clone(),centre:centre.clone(),depth,box:box.clone()})
 }
 if(opt.narrow){
  const centreDepth=-centre.clone().applyMatrix4(cam.matrixWorldInverse).z
  cam.near=Math.max(.0001,centreDepth-depth*.68)
  cam.far=Math.max(cam.near+depth*.2,centreDepth+depth*.68)
 }
 cam.updateProjectionMatrix()
 const rad=depth*.62;light.target.position.copy(centre);light.target.updateMatrixWorld(true)
 light.position.copy(centre).addScaledVector(new T.Vector3(-.73,1.42,.83),depth*2)
 Object.assign(light.shadow.camera,{near:.01,far:depth*8+1,left:-rad,right:rad,top:rad,bottom:-rad})
 light.shadow.camera.updateProjectionMatrix()
 light.shadow.normalBias=.00065*depth
 ground.position.y=box.min.y-.00087*depth;ground.visible=alt>0&&opt.lit!==false
 let stage=[]
 root.traverseVisible(o=>{if(o.isMesh)stage.push(o)})
 for(let i=0;i<stage.length;i++){
  const obj=stage[i],geo=obj.geometry
  // Transparent panes intentionally keep their normal compositing order.
  if(obj.material.transparent)continue
  obj.renderOrder=flip?-i:i
  if(Boolean(geo.userData.reversed)!==flip){
   const a=geo.index.array
   for(let l=0,r=a.length-3;l<r;l+=3,r-=3)for(let k=0;k<3;k++){
    const v=a[l+k];a[l+k]=a[r+k];a[r+k]=v
   }
   geo.index.needsUpdate=true;geo.userData.reversed=flip
  }
 }
 renderer.render(world,cam)
 return renderer.domElement.toDataURL('image/png').split(',')[1]
}
