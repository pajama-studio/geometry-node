/* Typeset real studio renders, native sheets and screenshots. */
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const {join}=require('path'),fs=require('fs'),sharp=require('sharp')
const {W,H}=process.env,M=process.env.EXTRA,G=M,src=join(W,'photographs')
const fonts=process.env.COVERFONTS||'../shop-cats/build/temp'
for(const [font,alias] of [['nunito-950','Headline'],['nunito-820','Label'],['jetbrains-mono-750','Mono']])if(!GlobalFonts.registerFromPath(join(fonts,font+'.ttf'),alias))throw Error('Missing '+alias)
const B='#f4f3ed',P='#fffef8',I='#121212',L='#c4db22',V='#6f3db4',D='#4e4b55',R='#dedbd2'
const E=JSON.parse(fs.readFileSync(join(W,'web.json')))
for(let d of [M,G])fs.mkdirSync(d,{recursive:true})
const img=k=>loadImage(join(src,k+'.png'))
const tree=n=>loadImage(join(W,'portraits',String(n).padStart(3,'0')+'-2.png'))
const body=(w,h,b=B)=>{
 const c=createCanvas(w,h),g=c.getContext('2d')
 fill(g,0,0,w,h,b);g.imageSmoothingQuality='high'
 return [c,g]
}
function fill(q,x,y,w,h,c){q.fillStyle=c;q.fillRect(x,y,w,h)}
function dot(q,x,y,r,c,outline=false){q.fillStyle=c;q.beginPath();q.arc(x,y,r,0,Math.PI*2);q.fill();if(outline){q.strokeStyle=I;q.lineWidth=2.4;q.stroke()}}
function txt(q,t,x,y,size,f='Label',c=I,align='left',w=1e4){
 q.font=size+'px '+f;q.fillStyle=c;q.textAlign=align;q.textBaseline='alphabetic'
 const n=q.measureText(t).width
 if(n>w){size*=w/n;q.font=size+'px '+f}
 q.fillText(t,x,y)
 return q.measureText(t).width
}
function title(g,k,x,y,size,limit){
 const w=txt(g,k,x,y,size,'Headline',I,'left',limit)
 txt(g,'.',x+w,y,size,'Headline',V)
}
function brand(g,x,y,size=20){
 dot(g,x+size*.43,y-size*.37,size*.37,L,true)
 txt(g,'PAJAMA MINIATURES',x+size*1.35,y,size,'Mono')
}
function label(g,str,x,y,size=22){txt(g,str,x,y,size,'Mono',V,'right')}
function grid(g,w,h,s=40){
 for(let i=s;i<=w;i+=s)fill(g,i,0,1,h,'#e9e7df')
 for(let j=s;j<=h;j+=s)fill(g,0,j,w,1,'#e9e7df')
}
const jpg=async (q,p,qual=95)=>sharp(q.toBuffer('image/png')).jpeg({quality:qual,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(p)
async function send(q,slug,also,w=1300){
 const p=join(M,slug+'.jpg')
 await jpg(q,p)
 if(also)await small(p,also,w)
}
async function small(p,slug,w=1360){
 await sharp(p).resize({width:w,withoutEnlargement:true}).webp({quality:91,effort:5,smartSubsample:true}).toFile(join(G,slug+'.webp'))
}
function lozenge(g,x,y,scale){
 g.save();g.translate(x,y);g.rotate(-.062);g.scale(scale,scale)
 const shape=(x,y,c)=>{g.beginPath();g.roundRect(x,y,227,169,24);g.fillStyle=c;g.fill();g.strokeStyle=I;g.lineWidth=5;g.stroke()}
 shape(-110,-80,I);shape(-115,-86,L)
 txt(g,'100',-2,21,109,'Headline',I,'center',202)
 txt(g,'3D TREES',-2,61,28,'Mono',I,'center')
 g.restore()
}
function stripe(g,w,h,H){
 let top=h-H
 fill(g,0,top,w,H,I)
 const n=w<1500?H*.318:H*.321,y=top+H*.631
 txt(g,'3 LODs',w*.061,y,n,'Headline',L)
 for(let x of [.284,.649])dot(g,x*w,top+.51*H,H*.058,'#b995ff')
 txt(g,'Offline editor',w*.469,y,n,'Label',P,'center')
 txt(g,'Blender + GLB',w*.937,y,n,'Label',P,'right')
}
function box(g,im,x,y,w,h){
 const k=Math.max(w/im.width,h/im.height),a=w/k,b=h/k
 g.drawImage(im,(im.width-a)/2,(im.height-b)/2,a,b,x,y,w,h)
}
async function covers(){
 const line=await img('Line')
 for(const [w,h,slug,top,band]of [[1260,1000,'01-Itch-cover',273,108],[1920,1080,'02-Gumroad-cover',207,106]]){
  const [c,g]=body(w,h);grid(g,w,top)
  const z=w/1260
  brand(g,w*.046,top*.265,w<1500?24:25)
  title(g,'Bellwater Grove',w*.042,top*.78,w<1500?130:148,w<1500?w*.658:w*.732)
  fill(g,0,top-3,w,3,I)
  const height=h-top-band
  // Keep all five trees in frame. Extend the studio backdrop only above and below the photo.
  const rh=w*line.height/line.width,y=top+(height-rh)*.5
  g.save();g.beginPath();g.rect(0,top,w,height);g.clip()
  if(y>top){
   g.drawImage(line,0,0,line.width,1,0,top,w,y-top+2)
   g.drawImage(line,0,line.height-2,line.width,2,0,y+rh-2,w,y-top+2)
  }
  g.drawImage(line,0,y,w,rh);g.restore()
  lozenge(g,w*.862,top*.523,w<1500?1.04:1.047)
  stripe(g,w,h,band)
  await send(c,slug)
 }
 const [q,k]=body(1200,1200);grid(k,1200,1200,38)
 brand(k,54,70,25)
 txt(k,'Bellwater',45,214,150,'Headline',I,'left',760);title(k,'Grove',46,342,158,670)
 lozenge(k,988,185,1.22)
 // Three full release thumbnails at the same viewing angle.
 for(let [id,x,y,s] of [[52,226,274,769],[1,-1,505,546],[13,635,477,567]])k.drawImage(await tree(id),x,y,s,s)
 stripe(k,1200,1200,100)
 await send(q,'03-Square')
}
async function atlas(){
 const [c,g]=body(2340,2480,P)
 brand(g,53,75,28);title(g,'The complete grove',45,186,104,1540);label(g,'10 FAMILIES    /    100 TREES',2279,151,31)
 for(let y=0;y<10;y++){
  const v=222+y*222
  fill(g,48,v,2244,2,R)
  txt(g, String(10*y+1).padStart(3,'0')+' – '+String(10*y+10).padStart(3,'0'),50,v+101,23,'Mono',V)
  txt(g,E[y*10].family,48,v+142,30,'Headline',I,'left',198)
  for(let x=0;x<10;x++){
   const n=10*y+x, px=257+x*204
   g.drawImage(await tree(n+1),px+15,v+4,175,175)
   txt(g,E[n].title,px+103,v+201,19,'Label',D,'center',193)
  }
 }
 await sharp(c.toBuffer('image/png')).resize(1660).jpeg({quality:90,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(join(M,'Grove-itch-atlas.jpg'))
}
async function detail(){
 const [c,g]=body(1920,1500,P)
 brand(g,50,59,23);label(g,'BELLWATER GROVE    /    FIELD NOTES',1866,59)
 title(g,'Look between the branches',47,167,91,1670)
 const parts=[[1,'Blossom','Cherry blossom'],[13,'Pippin','Fruit & stems'],[33,'Maple','Folded maple leaves'],[52,'Spruce','Layered needles']]
 for(let [m,[id,slug,str]] of parts.entries()){
  const x=50+(m%2)*921,y=211+(m>>1)*641
  box(g,await img(slug),x,y,899,555)
  txt(g,E[id-1].id,x,y+603,26,'Mono',V)
  txt(g,str,x+86,y+604,33,'Headline',I)
 }
 await send(c,'05-Leaf-studies','detail',1520)
}
async function levels(){
 const [c,g]=body(1920,1514,B)
 brand(g,59,63,26);label(g,'SAME CAMERA    /    TRIANGLES PER TREE',1855,63,26)
 title(g,'Three levels of detail',55,172,96,1430)
 for(let [x,str] of ['Near','Mid','Far'].entries()){
  let start=293+x*534
  fill(g,start,216,504,61,x===0?L:I)
  txt(g,str,start+252,259,34,'Headline',x===0?I:P,'center')
 }
 for(let [m,id] of [13,52,61].entries()){
  const item=E[id-1],top=294+m*401
  if(m)fill(g,52,top-4,1813,2,R)
  txt(g,item.id,54,top+157,27,'Mono',V)
  txt(g,item.title,54,top+201,34,'Headline',I,'left',229)
  txt(g,item.h.toFixed(2)+' m',54,top+252,26,'Mono',D)
  for(let [x,t] of [2,1,0].entries()){
   const mid=545+x*534
   g.drawImage(await img(item.id+'-'+t),mid-175,top,350,350)
   txt(g,item.counts[t].toLocaleString('en-US'),mid,top+373,27,'Mono',I,'center')
  }
 }
 await send(c,'06-LOD-comparison','levels',1470)
}
async function simple(){
 for(let [a,b]of [['Reading-Pool','07-Reading-pool'],['The-book','08-Bench-and-book'],['Palm','09-Date-palm'],['Pine','10-Huangshan-pine']]){
  const dst=join(M,b+'.jpg')
  await sharp(join(src,a+'.png')).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(dst)
  await small(join(src,a+'.png'),a==='Reading-Pool'?'pool':a==='The-book'?'bench':a.toLowerCase())
 }
}
async function editor(){
 for(let [a,slug,smallname]of [['editor','11-Offline-editor','editor'],['comparison','13-Editor-compare','editor-levels']]){
  let p=join(W,'screen',a+'.png')
  fs.copyFileSync(p,join(M,slug+'.png'))
  await small(p,smallname,1420)
 }
}
const tasks={covers,atlas,detail,levels,simple,editor}
;(async()=>{for(const l of process.argv.length>2?process.argv.slice(2):Object.keys(tasks)){await tasks[l]();console.log('Composed',l)}})().catch(e=>{console.error(e);process.exitCode=1})
