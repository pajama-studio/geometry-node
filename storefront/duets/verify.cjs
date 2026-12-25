// Compare every copied mesh, complete animation, timing and skin against the sealed original GLBs.
'use strict';
const {join}=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const base=process.env.PAIR,src=join(base,'Duets'),dest=join(process.env.DW,'tests'),report=process.env.QA;
require(join(src,'Cast.js'));require(join(src,'Assemble.js'));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const data=r=>{
 const bytes=fs.readFileSync(join(process.env.TW,'Readback/Town-at-Work',r.model));
 assert.equal(sha(bytes),r.sha256);return new Uint8Array(bytes).buffer;
};
const db=new Map(Ensemble.map(r=>[r.number,data(r)]));
const logs=[];
let samples=0,primitives=0,keys=0,minDot=1,worstClosure=0;
const spacing={minMM:Infinity,maxMM:0,minClearanceMM:Infinity,maxClearanceMM:0,byAngle:{}};
let layouts=0;
for(const angle of [0,24,48]){
 const k=angle/24;
 const direction={minGap:Infinity,maxGap:0,minSpacing:Infinity,maxSpacing:0};
 for(const a of Ensemble)for(const b of Ensemble)if(a!==b){
   const layout=Duet.layout(a,b,angle,0),dist=layout.mm;
   const delta=dist-a.high[k]+b.low[k+3];
   assert.equal(layout.gap,delta);assert(delta>=120&&dist>=960);
   direction.minGap=Math.min(direction.minGap,delta);direction.maxGap=Math.max(direction.maxGap,delta);
   direction.minSpacing=Math.min(direction.minSpacing,dist);direction.maxSpacing=Math.max(direction.maxSpacing,dist);
   layouts++;
 }
 spacing.byAngle[angle]=direction;
 spacing.minMM=Math.min(spacing.minMM,direction.minSpacing);
 spacing.maxMM=Math.max(spacing.maxMM,direction.maxSpacing);
 spacing.minClearanceMM=Math.min(spacing.minClearanceMM,direction.minGap);
 spacing.maxClearanceMM=Math.max(spacing.maxClearanceMM,direction.maxGap);
}
assert.equal(layouts,29700);
let examples=process.env.ONLY_PRESETS==='1'?Scenes:Scenes.concat(Array.from({length:50},(_,i)=>({
 left:1+i,right:100-i,delay:i===0?-36:i===49?36:((i*17)%73-36),angle:[0,24,48][i%3],extra:i%5===0?80:i%2===1?0:i%20
})));
const used=new Set();
for(const setup of examples){
 const {left,right,delay,angle,extra}=setup;
 const a=Ensemble[left-1],b=Ensemble[right-1];
 const {bytes,name,stage}=Duet.assemble(a,b,db.get(left),db.get(right),delay,angle,extra);
 const {doc:d,array}=Duet.read(bytes);
 const clip=d.animations[0];
 assert.equal(d.skins.length,2);assert.equal(d.meshes.length,20);assert.equal(d.animations.length,1);assert.equal(d.nodes.length,136);
 assert.equal(d.scenes.length,1);assert.equal(d.scenes[0].nodes.length,2);
 assert.equal(d.scenes[0].extras.rightDelayFrames,delay);
 assert.equal(new Set(d.nodes.map(n=>n.name)).size,136);
 assert.equal(new Set(d.materials.map(m=>JSON.stringify(m))).size,d.materials.length);
 assert.deepEqual(new Set(d.extensionsUsed||[]),new Set(d.materials.flatMap(m=>Object.keys(m.extensions||{}))));
 let all=new Set(),chIndex=0;
 const get=i=>{all.add(i);return array(i)};
 for(const [side,role]of [a,b].entries()){
  used.add(role.number);
  const {doc:orig,array:ref}=Duet.read(db.get(role.number));
  const refAnim=orig.animations[0],offset=side*68,above=d.nodes[d.scenes[0].nodes[side]];
  assert.equal(above.name,role.code);assert.deepEqual(above.scale,orig.nodes[67].scale);
  assert.equal(above.translation[0],(side?1:-1)*stage.mm/2000);
  assert(Math.abs(above.rotation[1]-Math.sin(angle*Math.PI/360)*(side?-1:1))<1e-10);
  const sk=d.skins[side];assert.equal(sk.joints.length,57);
  assert.deepEqual(sk.joints,orig.skins[0].joints.map(i=>offset+i));
  assert.deepEqual(get(sk.inverseBindMatrices),ref(orig.skins[0].inverseBindMatrices));
  for(let id=0;id<68;id++){
   const o=orig.nodes[id],n=d.nodes[id+offset];
   if(o.children)assert.deepEqual(n.children,o.children.map(i=>offset+i));
   if(id<67)for(let key of ['translation','scale','rotation'])assert.deepEqual(n[key],o[key]);
   if(o.mesh!==undefined){
    assert.equal(n.skin,side);
    const origPrims=orig.meshes[o.mesh].primitives,prims=d.meshes[n.mesh].primitives;
    assert.equal(prims.length,origPrims.length);
    for(const [j,p]of prims.entries()){
     const raw=origPrims[j];
     assert.deepEqual(d.materials[p.material],orig.materials[raw.material]);assert.deepEqual(get(p.indices),ref(raw.indices));primitives++;
     for(const prop of Object.keys(raw.attributes)){
      const f=get(p.attributes[prop]);assert.deepEqual(f,ref(raw.attributes[prop]));samples+=f.length;
     }
    }
   }
  }
  for(const ch of refAnim.channels){
    const profile=clip.channels[chIndex++];
    assert.equal(profile.target.node,ch.target.node+offset);assert.equal(profile.target.path,ch.target.path);
    const sampler=clip.samplers[profile.sampler],from=refAnim.samplers[ch.sampler];
    assert.deepEqual(get(sampler.input),ref(from.input));assert.equal(sampler.interpolation,from.interpolation);
    const values=get(sampler.output),expected=ref(from.output),stride=values.length/97;
    assert.equal(values.length,expected.length);assert([3,4].includes(stride));
    for(let f=0;f<97;f++){
      let row=side&&delay?((f+96-delay)%96):f;
      let dp=0;
      for(let k=0;k<stride;k++){
        assert.equal(values[stride*f+k],expected[stride*row+k]);
        if(f&&stride===4)dp+=values[stride*f+k]*values[stride*(f-1)+k];
        if(f===96)worstClosure=Math.max(worstClosure,Math.abs(values[stride*f+k]-values[k]));
        keys++;
      }
      if(f&&stride===4)minDot=Math.min(minDot,dp);
    }
  }
 }
 assert.equal(chIndex,clip.channels.length);assert.equal(all.size,d.accessors.length);
 const file=join(dest,name);
 fs.writeFileSync(file,new Uint8Array(bytes));
 logs.push({...setup,stage,name,sha256:sha(new Uint8Array(bytes)),size:bytes.byteLength});
}
assert.equal(used.size,100);
assert.equal(new Set(logs.map(r=>r.name)).size,logs.length);
assert(minDot>.98);assert(worstClosure<.0001);
for(const setup of [[1,1,0,24,0],[1,2,37,24,0],[1,2,0,26,0],[1,2,0,0,81],[1,2,0,0,-1],[1,2,.5,24,0]]){
 const [a,b,d,o,g]=setup;
 assert.throws(()=>Duet.assemble(Ensemble[a-1],Ensemble[b-1],db.get(a),db.get(b),d,o,g));
}
assert.throws(()=>Duet.assemble(Ensemble[0],Ensemble[1],db.get(1),db.get(3),1,24,0));
const sum={shas:Object.fromEntries(['Cast.js','Assemble.js'].map(k=>[k,sha(fs.readFileSync(join(src,k)))])),
 sourceActors:used.size,presets:Scenes.length,testExports:logs.length,layouts,spacing,vertexAttributes:samples,primitives,keyComponents:keys,minDot,worstClosure};
fs.writeFileSync(join(report,'Exports.json'),JSON.stringify({summary:sum,cases:logs},null,1));
console.log('Passed',layouts,logs.length,samples,primitives,keys,minDot,worstClosure);
console.log(spacing);

