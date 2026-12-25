const {product,digest}=require('./arrange.cjs'),{decode}=require('./merge.cjs'),{labels,pose}=require('./pose9.cjs'),fs=require('fs'),path=require('path'),{validateBytes}=require('gltf-validator'),assert=require('node:assert/strict');
async function generate(mode){
 const {root,job,manifest:m}=product(9),records=[],top=process.env.READER||job;
 for(let item of m.items){
  const info=item.files[0],source=fs.readFileSync(path.join(top,info.path));
  assert.equal(digest(source),info.sha256);
  const seen=new Set();
  for(let [i,label]of labels.entries()){
   const name='Poses/'+label+'/'+info.file,raw=pose(source,i*.25);
   const file=path.join(top,name);
   if(mode==='write'){
    fs.mkdirSync(path.dirname(file),{recursive:true});fs.writeFileSync(file,raw)
   }
   const bytes=fs.readFileSync(file),D=decode(bytes).doc;
   assert.equal(digest(bytes),digest(raw));assert(!D.animations);assert.equal(D.nodes[0].extras.repairPose,label);
   const transforms=JSON.stringify(D.nodes.map(n=>[n.translation,n.rotation,n.scale]));
   assert(!seen.has(transforms));seen.add(transforms);
   const r=(await validateBytes(bytes,{maxIssues:50})).issues;
   assert.equal(r.numErrors+r.numWarnings,0,JSON.stringify(r.messages.slice(0,1)));
   records.push({id:item.id,path:name,label,phase:i*.25,bytes:bytes.length,sha256:digest(bytes),nodes:D.nodes.length,triangles:info.triangles,channels:0,errors:r.numErrors,warnings:r.numWarnings})
  }
 }
 const log=path.join(root,'Verification','State-Models.json');
 if(mode==='write')fs.writeFileSync(log,JSON.stringify(records,null,2));
 else assert.deepEqual(JSON.parse(fs.readFileSync(log,'utf8')),records);
 console.log(records.length,'distinct, frozen states',records.reduce((s,p)=>s+p.bytes,0),'bytes')
}
generate(process.argv[2]).catch(e=>{console.error(e);process.exitCode=1})

