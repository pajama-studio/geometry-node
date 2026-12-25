import * as T from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:false})
renderer.setSize(720,408)
renderer.setClearColor(0xf4f3ed)
const stage=new T.Scene()
const sky=new T.HemisphereLight(0xfff7e8,0xe4dace,2.08)
const sun=new T.DirectionalLight(0xffefd1,2.33)
const rim=new T.DirectionalLight(0xeafaff,1.19)
sun.position.set(-3,6,4);rim.position.set(4,4,-5)
stage.add(sun,rim,sky)
const targets=[]
const reference=new T.Vector3(-4.338,.248,3.812)
const camera=new T.OrthographicCamera(-.658,.658,.658*408/720,-.658*408/720,.15,6)
camera.position.copy(reference).add(new T.Vector3(-.92,.51,2.9))
camera.lookAt(reference)
window.part=async (b64,at)=>{
 const data=Uint8Array.from(atob(b64),c=>c.charCodeAt(0))
 const model=await new GLTFLoader().parseAsync(data.buffer,'')
 const obj=model.scene
 const [x,y,z]=at.xyz
 if(at.azimuth!==0)throw Error('Unexpected track rotation')
 obj.position.set(x,z,-y)
 obj.traverse(o=>{if(o.isMesh)o.frustumCulled=false})
 stage.add(obj)
 targets.push(obj)
}
window.photo=(row,column,flip)=>{
 const tri=[]
 let faces=0,additional=0
 for(let i=0;i<targets.length;i++){
  const obj=targets[i]
  obj.visible=Math.floor(i/3)===(i%3===2?row:column)
  obj.traverseVisible(o=>{
   if(!o.isMesh)return
   const n=o.geometry.index.count/3
   faces+=n
   if(!o.material.transparent)tri.push(o)
   else if(o.material.side===T.DoubleSide&&!o.material.forceSinglePass)additional+=n
  })
 }
 for(const [i,node] of tri.entries()){
  node.renderOrder=flip?-i:i
  const geometry=node.geometry
  if(!!geometry.userData.changed===flip)continue
  const v=geometry.index.array
  for(let a=0,b=v.length-3;a<b;a+=3,b-=3)for(let k=0;k<3;k++){
   const tmp=v[a+k];v[a+k]=v[b+k];v[b+k]=tmp
  }
  geometry.index.needsUpdate=true;geometry.userData.changed=flip
 }
 if(targets.filter(t=>t.visible).length!==3)throw Error('Mixed rail test requires three visible modules')
 renderer.render(stage,camera)
 return {image:renderer.domElement.toDataURL('image/png').split(',')[1],faces,additional,drawn:renderer.info.render.triangles}
}
