/* Compare motion channels from the exported files against the original samples, including staggered rows. */
'use strict';
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),{validateBytes}=require('gltf-validator');
const {decode}=require('./merge.cjs'),{product,digest}=require('./arrange.cjs'),W=require('./windrow.cjs');
const p=product(10),job=process.env.READER||p.job;
const json=fs.readFileSync(path.join(job,'Tool/Collection.js'),'utf8').trim();
const book=JSON.parse(json.slice(json.indexOf('=')+1,-1)),cache=new Map();
const result={exactSolo:0,exactSets:0,invalidRejected:0,presetRecipes:[],exports:0,comparedClips:0,comparedChannels:0,keyComparisons:0,clearances:0,validation:[],largestError:0};
function load(id,l){
 const key=String(id).padStart(3,'0')+'-'+l;
 if(cache.has(key))return cache.get(key);
 const data=fs.readFileSync(path.join(job,'Tool/Data/'+key+'.js'),'utf8');
 const raw=require('zlib').gunzipSync(Buffer.from(data.split('="')[1].split('"')[0],'base64'));
 if(typeof id==='number')assert.equal(digest(raw),p.manifest.items[id-1].files[l].sha256);
 cache.set(key,raw);return raw
}
function samples(g,idx){
 const a=g.doc.accessors[idx],v=g.doc.bufferViews[a.bufferView];
 assert.equal(a.count,49);assert.equal(a.componentType,5126);
 const n={SCALAR:1,VEC3:3,VEC4:4}[a.type];assert(n);
 return new Float32Array(g.bin.buffer,g.bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),a.count*n)
}
function compare(expected,actual){
 const d=Math.abs(expected-actual);result.largestError=Math.max(d,result.largestError);assert(d<2.1e-6,[expected,actual]);
}
const detail=(s)=>s.ids.map((id,i)=>String(id)+'@'+s.turns[i]).join('/');
function clearance(s){
 let prev;
 for(const a of W.slots(s,book)){
  const bounds=book.items[a.id-1].files[a.level].windBox;
  const xx=bounds.flatMap(q=>bounds.map(b=>a.offset[0]+q[0]*Math.cos(a.rotate)+b[2]*Math.sin(a.rotate)));
  if(s.mode==='row'&&prev!=null){
   assert(Math.min(...xx)-prev>=s.gap/100-.00000001,detail(s));
   result.clearances++
  }
  prev=Math.max(...xx)
 }
}
async function test(s,validate=false){
 const exported=await W.bake(s,book,load),g=decode(exported);
 if(validate){
  const info=(await validateBytes(exported,{maxIssues:60})).issues;
  assert.equal(info.numErrors+info.numWarnings,0,JSON.stringify(info.messages.slice(0,2)));
  result.validation.push({subject:detail(s),level:s.level,gain:s.gain,length:s.cycle,bytes:exported.length,sha256:digest(exported),errors:info.numErrors,warnings:info.numWarnings})
 }
 const clip=g.doc.animations[0];assert.equal(g.doc.animations.length,1);
 const slots=W.slots(s,book);let ii=0;clearance(s);
 for(const [j,p]of slots.entries()){
  const src=decode(load(p.id,p.level)),base=src.doc.animations[0];
  const off=s.mode==='row'?-j*s.delay:s.mode==='scene'?book.examples[s.scene].places[j][4]:0;
  for(const orig of base.channels){
   const ch=clip.channels[ii++],a=src.doc.nodes[orig.target.node],b=g.doc.nodes[ch.target.node];
   assert(b.name.endsWith(a.name));assert.equal(ch.target.path,orig.target.path);
   const dim=ch.target.path==='rotation'?4:3;
   const signal=samples(src,base.samplers[orig.sampler].output);
   const values=samples(g,clip.samplers[ch.sampler].output),tt=samples(g,clip.samplers[ch.sampler].input);
   const weight=a.extras?.wind==='flutter'?s.gain*.01:1;
   for(let t=0;t<=48;t++){
    const k=((t*(s.reverse?-1:1)+s.phase+off+240)%48)*dim;
    const v=Array.from(signal.subarray(k,k+dim));
    if(weight!==1){
     assert.equal(dim,4);
     const angle=Math.acos(Math.min(1,Math.abs(v[3]))),sn=Math.sin(angle);
     let f=sn<.000001?weight:Math.sin(angle*weight)/sn;
     for(let m=0;m<3;m++)v[m]*=f;
     v[3]=Math.cos(angle*weight)
    }
    let sign=1;
    if(dim===4&&v.reduce((sum,y,u)=>sum+values[t*dim+u]*y,0)<0)sign=-1;
    for(let m=0;m<dim;m++){
     compare(sign*v[m],values[t*dim+m]);
     if(t===0)compare(values[m],b[ch.target.path][m]);
    }
    compare(tt[t],t*s.cycle/48);
    result.keyComparisons++
   }
   result.comparedChannels++
  }
  result.comparedClips++
 }
 assert.equal(ii,clip.channels.length);result.exports++;
 return exported
}
async function main(){
 for(let l=0;l<2;l++)for(let id=1;id<=25;id++){
  const base={...W.fresh(id),level:l};
  assert.equal(digest(await test(base)),digest(load(id,l)));result.exactSolo++;
  for(let gain=10;gain<=100;gain+=10){
   const r={...base,gain,turns:[gain%30===0?179:0],phase:gain===10?47:gain/10,cycle:gain===10?2:18,reverse:gain%30!==0};
   await test(r,gain===10)
  }
 }
 for(let i=0;i<4;i++){
  const scene=W.sceneState(i,book);
  const exported=await test(scene,true);
  assert.equal(digest(exported),digest(fs.readFileSync(path.join(job,'Examples',book.examples[i].name+'.glb'))));result.exactSets++;
  await test({...scene,reverse:true,gain:10,phase:47,cycle:2},true)
 }
 const recipes=[
  ['01-Headland',{...W.rowState(0),ids:[1,2,10],turns:[15,-12,0],gain:70,cycle:8,delay:4}],
  ['02-Flags-at-dusk',{...W.rowState(4),delay:-6,gain:30,cycle:10,level:1}],
  ['03-Washday',{...W.rowState(1),turns:[8,-5,4,-9],gain:50,cycle:8.5}],
  ['04-Mobile-stall',{...W.rowState(2),phase:3,gain:80,cycle:6.5,delay:2}],
  ['05-Storm-edition',{...W.rowState(3),ids:[22,23,21,24,25],turns:[39,5,14,-23,0],delay:3,gain:100,cycle:4.5}]
 ];
 if(!process.env.READER)fs.mkdirSync(path.join(job,'Recipes'),{recursive:true});
 for(const [name,state] of recipes){
  const target=path.join(job,'Recipes',name+'.json'),data=JSON.stringify(state,null,2)+'\n';
  if(!process.env.READER)fs.writeFileSync(target,data);
  assert.equal(fs.readFileSync(target,'utf8'),data);
  const b=await test(W.check(JSON.parse(data),book),true);
  result.presetRecipes.push({name,sha256:digest(b),ids:state.ids,bytes:b.length})
 }
 for(let n=2;n<=6;n++)for(let l=0;l<=1;l++)for(let delay of [-12,0,12]){
  const pick=Array.from({length:n},(_,k)=>(k*11+n+delay+26)%25+1);
  const row={...W.rowState(),level:l,delay,ids:pick,turns:pick.map((k,i)=>[180,-180,0,42,-92,89][i]),gain:delay?30:100,phase:47,cycle:delay>0?18:2,gap:delay===0?140:10,reverse:delay<0};
  await test(row,true)
 }
 for(let a=1;a<=25;a++)for(let b=1;b<=25;b++)for(let level of [0,1])for(let v of [-180,-129,-91,-40,0,45,90,131,180]){
  clearance({...W.rowState(0),level,ids:[a,b],turns:[v,-v],gap:10})
 }
 for(const x of [{level:2},{ids:[0]},{ids:[26]},{gain:0},{version:2},{phase:48},{gap:9},{turns:[182]},{delay:-13},{cycle:2.3},{cycle:-4},{reverse:'true'},{mode:'scene',scene:1},{mode:'row'},{pack:'LW01'}]){
  assert.throws(()=>W.check({...W.fresh(),...x},book));result.invalidRejected++
 }
 fs.writeFileSync(path.join(p.root,'Verification/Wind-editor.json'),JSON.stringify(result,null,2));
 console.log(JSON.stringify({...result,validation:result.validation.length,presetRecipes:result.presetRecipes.length}))
}
main().catch(e=>{console.error(e.stack);process.exitCode=1})
