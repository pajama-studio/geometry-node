'use strict'
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict")
const {pathToFileURL}=require("node:url")
const {createHash}=require('node:crypto')
globalThis.self=globalThis
globalThis.createImageBitmap=async blob=>{
 const {data,info:{width,height}}=await require('sharp')(Buffer.from(await blob.arrayBuffer())).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 return {width,height,data}
}
const folder=path.resolve(process.argv[2])
const target=path.resolve(process.argv[3])
const vals=JSON.parse(fs.readFileSync(process.argv[4]))
const read=p=>JSON.parse(fs.readFileSync(path.join(folder,p)))
const largest=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])))
async function test(){
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve("three")),"three.module.js")))
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))
 const loader=new GLTFLoader(),result=[]
 for(const q of read('index.json')){
  const rig=read(q.interface), controls=vals[q.key],names=Object.keys(rig.nodes),num=controls.length-1
  const record={id:q.id,key:q.key,levels:[]}
  for(const tag of ["file","lite"]){
   const raw=fs.readFileSync(path.join(folder,q[tag]))
   const obj=await loader.parseAsync(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength),'')
   const active=obj.scene,manual=active.clone(),other=active.clone()
   const clip=obj.animations[0]
   const mixer=new T.AnimationMixer(active),action=mixer.clipAction(clip)
   action.setLoop(T.LoopOnce,1);action.clampWhenFinished=true;action.play()
   const A={},M={},O={},R={}
   for(const row of [active,manual,other])row.updateMatrixWorld(true)
   for(const n of names){
    A[n]=active.getObjectByName(n);M[n]=manual.getObjectByName(n);O[n]=other.getObjectByName(n)
    R[n]=O[n].matrixWorld.toArray()
   }
   const set=(v)=>{
    for(const b of rig.bindings){
     const [prop,axis]=b.field.split("."),attr=rig.controls[b.control]
     let value=v[b.control]??attr.rest
     assert(value>=attr.min-1e-7&&value<=attr.max+1e-7)
     if(b.interval)value=T.MathUtils.clamp((value-b.interval[0])/(b.interval[1]-b.interval[0]),0,1)
     const ref=prop==="position"?rig.nodes[b.node].position["xyz".indexOf(axis)]:prop==="rotation"?0:1
     M[b.node][prop][axis]=ref+b.gain*value
    }
    manual.updateMatrixWorld(true)
   }
   let worst=0,pos=0,still=0,restored=0
   for(let i=0;i<=num;i++){
    mixer.setTime(i===num?clip.duration:i/24)
    active.updateMatrixWorld(true)
    set(controls[i])
    for(const k of names){
     const a=A[k].matrixWorld.elements,b=M[k].matrixWorld.elements
     worst=Math.max(worst,largest(a,b))
     pos=Math.max(pos,Math.hypot(a[12]-b[12],a[13]-b[13],a[14]-b[14]))
     still=Math.max(still,largest(O[k].matrixWorld.elements,R[k]))
    }
   }
   mixer.stopAllAction();active.updateMatrixWorld(true)
   for(const nm of names)restored=Math.max(restored,largest(A[nm].matrixWorld.elements,R[nm]))
   assert(still===0&&restored<1e-6&&worst<.0002,[q.key,worst,pos,still,restored].join(' / '))
   const keys=Object.keys(rig.controls)
   for(let i=0;i<2**keys.length;i++){
    const v=Object.fromEntries(keys.map((s,j)=>[s,rig.controls[s][i&(1<<j)?'max':'min']]))
    set(v)
    for(const n of names)assert(M[n].matrixWorld.elements.every(Number.isFinite))
   }
   record.levels.push({tag,sha256:createHash('sha256').update(raw).digest('hex'),frames:num+1,extremePoses:2**keys.length,worst,pos,still,restored})
  }
  result.push(record)
  if(q.id%10===0)console.log('CONTROLS',q.id)
 }
 fs.writeFileSync(target,JSON.stringify(result,null,2))
 console.log('Manual and animated pose max matrix difference',Math.max(...result.flatMap(q=>q.levels.map(r=>r.worst))))
}
test().catch(e=>{console.error(e);process.exitCode=1})
