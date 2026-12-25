// Print covers and gallery plates with real stills and files from the store extraction.
const path=require('path'),fs=require('fs'),sharp=require('sharp'),{createCanvas,GlobalFonts,loadImage}=require(process.env.PAW_CANVAS||path.resolve('build/shops/typeset/node_modules/@napi-rs/canvas'))
const fonts=process.env.COVERFONTS||'../shop-cats/build/temp'
for(const [font,alias] of [['nunito-950','Headline'],['nunito-820','Label'],['jetbrains-mono-750','Mono']])if(!GlobalFonts.registerFromPath(path.join(fonts,font+'.ttf'),alias))throw Error(font)
const folder=path.join(process.env.OLD,'016-Paw-Island','Listing','Media')
const W='build/shops',D=W+'/lamp',proof=W+'/gallery',P=fs.readFileSync(W+'/unpack.txt','utf8').trim()
const rows=JSON.parse(fs.readFileSync(P+'/index.json'))
const B='#f4f3ed',PAPER='#fffef8',I='#121212',L='#c4db22',V='#6f3db4',DARK='#4e4b55',RULE='#dedbd2'
function fill(g,x,y,w,h,c){g.fillStyle=c;g.fillRect(x,y,w,h)}
function dot(g,x,y,r,c,o){g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fillStyle=c;g.fill();if(o){g.strokeStyle=I;g.lineWidth=o;g.stroke()}}
function txt(q,t,x,y,size,f='Label',c=I,align='left',w=1e4){
 q.font=size+'px '+f;q.fillStyle=c;q.textAlign=align;q.textBaseline='alphabetic'
 const n=q.measureText(t).width
 if(n>w){size*=w/n;q.font=size+'px '+f}
 q.fillText(t,x,y)
 return q.measureText(t).width
}
function brand(g,x,y,t){dot(g,x+t*.43,y-t*.37,t*.35,L,t*.107);txt(g,'PAJAMA MINIATURES',x+t*1.35,y,t,'Mono')}
function grid(g,w,h,s=40){
 for(let i=s;i<=w;i+=s)fill(g,i,0,1,h,'#e9e7df')
 for(let j=s;j<=h;j+=s)fill(g,0,j,w,1,'#e9e7df')
}
function canvas(w,h){
 let c=createCanvas(w,h),g=c.getContext('2d')
 fill(g,0,0,w,h,B);g.imageSmoothingQuality='high';return [c,g]
}
function tile(g,x,y,scale){
 g.save();g.translate(x,y);g.rotate(-.067);g.scale(scale,scale)
 for(const [a,b,c]of [[-116,-81,I],[-120,-90,L]]){
  g.beginPath();g.roundRect(a,b,240,180,20);g.fillStyle=c;g.fill();g.strokeStyle=I;g.lineWidth=5;g.stroke()
 }
 txt(g,'100',-3,24,126,'Headline',I,'center',205)
 txt(g,'MODELS',1,65,29,'Mono',I,'center')
 g.restore()
}
async function save(c,slug,quality=94){
 const dest=path.join(folder,slug+'.jpg')
 await sharp(c.toBuffer('image/png')).jpeg({quality,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(dest)
 await sharp(dest).resize(slug.startsWith('04')?600:425).png().toFile(D+'/'+slug+'.png')
 console.log(slug,c.width,c.height,fs.statSync(dest).size)
}
function title(g,t,x,y,k,limit,c=I){let n=txt(g,t,x,y,k,'Headline',c,'left',limit);txt(g,'.',x+n,y,k,'Headline',V)}
async function cover(img,w,h,name,header,footer,ratio){
 const [c,g]=canvas(w,h);grid(g,w,header,Math.round(w/32))
 const sx=w/1260,sy=header/240,x=.052*w
 brand(g,x,.18*header,22*Math.min(sx,sy))
 title(g,'Paw Island',x*.88,header*.688,Math.min(171*sy,165*sx),w*.635)
 const tagline='Animated 3D cat props'
 txt(g,tagline,x,.904*header,Math.min(44*sy,51*sx),'Label',DARK,'left',w*.68)
 tile(g,.846*w,header*.481,Math.min(.97*sy,1.03*sx))
 const f=h-footer-header,iw=w*ratio,ih=iw/img.width*img.height
 if(ih+1<f)throw Error('plate short')
 g.save();g.beginPath();g.rect(0,header,w,f);g.clip();g.drawImage(img,(w-iw)*.5,header+(f-ih)*.5,iw,ih);g.restore()
 fill(g,0,header,w,2,I);fill(g,0,h-footer,w,footer,I)
 const sc=Math.min(footer*.38,w*.0254)
 const labels=[['Blender + GLB',.185],['Full + Lite',.5],['Offline catalogue',.815]]
 for(const [s,xx]of labels)txt(g,s,xx*w,h-footer*.5+sc*.35,sc,'Label',PAPER,'center',w*.291)
 for(const xx of [.35,.65])dot(g,w*xx,h-footer*.50,sc*.204,L)
 await save(c,name)
}
async function inventory(){
 const w=1980,h=2100,[c,g]=canvas(w,h)
 grid(g,w,135,42)
 title(g,'All 100 props',50,100,89,1050)
 txt(g,'PAW ISLAND   /   001 – 100',w-49,85,31,'Mono',V,'right')
 let i=0
 for(const row of rows){
   const pic=await loadImage(await sharp(path.join(P,row.preview)).resize(183).png().toBuffer())
   const x=44+(i%10)*190,y=140+Math.floor(i/10)*190
   g.drawImage(pic,x,y,183,183)
   fill(g,x,y,44,24,PAPER);txt(g,String(row.id).padStart(3,'0'),x+3,y+18,17,'Mono',I)
   i++
 }
 txt(g,'PAJAMA MINIATURES',45,h-22,22,'Mono')
 txt(g,'One action per prop   /   Full and Lite models',w-45,h-22,24,'Label',DARK,'right')
 await save(c,'04-All-100',90)
}
async function actions(){
 const [c,g]=canvas(1728,1180);grid(g,1728,1180,44)
 brand(g,49,57,23)
 title(g,'Slide, swing, relatch',41,174,106,1460)
 txt(g,'008    /    HERRING LATCH',1682,58,25,'Mono',V,'right')
 for(let [j,id] of [0,8,20].entries()){
  const img=await loadImage(D+'/Loop008/f'+String(id).padStart(3,'0')+'.png')
  const x=45+j*550;g.drawImage(img,x,211,538,420)
  const cap=['1     Bolt in place','2     Slide to unlock','3     Swing clear'][j]
  txt(g,cap,x+3,688,35,'Label')
 }
 fill(g,45,735,1638,2,I)
 let pic=await loadImage(W+'/catalogue/Herring.png')
 const factor=Math.min(864/pic.width,360/pic.height)
 g.drawImage(pic,443-pic.width*factor*.5,775,pic.width*factor,pic.height*factor)
 const x=869
 txt(g,'TRY IT   /   008',x,827,26,'Mono',V)
 txt(g,'Choose the motion',x,912,63,'Headline')
 txt(g,'Play FishLatchDemo in the GLB,',x,978,37)
 txt(g,'or use the Open control in Blender',x,1031,37)
 txt(g,'to set the gate just where you need it.',x,1084,37)
 await save(c,'05-Herring-Latch')
}
async function main(){
 fs.mkdirSync(folder,{recursive:true})
 let img=await loadImage(D+'/FinalF.png'),wide=await loadImage(D+'/FinalG.png')
 await cover(img,1260,1000,'01-Itch-cover',258,91,1.04)
 await cover(wide,1920,1080,'02-Gumroad-cover',244,85,1.015)
 await cover(img,1200,1200,'03-Square',391,131,1.115)
 await inventory();await actions()
 let real=await loadImage(W+'/catalogue/Catalogue.png'),[c,g]=canvas(real.width,real.height)
 g.drawImage(real,0,0);await save(c,'06-Offline-catalogue',93)
}
main().catch(e=>{console.error(e);process.exitCode=1})
