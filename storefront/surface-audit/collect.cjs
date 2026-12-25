// Geometry-only, offline inspection of artists' output and actual game packets.
const fs=require('fs'),path=require('path'),zlib=require('zlib'),{pathToFileURL}=require('url'),crypto=require('crypto')
const {MW,OUT,W,GH}=process.env,requireGame=require('module').createRequire(MW+'/package.json')
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
let T,GLTFLoader,loader,unpack
const j=p=>JSON.parse(fs.readFileSync(p))
const stats={},files=new Map(),mode=process.argv[2]||'game',indexfile=W+'/'+mode+'.jsonl'
let all=[],errors=[]
function rawPath(id){return W+'/meshes/'+id+'.flat'}
function record(bytes,data){
 if(!data.faces) throw Error('empty: '+data.source)
 const id=sha(bytes).slice(0,24)
 if(!fs.existsSync(rawPath(id)))fs.writeFileSync(rawPath(id),bytes)
 const r={id,...data};all.push(r);fs.appendFileSync(indexfile,JSON.stringify(r)+'\n')
 if(all.length%60==0)console.log('done',all.length,r.source)
}
function buffer(faces){let A=new ArrayBuffer(faces*40);return {f:new Float32Array(A),u:new Uint32Array(A),b:Buffer.from(A)}}
function packArrays(pts,ix,data,name){
 const N=ix.length/3;const {f,u,b}=buffer(N)
 for(let i=0;i<ix.length;i++){
  let to=(i/3|0)*10+(i%3)*3,from=ix[i]*3
  for(let j=0;j<3;j++)f[to+j]=pts[from+j]
 }
 record(b,{...data,faces:N,objects:[name]})
}
async function fromScene(glb,meta,frames=[null]){
 let json=JSON.parse(glb.subarray(20,20+glb.readUInt32LE(12)).toString('utf8'))
 if(json.buffers.some(v=>v.uri))throw Error('External buffer')
 const gltf=await loader.parseAsync(glb.buffer.slice(glb.byteOffset,glb.byteOffset+glb.byteLength),'')
 let scene=gltf.scene,mixer
 if(frames.length>1&&gltf.animations.length>0){mixer=new T.AnimationMixer(scene);mixer.clipAction(gltf.animations[0]).play()}
 for(const frame of frames){
  if(frame!==null&&!mixer)continue
  if(frame!==null)mixer.setTime(frame)
  scene.updateMatrixWorld(true)
  let N=0,objects=[],parts=[]
  scene.traverse(node=>{
   if(!node.isMesh||!node.visible)return
   if(node.isSkinnedMesh)node.skeleton.update()
   const g=node.geometry,ix=g.index?.array, count=(ix?.length??g.attributes.position.count)/3
   if(!Number.isInteger(count))throw Error('unsupported topology')
   for(let i=0;i<(node.isInstancedMesh?node.count:1);i++){
     const mat=node.matrixWorld.clone()
     if(node.isInstancedMesh){let tr=new T.Matrix4();node.getMatrixAt(i,tr);mat.multiply(tr)}
     const label=(node.parent?.name?node.parent.name+' / ':'')+(node.name||g.name||'mesh')+(node.isInstancedMesh?' #'+i:'')
     parts.push({node,g,ix,count,mat,label});N+=count
   }
  })
  const {f,u,b}=buffer(N);let off=0,y=new T.Vector3()
  for(let {node,g,ix,count,mat,label} of parts){
   const n=g.attributes.position.count,points=new Float32Array(n*3),order=mat.determinant()<0?[0,2,1]:[0,1,2]
   for(let i=0;i<n;i++){node.getVertexPosition(i,y);y.applyMatrix4(mat);y.toArray(points,i*3)}
   let gid=objects.length
   objects.push(label)
   for(let i=0;i<count;i++){
    for(let j=0;j<3;j++){
      let to=off+j*3,from=(ix?ix[i*3+order[j]]:i*3+order[j])*3
      f[to]=points[from];f[to+1]=points[from+1];f[to+2]=points[from+2]
    }
    u[off+9]=gid;off+=10
   }
  }
  record(b,{...meta,faces:N,objects,level:frame==null?meta.level:'Motion '+frame.toFixed(3),animations:gltf.animations.map(a=>[a.name,a.duration])})
 }
}
const walk=p=>fs.readdirSync(p,{withFileTypes:true}).flatMap(e=>e.name.startsWith('.')||['Source','Verification','Backup','Backups','Listing','Integration','Lab','Reports','Review'].includes(e.name)?[]:e.isDirectory()?walk(path.join(p,e.name)):e.name.toLowerCase().endsWith('.glb')?[path.join(p,e.name)]:[])
async function processFile(source,aliases=[]){
 const actual=OUT+'/'+source
 if(!fs.existsSync(actual))throw Error('not available '+source)
 let b=fs.readFileSync(actual),sig=sha(b)
 if(files.has(sig)){for(let r of files.get(sig)){let n={...r,source,aliases};all.push(n);fs.appendFileSync(indexfile,JSON.stringify(n)+'\n')}return}
 const where=all.length
 await fromScene(b,{source,sha256:sig,aliases,level:'Source'})
 files.set(sig,all.slice(where))
}
async function processGame(){
 const {registry}=j(MW+'/web/library.json'),folder=MW+'/web/public/scene/'
 const sources=j(MW+'/docs/scenery.json'),byFile={}
 const overlay=mode==='planar'?W+'/planar/':mode==='restore'?W+'/reinstate/':mode==='deep'?W+'/depth-pass/':process.env.QA+'/Candidates/Mini-World/'
 if(['candidate','deep','restore','planar'].includes(mode))Object.assign(registry,j(overlay+'registry-changes.json'))
 for(const [key,x] of Object.entries(registry)){
  if(!byFile[x.file])byFile[x.file]=[]
  byFile[x.file].push(key)
 }
 for(const [file,keys] of Object.entries(byFile)){
  const meta=registry[keys[0]],b=fs.readFileSync(['candidate','deep','restore','planar'].includes(mode)&&fs.existsSync(overlay+'scene/'+file)?overlay+'scene/'+file:folder+file),raw=zlib.gunzipSync(b)
  const base={source:'scene/'+file,aliases:keys,origin:sources[keys[0]]||null,sha256:sha(b)}
  if(meta.native){await fromScene(raw,{...base,level:'Native'});continue}
  const a=await unpack(meta,raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength))
  if(a.near.length!==meta.near*3||(a.far?.length||a.near.length)!==(meta.far||0)*3)throw Error(file+' size mismatch')
  packArrays(a.pos,a.near,{...base,level:a.far?'Near':'Shared'},keys[0])
  if(a.far)packArrays(a.pos,a.far,{...base,level:'Far'},keys[0])
 }
 for(let file of ['coast/boat.mw','coast/tidemarch.mw']){
  const b=fs.readFileSync(MW+'/web/public/'+file)
  await fromScene(zlib.gunzipSync(b),{source:file,aliases:[file],level:'Native',sha256:sha(b)},file.includes('tide')?[null,0,.5,1,1.5,2,2.5,3,3.5]:[null])
 }
}
async function processLiveTrees(){
 const game=bundle(MW+'/web/trees.js','trees')
 for(let k=0;k<100;k++)for(let variety=0;variety<2;variety++){
  const sp=game.atlas[k],height=sp.h*(variety?1.027:.973)
  const a=game.grow({...sp,id:k,variant:variety,petal:sp.accent||sp.color,max:[sp.d/2,height,sp.d/2]})
  for(let level of ['near','mid','far']){
    const o=a[level]
    if(mode==='live-motion'){
     require('./dynamic.cjs').samples(o.attributes,o.index.array.subarray(0,Math.min(o.index.count,o.drawRange.count)),false,level,variety,{source:'tree/'+k+'/'+variety,aliases:['grove/'+k],sha256:sha(fs.readFileSync(MW+'/web/trees.js'))},packArrays)
     continue
    }
    packArrays(o.attributes.position.array,o.index.array.subarray(0,Math.min(o.index.count,o.drawRange.count)),{source:'tree/'+k+'/'+variety,aliases:['grove/'+k],level,sha256:sha(fs.readFileSync(MW+'/web/trees.js'))},'Live tree '+k)
  }
 }
}
function bundle(entry,name){
 const out=W+'/snapshot-'+name+'.cjs'
 require('esbuild').buildSync({entryPoints:[entry],bundle:true,platform:'node',format:'cjs',external:['three'],outfile:out})
 return require(out)
}
async function run(){
 fs.writeFileSync(indexfile,'')
 globalThis.self=globalThis
 T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')))
 GLTFLoader=(await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))).GLTFLoader
 const decoder=(await import(pathToFileURL(requireGame.resolve('meshoptimizer/decoder')))).MeshoptDecoder
 await decoder.ready
 loader=new GLTFLoader().setMeshoptDecoder(decoder)
 loader.register(parser=>({name:'GeometryOnly',loadTexture(i){return Promise.resolve(new T.Texture())}}))
 unpack=bundle(MW+'/web/decode.js','read').unpack
 if(mode==='game'||['candidate','deep','restore','planar'].includes(mode))await processGame()
 else if(mode==='static'){for(const e of j(process.env.QA+'/Candidates/Static/Changes.json')){let b=fs.readFileSync(process.env.QA+'/'+e.candidate);if(sha(b)!==e.afterSHA256)throw Error('Changed corrected copy');await fromScene(b,{source:e.candidate,sha256:sha(b),level:'Repaired',aliases:[e.source]})}}
 else if(mode==='ancillary'||mode==='extras')await require('./ancillary.cjs')({record,buffer,fromScene,sha,packArrays})
 else if(mode==='live-trees'||mode==='live-motion')await processLiveTrees()
 else if(mode==='assets'){
  const sources=j(MW+'/docs/scenery.json')
  const paths={}
  for(const [k,f] of Object.entries(sources)){if(!paths[f])paths[f]=[];paths[f].push(k)}
  const roots=['Quality-2026-12-15/Final','006-Cycle-Works','007-Bellwater','Lighthouse-100','010-Boardwalk','011-Juniper-Line','012-Shop-Cats','013-Tidemarch','Room-to-Talk-8-in-1','008-Whitebox']
  for(const dir of roots)for(const p of walk(OUT+'/'+dir)){
   let key=path.relative(OUT,p)
   if(!paths[key])paths[key]=[]
  }
  for(let [f,aliases] of Object.entries(paths)){
   try{await processFile(f,aliases)}catch(e){errors.push([f,String(e)]);console.error('Error',f,String(e))}
  }
 } else if(mode==='sign'){
  for(const p of walk(process.env.QA+'/Candidates/Boardwalk-Sign')){
   const b=fs.readFileSync(p);await fromScene(b,{source:path.relative(process.env.QA,p),sha256:sha(b),aliases:['board/Boardwalk-Shop'],level:'Test'})
  }
 } else if(mode==='gallery'){
  for(const p of walk(process.env.QA+'/Candidates/Beacon-Atlas-Gallery')){
   const b=fs.readFileSync(p);await fromScene(b,{source:path.relative(process.env.QA,p),sha256:sha(b),aliases:['tower'+parseInt(path.basename(p))],level:'Test'})
  }
 } else if(mode==='field'||mode==='field-motion'){
  const {loadGroveScenes}=await import(pathToFileURL(GH+'/Integration/grove-adapter.mjs'))
  for(let record of j(GH+'/Integration/manifest.json')){
   let p=GH+'/Integration/'+record.file,b=fs.readFileSync(p)
   const gltf=await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'')
   if(sha(b)!==record.sha256)throw Error('Invalid checksum')
   for(let variant of [0,1,2]){
    let v=variant===2?1:variant===0?.973:1.027,key=variant===2?record.id:record.variantKeys[variant]
    let sets=loadGroveScenes(gltf,{id:record.variety,max:[record.d/2,record.h*v,record.d/2]})
    for(let [name,g] of Object.entries(sets)){
     let st=g.attributes,ix=g.index.array
     if(!['bud','flex','color','position','normal'].every(a=>st[a].count===st.position.count))throw Error('wind streams')
     if(record.triangles[name[0].toUpperCase()+name.slice(1)]!==ix.length/3)throw Error('Wrong index count')
     if(st!==sets.near.attributes && ['bud','flex','color','position','normal'].some(a=>st[a]!==sets.near.attributes[a]))throw Error('Buffers not shared')
     if(mode==='field-motion'){
      if(variant<2)require('./dynamic.cjs').samples(st,ix,true,name,variant,{source:'Integration/'+record.file,aliases:[key],sha256:record.sha256},packArrays)
      continue
     }
     packArrays(st.position.array,ix,{source:'Integration/'+record.file,aliases:[key],level:name,variant,sha256:record.sha256},key)
    }
   }
  }
 } else if(mode==='pool'){
  const p=GH+'/Grove/Examples/Reading-Pool.glb',b=fs.readFileSync(p)
  await fromScene(b,{source:'Examples/Reading-Pool.glb',sha256:sha(b),aliases:['Reading pool'],level:'Rest'})
 } else if(mode==='grove'){
  let base=GH+'/Grove/GLB'
  for(const p of walk(base)){
    let f=path.relative(OUT,p),b=fs.readFileSync(p)
    await fromScene(b,{source:f,sha256:sha(b),aliases:[path.basename(p,'.glb')],level:path.basename(path.dirname(p))})
  }
 } else throw Error(mode)
 fs.writeFileSync(W+'/'+mode+'-errors.json',JSON.stringify(errors,null,1))
 console.log(mode,all.length,all.reduce((n,g)=>n+g.faces,0),new Set(all.map(g=>g.id)).size,'unique',errors.length,'failures')
 if(errors.length)process.exitCode=1
}
run().catch(e=>{console.error(e);process.exitCode=1})
