/* Typeset the native plates, actual viewer and actual GLB captures only. */
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const {join,basename}=require('path'),fs=require('fs'),sharp=require('sharp')
const {W,H,R}=process.env,M=join(H,'Listing/Media'),P=join(W,'photos'),T=join(W,'plates')
const fonts=process.env.COVERFONTS||'../shop-cats/build/temp'
for(const [font,family] of [['nunito-950','Heavy'],['nunito-820','Round'],['jetbrains-mono-750','Mono']])if(!GlobalFonts.registerFromPath(join(fonts,font+'.ttf'),family))throw Error(font)
const B='#f4f3ed',C='#fffef8',I='#121212',L='#c4db22',V='#6f3db4',G='#4e4b55',D='#dedbd2'
const file=JSON.parse(fs.readFileSync(join(R,'Engineering/catalogue.json')))
const shots=file.displayFiles.filter(q=>q.detail==='Near').map(q=>basename(q.label,'.glb'))
const names=[...new Set(file.library.map(x=>x.region))]
const taglines=['Resin, cordwood and a forest post house','Evaporation pans, a windpump and a weighing shed','A timber flume, a waterwheel and a crossing','Mail-order seed, a threshing barn and a working gate','A branch halt, inspection car and timber trestle']
const pictures=async key=>loadImage(join(P,key+'.png'))
fs.mkdirSync(M,{recursive:true})
function block(g,x,y,w,h,c){g.fillStyle=c;g.fillRect(x,y,w,h)}
function line(g,x1,y1,x2,y2,c=I,w=2){
 g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()
}
function txt(g,s,x,y,size,f='Round',c=I,align='left',max=30000){
 g.textAlign=align;g.textBaseline='alphabetic';g.fillStyle=c;g.font=size+'px '+f
 let w=g.measureText(s).width
 if(w>max){size*=max/w;g.font=size+'px '+f;w=g.measureText(s).width}
 g.fillText(s,x,y)
 return w
}
function dot(g,x,y,r,c,edge=false){
 g.beginPath();g.fillStyle=c;g.arc(x,y,r,0,Math.PI*2);g.fill()
 if(edge){g.strokeStyle=I;g.lineWidth=2.8;g.stroke()}
}
function mast(g,x,y,t=19){
 dot(g,x+t*.44,y-t*.36,t*.42,L,true)
 txt(g,'PAJAMA MINIATURES',x+t*1.43,y,t,'Mono')
}
function title(g,t,x,y,size,max){
 const n=txt(g,t,x,y,size,'Heavy',I,'left',max-size*.2)
 txt(g,'.',x+n,y,size,'Heavy',V)
}
function wrap(g,n,x,y,a=1){
 g.save();g.translate(x,y);g.rotate(-.06);g.scale(a,a)
 g.lineJoin='round'
 g.beginPath();g.roundRect(-94,-61,188,122,16);g.fillStyle=L;g.fill();g.lineWidth=4;g.strokeStyle=I;g.stroke()
 txt(g,n,0,15,79,'Heavy',I,'center')
 txt(g,'3D PARTS',0,43,21,'Mono',I,'center')
 g.restore()
}
function canvas(w,h,c=B){
 const cn=createCanvas(w,h),g=cn.getContext('2d')
 block(g,0,0,w,h,c);g.imageSmoothingQuality='high'
 return {cn,g,w,h}
}
function show(g,img,x,y,w,h,fit='cover',px=.5,py=.5){
 const r=(fit==='cover'?Math.max:Math.min)(w/img.width,h/img.height),ww=r*img.width,hh=r*img.height
 g.save();g.beginPath();g.rect(x,y,w,h);g.clip()
 g.drawImage(img,x+(w-ww)*px,y+(h-hh)*py,ww,hh)
 g.restore()
}
async function jpg(cn,name,f=M,qual=95){
 const data=await cn.encode('jpeg',qual)
 fs.mkdirSync(f,{recursive:true});fs.writeFileSync(join(f,name+'.jpg'),data)
}
function foot(g,w,h,sz,words){
 block(g,0,h-sz,w,sz,I)
 words.forEach((v,j)=>{
  if(j)dot(g,j*w/words.length,h-sz/2,sz*.058,V)
  txt(g,v,(j+.5)*w/words.length,h-sz*.344,sz*.412,'Round',j===0?L:C,'center',w/words.length-44)
 })
}
async function cover(){
 const photo=await pictures(shots[4])
 for(const [w,h,name,top,footer]of [[1260,1000,'01-Itch-cover',155,66],[1280,1280,'02-Square',241,82]]){
  const {cn,g}=canvas(w,h)
  const wide=h===1000
  show(g,photo,0,top,w,h-top-footer)
  line(g,0,top,w,top,I,3)
  mast(g,42,wide?36:41,wide?18:21)
  title(g,'Longwind',35,wide?125:164,wide?104:135,wide?626:790)
  if(wide){
   line(g,640,40,640,117,I,2.5)
   txt(g,'The Fourth Harbour',669,72,34,'Round',I,'left',303)
   txt(g,'Post Road',669,111,34,'Round')
  }else txt(g,'THE FOURTH HARBOUR POST ROAD',46,220,24,'Mono')
  wrap(g,'100',w-(wide?138:183),wide?77:121,wide?.93:1.275)
  foot(g,w,h,footer,['5 miniature scenes','7 working mechanisms','Blender + GLB'])
  await jpg(cn,name)
 }
 const {cn,g,w,h}=canvas(1920,1080)
 const edge=650
 show(g,photo,edge,0,w-edge,h-192,'cover')
 // Each stop appears once. The strip uses the other four complete boards.
 block(g,edge,h-192,w-edge,192,I)
 const span=(w-edge)/4
 for(let k=0;k<4;k++){
  const im=await pictures(shots[k])
  const x=edge+span*k
  show(g,im,x+1.5,h-189,span-3,189,'cover')
 }
 line(g,edge,h-192,w,h-192,I,2.5)
 line(g,edge,0,edge,h,I,3)
 mast(g,47,71,23)
 title(g,'Longwind',36,221,113,578)
 txt(g,'The Fourth Harbour',43,302,47,'Heavy')
 txt(g,'Post Road',43,354,47,'Heavy')
 line(g,47,407,589,407,I,2)
 txt(g,'100',36,598,198,'Heavy',I)
 txt(g,'miniature',394,518,42,'Round',I,'left',207)
 txt(g,'3D parts',394,571,42,'Round',I,'left',205)
 const fields=['5 ready-to-open scenes','3 levels of detail','7 moving mechanisms']
 for(const [j,s] of fields.entries()){
  dot(g,60,691+j*59,8.4,V)
  txt(g,s,86,704+j*59,37,'Round',I,'left',495)
 }
 block(g,0,h-192,edge,192,L)
 line(g,0,h-192,edge,h-192,I,3)
 txt(g,'BLENDER   /   GLB',48,h-109,30,'Mono')
 txt(g,'Includes an offline viewer',48,h-59,34,'Round')
 await jpg(cn,'03-Store-banner')
}
async function overview(index=-1){
 const full=index<0,side=full?10:5,rows=full?10:4
 const u=full?289:389,v=full?335:445,top=full?218:170,margin=full?52:45
 const {cn,g,w,h}=canvas(u*side+2*margin,v*rows+margin+top)
 mast(g,margin+2,full?58:44,full?27:18)
 title(g,full?'Longwind':names[index],margin-3,top-42,full?135:102,full?960:922)
 txt(g,full?'100 MINIATURES   /   FIVE STOPS':'0'+(index+1)+'  /  LONGWIND',w-margin,full?76:52,full?33:22,'Mono',V,'right')
 txt(g,full?'The Fourth Harbour Post Road':taglines[index],w-margin,top-54,full?59:37,'Round',I,'right',full?1770:976)
 line(g,margin,top-21,w-margin,top-21,I,full?4:2.5)
 const parts=full?file.library:file.library.slice(index*20,(index+1)*20)
 for(const [i,p] of parts.entries()){
  const x=margin+u*(i%side),y=top+v*Math.floor(i/side),gap=full?10:14,dw=u-gap,dh=v-gap
  block(g,x,y,dw,dh,C)
  const img=await loadImage(join(T,p.id+'.png'))
  const span=full?dh-46:dh-56
  show(g,img,x,y,dw,span,'contain')
  block(g,x,y,full?63:80,full?37:49,full?I:V)
  txt(g,p.id,x+(full?31:40),y+(full?27:36),full?23:28,'Mono',C,'center')
  txt(g,p.name,x+dw/2,y+dh-(full?13:17),full?22:30,'Round',I,'center',dw-15)
 }
 await jpg(cn,full?'04-All-100':(21+index)+'-'+names[index].replaceAll(' ','-')+'-parts')
}
async function story(){
 const selected=[...shots,'Trestle','Pump','Relay-Open','Paddles','Rows','Spout','Counter','Balance','Beam','Farm']
 for(const [i,k] of selected.entries()){
  const dest=String(i+5).padStart(2,'0')+'-'+k.replace(/^0\d-/,'')+'.jpg'
  await sharp(join(P,k+'.png')).jpeg({quality:95,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(join(M,dest))
 }
 for(const [name,title]of [['Desk','20-Offline-viewer'],['RoofScene','26-Open-scene'],['Cutaway','27-Relay-preview'],['Sheet','28-Parts-tray']]){
  await sharp(join(W,'screen',name+'.png')).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(join(M,title+'.jpg'))
 }
}
async function comparisons(){
 const ids=['001','002','021','085']
 const {cn,g,w,h}=canvas(2050,2210,C),mx=57,top=286,cw=645,v=452
 mast(g,mx,52,22)
 title(g,'One part, three distances',mx-4,144,97,1612)
 txt(g,'GLB / SAME CAMERA',w-mx,137,28,'Mono',V,'right')
 line(g,mx,181,w-mx,181,I,3)
 ;['Near','Mid','Far'].forEach((name,j)=>txt(g,name,mx+(j+.5)*cw,255,49,'Heavy',j===0?V:I,'center'))
 for(const [i,id]of ids.entries()){
  const p=file.library[+id-1],y=top+i*v
  line(g,mx,y,w-mx,y,D,2)
  for(let k=0;k<3;k++){
   const shot=await loadImage(join(W,'compares',id+'-'+k+'.png'))
   show(g,shot,mx+cw*k+7,y+4,cw-14,368,'contain')
   txt(g,p.levels[k].triangles.toLocaleString('en-US')+' tris',mx+cw*(k+.5),y+416,26,'Mono',G,'center')
  }
  block(g,mx,y,74,43,I);txt(g,id,mx+37,y+32,25,'Mono',C,'center')
 }
 foot(g,w,h,76,['100 independent models','300 individual GLBs','15 complete scene GLBs'])
 await jpg(cn,'29-Actual-LOD-comparison')
}
async function run(){
 const selected=new Set(process.argv.slice(2)),will=k=>selected.size===0||selected.has(k)
 if(will('covers'))await cover()
 if(will('overview')){
  for(let t=-1;t<5;t++)await overview(t)
 }
 if(will('story'))await story()
 if(will('compare'))await comparisons()
}
run().catch(e=>{console.error(e);process.exitCode=1})
