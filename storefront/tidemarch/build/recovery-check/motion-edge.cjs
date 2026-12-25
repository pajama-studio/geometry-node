const {pathToFileURL}=require('node:url'),fs=require('node:fs'),path=require('node:path');
(async()=>{
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')));
 const filename=process.argv[2],raw=fs.readFileSync(filename),single=filename.includes('Walker');
 const {scene,animations}=await new GLTFLoader().parseAsync(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength),'');
 const stats={filename:path.basename(filename),three:T.REVISION};
 const feet=Array.from({length:single?1:6},(_,j)=>scene.getObjectByName('Footway_0'+(j+1)+'_Shoe'));
 scene.updateMatrixWorld(true);
 const targets=feet.map((foot,j)=>{
  let inv=foot.matrixWorld.clone().invert(),points=new Map();
  let walk=o=>{if(!o.isMesh)return;let p=o.geometry.attributes.position,M=new T.Matrix4().multiplyMatrices(inv,o.matrixWorld);
   for(let k=0;k<p.count;k++){let v=new T.Vector3().fromBufferAttribute(p,k).applyMatrix4(M);if(Math.abs(v.y)<1e-5)points.set(v.x.toFixed(3)+','+v.z.toFixed(3),v)}
  };
  foot.traverse(walk);
  return [...points.values()]
 });
 if(targets.some(pts=>pts.length<8))throw Error('Missing contact face');
 stats.samplesPerFoot=targets.map(o=>o.length);
 for(const clip of animations){
  let watch=clip.name==='Watch',mix=new T.AnimationMixer(scene),act=mix.clipAction(clip);
  act.setLoop(T.LoopOnce,1);act.clampWhenFinished=true;act.play();
  const refs=feet.map(()=>null),start=feet.map(()=>null);let floor=10,high=-1,stanceShift=0,stepShift=0,contactZ=0,counts=0,closure=0,allFeet=6;
  for(let i=0;i<=384;i++){
   mix.setTime(i/96);scene.updateMatrixWorld(true);let stance=0;
   feet.forEach((shoe,j)=>{
    let phase=(i/384+(j%2)*.5)%1;
    let planted=watch||phase<=56/96+1e-10;
    let v=targets[j].map(p=>p.clone().applyMatrix4(shoe.matrixWorld));
    if(i===0)start[j]=v.map(p=>p.clone());
    if(i===384)closure=Math.max(closure,...v.map((p,k)=>p.distanceTo(start[j][k])));
    floor=Math.min(floor,...v.map(p=>p.y));high=Math.max(high,...v.map(p=>p.y));
    if(planted){
     stance++;counts+=v.length;
     if(!watch)v.forEach(p=>p.z+=i/384*6.4);
     if(refs[j]){
      let d=Math.max(...v.map((p,k)=>p.distanceTo(refs[j][k])));
      stanceShift=Math.max(stanceShift,d);if(i%4===0)stepShift=Math.max(stepShift,d);
     }else refs[j]=v;
     contactZ=Math.max(contactZ,...v.map(p=>Math.abs(p.y)));
    }else refs[j]=null;
   });
   allFeet=Math.min(stance,allFeet)
  }
  stats[clip.name]={samples:385,contacts:counts,minSupportingFeet:allFeet,minY:floor,maxY:high,contactMax:contactZ,plantedRimTotalDisplacement:stanceShift,keyDisplacement:stepShift,closure};
  act.stop();mix.stopAllAction();scene.updateMatrixWorld(true);
  if(closure>.0001 || stanceShift>.004 || contactZ>.002 || allFeet<(watch?6:single?0:3))process.exitCode=1;
 }
 console.log(JSON.stringify(stats,null,2))
})()
