// Private fit gauges. Geometry-only reads of the studio originals, never included in the delivery GLB.
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),assert=require('node:assert/strict'),z=require('zlib'),crypto=require('crypto')
const {W,CATGLB,CATGAME,GAIT}=process.env
const sha=buf=>crypto.createHash('sha256').update(buf).digest('hex')
const toPath=k=>pathToFileURL(require.resolve(k))
const load=async()=>import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')))
global.self=globalThis
global.createImageBitmap=async()=>({width:1,height:1,close(){}})
async function scene(index=0,src=CATGLB){
 const T=await load(),{GLTFLoader}=await import(toPath('three/examples/jsm/loaders/GLTFLoader.js'))
 const {MeshoptDecoder}=await import(toPath('three/examples/jsm/libs/meshopt_decoder.module.js'))
 await MeshoptDecoder.ready
 const parse=async buf=>new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.length),'')
 const cat=fs.readFileSync(src),base=z.gunzipSync(fs.readFileSync(path.join(CATGAME,index+'.mw'))),gestures=z.gunzipSync(fs.readFileSync(path.join(CATGAME,'../acting-v2',index+'.mw')))
 const studio=await parse(cat),game=await parse(base),extras=await parse(gestures)
 const gait=fs.readFileSync(GAIT,'utf8')
 for(const line of ['courierScale = 0.9','modelSize = 0.42 * courierScale','rigScale = 3.35 * modelSize'])assert.ok(gait.includes(line))
 const scale=.9*.42*3.35
 const hashes={studio:sha(cat),game:sha(base),extra:sha(gestures),gait:sha(gait)}
 game.animations.push(...extras.animations)
 return {T,studio,game,scale,hashes,base}
}
function gauge(T,asset,scale){
 const body=asset.scene,mixer=new T.AnimationMixer(body)
 const targets=[]
 body.scale.setScalar(scale)
 body.traverse(m=>{if(m.isMesh)targets.push(m)})
 const bones=[]
 body.traverse(n=>{if(n.isBone&&/Paw|Neck|Shoulder|Elbow|Head|Wrist|Rump/.test(n.userData.name||n.name))bones.push(n)})
 const vector=new T.Vector3(),bounds=new T.Box3()
 function measure(clip,t,raw=false){
  const tc=asset.animations.find(a=>a.name===clip)
  assert.ok(tc,'missing '+clip)
  mixer.stopAllAction()
  const act=mixer.clipAction(tc);act.setLoop(T.LoopOnce);act.clampWhenFinished=true;act.play()
  mixer.setTime(t);body.updateMatrixWorld(true)
  const out={},all=new T.Box3()
  for(const m of targets){
   if(m.skeleton)m.skeleton.update()
   bounds.makeEmpty()
   const name=m.userData.name||m.name
   const data=raw?[]:null
   for(let i=0;i<m.geometry.attributes.position.count;i++){
    m.getVertexPosition(i,vector)
    vector.applyMatrix4(m.matrixWorld)
    if(raw)data.push(...vector.toArray())
    bounds.expandByPoint(vector)
   }
   all.union(bounds)
   out[name]=raw?[data,Array.from(m.geometry.index.array)]:[bounds.min.toArray(),bounds.max.toArray()]
  }
  const pivots=Object.fromEntries(bones.map(b=>[b.userData.name||b.name,b.getWorldPosition(new T.Vector3()).toArray()]))
  return {clip,t,parts:out,pivots,lo:all.min.toArray(),hi:all.max.toArray()}
 }
 return measure
}
module.exports={scene,gauge}
async function run(){
 const {T,studio,game,scale,hashes}=await scene()
 const a=gauge(T,studio,scale),b=gauge(T,game,scale)
 const mm=x=>x.map(p=>Math.round(1000*p)).join(' ')
 console.log('Game scale',scale,'clips',game.animations.map(a=>a.name))
 const series=[]
 for(const clip of studio.animations){
  const name=clip.name
  if(!game.animations.some(c=>c.name===name))continue
  const samples=[0,.25,.5,.75].map(f=>b(name,clip.duration*f))
  const item={name,lo:[0,1,2].map(i=>Math.min(...samples.map(p=>p.lo[i]))),hi:[0,1,2].map(i=>Math.max(...samples.map(p=>p.hi[i]))),samples}
  console.log(name,mm(item.lo),' / ',mm(item.hi))
  series.push(item)
 }
 for(const p of [a('Window watch',0),b('Window watch',0),b('Sitting',0)]){
  console.log(p.clip,mm(p.lo),mm(p.hi))
  const id=Object.keys(p.parts)
  console.log(id.filter(name=>/Tail|Torso|Ear.L|Eye.L|Head|Whiskers/.test(name)).map(k=>k+' '+p.parts[k].map(mm).join('   ')).join('\n'))
  console.log('paws',Object.entries(p.pivots).filter(([n])=>n.includes('Paw')).map(([n,v])=>n+':'+mm(v)).join(';'))
 }
 fs.writeFileSync(path.join(W,'size.json'),JSON.stringify({scale,hashes,series}))
}
if(require.main===module)run().catch(e=>{console.error(e);process.exitCode=1})
