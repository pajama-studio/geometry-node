/* Local regression gate for self-contained GLBs. Run one process at a time.
   node inspect-glb.cjs path/to/GLB --out scratch --strict
   Only examines supplied geometry. Images are not loaded. */
'use strict'
const path=require('node:path'),fs=require('node:fs'),crypto=require('node:crypto')
const {pathToFileURL}=require('node:url'),{execFileSync}=require('node:child_process')
const validate=require('gltf-validator').validateBytes
const args=process.argv.slice(2)
let targets=[],dest=null,samples=0,strict=false,retain=false,validateInput=true
for(let i=0;i<args.length;i++){
 const s=args[i]
 if(s==='--out')dest=path.resolve(args[++i])
 else if(s==='--frames')samples=Number(args[++i])
 else if(s==='--strict')strict=true
 else if(s==='--retain')retain=true
 else if(s==='--geometry-only')validateInput=false
 else if(s.startsWith('-'))throw Error('Unknown option '+s)
 else targets.push(path.resolve(s))
}
if(!dest||!targets.length||!Number.isInteger(samples)||samples<0||samples>500)throw Error('Supply files or a folder and --out DIRECTORY. Optional --frames 0..500 --retain --strict --geometry-only.')
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
const exists=x=>fs.existsSync(x)
const tree=x=>fs.lstatSync(x).isSymbolicLink()?[]:fs.statSync(x).isDirectory()?fs.readdirSync(x).sort().filter(a=>!a.startsWith('.')).flatMap(y=>tree(path.join(x,y))):/\.glb$/i.test(x)?[x]:[]
const inputs=[...new Set(targets.flatMap(tree))]
if(!inputs.length)throw Error('No GLBs located')
const write=(p,obj)=>fs.writeFileSync(p,JSON.stringify(obj,null,1)+'\n')
fs.mkdirSync(dest,{recursive:true})
const compiler=process.env.CXX||'c++'
const compile=name=>{
 const src=path.join(__dirname,"../../../surface-audit",name+'.cpp'),bin=path.join(dest,name)
 if(!exists(bin)||fs.statSync(bin).mtimeMs<fs.statSync(src).mtimeMs)execFileSync(compiler,['-O3','-std=c++17',src,'-o',bin],{stdio:'inherit'})
 return bin
}
const scan=compile('find'),repeat=compile('repeat')
const out=[],basis=path.dirname(targets[0])
const series=['fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite']
const results=new Map()
const load=spec=>import(pathToFileURL(require.resolve(spec)))
function flatten(T,scene){
 scene.updateMatrixWorld(true)
 let n=0,parts=[]
 scene.traverseVisible(node=>{
  if(!node.isMesh)return
  if(node.isSkinnedMesh)node.skeleton.update()
  const g=node.geometry,ix=g.index?.array,c=ix?.length??g.attributes.position.count
  if(c%3)throw Error('Triangle primitives required')
  for(let k=0;k<(node.isInstancedMesh?node.count:1);++k){
   const mat=node.matrixWorld.clone()
   if(node.isInstancedMesh){const sub=new T.Matrix4();node.getMatrixAt(k,sub);mat.multiply(sub)}
   const label=(node.parent?.name?node.parent.name+' / ':'')+(node.name||g.name||'mesh')+(node.isInstancedMesh?' #'+k:'')
   parts.push({node,g,ix,c,mat,label});n+=c/3
  }
 })
 if(!n)throw Error('No visible triangles in scene')
 const bytes=new ArrayBuffer(n*40),f=new Float32Array(bytes),u=new Uint32Array(bytes),objects=[]
 const y=new T.Vector3();let off=0
 for(const {node,g,ix,c,mat,label} of parts){
  const len=g.attributes.position.count,v=new Float32Array(len*3),order=mat.determinant()<0?[0,2,1]:[0,1,2]
  for(let k=0;k<len;++k){
   node.getVertexPosition(k,y);y.applyMatrix4(mat);y.toArray(v,k*3)
   if(!Number.isFinite(v[k*3]+v[k*3+1]+v[k*3+2]))throw Error('Nonfinite vertex')
  }
  const id=objects.push({name:label,firstFace:off/10,faces:c/3})-1
  for(let i=0;i<c;i+=3){
   for(let j=0;j<3;j++){
    const from=(ix?ix[i+order[j]]:i+order[j])*3,to=off+j*3
    if(from>=v.length)throw Error('Invalid mesh index')
    f[to]=v[from];f[to+1]=v[from+1];f[to+2]=v[from+2]
   }
   u[off+9]=id;off+=10
  }
 }
 return {b:Buffer.from(bytes),objects,faces:n}
}
// Batch both independent geometric tests across a model so other applications keep the CPU.
const queue=[]
function inspect(T,scene,meta){
 const {b,objects,faces}=flatten(T,scene),hash=sha(b),id=hash.slice(0,24),base=path.join(dest,id)
 const prior=results.get(id)
 if(!prior) {
  fs.writeFileSync(base+'.flat',b)
  results.set(id,{hash,done:false})
 }else if(prior.hash!==hash)throw Error("ID collision")
 queue.push({hash,id,base,objects,faces,meta})
}
function commit(){
 const ids=[...new Set(queue.filter(x=>!results.get(x.id).done).map(x=>x.id))]
 if(ids.length){
  const input=ids.join('\n')+'\n'
  execFileSync(scan,[dest,dest],{input,maxBuffer:4e6})
  const report=execFileSync(repeat,[dest],{input,encoding:'utf8',maxBuffer:4e6}).trim().split('\n')
  if(report.length!==ids.length)throw Error("Repeat count")
  report.forEach((line,i)=>{
   const [id,...rest]=line.split(','),base=path.join(dest,id)
   if(ids[i]!==id)throw Error('Mismatch in batch order '+id)
   const exact=rest.map(Number),a=fs.readFileSync(base+'.counts','utf8').trim().split(',').map(Number)
   const original=queue.find(x=>x.id===id)
   if(a.length!==27||a[0]!==exact[0]||a[0]!==original.faces||a[3]<exact[1]||a[7]<exact[2])throw Error('Inconsistent count '+id)
   const res={faces:a[0],zero:a[1],tiny:a[2],bitSame:exact[1],bitOpposite:exact[2],repeatedCorner:exact[3]}
   series.forEach((k,j)=>{res[k]=a[3+4*j];res[k+'Area']=a[4+4*j]})
   results.set(id,{hash:original.hash,done:true,...res})
   fs.unlinkSync(base+'.flat')
   if(!series.some(k=>res[k])&&!res.zero)for(const suffix of ['.counts','.csv'])fs.unlinkSync(base+suffix)
  })
 }
 for (const {id,meta,base,objects,faces} of queue){
  const {done,...res}=results.get(id)
  if(!done||faces!==res.faces)throw Error("Missing result "+id)
  if(series.some(k=>res[k])||res.zero){
   write(base+'-'+out.length+'.objects.json',objects)
   console.log('CANDIDATE',meta.file,meta.seconds,id,series.map(k=>res[k]).join('/'))
  }
  out.push({id,objectFile:id+'-'+out.length+'.objects.json',...meta,...res})
 }
 queue.length=0
}

