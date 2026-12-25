const fs=require('fs'),path=require('path'),gltf=require('gltf-validator'),{pathToFileURL}=require('url'),assert=require('node:assert/strict'),crypto=require('crypto');
const digest=x=>crypto.createHash('sha256').update(new Uint8Array(x)).digest('hex');
const W=process.env.W||'build',K=process.env.AUDIT_ROOT||path.join(process.env.H,'Tidemarch'),result=path.join(process.env.AUDIT_OUT||W,'permutations.json');
const src=fs.readFileSync(path.join(K,'Guide/library.js'),'utf8');
const {parts,archive,paints,examples}=JSON.parse(src.slice(src.indexOf('=')+1,src.lastIndexOf(';')));
(async()=>{
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const {finish,split,stats,unpack}=await import('./web/mesh.mjs');
 let rest=[];
 for(const key of Object.keys(archive)){
  const file=path.join(K,'GLB',parts.some(p=>p.name===key)?'Parts':'',key+'.glb');
  const ary=await unpack(archive[key]);
  assert.equal(digest(ary),digest(fs.readFileSync(file)),key);
  rest.push(key)
 }
 assert.equal(rest.length,108);
 const raw=await unpack(archive.Tidemarch),all=[],same=new Set(),sizes=new Set();
 const baseline=split(raw).doc;
 const motion=baseline.animations.map(x=>x.channels.map(c=>[baseline.nodes[c.target.node].name,c.target.path]));
 const loader=new GLTFLoader();
 for(let mask=0;mask<16;mask++){
  const chosen={shops:!!(mask&8),green:!!(mask&4),signal:!!(mask&2),freight:!!(mask&1)};
  for(const swatch of paints){
   const {bytes,painted}=finish(raw,swatch.map,mask!==15?chosen:null);
   const report=await gltf.validateBytes(new Uint8Array(bytes),{maxIssues:8});
   assert.equal(report.issues.numErrors+report.issues.numWarnings,0,JSON.stringify(report.issues.messages));
   const {doc}=split(bytes);
   assert.deepEqual(doc.animations.map(x=>x.channels.map(c=>[doc.nodes[c.target.node].name,c.target.path])),motion);
   const gltfView=await loader.parseAsync(bytes.slice(0),'');
   assert.deepEqual(gltfView.animations.map(a=>a.name),['Tread','Watch']);
   const enabled=doc.nodes.map(x=>x.name);
   const count=n=>enabled.filter(key=>key.startsWith('Unit_'+('00'+n).slice(-3)+'_')).length;
   assert.equal(count(96),chosen.shops?3:1);
   assert.equal(count(48),chosen.shops?3:0);
   assert.equal(count(50),chosen.shops?4:0);
   assert.equal(count(67),chosen.shops?1:0);
   assert.equal(count(49),count(67));assert.equal(count(82),count(41));
   for(const id of [41,42,43,44,45,46,81,97])assert.equal(count(id),Number(chosen.shops));
   assert.equal(count(94),count(91));assert.equal(count(91),chosen.green?4:0);
   assert.equal(count(71),count(88));assert.equal(count(71),count(72));assert.equal(count(88),Number(chosen.freight));
   assert.equal(count(80),Number(chosen.freight));assert.equal(count(79),2*count(80));assert.equal(count(64),chosen.signal?3:0);
   assert.equal(count(3),1);assert.equal(count(19),2);assert.equal(count(47),1);assert.equal(count(84),2);
   assert.equal(count(40),4);
   const key=digest(bytes);same.add(key);sizes.add(bytes.byteLength);
   if(mask===15&&!swatch.map.length)assert.equal(key,digest(raw));
   const d=stats(bytes);all.push({mask:mask.toString(2).padStart(4,'0'),swatch:swatch.name,changed:painted,triangles:d.tris,units:d.units,bytes:bytes.byteLength,sha256:key,warnings:0,errors:0});
   gltfView.scene.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.dispose()}})
  }
 }
 assert.equal(same.size,80);assert.equal(all.length,80);
 const studies=[];
 for(const [name,config] of Object.entries(examples)){
  const source=await unpack(archive[name]);
  for(const mode of ['Fitted','Separated'])for(const paint of paints){
   const {bytes}=finish(source,paint.map,null,mode==='Separated'?config:null);
   const {doc}=split(bytes),val=await gltf.validateBytes(new Uint8Array(bytes));
   assert.equal(val.issues.numErrors+val.issues.numWarnings,0);
   for(const [i,n] of doc.nodes.entries()){
    const expect=config.nodeOrder[i][mode==='Separated'?'diagramLocation':'location'];
    assert(Math.hypot(n.translation[0]-expect[0],n.translation[1]-expect[2],n.translation[2]+expect[1])<.00001)
   }
   studies.push({name,mode,paint:paint.name,sha256:digest(bytes)})
  }
 }
 const summary={studies,validated:all.length,unique:same.size,distinctBinaryLengths:sizes.size,archiveMatches:rest.length,three:'180',cases:all};
 fs.mkdirSync(path.dirname(result),{recursive:true});
 fs.writeFileSync(result,JSON.stringify(summary,null,1));
 console.log('Pass',summary.validated,summary.archiveMatches,all[0].units,all[79].units);
})().catch(e=>{console.error(e);process.exitCode=1})
