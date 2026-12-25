const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),crypto=require('crypto')
const {strict:assert}=require('assert')
const validator=require('gltf-validator')
const {H,W,EXTRACT,MW}=process.env
const K=EXTRACT||H+'/Grove',target=H+'/Integration',manifest=JSON.parse(fs.readFileSync(target+'/manifest.json'))
const digest=b=>crypto.createHash('sha256').update(b).digest('hex')
const gh=Object.fromEntries(manifest.map(x=>[x.id,x]))
;(async()=>{
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')))
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))
 const {loadGroveScenes}=await import(pathToFileURL(target+'/grove-adapter.mjs'))
 const report=[],store=EXTRACT?'from-archive':'from-master',loader=new GLTFLoader()
 let validation=0,models=0,trees=0,triangles=0,data=0
 async function run(source,rel,type,l=0,id=''){
  const row=gh[id],b=fs.readFileSync(source+'/'+rel)
  let a=await validator.validateBytes(new Uint8Array(b),{maxIssues:50})
  const {numErrors:errors,numWarnings:warnings,numInfos:infos}=a.issues
  if(errors||warnings){
    console.log(rel,errors,warnings,JSON.stringify(a.issues.messages.filter(m=>m.severity<=1)).slice(0,418))
    validation++
  }
  const gltf=await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'')
  assert.equal(gltf.scenes.length,type==='field'?3:1)
  assert.equal(gltf.animations.length,0)
  let objects=0,count=0
  gltf.scenes.forEach((q,i)=>{
   assert(q.isGroup)
   q.updateMatrixWorld()
   q.traverse(o=>{
    if(!o.isMesh)return
    objects++
    const g=o.geometry,A=g.attributes
    assert(g.index&&g.index.count%3===0)
    count+=g.index.count/3
    assert(A.color&&A.position&&A.normal&&o.material.vertexColors&&o.material.side===T.DoubleSide)
    if(type==='example')return
    const h=row.h,d=row.d/2
    const y=A.position
    assert(A._flex.itemSize===3&&A._bud.itemSize===3)
    let maxLength=0,minLength=2,rootCount=0
    for(let j=0;j<y.count;++j){
     const norm=Math.hypot(A.normal.getX(j),A.normal.getY(j),A.normal.getZ(j))
     minLength=Math.min(minLength,norm);maxLength=Math.max(maxLength,norm)
     assert.equal(A._flex.getX(j),4)
     const bend=A._flex.getY(j)
     assert(Number.isFinite(bend)&&bend>=0&&bend<=1)
     if(y.getY(j)===0){assert.equal(bend,0);rootCount++}
     const tier=A._flex.getZ(j)
     assert([0,1,2].includes(tier))
     assert.equal(A.color.getW(j),1)
    }
    assert(minLength>.99999&&maxLength<1.00001&&rootCount>=3)
    const limit=type==='field'?2-i:l,bounds=new T.Box3(),v=new T.Vector3()
    for(let n of g.index.array){
     assert(A._flex.getZ(n)<=limit)
     bounds.expandByPoint(v.fromBufferAttribute(y,n))
    }
    const ref=[-d,0,-d,d,h,d]
    assert([...bounds.min,...bounds.max].every((a,k)=>Math.abs(a-ref[k])<.000002),JSON.stringify([rel,bounds,ref]))
   })
  })
  const sha256=digest(b)
  if(type==='field'){
   assert.equal(row.sha256,sha256)
   for(let mult of [.973,1.027]){
    const loaded=loadGroveScenes(gltf,{id:row.variety,max:[row.d/2,row.h*mult,row.d/2]})
    for(let [k,g]of Object.entries(loaded)){
     assert.equal(g.attributes.flex.itemSize,2)
     assert.equal(g.attributes.bud.itemSize,4)
     if(k==='near'){
      let attr=gltf.scenes[0].children[0].geometry.attributes
      for(let n=0;n<attr.position.count;n++){
       assert.equal(attr._flex.getZ(n),g.attributes.bud.getW(n))
       assert.equal(attr._flex.getY(n),g.attributes.flex.getY(n))
       assert(Math.abs(g.attributes.bud.getY(n)-attr._bud.getY(n)*mult)<.000002)
      }
     }
     assert.equal(g.index.count/3,row.triangles[k[0].toUpperCase()+k.slice(1)])
     assert(Math.abs(g.boundingBox.max.y-row.h*mult)<.000003)
     for(let n in g.attributes)assert(g.attributes[n]===loaded.near.attributes[n])
    }
   }
  }else if(type==='standalone'){
   trees++;triangles+=count;data+=b.length
  }
  models++;report.push({file:rel,type,bytes:b.length,sha256,errors,warnings,infos,objects,triangles:count,information:[...new Set(a.issues.messages.filter(m=>m.severity>1).map(m=>m.code))]})
 }
 for(let r of manifest){
  for(let [j,key] of ['Far','Mid','Near'].entries())await run(K,'GLB/'+key+'/'+r.id+'.glb','standalone',j,r.id)
  await run(target,r.file,'field',2,r.id)
 }
 await run(K,'Examples/Reading-Pool.glb','example')
 let result={three:T.REVISION,validator:validator.version(),trees,triangles,data,models,validation,files:report}
 fs.mkdirSync(W+'/reopened',{recursive:true})
 fs.writeFileSync(W+'/reopened/'+store+'.json',JSON.stringify(result,null,1)+'\n')
 console.log('Checked',models,trees,triangles,data,'warnings or errors',validation)
 if(validation)process.exitCode=1
})().catch(e=>{console.error(e);process.exitCode=1})
