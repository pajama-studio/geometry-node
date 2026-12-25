// Validate the unpacked artefacts and exercise both GLB export branches for each cat.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),z=require('zlib'),assert=require('assert').strict
const validate=require('gltf-validator'),crypto=require('crypto')
const {K,W}=process.env,join=path.join
const read=f=>fs.readFileSync(f),json=f=>JSON.parse(read(f)),bytes=f=>new Uint8Array(read(f))
const checks=[]
const save=(name,info)=>fs.writeFileSync(join(W,'check',name+'.json'),JSON.stringify(info,null,1))
const decode=s=>new Uint8Array(z.inflateSync(Buffer.from(s,'base64')))
const log=async(key,b)=>{
 let out=await validate.validateBytes(b,{maxIssues:200})
 let note={key,errors:out.issues.numErrors,warnings:out.issues.numWarnings,infos:out.issues.numInfos,triangles:out.info?.totalTriangleCount,vertices:out.info?.totalVertexCount,clips:out.info?.animationCount}
 if(note.errors||note.warnings)note.messages=out.issues.messages.filter(a=>a.severity<=1).slice(0,5)
 checks.push(note)
 if(note.errors||note.warnings)console.log('FLAG',JSON.stringify(note).slice(0,550))
 return note
}
const cssColors=['#78899a','#3b4357','#f8f0e5','#a7bace','#dca843','#ad4d32','#91595e']
const fmt=(x)=>String(x).padStart(3,'0')
const variant=async(c,m,tools,tea,exportOnly)=>{
 const {buildGLB,recolour,parseGLB,shapeLimits}=tools
 const tab=join(K,'Studio/Cats',c.id+'.js')
 const obj=JSON.parse(read(tab).toString().split(']=')[1].slice(0,-2))
 const base=decode(obj.glb),mask=decode(obj.paint)
 assert.equal(mask.length,1024*1024*5)
 const d=obj.meta,g=join(K,'GLB',c.label+'.glb')
 assert.equal(Buffer.compare(base,read(g)),0)
 assert.equal(d.cup.y.length,133)
 if(!exportOnly)await log('GLB/'+c.label,base)
 const {gltf,body}=parseGLB(base)
 assert.equal(gltf.animations.length,12);assert.equal(gltf.skins[0].joints.length,46)
 assert.deepEqual(gltf.animations.map(a=>a.name).sort(),m.map(([n])=>n).sort())
 const v=gltf.bufferViews[gltf.images[0].bufferView],offset=v.byteOffset||0
 const old=await sharp(body.subarray(offset,offset+v.byteLength)).ensureAlpha().raw().toBuffer()
 const dest=new Uint8ClampedArray(old.length)
 recolour(dest,old,mask,d,c.colors,c.colors)
 assert.equal(Buffer.compare(old,new Uint8Array(dest.buffer)),0)
 recolour(dest,old,mask,d,c.colors,cssColors)
 assert.notEqual(Buffer.compare(old,new Uint8Array(dest.buffer)),0)
 const replacement=new Uint8Array(await sharp(dest,{raw:{width:1024,height:1024,channels:4}}).png({compressionLevel:4}).toBuffer())
 for(const sign of [-1,1]){
  let shape=Object.fromEntries(Object.entries(shapeLimits).map(([k,w])=>[k,sign*w]))
  const name=c.label+(sign<0?'-Min':'-Max')
  const model=buildGLB(base,d,shape,replacement,sign>0?tea:null)
  const {gltf:g,body:newBody}=parseGLB(model)
  assert.equal(g.animations.length,sign<0?12:1)
  assert.deepEqual(g.skins[0].joints,gltf.skins[0].joints)
  const image=g.bufferViews[g.images[0].bufferView]
  assert.equal(Buffer.compare(replacement,newBody.subarray(image.byteOffset,image.byteOffset+image.byteLength)),0)
  for(const a of g.accessors)if(a.type==='VEC3'&&a.min){
     assert(a.min.every((m,i)=>Number.isFinite(m)&&m<=a.max[i]))
  }
  if(sign>0){
   const cup=g.nodes.find(n=>n.name==='Tea-mug')
   assert(cup);assert.deepEqual(cup.scale,[d.cup.sx,d.cup.sz,Math.abs(d.cup.sx)])
   const move=g.animations[0],sam=move.samplers.at(-1)
   const t=g.accessors[sam.output],b=g.bufferViews[t.bufferView]
   const points=new Float32Array(newBody.buffer,newBody.byteOffset+b.byteOffset,3*t.count)
   for(let j=0;j<t.count;j++)assert(Math.abs(points[j*3+2]+d.cup.y[j])<1e-7)
  }
  const note=await log('Studio/'+name,model)
  if(sign<0)assert.deepEqual(g.animations,gltf.animations)
  fs.mkdirSync(join(W,'extremes'),{recursive:true})
  fs.writeFileSync(join(W,'extremes',name+'.glb'),model)
 }
}
;(async()=>{
 const tools=await import('./studio/parts.mjs')
 const s=JSON.parse(read(join(K,'Studio/catalogue.js')).toString().slice(14,-2))
 const {cats,moves}=s
 assert.equal(cats.length,100);assert.equal(new Set(cats.map(c=>c.name)).size,100)
 assert.equal(new Set(cats.map(c=>c.build+'-'+c.coat)).size,100)
 const tea=decode(s.tea)
 assert.equal(Buffer.compare(tea,read(join(K,'Props/GLB/Tea-mug.glb'))),0)
 const corrupt=new Uint8Array(tea);corrupt[0]=0
 assert.throws(()=>tools.parseGLB(corrupt))
 for(const dir of ['Props/GLB','Scenes','observed']){
   const home=dir==='observed'?join(W,dir):join(K,dir)
   for(const f of fs.readdirSync(home).filter(f=>f.endsWith('.glb')))await log(dir+'/'+f,bytes(join(home,f)))
 }
 const max=Number(process.argv[2]||100)
 for(const c of cats.slice(0,max)){
   await variant(c,moves,tools,tea)
   if(c.id%10===0)console.log('GLB checked',c.id)
 }
 const issues=checks.filter(q=>q.errors||q.warnings)
 save(max===100?'formats':'formats-demo',{checked:checks.length,issued:issues.length,negativeTest:true,checks})
 console.log('REPORT',checks.length,issues.length)
 if(issues.some(q=>q.errors))process.exitCode=1
})().catch(e=>{console.error(e.stack);process.exitCode=1})