async function main(){
 globalThis.self=globalThis
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')))
 const {GLTFLoader}=await load('three/examples/jsm/loaders/GLTFLoader.js')
 const {MeshoptDecoder}=await load('three/examples/jsm/libs/meshopt_decoder.module.js');await MeshoptDecoder.ready
 const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
 loader.register(()=>({name:'GeometryOnly',loadTexture(){return Promise.resolve(new T.Texture())}}))
 for(let f of inputs){
  const b=fs.readFileSync(f),file=path.relative(basis,f).split(path.sep).join('/')
  if(b.toString('ascii',0,4)!=='glTF'||b.readUInt32LE(4)!==2||b.readUInt32LE(8)!==b.length)throw Error('Invalid glTF 2 file '+file)
  const j=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)))
  if([...(j.buffers||[]),...(j.images||[])].some(v=>v.uri&&!v.uri.startsWith('data:')))throw Error('External reference in '+file)
  if((j.meshes||[]).some(m=>m.primitives.some(p=>p.mode!==undefined&&p.mode!==4)))throw Error('Requires triangle lists '+file)
  const issues=validateInput?(await validate(new Uint8Array(b.buffer,b.byteOffset,b.length),{maxIssues:100})).issues:null
  if(issues?.numErrors)throw Error('Validator errors '+file+' '+issues.numErrors)
  const gltf=await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'')
  for(const [index,scene] of gltf.scenes.entries()){
   let meta={file,sourceSHA256:sha(b),scene:index,name:scene.name,clip:null,seconds:null,validator:issues?[issues.numErrors,issues.numWarnings,issues.numInfos]:null}
   inspect(T,scene,meta)
   if(samples)for(const clip of gltf.animations){
    const m=new T.AnimationMixer(scene),action=m.clipAction(clip);action.setLoop(T.LoopOnce,1);action.clampWhenFinished=true;action.play();samples=Math.round(clip.duration*24)
    for(let k=0;k<=samples;k++){const seconds=k===samples?clip.duration:k/24;m.setTime(seconds);inspect(T,scene,{...meta,clip:clip.name,seconds})}
    m.stopAllAction();m.uncacheRoot(scene)
   }
  }
  commit()
  console.log('VERIFIED',file,out.length,results.size)
  write(path.join(dest,sha(b)+'.json'),out.filter(x=>x.sourceSHA256===sha(b)))
 }
 const flags=out.filter(r=>r.fullSame||r.fullOpposite||r.zero||r.validator?.[1])
 const report={format:1,unit:'m',three:T.REVISION,files:inputs.length,streams:out.length,validated:validateInput,failed:flags.length,issueOrder:['error','warning','info'],rows:out}
 write(path.join(dest,'Report.json'),report)
 console.log('Inspected',inputs.length,'GLBs,',out.length,'streams,',flags.length,'with full overlaps, zero area or validator warnings.')
 if(strict&&flags.length)process.exitCode=2
}
main().catch(e=>{console.error(e);process.exitCode=1})
