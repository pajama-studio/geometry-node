/* Project final GLBs over one shared frame per design and compare foreground 
   support. Measures a silhouette, not paint or mechanical contact. */
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),{pathToFileURL}=require('url')
const {W,K,UNPACK,R}=process.env,home=UNPACK||K
const T=require('three')
const loadP=JSON.parse(fs.readFileSync(R+'/Engineering/catalogue.json','utf8'))
const dims=160
const dir=[[0,0,1],[1,0,0],[0,1,0],[.51,.498,.87],[-.73,.558,.431],[.563,.319,-.497]]
function paint(x1,y1,x2,y2,x3,y3,d){
 const a=(x2-x1)*(y3-y1)-(x3-x1)*(y2-y1)
 if(Math.abs(a)<1e-10)return
 const x0=Math.max(0,Math.floor(Math.min(x1,x2,x3))),xEnd=Math.min(dims-1,Math.ceil(Math.max(x1,x2,x3)))
 const y0=Math.max(0,Math.floor(Math.min(y1,y2,y3))),yEnd=Math.min(dims-1,Math.ceil(Math.max(y1,y2,y3)))
 const sg=a>0?1:-1,dx1=(x2-x1)*sg,dy1=(y2-y1)*sg,dx2=(x3-x2)*sg,dy2=(y3-y2)*sg,dx3=(x1-x3)*sg,dy3=(y1-y3)*sg
 for(let y=y0;y<=yEnd;y++){
  let o=dims*y+x0
  for(let x=x0;x<=xEnd;x++,o++){
   if(d[o])continue
   const X=x+.5,Y=y+.5
   if(dx1*(Y-y1)>=dy1*(X-x1)&&dx2*(Y-y2)>=dy2*(X-x2)&&dx3*(Y-y3)>=dy3*(X-x3))d[o]=1
  }
 }
}
function project(group,rot,extent){
 group.updateMatrixWorld(true)
 const pos=new T.Vector3(),model=new T.Matrix4(),xy=[]
 for(const o of meshes(group)){
  const p=o.geometry.attributes.position,v=new Float32Array(p.count*2)
  model.multiplyMatrices(rot,o.matrixWorld)
  for(let k=0;k<p.count;k++){
   pos.fromBufferAttribute(p,k).applyMatrix4(model)
   v[2*k]=pos.x;v[2*k+1]=-pos.y
   extent[0]=Math.min(extent[0],pos.x);extent[1]=Math.min(extent[1],-pos.y)
   extent[2]=Math.max(extent[2],pos.x);extent[3]=Math.max(extent[3],-pos.y)
  }
  xy.push([v,o.geometry.index.array])
 }
 return xy
}
function meshes(group){const data=[];group.traverse(o=>{if(o.isMesh)data.push(o)});return data}
function mask(xy,[x,y,x1,y1]){
 const a=(dims-8)/Math.max(y1-y,x1-x),u=(x+x1)*.5,v=(y+y1)*.5,d=new Uint8Array(dims*dims)
 for(const [loc,ix] of xy){
  for(let j=0;j<loc.length;j+=2){loc[j]=(loc[j]-u)*a+dims*.5;loc[j+1]=(loc[j+1]-v)*a+dims*.5}
  for(let j=0;j<ix.length;j+=3){
   const l=ix[j]*2,m=ix[j+1]*2,n=ix[j+2]*2
   paint(loc[l],loc[l+1],loc[m],loc[m+1],loc[n],loc[n+1],d)
  }
 }
 return d
}
function compare(a,b){
 let either=0,both=0,l=0,r=0
 for(let j=0;j<a.length;j++){
  either+=a[j]|b[j];both+=a[j]&b[j];l+=a[j];r+=b[j]
 }
 assert(either&&l&&r)
 return [Number((both/either).toFixed(5)),Number((r/l).toFixed(5))]
}
async function main(){
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')).href)
 const gltf=new GLTFLoader()
 const test=[]
 const items=[...loadP.library,...Array.from({length:5},(_,j)=>({id:'D'+(j+1),levels:loadP.displayFiles.slice(j*3,j*3+3).map(a=>({...a,url:a.file}))}))]
 for(const row of items){
  const roots=[]
  for(const f of row.levels){
   const b=fs.readFileSync(path.join(home,f.url)),doc=await gltf.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'')
   const s=doc.scene;s.updateMatrixWorld(true);roots.push(s)
  }
  const pairs=[]
  for(let k=0;k<dir.length;k++){
   const d=new T.Vector3(...dir[k]),up=k===2?new T.Vector3(0,0,-1):new T.Vector3(0,1,0)
   const mat=new T.Matrix4().lookAt(d,new T.Vector3(),up).invert()
   const extent=[1e9,1e9,-1e9,-1e9]
   const planes=roots.map(s=>project(s,mat,extent)).map(p=>mask(p,extent))
   pairs.push({view:k,mid:compare(planes[0],planes[1]),far:compare(planes[0],planes[2])})
  }
  test.push({id:row.id,views:pairs})
  for(const s of roots)for(const o of meshes(s)){o.geometry.dispose();o.material.dispose()}
 }
 const mean=v=>v.reduce((a,b)=>a+b,0)/v.length
 const summaries=test.map(r=>({id:r.id,avg:+mean(r.views.map(a=>a.far[0])).toFixed(4),worst:Math.min(...r.views.map(a=>a.far[0])),mid:+mean(r.views.map(a=>a.mid[0])).toFixed(4)}))
 const avg=mean(summaries.map(q=>q.avg))
 console.log('all',test.length,'near/far mean',avg.toFixed(4))
 console.log('mean',JSON.stringify(summaries.sort((a,b)=>a.avg-b.avg).slice(0,11)))
 console.log('min',JSON.stringify(summaries.sort((a,b)=>a.worst-b.worst).slice(0,9)))
 fs.writeFileSync(W+'/profiles.json',JSON.stringify({note:'One common projection for the three levels in each view. Each field is [intersection over union, occupancy ratio] compared to Near. Two-sided masks at rest.',size:dims,dir,average:avg,test},null,1))
}
main().catch(e=>{console.error(e);process.exitCode=1})
