// Read-only fit gauges. These meshes stay in the ignored working directory.
'use strict'
const {W,MW,LIFT,CATGLB}=process.env
const fs=require('fs'),path=require('path'),crypto=require('crypto'),z=require('zlib'),{pathToFileURL}=require('url'),assert=require('assert/strict')
const {scene,gauge}=require(path.join(LIFT,'measure.cjs'))
const data=(k,v)=>fs.writeFileSync(path.join(W,k+'.json'),JSON.stringify(v))
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
const meshFile=path.join(MW,'web/public/coast/boat.mw')
async function read(){
 const {T,game,base,scale,hashes}=await scene(0,CATGLB)
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))
 const {MeshoptDecoder}=await import(pathToFileURL(require.resolve('meshoptimizer/decoder')))
 await MeshoptDecoder.ready
 const zip=fs.readFileSync(meshFile),body=z.gunzipSync(zip)
 const asset=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(body.buffer.slice(body.byteOffset,body.byteOffset+body.length),'')
 const scalar=1.13
 const o=asset.scene
 o.rotation.y=-Math.PI/2;o.scale.setScalar(scalar);o.updateMatrixWorld(true)
 const parts=[]
 o.traverse(c=>{
  if(!c.isMesh)return
  const g=c.geometry;let v=[],n=[]
  for(let i=0;i<g.attributes.position.count;i++){
   const a=c.getVertexPosition(i,new T.Vector3()).applyMatrix4(c.matrixWorld)
   v.push(...a.toArray())
   n.push(...new T.Vector3().fromBufferAttribute(g.attributes.normal,i).transformDirection(c.matrixWorld).toArray())
  }
  parts.push({mesh:c.name,mat:c.material.name,col:c.material.color.toArray(),rough:c.material.roughness,metal:c.material.metalness,v,ix:Array.from(g.index.array),n})
 })
 data('skiff',{scale:scalar,rotY:-Math.PI/2,sha256:sha(zip),geometry:parts})
 const get=gauge(T,game,scale)
 const atlas=JSON.parse(base.subarray(20,20+base.readUInt32LE(12)))
 const view=atlas.bufferViews[atlas.images[0].bufferView],offset=28+base.readUInt32LE(12)+(view.byteOffset||0)
 fs.writeFileSync(path.join(W,'pip.png'),base.subarray(offset,offset+view.byteLength))
 const actions=game.animations.map(c=>[c.name,c.duration])
 console.log('loader',T.REVISION,'scale',scale,'boat',parts.length,sha(zip));console.log(actions.filter(x=>/Sitting|Window watch|Ear to|Take a seat/.test(x[0])))
 const all=[]
 for(const name of ['Sitting','Window watch','Ear to the door','Take a seat']){
  const clip=game.animations.find(c=>c.name===name)
  if(!clip)continue
  const n=Math.round(clip.duration*24)
  for(const f of Array.from(new Set([0,...Array.from({length:12},(_,i)=>Math.round(i*n/12)),Math.min(25,n)]))){
   const r=get(name,f/24,true)
   all.push({clip:name,frame:f,pivots:r.pivots,lo:r.lo,hi:r.hi,tail:r.parts.Tail[0].map(x=>+x.toFixed(6))})
   if(((name==='Sitting'&&f===25)||(name==='Window watch'&&f===0))){
    const key=name==='Sitting'?'seat':'watch'
    for(const [k,[v,ix]]of Object.entries(r.parts)){
     let obj;game.scene.traverse(c=>{if(c.isMesh&&c.userData.name===k)obj=c})
     const attr=obj.geometry.attributes.uv,uv=[]
     for(let j=0;j<attr.count;j++)uv.push(attr.getX(j),1-attr.getY(j))
     r.parts[k]={v:v.map(x=>+x.toFixed(7)),ix,uv:uv.map(x=>+x.toFixed(7)),metal:obj.material.metalness,rough:obj.material.roughness}
    }
    for(const t of Object.values(r.parts))t.mat={m:t.metal,r:t.rough}
    fs.copyFileSync(path.join(W,'pip.png'),path.join(W,key+'.png'))
    data(key,r)
   }
  }
 }
 data('probes',{scale,hashes,all})
}
read().catch(e=>{console.error(e);process.exitCode=1})
