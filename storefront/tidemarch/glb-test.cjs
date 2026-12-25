const {pathToFileURL}=require('node:url'),fs=require('node:fs'),path=require('node:path');
(async()=>{
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')));
 const filename=process.argv[2],raw=fs.readFileSync(filename);
 const gltf=await new GLTFLoader().parseAsync(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength),'');
 const {scene,animations}=gltf;const clip=animations.find(a=>a.name==='Tread');
 const box=new T.Box3().setFromObject(scene,true);let tris=0,draws=0;scene.traverse(o=>{if(o.isMesh){draws++;tris+=o.geometry.index.count/3}});
 const mix=new T.AnimationMixer(scene); const a=mix.clipAction(clip);a.setLoop(T.LoopOnce,1);a.clampWhenFinished=true;a.play();
 const stats={filename:path.basename(filename),three:T.REVISION,rest:[box.min.toArray(),box.max.toArray()],tris,draws,clip:clip.name,duration:clip.duration,tracks:clip.tracks.length};
 const start=[],end=[],steps=[],foot=new T.Vector3(),orient=new T.Quaternion();let low=100,peak=0,level=0,drift=0,maxram=0,minram=10,minst=6;
 for(let i=0;i<=384;i++){
  mix.setTime(i/96);scene.updateMatrixWorld(true);const st=[];
  for(let j=0;j<(filename.includes('Walker')?1:6);j++){
   const tag='Footway_0'+(j+1)+'_'; const shoe=scene.getObjectByName(tag+'Shoe');shoe.getWorldPosition(foot);shoe.getWorldQuaternion(orient);level=Math.max(level,Math.hypot(orient.x,orient.z));
   const sleeve=scene.getObjectByName(tag+'PortSleeve').getWorldPosition(new T.Vector3()),ram=scene.getObjectByName(tag+'PortRam').getWorldPosition(new T.Vector3());
   maxram=Math.max(maxram,sleeve.distanceTo(ram));minram=Math.min(minram,sleeve.distanceTo(ram));
   st.push({p:foot.toArray(),contact:Math.abs(foot.y)<.00002});low=Math.min(low,foot.y);peak=Math.max(peak,foot.y);
   if(i===0)start.push(foot.clone());if(i===384)end.push(foot.clone());
   if(i>=4&&i%4===0&&st[j].contact&&steps[i-4][j].contact)drift=Math.max(drift,Math.abs(st[j].p[2]-steps[i-4][j].p[2]+6.4/96));
  }
  steps.push(st);minst=Math.min(minst,st.filter(x=>Math.abs(x.p[1])<.002).length)
 }
 const closure=Math.max(...start.map((v,i)=>v.distanceTo(end[i])));
 Object.assign(stats,{low,peak,level,drift,minram,maxram,minst,closure});console.log(JSON.stringify(stats,null,2));
 if(low<-.002||peak<1.4||drift>.002||closure>.0001||level>.001)process.exitCode=1;
})()
