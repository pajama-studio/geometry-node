// Read-only study against the actual fitted courier meshes. Private proof files stay in build.
const {scene,gauge}=require('./measure.cjs')
const fs=require('fs'),path=require('path')
const {W,CAT}=process.env
const opts=[
 [0,'001-Pip','Pip','Window watch',0],
 [0,'001-Pip','PipSeat','Sitting',25],
 [0,'001-Pip','PipLeft','Paper chase',46],
 [0,'001-Pip','PipPaw','Paper chase',20],
 [10,'011-Boots','Boots','Paper chase',20],
 [10,'011-Boots','BootsLeft','Paper chase',48],
 [10,'011-Boots','BootsStay','Window watch',0]
]
async function run(){
 for(const [i,n,code,act,fr]of opts){
  const {T,game,studio,base,scale,hashes}=await scene(i,path.join(CAT,'Shop-Cats/GLB',n+'.glb'))
  const a=gauge(T,game,scale),b=gauge(T,studio,scale)
  const now=a(act,fr/24,true),native=b(act,fr/24)
  const nbytes=base.readUInt32LE(12),g=JSON.parse(base.subarray(20,20+nbytes))
  const pv=g.bufferViews[g.images[0].bufferView],start=28+nbytes+(pv.byteOffset||0)
  fs.writeFileSync(path.join(W,code+'.png'),base.subarray(start,start+pv.byteLength))
  const pieces=Object.entries(now.parts)
  now.parts={}
  for(const [k,[v,ix]] of pieces){
   let obj
   game.scene.traverse(o=>{if(o.isMesh&&o.userData.name===k)obj=o})
   const uv=obj.geometry.attributes.uv
   let coords=[]
   for(let j=0;j<uv.count;j++)coords.push(uv.getX(j),1-uv.getY(j))
   now.parts[k]={v:v.map(x=>+x.toFixed(7)),ix,uv:coords.map(a=>+a.toFixed(7)),mat:obj.material.pbrMetallicRoughness||{m:obj.material.metalness,r:obj.material.roughness}}
  }
  now.scale=scale;now.hashes=hashes
  now.original={lo:native.lo,hi:native.hi,pivots:native.pivots}
  fs.writeFileSync(path.join(W,code+'.json'),JSON.stringify(now))
  console.log(code,act,fr,now.lo.map(x=>x.toFixed(3)),now.hi.map(x=>x.toFixed(3)))
 }
}
run().catch(e=>{console.error(e);process.exitCode=1})
