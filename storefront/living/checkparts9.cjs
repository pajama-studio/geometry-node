/* Exercise both levels of all removeable fittings. The customer receives the
   editor, the little reference table and original files, with no cached exports. */
const {extract}=require('./fitting9.cjs'),{pose}=require('./pose9.cjs');
const fs=require('fs'),path=require('path'),{product,digest}=require('./arrange.cjs'),{decode}=require('./merge.cjs');
const {validateBytes}=require('gltf-validator'),assert=require('node:assert/strict');
const T=require('three'),{GLTFLoader}=require('three/addons/loaders/GLTFLoader.js');
const {root,job,manifest}=product(9),top=process.env.READER||job,qr=path.join(root,'Verification');
async function check(){
 const input=JSON.parse(fs.readFileSync(path.join(qr,'Resting.json'))),tests=[],rows=['ID,Prop,Part,Direct parent,X in prop (m),Y in prop (m),Z in prop (m),Near triangles,Mid triangles'];
 for(let item of manifest.items){
  const id=item.id,source=input.find(i=>i.pose===.5&&i.level===0&&i.id===id);
  const raw=[0,1].map(k=>fs.readFileSync(path.join(top,item.files[k].path))),base=raw.map(bytes=>pose(bytes,.5)),m=decode(base[0]).doc;
  const prefix=String(id).padStart(3,'0');
  for(let part of source.anchors){
   const selected=m.nodes.findIndex(o=>o.name===part);
   const parent=m.nodes.find(o=>o.children?.includes(selected)).name;
   const row=[prefix,'"'+item.title+'"',part,parent];
   for(let level of [0,1]){
    const bytes=extract(base[level],part);
    const test=(await validateBytes(bytes,{maxIssues:80})).issues;
    assert.equal(test.numWarnings+test.numErrors,0,JSON.stringify(test.messages.slice(0,2)));
    const {doc,bin}=decode(bytes),o=doc.nodes[0],offset=o.extras.assembledOffset;
    assert.equal(o.name,part);assert.equal(doc.meshes.length,1);assert.equal(doc.nodes.length,1);
    assert(!doc.animations&&o.translation==null);
    const d=decode(base[level]),mesh=d.doc.meshes[d.doc.nodes.find(k=>k.name===part).mesh];
    let triangles=0;
    const bytesOf=(d,buffer,a)=>{
     let v=d.bufferViews[d.accessors[a].bufferView];
     return Buffer.from(buffer.subarray(v.byteOffset,(v.byteOffset||0)+v.byteLength))
    }
    assert.equal(mesh.primitives.length,doc.meshes[0].primitives.length);
    for(let [i,prim] of doc.meshes[0].primitives.entries()){
     let orig=mesh.primitives[i];
     triangles+=doc.accessors[prim.indices].count/3;
     assert(bytesOf(doc,bin,prim.indices).equals(bytesOf(d.doc,d.bin,orig.indices)));
     for(let k of Object.keys(prim.attributes))assert(bytesOf(doc,bin,prim.attributes[k]).equals(bytesOf(d.doc,d.bin,orig.attributes[k])))
    }
    assert(triangles>0);
    if(!level)row.push(...offset.map(v=>+v.toFixed(6)));
    else offset.forEach((v,k)=>assert(Math.abs(v-row[4+k])<=.00001));
    row.push(triangles);
    tests.push({id,part,level,parent,offset,triangles,sha256:digest(bytes),errors:test.numErrors,warnings:test.numWarnings})
   }
   rows.push(row.join(','))
  }
 }
 const f=path.join(top,'Fittings.csv'),log=path.join(qr,'Part-exports.json');
 const csv=rows.join('\n')+'\n';
 assert.equal(rows.length,219);
 if(process.env.READER){assert.deepEqual(tests,JSON.parse(fs.readFileSync(log)));assert.equal(fs.readFileSync(f,'utf-8'),csv)}
 else{fs.writeFileSync(f,csv);fs.writeFileSync(log,JSON.stringify(tests,null,2))}
 console.log(tests.length,'parts exported with independently verified geometry, axes and lookup rows')
}
check().catch(e=>{console.error(e);process.exitCode=1})

