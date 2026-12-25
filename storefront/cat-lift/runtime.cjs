// Purely local format checks, with the same decoded format, loader and scene units as the game.
'use strict'
const path=require('node:path'), fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto')
const zlib=require('node:zlib')
const {W,H,MW}=process.env
const p=(...t)=>path.join(...t)
const {pathToFileURL}=require('node:url')
const TDir=p(MW,'node_modules','three')
const read=(...t)=>fs.readFileSync(p(...t))
const digest=buf=>crypto.createHash('sha256').update(buf).digest('hex')
const json=(...t)=>JSON.parse(read(...t))
const files=json(H,'Model','anchors.json')
const clamp=x=>Math.max(0,Math.min(1,x))
const smooth=x=>clamp(x)**2*(3-2*clamp(x))
const torque=i=>[1.2*(1-Math.cos(Math.PI*clamp((i-14)/79))),.068*smooth((i-3)/10)*(1-smooth((i-94)/10))]
const zero=[0,0,0]
async function test(){
 const T=await import(pathToFileURL(p(TDir,'build/three.module.js')))
 const {GLTFLoader}=await import(pathToFileURL(p(TDir,'examples/jsm/loaders/GLTFLoader.js')))
 const {MeshoptDecoder}=await import(pathToFileURL(require.resolve('meshoptimizer/decoder')))
 await MeshoptDecoder.ready
 const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
 let loaded=[],sizes=[]
 const dir=p(W,'capsules')
 fs.mkdirSync(dir,{recursive:true})
 for(const item of files.files){
  const raw=read(H,'Model',item.file)
  assert.equal(digest(raw),item.sha256);assert.equal(raw.length,item.bytes)
  const name=item.file.replace('.glb','.mw').toLowerCase()
  const packed=read(W,'mobile',item.file)
  const original=await loader.parseAsync(raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.length),'')
  const bytes=zlib.gzipSync(packed,{level:9})
  fs.writeFileSync(p(dir,name),bytes)
  const decoded=await new Response(new Blob([read(dir,name)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
  assert.equal(digest(Buffer.from(decoded)),digest(packed))
  const asset=await loader.parseAsync(decoded,'')
  assert.equal(asset.scenes.length,1)
  const surface=require('./equivalence.cjs').check(T,original,asset,files)
  loaded.push(asset)
  let tri=0,draw=0,meshes=new Set()
  asset.scene.traverse(o=>{
   if(o.isMesh){
    assert.ok(o.material.vertexColors && !o.material.map && !o.material.transparent)
    assert.ok(o.geometry.attributes.color&&o.geometry.attributes.normal)
    meshes.add(o.geometry.uuid)
    tri+=o.geometry.index.count/3;draw++
   }
  })
  assert.ok(tri===item.triangles&&draw===item.drawPrimitives)
  sizes.push({file:name,bytes:bytes.length,sha256:digest(bytes),compressedFrom:item.file,decodedSha256:digest(packed),surface,triangles:tri,drawPrimitives:draw,sharedGeometryBuffers:draw-meshes.size})
 }
 const [main,alternative]=loaded
 const root=main.scene
 const get=s=>{const obj=root.getObjectByName(s);assert.ok(obj,'Missing node '+s);return obj}
 const set=Object.keys(files.nodes)
 assert.equal(main.animations.length,1)
 const clip=main.animations[0]
 assert.equal(clip.name,'LiftOnce')
 assert.equal(clip.duration,4.5)
 assert.equal(clip.tracks.length,8)
 const frame=new T.Group()
 frame.rotation.y=-1.3272;frame.position.set(9.38,1.17,-4.71);frame.add(root)
 get('LadderSocket').add(alternative.scene)
 assert.deepEqual(alternative.scene.position.toArray(),zero)
 assert.deepEqual(alternative.scene.scale.toArray(),[1,1,1])
 let maximum=0,maxInterp=0,phaseError=0,maxCordError=0,visibleMin=1e9,visibleMax=0
 function close(e,id,bound=.000006){
  assert.ok(Number.isFinite(e)&&Math.abs(e)<bound,id+' error '+e)
  maximum=Math.max(maximum,Math.abs(e))
 }
 function coords(node){
  const pt=new T.Vector3()
  get(node).getWorldPosition(pt)
  return root.worldToLocal(pt)
 }
 function placement(tag){
  frame.updateMatrixWorld(true)
  for(const name of set){
   const object=get(name)
   let cursor=object.parent
   while(cursor&&!set.includes(cursor.name))cursor=cursor.parent
   assert.equal(cursor?.name||null,files.nodes[name].parent)
   close(coords(name).distanceTo(new T.Vector3(...files.nodes[name][tag])),name+' '+tag)
  }
 }
 function swap(down){
  get('LadderRolled').visible=!down;alternative.scene.visible=down
  let n=0
  root.traverseVisible(o=>{if(o.isMesh)n+=o.geometry.index.count/3})
  assert.equal(n,down?28936:30216)
  visibleMin=Math.min(visibleMin,n);visibleMax=Math.max(visibleMax,n)
 }
 swap(false);placement('atRest')
 const state=(i,exact=false)=>{
  const [d,s]=torque(i),rd=get('Basket').position.y,rs=.282-get('PullKnot').position.y
  frame.updateMatrixWorld(true)
  if(exact){
   close(rd-d,'ride');close(rs-s,'pull')
   close(get('PullKnot').position.x-(1.222-Math.sqrt(.381**2-s*s)),'pull-x')
   close(get('Brake').rotation.z-Math.asin(s/.381),'brake')
  }
  close(rd+get('Counterweight').position.y-3.218,'opposition')
  const lengths=get('LoadLine').scale.y+get('BalanceLine').scale.y
  close(lengths-3.305,'running line')
  for(const [fixed,dest] of [['LoadLine','LoadEnd'],['BalanceLine','BalanceEnd']]){
   const start=get(fixed)
   const tip=start.localToWorld(new T.Vector3(0,-1,0))
   const e=tip.distanceTo(get(dest).getWorldPosition(new T.Vector3()))
   close(e,'pin '+dest)
  }
  for(const wheel of ['PulleyLoad','PulleyReturn']){
   let e=get(wheel).quaternion.clone().normalize().angleTo(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),-rd/.182))
   close(e,'pulley phase',.000010)
   phaseError=Math.max(e,phaseError)
  }
  const pivot=get('Brake').localToWorld(new T.Vector3(-.381,0,.346))
  const cord=get('TripCord').localToWorld(new T.Vector3(0,3.091,0))
  const e=pivot.distanceTo(cord)
  assert.ok(e<.00018,'linkage drift '+e)
  maxCordError=Math.max(maxCordError,e)
  const drift=Math.abs(rd-d)
  maxInterp=Math.max(drift,maxInterp)
 }
 const mixer=new T.AnimationMixer(root)
 const take=mixer.clipAction(clip)
 take.setLoop(T.LoopOnce,1);take.clampWhenFinished=true;take.play()
 for(let j=0;j<=432;j++){
  mixer.setTime(j/96);state(j/4,j%4===0)
 }
 placement('atLoft')
 swap(true)
 mixer.update(.55);state(108,true);placement('atLoft')
 // A held last frame should be safe even if an idle tick arrives before the step swap.
 const back=take.reset().play()
 for(let j=108;j>=0;j--){
  back.paused=false;mixer.setTime(j/24);state(j,true)
 }
 placement('atRest')
 swap(false)
 const report={three:json(TDir,'package.json').version,node:process.versions.node,
  support:'Read from local disk, gzip decompressed with DecompressionStream, SHA-256 compared, parsed with GLTFLoader and the locally installed decoder. Rotated and translated test parent. No game scripts run.',
  files:sizes,clip:clip.name,duration:clip.duration,channels:clip.tracks.length,forwardSamples:433,reverseSamples:109,heldEnd:true,visibleTriangles:{down:visibleMin,rolled:visibleMax},
  peakTransformError:maximum,maxRotationErrorRadians:phaseError,peakBrakeEndInterpolationGap:maxCordError,peakLiftLinearInterpolationError:maxInterp}
 fs.writeFileSync(p(W,'runtime.json'),JSON.stringify(report,null,2)+'\n')
 for(const {file} of sizes){
  fs.mkdirSync(p(H,'Integration'),{recursive:true})
  fs.copyFileSync(p(dir,file),p(H,'Integration',file))
  assert.deepEqual(read(H,'Integration',file),read(dir,file))
 }
 console.log(report)
}
test().catch(e=>{console.error(e);process.exitCode=1})

