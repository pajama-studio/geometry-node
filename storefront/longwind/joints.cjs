/* Fit measured positions, not asset names. Blender x,y,z = glTF x,-z,y. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert')
const {pathToFileURL}=require('url')
const {W,H}=process.env,home=process.env.UNPACK||H+'/Longwind',origin=process.env.JUNIPER||process.env.OUT+'/011-Juniper-Line/Juniper-Line/GLB/Parts'
const precision=2e-6,fields=['Near','Mid','Far'],T=require('three')
const slug=n=>String(n).padStart(3,'0')
const address=(n,l)=>{let folder=path.join(home,'GLB',l);return path.join(folder,fs.readdirSync(folder).find(t=>t.startsWith(slug(n))))}
async function read(loader,file,key){
 const src=fs.readFileSync(file)
 const {scene}=await loader.parseAsync(src.buffer.slice(src.byteOffset,src.byteOffset+src.length),'')
 const v=new T.Vector3(),points=[]
 scene.updateMatrixWorld(true)
 scene.traverseVisible(o=>{
  if(o.isMesh){
   let p=o.geometry.getAttribute('position')
   for(let i=0;i<p.count;i++){
    v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld)
    points.push([v.x,-v.z,v.y])
   }
  }
 })
 return {key,points,sha256:crypto.createHash('sha256').update(src).digest('hex')}
}
function head(record,origin,angle){
 let c=Math.cos(angle),s=Math.sin(angle),widths=[]
 for(let [x,y,z] of record.points){
  let u=(x-origin[0])*c+(y-origin[1])*s
  if(Math.abs(u)<precision&&Math.abs(z-.15)<precision){
   let t=-(x-origin[0])*s+(y-origin[1])*c
   if(!widths.some(k=>Math.abs(k-t)<precision))widths.push(t)
  }
 }
 assert(widths.length===4,record.key+' '+origin+' '+String(widths))
 return widths.sort((a,b)=>a-b)
}
function track(model,R=0,terminal=false){
 let entry=head(model,[0,0],0),end=terminal?null:head(model,R?[R,R]:[3,0],R?Math.PI/2:0)
 return {id:model.key,entry,exit:end,radius:R,sha256:model.sha256}
}
function wheel(model){
 const v=model.points
 const surface=v.filter(([x,y,z])=>Math.abs(z)<precision&&Math.abs(Math.abs(y)-.4)<.096)
 const a=surface.map(p=>Math.abs(p[0])),d=surface.map(p=>Math.abs(p[1]))
 let ax=(Math.max(...a)+Math.min(...a))*.5
 let bottom=Math.min(...v.map(q=>q[2]))
 let flange=v.filter(p=>p[2]<-precision).map(p=>Math.abs(p[1]))
 return {id:model.key,sha256:model.sha256,ax,foot:[Math.min(...d),Math.max(...d)],flange:flange.length?Math.max(...flange):null,bottom,points:surface.length}
}
async function run(){
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')).href)
 const loader=new GLTFLoader(),tracks=[],cars=[]
 const live=!!(process.env.JUNIPER||fs.existsSync(origin+'/Rail/Straight.glb'))
 if(!live){
  // Measured values for isolated source replays. The release check read both libraries.
  const saved=JSON.parse(fs.readFileSync(path.join(__dirname,'reference-geometry.json')))
  tracks.push(...saved.tracks);cars.push(...saved.cars)
 }else{
 for(let [n,r]of [['Straight',0],['Bend-6',6],['Bend-9',9]])tracks.push(track(await read(loader,origin+'/Rail/'+n+'.glb','Juniper/'+n),r))
 for(let k of ['Pine','Post','Saloon','Milk'])cars.push(wheel(await read(loader,origin+'/Rolling-stock/'+k+'.glb','Juniper/'+k)))
 }
 for(let l of fields){
  for(let n of [82,83,84,98])tracks.push(track(await read(loader,address(n,l),slug(n)+'/'+l),n==84?6:0,n==98))
  for(let n of [85,90])cars.push(wheel(await read(loader,address(n,l),slug(n)+'/'+l)))
 }
 let seams=[],fits=[],required=[-.4295,-.3705,.3705,.4295]
 for(let a of tracks){
  assert(Math.max(...a.entry.map((x,i)=>Math.abs(x-required[i])))<precision)
  if(!a.exit)continue
  for(let b of tracks){
   let discrepancy=Math.max(...a.exit.map((u,i)=>Math.abs(u-b.entry[i])))
   seams.push({a:a.id,b:b.id,discrepancy})
   assert(discrepancy<precision)
  }
  for(let car of cars){
   let t=car.ax
   let inset=a.radius?a.radius-Math.sqrt(a.radius*a.radius-t*t):0
   const lanes=[-.4,.4].map(w=>a.radius?Math.sqrt((a.radius-inset-w)**2+t*t)-a.radius:Math.abs(w)).map(Math.abs)
   const drift=Math.max(...lanes.map(w=>Math.abs(w-.4)))
   let margin=Math.min(.3705-car.foot[0],car.foot[1]-.4295)-drift
   let flangeMargin=car.flange!==null?0.3705-car.flange-drift:null
   fits.push({track:a.id,vehicle:car.id,inset,drift,margin,flangeMargin})
  }
 }
 const result={reference:live?'measured from original GLBs':'saved dimensional measurements',read:'GLB mesh vertices, metres. Chord fit is the nominal axle centre on a constant-radius line, not a running simulation.',tracks,cars,seams,fits}
 fs.writeFileSync(path.join(W,'joints.json'),JSON.stringify(result,null,1))
 console.log('Join pairs',seams.length,'max error',Math.max(...seams.map(m=>m.discrepancy)))
 console.log('nominal fits',fits.length,'min tread margin',Math.min(...fits.map(x=>x.margin)),'min flange',Math.min(...fits.filter(a=>a.flangeMargin!=null).map(x=>x.flangeMargin)))
 for(let v of cars.filter(m=>m.id.includes('Near')||m.id==='Juniper/Post'))console.log(v.id,v.ax,v.foot,v.flange,v.bottom)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
