const fs=require('fs'),p=require('path')
global.window={}
require('esbuild').buildSync({entryPoints:['glb.js'],outfile:'build/serialize.cjs',format:'cjs',bundle:true});
const {buildGLB,printBytes}=require('./serialize.cjs'),items=require('./catalog.json'),{K,W}=process.env;let count=0;
for (const q of items) {
 const full=new Uint8Array(fs.readFileSync(p.join(K,q.file))).buffer
 const pic=printBytes(full)
 for(const k of ['deck','front','rear','wheel','all',...(q.pieces.length===10?['equipment']:[])]) {
  let ab=buildGLB(full,q,{colours:{[q.wheel]:'bbeeff'},print:pic},k,k==='all'),b=Buffer.from(ab),g=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)))
  for (const m of g.meshes) for(const t of m.primitives)if(!g.materials[t.material]||!g.accessors[t.indices]||!g.accessors[t.attributes.NORMAL])throw Error(q.name)
  if(k==='all'&&g.animations.length!==1)throw Error(q.name)
  if(k==='wheel'&&g.images)throw Error('Extra artwork')
  count++
  if(['001','090','100'].includes(q.id))fs.writeFileSync(p.join(W,'exports',q.id+'-'+k+'.glb'),b)
 }
}
console.log('Model builds',count);
