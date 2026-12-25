/* Inspect world matrices after glTF import, including between-key samples.
   Decoding of raster images is separately exercised in offline Chromium. */
const {product,digest}=require('./arrange.cjs'),{pose}=require('./pose9.cjs');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const T=require('three'),{GLTFLoader}=require('three/addons/loaders/GLTFLoader.js');
const {validateBytes}=require('gltf-validator');
global.self=global;global.createImageBitmap=async()=>({width:1,height:1,close(){}});
if(!global.ProgressEvent)global.ProgressEvent=class{};
const load=new GLTFLoader();
const {job,root,manifest:m}=product(9),base=process.env.READER||job;
const parse=b=>load.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'');
function animated(g){
 const mixer=new T.AnimationMixer(g.scene),a=mixer.clipAction(g.animations[0]);
 a.clampWhenFinished=true;a.setLoop(T.LoopOnce,1);a.play();
 return f=>{a.reset().play();mixer.setTime(g.animations[0].duration*f);return matrices(g)}
}
function matrices(g){
 g.scene.updateMatrixWorld(true);let points=[];
 g.scene.traverse(o=>{if(o.isMesh)points.push(...o.matrixWorld.elements)});
 return points
}
function clear(g){
 const maps=new Set();g.scene.traverse(o=>{if(o.isMesh){o.geometry.dispose();for(let m of [].concat(o.material)){m.map?.dispose();m.dispose()}}})
}
async function check(){
 let data=[],max=0,poses=0,tracks=0;
 for(let item of m.items)for(let [level,fn] of Object.entries(item.files)){
  let b=fs.readFileSync(path.join(base,fn.path));assert.equal(digest(b),fn.sha256);
  const g=await parse(b),a=animated(g);
  let error=0;
  function diff(p,q){
   assert.equal(p.length,q.length);
   for(let i in p)error=Math.max(error,Math.abs(p[i]-q[i]));
   assert(error<.00004,item.id+' '+level+' '+error)
  }
  const fractions=[0,.05041,.19393,.25,.312345,.4763,.5];
  for(let t of fractions){
   let s=await parse(pose(b,t));
   assert.equal(s.animations.length,0);
   diff(a(t),matrices(s));diff(a(1-t),matrices(s));clear(s);poses++
  }
  let durations=[1,1+(item.id*71+ +level)%79/10,9];
  for(let d of durations){
   const u=pose(b,0,false,d),r=(await validateBytes(u,{maxIssues:60})).issues;
   assert.equal(r.numErrors+r.numWarnings,0,JSON.stringify(r.messages.slice(0,1)));
   const k=await parse(u),one=animated(k);
   assert(Math.abs(k.animations[0].duration-d)<1e-5);
   for(let t of fractions)diff(a(t),one(t*2));
   tracks+=k.animations[0].tracks.length;clear(k)
  }
  data.push({id:item.id,level:+level,sha256:fn.sha256,durations,error});max=Math.max(max,error);clear(g)
 }
 fs.writeFileSync(path.join(root,'Verification/Repair-playback.json'),JSON.stringify({three:T.REVISION,worldMatrixMaxAbsError:max,poses,oneWayTests:data.length*3,tracks,data},null,2));
 console.log(data.length,'imported loops',poses,'still poses',data.length*3,'one-way animations',tracks,'tracks','max world matrix error',max)
}
check().catch(e=>{console.error(e);process.exitCode=1})
