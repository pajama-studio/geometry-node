/* Drive the real shipping channels and inspect the moving profile between authored keys. */
'use strict';
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {product,digest}=require('./arrange.cjs'),{pathToFileURL}=require('node:url');
async function inspect(){
 globalThis.self=globalThis;
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')));
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const {root,job,manifest}=product(5),library=process.env.READER||job;
 const loader=new GLTFLoader();loader.register(()=>({name:'MeshGeometryOnly',loadTexture(){return Promise.resolve(new T.Texture())}}))
 const result=[];
 for(let f of Object.values(manifest.items[0].files)){
  const b=fs.readFileSync(path.join(library,f.path));assert.equal(digest(b),f.sha256);
  const g=await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'');
  const scene=g.scene,clip=g.animations[0],mix=new T.AnimationMixer(scene);mix.clipAction(clip).play();
  const cabins=Array.from({length:8},(_,j)=>scene.getObjectByName('Cabin'+(j+1))),hub=scene.getObjectByName('SkyWheel');
  let record={file:f.path,sha256:f.sha256,samples:192,worstTiltDegrees:0,minimumDeckClearanceM:Infinity,minimumCabinGapM:Infinity,bearingWobbleM:0,travel:0};
  const q=new T.Quaternion(),ctr=new T.Vector3(),down=new T.Vector3(),up=new T.Vector3(0,1,0),point=new T.Vector3();
  let prev=null;
  for(let k=0;k<=record.samples;k++){
   mix.setTime(clip.duration*k/record.samples);scene.updateMatrixWorld(true);hub.getWorldPosition(ctr);
   const boxes=cabins.map(c=>{
    c.getWorldQuaternion(q);
    record.worstTiltDegrees=Math.max(record.worstTiltDegrees,down.copy(up).applyQuaternion(q).angleTo(up)*180/Math.PI);
    let at=c.getWorldPosition(point);
    record.bearingWobbleM=Math.max(record.bearingWobbleM,Math.abs(at.distanceTo(ctr)-2.137));
    if(c===cabins[0]){if(prev)record.travel+=prev.distanceTo(point);prev=point.clone()}
    let box=new T.Box3().setFromObject(c);
    record.minimumDeckClearanceM=Math.min(record.minimumDeckClearanceM,box.min.y-.231);
    return box
   })
   for(let [i,a]of boxes.entries())for(let c of boxes.slice(i+1)){
    let d=Math.hypot(...['x','y','z'].map(l=>Math.max(0,c.min[l]-a.max[l],a.min[l]-c.max[l])));
    record.minimumCabinGapM=Math.min(record.minimumCabinGapM,d);
   }
  }
  console.log(record);
  assert(record.worstTiltDegrees<.01);assert(record.minimumDeckClearanceM>.11);assert(record.minimumCabinGapM>.24);assert(record.bearingWobbleM<.0001);assert(record.travel>13.3);
  result.push(record)
 }
 fs.writeFileSync(path.join(root,'Verification','Wheel.json'),JSON.stringify(result,null,2))
}
inspect().catch(e=>{console.error(e);process.exitCode=1})

