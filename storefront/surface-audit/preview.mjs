// Controlled order reversal, with actual submitted positions and linear pigment.
import * as T from 'three'
let renderer,scene,cam,base
function init(){
 const canvas=document.createElement('canvas')
 document.body.append(canvas)
 renderer=new T.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true})
 renderer.setSize(832,744)
 renderer.setClearColor(0xf4f3ed)
 scene=new T.Scene()
 cam=new T.OrthographicCamera(-2,2,2,-2,.1,80)
 base=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})
}
const bytes=data=>Uint8Array.from(atob(data),c=>c.charCodeAt(0))
window.draw=({source,ink,angle,focus})=>{
 if(!renderer)init()
 const pos=new Float32Array(bytes(source).buffer),tint=bytes(ink),n=pos.length/10
 const values=new Float32Array(n*9),color=new Float32Array(n*9)
 for(let k=0;k<n;k++)for(let j=0;j<9;j++){
  values[9*k+j]=pos[10*k+j]
  color[9*k+j]=(tint[30*k+10*(j/3|0)+j%3]/255)**2
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.BufferAttribute(values,3))
 g.setAttribute('color',new T.BufferAttribute(color,3))
 const mesh=new T.Mesh(g,base)
 scene.add(mesh)
 const box=new T.Box3().setFromObject(mesh)
 const center=box.getCenter(new T.Vector3())
 let dir=new T.Vector3(...angle).normalize()
 cam.position.copy(center).addScaledVector(dir,35);cam.lookAt(center)
 cam.updateMatrixWorld(true)
 const b=new T.Box3(),v=new T.Vector3()
 for(let i=0;i<values.length;i+=3)b.expandByPoint(v.fromArray(values,i).applyMatrix4(cam.matrixWorldInverse))
 const mid=b.getCenter(new T.Vector3()),size=b.getSize(new T.Vector3())
 let half=Math.max(size.x*.5,size.y*.5*832/744)*1.088
 if(focus){mid.x+=focus[0]*half;mid.y+=focus[1]*half;half*=focus[2]}
 cam.left=mid.x-half;cam.right=mid.x+half;cam.top=mid.y+half*744/832;cam.bottom=mid.y-half*744/832;cam.updateProjectionMatrix()
 const canvas=renderer.domElement
 renderer.render(scene,cam)
 const first=canvas.toDataURL()
 const ix=new Uint32Array(n*3)
 for(let i=0;i<n;i++)for(let j=0;j<3;j++)ix[i*3+j]=(n-1-i)*3+j
 g.setIndex(new T.BufferAttribute(ix,1))
 renderer.render(scene,cam)
 const second=canvas.toDataURL()
 renderer.resetState()
 scene.remove(mesh);g.dispose()
 return [first,second,renderer.getContext().getParameter(renderer.getContext().DEPTH_BITS)]
}
