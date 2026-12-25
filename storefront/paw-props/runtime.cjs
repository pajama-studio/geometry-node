'use strict'
const path = require('node:path'), fs = require('node:fs'), assert = require('node:assert/strict')
const {pathToFileURL} = require('node:url'), {createHash}=require('node:crypto')
const {validateBytes}=require('gltf-validator')
globalThis.self=globalThis
globalThis.createImageBitmap=async blob=>{
 const {data,info:{width,height}}=await require('sharp')(Buffer.from(await blob.arrayBuffer())).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 return {width,height,data}
}
const dir=path.resolve(process.env.CHECK_DIR||'build/kit')
const checkpath=path.resolve(process.env.REPORT_DIR||'build/checks')
fs.mkdirSync(checkpath,{recursive:true})
const select=new Set(process.argv.slice(2).flatMap(s=>{
 if(s.includes('-')){const [a,b]=s.split('-').map(Number);return Array.from({length:b-a+1},(_,i)=>i+a)}
 return Number(s)
}))
const hash=data=>createHash('sha256').update(data).digest('hex')
const maxError=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])))
async function main(){
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve("three")),"three.module.js")))
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))
 const loader=new GLTFLoader(),errors=[]
 for(const f of fs.readdirSync(path.join(dir,'Rig')).sort()){
  if(!f.endsWith('.json')||select.size&&!select.has(Number(f.slice(0,3)))&&!select.has(NaN))continue
  try{
   const doc=JSON.parse(fs.readFileSync(path.join(dir,'Rig',f)))
   let sequence=[],reports=[]
   for(const [index,sub]of ['GLB','Lite'].entries()){
    const fn=path.join(dir,sub,doc.files[index].file),data=fs.readFileSync(fn)
    const sha=hash(data);assert.equal(sha,doc.files[index].sha256)
    const validation=(await validateBytes(new Uint8Array(data),{maxIssues:120})).issues
    assert(!validation.numErrors&&!validation.numWarnings,JSON.stringify(validation.messages.slice(0,4)))
    const raw=JSON.parse(data.subarray(20,20+data.readUInt32LE(12)))
    assert(!(raw.extensionsRequired||[]).length)
    assert([...(raw.buffers||[]),...(raw.images||[])].every(p=>!p.uri))
    const obj=await loader.parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
    const scene=obj.scene;scene.updateMatrixWorld(true)
    assert.equal(obj.animations.length,1)
    const clip=obj.animations[0]
    assert.equal(clip.name,doc.clip)
    assert(Math.abs(clip.duration-doc.duration)<1e-5)
    const nodes={},meshes=[]
    for(const [name,n]of Object.entries(doc.nodes)){
     const o=scene.getObjectByName(name);assert(o,name)
     assert(maxError(o.position.toArray(),n.position)<1e-6)
     if(n.parent)assert(o.parent.name===n.parent)
     nodes[name]=o
    }
    let triangles=0
    scene.traverse(o=>{
     if(!o.isMesh)return
     const geo=o.geometry
     for(const a of Object.values(geo.attributes))assert(a.array.every(Number.isFinite))
     for(let i=0;i<geo.attributes.normal.count;i+=5){
      const n=new T.Vector3().fromBufferAttribute(geo.attributes.normal,i)
      assert(Math.abs(n.length()-1)<.0001,fn+' normals')
     }
     if(o.material.map)assert(o.material.map.image&&o.material.map.image.width,o.name)
     triangles+=geo.index.count/3;meshes.push(o)
    })
    assert.equal(triangles,doc.files[index].triangles)
    const mixer=new T.AnimationMixer(scene)
    const ac=mixer.clipAction(clip);ac.setLoop(T.LoopOnce,1);ac.clampWhenFinished=true;ac.play()
    const steps=Math.round(24*clip.duration)
    let first,last,maxChange=0,change={},lowest=Infinity,stationary=false,maxDiff=0,rootError=0
    const box=new T.Box3().setFromObject(scene,true)
    let maxLineError=0
    const lines=doc.ropes||[]
    if(doc.root==="ScratchTree")for(const [name,end,length,body]of [['LoadLine','LoadSocket',1.024,'Shuttle'],['ReturnLine','WeightSocket',.356,'Counterweight']]){
     lines.push({node:name,loadNode:body,fromNode:name,toNode:end,localStart:[0,0,0],localEnd:[0,-length,0]})
    }
    for(let i=0;i<=steps;i++){
     const time=i===steps?clip.duration:i/24
     mixer.setTime(time);scene.updateMatrixWorld(true)
     const frame=Object.values(nodes).map(o=>o.matrixWorld.elements.slice())
     for(const line of lines){
      const mesh=nodes[line.node]
      assert(mesh && nodes[line.loadNode] && nodes[line.fromNode] && nodes[line.toNode])
      for(const [off,name] of [[line.localStart,line.fromNode],[line.localEnd,line.toNode]]){
        const actual=new T.Vector3(...off).applyMatrix4(mesh.matrixWorld)
        const target=nodes[name].getWorldPosition(new T.Vector3())
        const err=actual.distanceTo(target)
        maxLineError=Math.max(maxLineError,err)
        assert(err<.00025,doc.root+' rope endpoint '+line.node+' '+name+' '+i+' '+err)
      }
     }
     if(!i)first=frame
     last=frame
     assert(frame.flat().every(Number.isFinite))
     rootError=Math.max(rootError,maxError(frame[0],new T.Matrix4().elements))
     for(const [idx,m]of frame.entries()){
      const e=maxError(m,first[idx])
      change[idx]=Math.max(change[idx]||0,e);maxChange=Math.max(maxChange,e)
     }
     if(!index)sequence.push(frame)
     else for(let j=0;j<frame.length;j++)maxDiff=Math.max(maxDiff,maxError(frame[j],sequence[i][j]))
     {
      const subBox=new T.Box3().setFromObject(scene,true)
      box.union(subBox);lowest=Math.min(lowest,subBox.min.y)
      assert(Math.abs(subBox.min.y)<.00015,doc.root+' ground '+i+' '+subBox.min.y)
     }
    }
    const loopError=Math.max(...first.map((m,i)=>maxError(m,last[i])))
    assert(loopError<.00015&&maxDiff<.00003&&rootError<.00001,JSON.stringify({loopError,maxDiff,rootError}))
    assert(maxChange>.018)
    const hasFixed=Object.entries(nodes).some(([k,n],j)=>change[j]<.0001&&(n.isMesh||n.children.some(c=>c.isMesh&&!nodes[c.name])))
    assert(hasFixed,doc.root+' must retain a grounded part')
    const changed=Object.entries(nodes).filter(([n],i)=>change[i]>.0002).map(([n])=>n)
    const changingMeshes=meshes.filter(m=>{
      for(let n=m;n;n=n.parent)if(changed.includes(n.name))return true
      return false
    })
    assert(changingMeshes.length&&changingMeshes.length<meshes.length)
    reports.push({sub,file:path.basename(fn),sha256:sha,bytes:data.length,triangles,changed,seconds:clip.duration,frames:steps+1,tracks:clip.tracks.length,maxLineError,loopError,maxDiff,stationaryRoot:rootError<1e-6,minimumY:lowest,worldMin:box.min.toArray(),worldMax:box.max.toArray(),errors:validation.numErrors,warnings:validation.numWarnings})
    mixer.stopAllAction();mixer.uncacheRoot(scene)
   }
   fs.writeFileSync(path.join(checkpath,doc.root+'-runtime.json'),JSON.stringify({loader:T.REVISION,variants:reports},null,2))
   console.log('PASS',doc.id,doc.root,reports[0].triangles,reports[1].triangles,reports[0].changed.join(','))
  }catch(e){
   console.error('FAIL',f,e.message);errors.push(f)
  }
 }
 if(errors.length)throw Error(errors.join(', '))
}
main().catch(e=>{console.error(e.message);process.exitCode=1})
