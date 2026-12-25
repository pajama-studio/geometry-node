'use strict'
const path = require("node:path"), fs = require("node:fs"), assert = require("node:assert/strict")
const {pathToFileURL} = require("node:url")
const dir = path.resolve(process.argv[2] || 'build/stage')
const lib = p=>import(pathToFileURL(require.resolve('three/'+p)))
globalThis.self = globalThis
globalThis.createImageBitmap=async blob=>{
 const {data,info:{width,height}}=await require('sharp')(Buffer.from(await blob.arrayBuffer())).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 return {width,height,data}
}
async function main(){
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve("three")),"three.module.js")))
 const {GLTFLoader}=await lib("examples/jsm/loaders/GLTFLoader.js")
 const reg=JSON.parse(fs.readFileSync(path.join(dir,"ScratchTree.json")))
 const at=(x,y,z)=>new T.Vector3(x,y,z)
 const checks=[]
 for(const file of reg.files){
  const data=fs.readFileSync(path.join(dir,file.file))
  assert.equal(require("node:crypto").createHash("sha256").update(data).digest('hex'),file.sha256)
  const glb=await new GLTFLoader().parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
  const root=glb.scene;root.updateMatrixWorld(true)
  const node=name=>{const n=root.getObjectByName(name);assert(n,name);return n}
  const rig={};for(const [name,entry]of Object.entries(reg.nodes)){
   const n=node(name);assert(n.position.distanceTo(at(...entry.position))<1e-6,name+' local')
   assert(n.getWorldPosition(at()).distanceTo(at(...entry.rootSpace))<1e-6,name+' world')
   if(entry.parent)assert.equal(n.parent.name,entry.parent)
   rig[name]=n
  }
  let shots=0,strokeHits=0,maxFoot=0,maxTip=0,high=0
  const ray=new T.Raycaster()
  function cast(eye,aim,n){
   ray.set(eye,aim);const r=ray.intersectObject(n,true)
   assert(r.length,n.name+' missed');return r[0].point
  }
  for(let i=0;i<=78;i++){
   const d=i/100,p=.08*Math.pow(Math.sin(i*Math.PI/13),2)
   rig.Shuttle.position.y=1.14+d; rig.Counterweight.position.y=1.795-d
   rig.ScratchPad.position.y=.46-p;rig.Sheave.rotation.x=-d/.15
   rig.LoadLine.scale.y=1-d/1.024;rig.ReturnLine.scale.y=1+d/.356;rig.Pawl.rotation.x=d?-.61:0
   root.updateMatrixWorld(true)
   for(const [name,tip,rest] of [['LoadLine','LoadSocket',1.024],['ReturnLine','WeightSocket',.356]]){
    const end=rig[name].localToWorld(at(0,-rest,0)), pin=rig[tip].getWorldPosition(at())
    maxTip=Math.max(maxTip,end.distanceTo(pin));assert(maxTip<1e-6)
   }
   for(const {node,centre} of reg.landings){
    const [x,y,z]=centre,h=y+(node==='Shuttle'?d:0)
    const values=[-.398,-.244,0,.244,.398]
    for(const dx of values)for(const dz of values){
     const point=cast(at(x+dx,h+.78,z+dz),at(0,-1,0),root)
     maxFoot=Math.max(maxFoot,Math.abs(point.y-h));shots++
     assert(Math.abs(point.y-h)<.00002,JSON.stringify({node,point,h}))
    }
   }
   for(const x of [.417,.501,.62,.739,.823])for(let k=0;k<13;k++){
    const hit=cast(at(x,.46-p+(k-6)*.506/13+.003,1.5),at(0,0,-1),root)
    const a=Math.abs(hit.z-.06);high=Math.max(high,a);strokeHits++
    assert(a<.004,JSON.stringify({hit,a}))
   }
  }
  const s = {file:file.file,loader:T.REVISION,nodes:Object.keys(rig).length,poses:79,landingRays:shots,maxLandingError:maxFoot,faceRays:strokeHits,maxGroove:high,maxRopeSocketError:maxTip}
  console.log(s);checks.push(s)
 }
 fs.writeFileSync('build/tree-runtime.json',JSON.stringify(checks,null,2))
}
main().catch(e=>{console.error(e);process.exitCode=1})
