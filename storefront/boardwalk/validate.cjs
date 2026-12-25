// Validate the shipping GLBs, browser downloads, and every combination of part and model.
// A separate checker recomputes wheel orientation from samples in the binary buffer.
const fs=require('fs'),p=require('path'),assert=require('node:assert/strict'),vm=require('vm'),crypto=require('crypto'),{W,K}=process.env;
const validator=require(p.join(W,'validate','node_modules','gltf-validator'));
const base=process.argv[2]||K,dest=process.argv[3]||p.join(W,'trial');
const scope={window:{}};
vm.runInNewContext(fs.readFileSync(p.join(base,'Guide/Catalog.js'),'utf8'),scope);
const items=scope.window.BoardwalkList;
global.window={};
require('esbuild').buildSync({entryPoints:['glb.js'],outfile:p.join(W,'serialize.cjs'),format:'cjs',bundle:true});
const {buildGLB,printBytes}=require(p.join(W,'serialize.cjs'));
const toArray=b=>new Uint8Array(b).buffer;
const report={tool:'Khronos glTF Validator '+validator.version(),errors:0,warnings:0,infos:{},files:{},parts:0,rolls:0,maxQuaternionError:0,maxTranslationError:0};
function read(ab){
 const bytes=Buffer.from(ab),n=bytes.readUInt32LE(12),g=JSON.parse(bytes.subarray(20,n+20));
 const float=(index,width)=>{
  const a=g.accessors[index],b=g.bufferViews[a.bufferView];
  assert.equal(a.componentType,5126);
  return new Float32Array(ab,28+n+(b.byteOffset||0)+(a.byteOffset||0),a.count*width);
 };
 return {g,float};
}
function clip(ab,q){
 const {g,float}=read(ab);
 assert.equal(g.animations.length,1);
 const a=g.animations[0];assert.equal(a.channels.length,5);
 for(const c of a.channels){
  const n=g.nodes[c.target.node],s=a.samplers[c.sampler],translation=c.target.path==='translation';
  const time=float(s.input,1),out=float(s.output,translation?3:4);
  assert.equal(time.length,49);assert.equal(s.interpolation,'LINEAR');
  for(let f=0;f<=48;f++){
   const t=f/48;assert(Math.abs(2*t-time[f])<1e-6);
   if(translation){
    assert.equal(n.extras.Number,q.id);
    report.maxTranslationError=Math.max(report.maxTranslationError,Math.abs(out[3*f]),Math.abs(out[3*f+1]),Math.abs(out[3*f+2]+t));continue;
   }
   const [x,y,z,w]=n.rotation||[0,0,0,1],a=-1000*t*n.extras.Spin/q.dia,c=Math.cos(a),b=Math.sin(a);
   const expected=[x*c+w*b,y*c+z*b,z*c-y*b,w*c-x*b];
   const quat=Array.from(out.slice(4*f,4*f+4));
   const d=Math.min(Math.hypot(...quat.map((v,k)=>v-expected[k])),Math.hypot(...quat.map((v,k)=>v+expected[k])));
   report.maxQuaternionError=Math.max(report.maxQuaternionError,d);
   assert(d<1e-5,q.id+' wheel '+n.name+' at '+f+' '+d);
  }
 }
 report.rolls++;
}
async function validate(name,ab,kind){
 const r=await validator.validateBytes(new Uint8Array(ab),{maxIssues:1000});
 const is=r.issues;
 report.warnings+=is.numWarnings;report.errors+=is.numErrors;
 if(is.numErrors||is.numWarnings)throw Error(name+' '+JSON.stringify(is.messages.filter(m=>m.severity<=1).slice(0,3)));
 for(const m of is.messages)report.infos[m.code]=(report.infos[m.code]||0)+1;
 report.files[name]={kind,bytes:ab.byteLength,sha256:crypto.createHash('sha256').update(Buffer.from(ab)).digest('hex'),infos:is.numInfos};
}
async function run(){
 for(const q of items){
  const full=toArray(fs.readFileSync(p.join(base,q.file)));
  await validate(q.file,full,'board');assert.equal(q.sha,report.files[q.file].sha256);
  const g=read(full).g;
  assert(!g.buffers.some(b=>b.uri)&&!g.images.some(im=>im.uri));
  for(const k of [q.wheel,q.truck,q.band,'Core '+q.id])assert(g.materials.some(m=>m.name==='BW | '+k));
  const other=items[(Number(q.id)+28)%100];
  const print=printBytes(toArray(fs.readFileSync(p.join(base,other.file))));
  for(const k of ['deck','front','rear','wheel','all',...(q.pieces.length===10?['equipment']:[])]){
   const ab=buildGLB(full,q,{colours:{[q.wheel]:'bbeeff'},print},k,k==='all');
   const {g}=read(ab);
   if(k==='all'){clip(ab,q);assert.equal(g.nodes.length,q.pieces.length+1)}
   else{
    report.parts++;assert(!g.animations);assert.equal(g.nodes.length,['front','rear'].includes(k)?5:2);
    if(k==='wheel')assert(!g.images&&!g.nodes[1].translation);
   }
   if(k==='deck'||k==='all')assert.equal(Buffer.compare(print,printBytes(ab)),0);
   await validate(q.id+'-'+k+'.glb',ab,'generated');
  }
  if(q.n%20===0)console.log('Tested through '+q.id);
 }
 for(const name of ['Boardwalk-Shop.glb','Roll-Study.glb'])await validate(name,toArray(fs.readFileSync(p.join(base,name))),'scene');
 const d=p.join(dest,'Downloads');
 if(fs.existsSync(d))for(const name of fs.readdirSync(d))if(name.endsWith('.glb'))await validate('Browser/'+name,toArray(fs.readFileSync(p.join(d,name))),'browser');
 assert(report.parts===419&&report.rolls===100&&report.maxTranslationError<1e-6);
 fs.writeFileSync(p.join(dest,'GLTF-Validation.json'),JSON.stringify(report,null,1));
 console.log(Object.keys(report.files).length,'files',report.parts,'parts',report.rolls,'clips',report.errors,'errors',report.warnings,'warnings',report.infos)
}
run().catch(e=>{console.error(e);process.exit(1)});
