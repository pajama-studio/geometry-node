// Validate handedness, axis positions, compressed triangles and linear colours.
const assert=require('node:assert/strict')
function check(T,a,b,register){
 const set=new Set(Object.keys(register.nodes))
 const maxError={position:0,unitNormal:0,color:0}
 let checked=0
 for(const [i,o] of a.animations.entries()){
  assert.equal(b.animations[i].name,o.name)
  for(const track of o.tracks){
   const other=b.animations[i].tracks.find(t=>t.name===track.name)
   assert.deepEqual(track.times,other.times);assert.deepEqual(track.values,other.values)
  }
 }
 function inspect(asset){
  const index=new Map()
  asset.scene.updateMatrixWorld(true)
  asset.scene.traverse(object=>{
   if(!object.isMesh)return
   let node=object
   while(node&&!set.has(node.name))node=node.parent
   assert.ok(node)
   const key=node.name+'/'+object.material.name
   assert.ok(!index.has(key))
   const worldToLocal=node.matrixWorld.clone().invert()
   const xf=worldToLocal.multiply(object.matrixWorld)
   const n=new T.Matrix3().getNormalMatrix(xf)
   const pts=[],ns=[],clr=[]
   const g=object.geometry
   assert.ok(xf.determinant()>0)
   for(let i=0;i<g.attributes.position.count;i++){
    pts.push(new T.Vector3().fromBufferAttribute(g.attributes.position,i).applyMatrix4(xf))
    ns.push(new T.Vector3().fromBufferAttribute(g.attributes.normal,i).applyNormalMatrix(n))
    clr.push(new T.Vector3().fromBufferAttribute(g.attributes.color,i))
   }
   index.set(key,{pts,ns,clr,ix:g.index.array})
  })
  return index
 }
 const ref=inspect(a),actual=inspect(b)
 assert.equal(ref.size,actual.size)
 for(let [key,x] of ref){
  const y=actual.get(key),corners=[]
  assert.ok(y,key);assert.equal(x.ix.length,y.ix.length)
  for(let j=0;j<x.ix.length;j+=3){
   let best=Infinity,order=0
   for(let k=0;k<3;k++){
    const d=x.pts[x.ix[j]].distanceToSquared(y.pts[y.ix[j+k]])
    if(d<best){order=k;best=d}
   }
   for(let t=0;t<3;t++){
    const f=x.ix[j+t],g=y.ix[j+((t+order)%3)]
    corners.push(...y.pts[g].toArray())
    const delta=x.pts[f].distanceTo(y.pts[g])
    assert.ok(delta<.000060,key+' point '+j+' moved by '+delta)
    maxError.position=Math.max(maxError.position,delta)
    maxError.unitNormal=Math.max(maxError.unitNormal,x.ns[f].distanceTo(y.ns[g]))
    maxError.color=Math.max(maxError.color,x.clr[f].distanceTo(y.clr[g]))
    checked++
   }
  }
  if(process.env.CHECK_COMPRESSED){
   const name=key.replace('/','-')
   require('node:fs').writeFileSync(require('node:path').join(process.env.W,'decoded-'+name+'.bin'),new Float64Array(corners))
  }
 }
 assert.ok(maxError.unitNormal<.0013&&maxError.color<.00003,JSON.stringify(maxError))
 return {checkedCornerCount:checked,localError:maxError,triangleWindingPreserved:true,unchangedMotionTracks:true}
}
module.exports={check}

