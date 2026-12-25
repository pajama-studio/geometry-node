/* Read the shipped GLBs with a real animation mixer. Sample all carrier keys and midpoints. */
'use strict';
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {product,examples,setup,digest}=require('./arrange.cjs'),{pathToFileURL}=require('node:url'),{decode}=require('./merge.cjs');
const works=require('./conveyor.cjs');
async function inspect(){
 globalThis.self=globalThis;
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')));
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const {root,job,manifest}=product(8),dir=process.env.READER||job;
 const loader=new GLTFLoader();loader.register(()=>({name:'OnlyGeometry',loadTexture(){return Promise.resolve(new T.Texture())}}));
 const log={models:0,joins:0,designEdgeGap:0,metrics:[],scenes:[],generated:[],carrierProbes:0,orientationChecks:0,inputTipSamples:0,actualPayloadChannels:0,gearAndBeltRatios:[]};
 for(let level of[0,1]){
  let radii=0,minEnd=1,extent=0,ids=[];
  for(let item of manifest.items){
   const f=item.files[level];
   assert.equal(digest(fs.readFileSync(path.join(dir,f.path))),f.sha256);
   const glb=decode(fs.readFileSync(path.join(dir,f.path))).doc;
   const shaft=glb.nodes.find(v=>v.name==='LineShaft'),bed=glb.nodes.find(v=>v.name==='Bench');
   assert(shaft&&bed);assert(Math.abs(shaft.translation[1]-.363)<1e-6&&Math.abs(shaft.translation[2]-.71)<1e-6);
   const [l,h]=f.sweep,z=Math.max(-l[0],h[0]);
   assert(z<=1.2+1e-6,item.id+' side '+z);assert(Math.abs(l[1])<.0001);
   extent=Math.max(extent,z);minEnd=Math.min(minEnd,1.2-z);log.models++;ids.push([l,h]);
   const first=glb.nodes.find(v=>v.name==='Roller01');
   if(first){
    radii++;
    assert(Math.abs(first.translation[1]+.6/(Math.PI*2)-.86)<1e-6);
    for(let i of [1,12]){
     const roller=glb.nodes.find(v=>v.name==='Roller'+('0'+i).slice(-2));
     assert(Math.abs(roller.translation[0]-(i===1?-1.1:1.1))<1e-5)
    }
   }else assert.equal(item.id,6)
  }
  for(let [,x]of ids)for(let [y]of ids){const junction=y[0]+2.4-x[0];assert(junction>.00018&&junction<.00022);log.joins++;log.designEdgeGap=junction}
  log.metrics.push({level,radii,extent,minEnd})
 }
 const read=async data=>loader.parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'');
 for(let id of [1,3]){
  let gltf=await read(fs.readFileSync(path.join(dir,manifest.items[id-1].files[0].path))),mixer=new T.AnimationMixer(gltf.scene);
  mixer.clipAction(gltf.animations[0]).play();
  let fast=gltf.scene.getObjectByName(id===1?'Pinion':'Driver'),slow=gltf.scene.getObjectByName(id===1?'Crown':'Driven');
  let drift=0;
  for(let k=0;k<=192;k++){
   mixer.setTime(k*6/192);
   let aim=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,-1),k/192*4*Math.PI);
   drift=Math.max(drift,1-Math.abs(aim.dot(fast.quaternion)),1-Math.abs(aim.dot(slow.quaternion.clone().multiply(slow.quaternion).multiply(id===1?fast.quaternion:fast.quaternion.clone().invert()).normalize().multiply(aim))));
  }
  assert(drift<2e-6);log.gearAndBeltRatios.push({id,samples:193,drift})
 }
 async function audit(data,record){
  const {scene,animations}=await read(data),mixer=new T.AnimationMixer(scene),clip=animations[0];
  mixer.clipAction(clip).play();
  const meta=decode(data).doc.nodes[0].extras,ids=meta.stations,n=ids.length;
  assert.equal(clip.duration,meta.seconds);
  let carrier,holders=[],sensors=[];
  scene.traverse(o=>{if(o.userData?.payload)carrier=o;else if(o.userData?.slot)holders.push(o)});
  holders.sort((a,b)=>a.userData.slot-b.userData.slot);
  assert(carrier);assert.equal(holders.length,n);
  const find=(j,name)=>scene.getObjectByName(('0'+(j+1)).slice(-2)+'_'+('00'+ids[j]).slice(-3)+'_'+name);
  for(let j=0;j<n;j++){
   const id=ids[j],o=holders[j];
   assert.equal(o.userData.id,id);
   assert(Math.abs(o.position.x-(j-.5*(n-1))*2.4)<1e-5);
   sensors.push(id===16?find(j,'SortDeck'):id===9?find(j,'Riser'):id===17?find(j,'WeighPan'):id===18?find(j,'Forks'):id===8?find(j,'Turntable'):null)
  }
  const track=clip.tracks.find(t=>t.name.endsWith('_Carrier.position'));assert(track);
  const half=(track.times.length-1)/2;
  assert.equal(half,96*(n-.625));
  let max=0,ang=0,tip=1,slip=0,visits=new Set(),turns=0,probes=0,side=0;
  for(let j=0;j<=4*half;j++){
   const t0=j/2,t=Math.min(t0,2*half-t0);
   const u=(meta.first==='right'?half-t:t)/96+.3125;
   const a=Math.floor(u),phase=u-a,id=ids[a],s=sensors[a];
   const time=(track.times[Math.floor(t0)]+track.times[Math.ceil(t0)])*.5;mixer.setTime(time);
   const p=carrier.position,d=holders[a].position.x;
   if(phase>.33&&phase<.65)visits.add(a);
   if(j%2===0){
    const x=d+(phase<=.3125?1.2*(Math.sin(phase*Math.PI/.625)-1):phase<.6875?0:1.2*(1-Math.cos((phase-.6875)*Math.PI/.625)));
    max=Math.max(max,Math.abs(p.x-x))
   }
   let h=.86,z=0;
   if([9,17,18].includes(id))h+=s.position.y;
   if(id===16){z=s.position.z;side=Math.max(side,Math.abs(z));assert((meta.tin==='RedTin'?1:-1)*z>-.00001)}
   if(id===8){
    ang=Math.max(ang,Math.max(0,1-Math.abs(carrier.quaternion.dot(s.quaternion))));
    log.orientationChecks++
   }
   if(id===11&&phase>.42&&phase<.58){
    const ram=find(a,'Ram');
    const gap=ram.position.y+1.435-(p.y+.164);
    tip=Math.min(gap,tip);assert(gap>=-.00001);log.inputTipSamples++;
   }
   max=Math.max(max,Math.abs(p.y-h),Math.abs(p.z-z));
   if(Math.abs(phase-.5)<.00001){
    if(id===16)assert(Math.abs(Math.abs(z)-.36)<.00001);
    if([9,17,18].includes(id))assert(Math.abs(p.y-.86-({9:.529,17:-.044,18:.723}[id]))<1e-5)
   }
   if(id===6||id===21)turns++;
   probes++;log.carrierProbes++
  }
  assert.equal(visits.size,n);assert(max<1.2e-5,'station drift '+max);assert(ang<1.2e-5);
  if(ids.includes(11))assert(Math.abs(tip)<.00001);
  const channels=clip.tracks.filter(t=>t.name.includes('_Carrier.')).length;
  log.actualPayloadChannels+=channels;
  record.push({name:clip.name,sha256:digest(data),metres:n*2.4,stations:ids,seconds:clip.duration,tin:meta.tin,from:meta.first,channels,probes,stationsVisited:visits.size,maxCentreOrSeatDriftMetres:max,turntableOrientationDotError:ang,closestRamMetres:tip===1?null:tip,sortTravelMetres:side,highSampleRateProbes:turns});
 }
 for(let e of examples(8))await audit(fs.readFileSync(path.join(dir,'Examples',e.name+'.glb')),log.scenes);
 const {data}=setup(8);
 for(let level of [0,1])for(let reverse of [false,true]){
  const s={...works.initial(1),level,reverse,cycle:reverse?60:4,ids:[8,9,16,17,18,11],beds:{tin:reverse?'BlueTin':'RedTin'}};
  await audit(works.bake(s,works.prepare(s).map(v=>({...v,data:data(v.id,level)})),'Travel'),log.generated)
 }
 for(let id of [6,21]){
  const s={...works.initial(1),level:1,ids:[id,id]};
  await audit(works.bake(s,works.prepare(s).map(v=>({...v,data:data(v.id,1)})),'Fast'),log.generated)
 }
 fs.writeFileSync(path.join(root,'Verification','Line-Tests.json'),JSON.stringify(log,null,2));
 console.log(log.models,'models',log.joins,'interfaces',log.carrierProbes,'observations',log.orientationChecks,'turntable samples',log.inputTipSamples,'ram samples');
 console.log('Maximum error (metres)',Math.max(...log.scenes.concat(log.generated).map(q=>q.maxCentreOrSeatDriftMetres)))
}
inspect().catch(e=>{console.error(e);process.exitCode=1})

