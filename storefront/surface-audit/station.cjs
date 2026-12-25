// Downward orthographic depth pass from the actual triangles, isolated to the station and rails.
const {W,QA}=process.env,fs=require('fs'),sharp=require('sharp')
const {createCanvas,GlobalFonts}=require('@napi-rs/canvas')
const read=p=>JSON.parse(fs.readFileSync(W+'/'+p)),stream=n=>fs.readFileSync(W+'/'+n+'.jsonl','utf8').trim().split('\n').map(s=>JSON.parse(s))
for(let [f,k]of [['nunito-950','Head'],['nunito-820','Label'],['jetbrains-mono-750','Mono']])GlobalFonts.registerFromPath('../shop-cats/build/temp/'+f+'.ttf',k)
const ink='#121212',purple='#6f3db4',lime='#c4db22',paper='#f4f3ed'
function make(plan,level){
 const rows=stream(plan?'candidate':'game'),site=read('site-site'+plan+'.json')
 const scale=136,nx=1500,ny=1500,offset=[-10.3,-7.5]
 const buffer=new Float32Array(nx*ny).fill(-100),paint=new Uint8ClampedArray(nx*ny*4),mask=new Uint8Array(nx*ny)
 const xf=x=>nx/2+(x-offset[0])*scale,zf=z=>ny/2+(z-offset[1])*scale
 const labels=[]
 let total=0
 for(const e of site){
  if(!['rail/Straight','rail/Juniper-Halt','rail/Baggage-shelf','works/4,-1'].includes(e.key)||e.x1<-15||e.x0>-5)continue
  const batch=e.key.startsWith('works/')
  const row=batch?stream('site'+plan)[0]:rows.find(r=>r.aliases.includes(e.key)&&r.level===level)||rows.find(r=>r.aliases.includes(e.key)&&r.level==='Shared')
  if(!row)throw Error(e.key)
  const flat=fs.readFileSync(W+'/meshes/'+row.id+'.flat')
  const f=new Float32Array(flat.buffer,flat.byteOffset,row.faces*10),u=new Uint32Array(flat.buffer,flat.byteOffset,row.faces*10)
  const cols=batch?null:fs.readFileSync(W+'/colors/'+row.id+'.paint')
  const cs=Math.cos(e.turn),sn=Math.sin(e.turn),a=e.scale
  const group=e.key==='rail/Juniper-Halt'?1:e.key==='rail/Baggage-shelf'?2:4
  for(let t=0;t<row.faces;t++){
   const i=t*10
   const points=[]
   for(let j=i;j<i+9;j+=3)points.push([xf(e.x+a*(f[j]*cs+f[j+2]*sn)),zf(e.z+a*(f[j+2]*cs-f[j]*sn)),e.y+f[j+1]*a])
   let [[x,y,z],[X,Y,Z],[b,c,d]]=points
   const det=(X-x)*(c-y)-(b-x)*(Y-y)
   if(Math.abs(det)<1.e-8)continue
   const xmin=Math.max(0,Math.floor(Math.min(x,X,b))),xmax=Math.min(nx-1,Math.ceil(Math.max(x,X,b)))
   const ymin=Math.max(0,Math.floor(Math.min(y,Y,c))),ymax=Math.min(ny-1,Math.ceil(Math.max(y,Y,c)))
   if(xmin>xmax||ymin>ymax)continue
   const color=batch?[...Buffer.from(row.objects[u[i+9]].split(' ')[1],'hex')]:[0,1,2].map(j=>(cols[t*30+j]+cols[t*30+j+10]+cols[t*30+j+20])/3)
   const dx=((Z-z)*(c-y)-(d-z)*(Y-y))/det*scale,dy=((X-x)*(d-z)-(b-x)*(Z-z))/det*scale
   const light=.77+.31*Math.max(0,(.9+dx*.35+dy*.42)/Math.hypot(dx,dy,1))
   for(let v=ymin;v<=ymax;v++)for(let h=xmin;h<=xmax;h++){
    let s=((h+.5-x)*(c-y)-(b-x)*(v+.5-y))/det,l=((X-x)*(v+.5-y)-(h+.5-x)*(Y-y))/det
    if(s<0||l<0||s+l>1)continue
    const px=v*nx+h,dep=z+(Z-z)*s+(d-z)*l
    mask[px]|=group
    if(dep<buffer[px])continue
    buffer[px]=dep
    for(let j=0;j<3;j++)paint[4*px+j]=color[j]*light
    paint[4*px+3]=255
   }
   total++
  }
 }
 const c=createCanvas(nx,ny),q=c.getContext('2d')
 q.fillStyle='#e6e3d9';q.fillRect(0,0,nx,ny)
 q.fillStyle='#d3cfc1'
 for(let i=0;i<=nx;i+=scale){q.fillRect(i,0,2,ny);q.fillRect(0,i,nx,2)}
 const im=q.createImageData(nx,ny);let hit=0
 for(let t=0;t<mask.length;t++){
  if((mask[t]&4)&&(mask[t]&3)){
   hit++
   for(let j=0;j<3;j++)paint[4*t+j]=[111,61,180][j]*.71+paint[4*t+j]*.29
   if(((t%nx)+Math.floor(t/nx))%36<6)for(let j=0;j<3;j++)paint[4*t+j]=[245,242,234][j]
  }
 }
 im.data.set(paint)
 const overlay=createCanvas(nx,ny)
 overlay.getContext('2d').putImageData(im,0,0)
 q.shadowColor='rgba(46,30,12,.33)';q.shadowOffsetY=14;q.shadowBlur=21
 q.drawImage(overlay,0,0);q.shadowColor='transparent'
 q.strokeStyle=ink;q.lineWidth=3;q.setLineDash([10,7])
 q.beginPath();q.moveTo(0,zf(-6));q.lineTo(nx,zf(-6));q.stroke()
 q.setLineDash([])
 const halt=site.find(e=>e.key==='rail/Juniper-Halt'),shelf=site.find(e=>e.key==='rail/Baggage-shelf'),zTop=Math.min(...site.filter(e=>e.key==='rail/Straight'||e.key==='works/4,-1').map(e=>e.z0))
 const gap=zTop-halt.z1,sgap=zTop-shelf.z1
 const r={lod:level,revision:plan,meshes:total,gridPixelsPerMetre:scale,projectedStationOrShelfOnTrackPixels:hit,surfaceMetres:hit/scale**2,clearanceToBuilding:gap,clearanceToShelf:sgap}
 if(plan&&(hit!==0||gap<1.31||sgap<.29))throw Error(JSON.stringify(r))
 if(!plan&&hit<45000)throw Error(JSON.stringify(r))
 if(plan){
   const x=xf(-11.63),first=zf(halt.z1),last=zf(zTop)
   q.strokeStyle=ink;q.lineWidth=4;q.beginPath();q.moveTo(x,first);q.lineTo(x,last);q.stroke()
   for(let v of [first,last]){q.beginPath();q.moveTo(x-16,v);q.lineTo(x+16,v);q.stroke()}
   q.fillStyle=ink;q.font='39px Mono';q.fillText(gap.toFixed(2)+' m',x+25,(first+last)/2+12)
 }
 return {canvas:c,report:r}
}
const folder=QA+'/Evidence/Station'
async function main(){
 fs.mkdirSync(folder,{recursive:true})
 const metrics=[]
 for(let l of ['Near','Far']){
  const can=createCanvas(1920,1392),q=can.getContext('2d')
  const txt=(t,x,y,n,f='Label',ink1=ink)=>{q.fillStyle=ink1;q.font=n+'px '+f;q.fillText(t,x,y)}
  const rect=(x,y,w,h,k)=>{q.fillStyle=k;q.fillRect(x,y,w,h)}
  rect(0,0,1920,1392,paper);rect(52,43,20,23,lime)
  txt('BELLWATER    /    LONGWIND    /    04, -01',89,64,21,'Mono')
  txt('Where the line meets the station',50,139,62,'Head')
  txt(l.toUpperCase()+'    /    PLAN    /    1 m GRID',1436,124,22,'Mono',purple)
  rect(51,170,1818,2,ink)
  for(let a of [0,1]){
   const x=51+a*924,b=make(a,l);metrics.push(b.report)
   txt(a?'Station beside the line':'Track through the station',x,229,32,'Head')
   q.drawImage(b.canvas,x,263,892,892)
   txt((a?'Revised':'Original')+'    /    '+b.report.surfaceMetres.toFixed(2)+' m² in projection',x,1204,23,'Mono',a?purple:ink)
  }
  rect(51,1245,1818,2,ink)
  txt('Hatching marks shared ground in plan view. The dashed line follows the track centre. The revised shelf clears the rail bed by 0.30 m.',51,1295,24)
  txt('Game meshes at their recorded positions. Depth rendered from above. Ground, plants and loose scenery are omitted.',51,1343,22,'Label','#4e4b55')
  await sharp(can.toBuffer('image/png')).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(folder+'/'+l+'.jpg')
 }
 fs.writeFileSync(folder+'/Plan-check.json',JSON.stringify(metrics,null,2))
 console.log(metrics.map(r=>[r.lod,r.revision,r.surfaceMetres,r.clearanceToBuilding,r.clearanceToShelf]))
}
main().catch(e=>{console.error(e);process.exitCode=1})
