/* Draw visible opaque geometry both ways. Change mesh order AND triangle
   order within each indexed primitive, leaving its winding unchanged. */
const sharp=require('sharp'),path=require('path'),fs=require('fs'),preview=require('./inspect-view.cjs')
const tight=process.env.DEPTH_CASE==='tight'
const {W,R,K,UNPACK}=process.env,source=UNPACK||K,home=path.join(W,tight?'narrow':'order'),m=JSON.parse(fs.readFileSync(path.join(R,'Engineering/catalogue.json'),'utf8'))
const sheet=tight?path.join(W,'tight-views'):path.join(R,'Visual-review')
for(const folder of [home,sheet,path.join(W,'compares')])fs.mkdirSync(folder,{recursive:true})
const full=m.library.filter(p=>'Roof' in p.pivots).map(p=>p.id)
const parts=[...m.library,...Array.from({length:5},(_,j)=>({id:'D'+(j+1),levels:m.displayFiles.slice(j*3,j*3+3).map(q=>({...q,url:q.file}))}))]
const angles=[['street',.425,.409,true],['reverse',3.944,.396,true],['top',1.302,1.229,true],['cut',-.584,.924,false],['side',1.515,.169,true],['under',4.235,-.521,true]]
const listFor=label=>full.includes(label)||label[0]==='D'?angles:angles.slice(0,2)
const rg=x=>[x.slice(0,-2),+x.at(-1)]
function levels(v){return v.flatMap(it=>it.levels.map((level,k)=>[it.id+'-'+k,path.join(source,level.url)]))}
const loc=(id,v,version)=>path.join(home,id+'_'+v+'_'+version+'.png')
function todo(id){
 const [label,level]=rg(id)
 const w=label[0]==='D'?438:full.includes(label)?344:232
 const items=listFor(label).flatMap(([v,yaw,alt,roof])=>[0,1].map(i=>['_'+v+'_'+i,{w,h:w,alt,yaw,roof,flip:!!i,lit:false,narrow:tight,padding:1.116,at:0,frame:label+'-'+v}]))
 return items
}
async function compare(asset){
 const file=asset[0],[id,detail]=rg(file),current=parts.find(p=>p.id===id)
 const tests=[]
 for(const [direction]of listFor(id)){
  const a=fs.readFileSync(loc(file,direction,0)),b=fs.readFileSync(loc(file,direction,1))
  const stat=await sharp(a).metadata()
  const q={direction,width:stat.width,height:stat.height,changed:0,above2:0,above16:0,max:0}
  if(!a.equals(b)){
   const x=await sharp(a).removeAlpha().raw().toBuffer(),y=await sharp(b).removeAlpha().raw().toBuffer()
   for(let i=0;i<x.length;i+=3){
    const k=Math.max(Math.abs(x[i]-y[i]),Math.abs(x[i+1]-y[i+1]),Math.abs(x[i+2]-y[i+2]))
    if(k)q.changed++
    if(k>2)q.above2++
    if(k>16)q.above16++
    q.max=Math.max(q.max,k)
   }
  }
  tests.push(q)
 }
 const r=current.levels[detail]
 return {item:id,detail:r.detail,file:r.url,sha256:r.sha256,tests}
}
async function sheetFor(label){
 const grid=[],w=label[0]==='D'?390:310
 for(let i=0;i<3;i++){
  for(let j=0;j<angles.length;j++){
   const image=await sharp(loc(label+'-'+i,angles[j][0],0)).resize(w,w).png().toBuffer()
   grid.push({left:j*w,top:i*w,input:image})
  }
 }
 await sharp({create:{width:w*6,height:w*3,channels:3,background:'#f4f3ed'}}).composite(grid).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(path.join(sheet,label+'-views.jpg'))
}
async function run(){
 if(process.argv[2]==='poster'){
  const data=parts.filter(p=>['001','002','021','085'].includes(p.id))
  await preview(levels(data),id=>[['',{w:866,h:552,yaw:.517,alt:.378,padding:1.102,frame:rg(id)[0],paper:0xfffef8}]],path.join(W,'compares'))
  return
 }
 const q=levels(parts),out=[]
 for(let at=0;at<q.length;at+=45){
  const group=q.slice(at,at+45)
  const complete=group.every(([label])=>todo(label).every(([a])=>fs.existsSync(path.join(home,label+a+'.png'))))
  if(!complete)await preview(group,todo,home)
  for(const f of group)out.push(await compare(f))
  console.log('Checked',at+group.length,'versions ·',out.flatMap(r=>r.tests).reduce((n,r)=>n+r.above2,0),'pixels above 2')
 }
 for(const id of [...full,'D1','D2','D3','D4','D5'])await sheetFor(id)
 const flat=out.flatMap(e=>e.tests)
 const control={depthRange:tight?'centre ± 0.68 × diagonal':'0.01 to 8 × diagonal plus 1',label:'Three.js r180, Chromium software WebGL 2, at rest. Opaque order forward vs reversed in mesh lists and every indexed triangle buffer. Glass kept in normal order, no shadow map. Identical camera per ID and view across all levels.',views:angles,files:out.length,comparisons:flat.length,pixels:flat.reduce((n,r)=>n+r.width*r.height,0),different:flat.reduce((n,r)=>n+r.changed,0),above2:flat.reduce((n,r)=>n+r.above2,0),above16:flat.reduce((n,r)=>n+r.above16,0),maximum:Math.max(...flat.map(r=>r.max)),results:out}
 fs.writeFileSync(path.join(W,tight?'narrow.json':'depth.json'),JSON.stringify(control,null,1))
 console.log(control.comparisons,'copies ·',control.above2,'pixels above 2 ·',control.above16,'above 16')
}
run().catch(e=>{console.error(e);process.exitCode=1})
