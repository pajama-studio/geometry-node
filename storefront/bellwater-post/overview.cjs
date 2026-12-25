// Studio proof pages, built from the actual numbered game edition.
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const sharp=require('sharp'),fs=require('fs'),path=require('path')
const {token,colors}=require('./engraving.cjs')
const {draw,fnum,unit,cuts}=require('./print.cjs')
const {SF,BW,POST}=process.env
const {join}=path
const {series,index}=JSON.parse(fs.readFileSync(join(BW,'catalogue.json')))
const fdir=join(SF,'shop-cats/build/temp')
for(const [name,src] of Object.entries({
   TownWide:join(fdir,'nunito-950.ttf'),TownSmall:join(fdir,'nunito-820.ttf'),TownMono:join(fdir,'jetbrains-mono-750.ttf'),
   TownCN:'/System/Library/Fonts/Hiragino Sans GB.ttc'
})){
 if(!GlobalFonts.registerFromPath(src,name))throw Error('Missing type for '+name)
}
const ink='#121212',soft='#4e4b55',warm='#f4f3ed',page='#fffef8',shade='#dedbd2',bloom='#6f3db4',leaf='#c4db22'
function inktools(c){
 const rect=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)}
 const text=(s,x,y,size,font='TownSmall',col=ink,align='left',space=0)=>{
   c.fillStyle=col;c.font=size+'px '+font;c.letterSpacing=space+'px';c.textAlign=align;c.textBaseline='alphabetic';c.fillText(s,x,y);return c.measureText(s).width
 }
 const dot=(x,y,r,col,width=0)=>{
   c.beginPath();c.arc(x,y,r,0,2*Math.PI)
   if(width){c.lineWidth=width;c.strokeStyle=col;c.stroke()}else{c.fillStyle=col;c.fill()}
 }
 const line=(x0,y0,x1,y1,col,width)=>{
   c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.lineWidth=width;c.strokeStyle=col;c.stroke()
 }
 const sl=(x,y,r,n,col)=>{c.save();c.translate(x,y);c.rotate(Math.PI*.25);rect(-r*.5,-r*.5,r,r,col);c.restore()}
 return {rect,text,dot,line,sl}
}
function seal(c,x,y){
 const {dot,text}=inktools(c)
 c.save();c.translate(x,y);c.rotate(-.128)
 c.lineCap='round'
 for(let j=-2;j<=2;j++){
   c.beginPath();c.moveTo(-349,16*j)
   for(let m=-349;m<-77;m+=1.5)c.lineTo(m,16*j+6*Math.sin(m*2*Math.PI/127))
   c.lineWidth=3;c.strokeStyle=bloom;c.stroke()
 }
 dot(0,0,86,page);dot(0,0,79,bloom,4);dot(0,0,69,bloom,1.9)
 text('100',0,16,58,'TownWide',bloom,'center',-.6)
 text('STAMPS',0,42,15,'TownMono',bloom,'center',1)
 const p=(x,y,r)=>{c.beginPath();for(let j=0;j<8;j++){
   let t=j*Math.PI/4,l=j%2===0?r:r*.395;c.lineTo(x+l*Math.sin(t),y-l*Math.cos(t))
 }c.closePath();c.fillStyle=bloom;c.fill()}
 p(0,-45,10.5);p(-20,-41,6);p(20,-41,6)
 c.restore()
}
const deck=[]
async function stampImage(n,proof=false){
 const file=join(POST,fnum(n)+'.webp')
 if(!fs.existsSync(file)&&proof){
   const src=join(BW,'stage',fnum(n)+'.png')
   let original=await loadImage(src)
   let flat=createCanvas(512,512),g=flat.getContext('2d');g.save();g.scale(1/unit,1/unit);draw(g,n,original,'draft');g.restore()
   const pixels=g.getImageData(0,0,512,512)
   for(let i=0;i<cuts.length;i++)pixels.data[4*i+3]=cuts[i]
   g.putImageData(pixels,0,0)
   return flat
 }
 return await loadImage(file)
}
async function pageGrid(proof){
 let W=2960,H=2906
 const canvas=createCanvas(W,H),c=canvas.getContext('2d')
 const {rect,text,line,dot,sl}=inktools(c)
 rect(0,0,W,H,warm)
 const start=248,x0=339,pitch=257,dy=259,size=248
 dot(89,67,11,ink);dot(89,67,8.2,leaf)
 text('PAJAMA MINIATURES',116,75,24,'TownMono',ink,'left',1.4)
 let n=text('Bellwater Post',71,184,112,'TownWide',ink,'left',-2.6)
 dot(n+91,174,11.8,bloom)
 line(n+146,110,n+146,184,shade,4)
 text('铃湾百景',n+194,176,62,'TownCN',ink,'left',4)
 text(proof?'COMPOSITION PROOF':'THE COMPLETE COLLECTION',1994,117,23,'TownMono',soft,'center',1.5)
 text('10 SERIES   /   001–100',1994,160,28,'TownMono',ink,'center',.45)
 seal(c,2787,118)
 line(70,224,2890,224,ink,3)
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
 for(let s=0;s<10;s++){
   let y=start+s*dy
   let [cn,en]=series[s],cx=184,[col,gold,ivory]=colors[s],center=y+size*.5
   if(s>0)line(72,y-6,2890,y-6,shade,1.6)
   dot(cx,center-63,37.4,col)
   token(c,s+1,cx,center-62.5,52,ivory,gold)
   text(cn,cx,center+22,36,'TownCN',ink,'center',2)
   let ew=text(en,cx,center+57,27.5,'TownWide',col,'center',-.1)
   if(ew>239)throw Error('Heading exceeds column '+en)
   text(fnum(1+s*10)+' – '+fnum(s*10+10),cx,center+96,21.9,'TownMono',soft,'center',1)
   for(let j=0;j<10;j++){
     let i=10*s+j+1,x=x0+j*pitch
     const img=await stampImage(i,proof)
     // A narrow contact shadow sits on the album. None is baked into the sprites.
     c.save();c.shadowColor='rgba(54,34,14,.19)';c.shadowOffsetY=3;c.shadowOffsetX=.6;c.shadowBlur=3.6
     c.drawImage(img,x,y,size,size)
     c.restore()
   }
 }
 line(70,H-53,2890,H-53,ink,3)
 const dest=proof?join(BW,'proofs/album-check.jpg'):join(POST,'overview.jpg')
 await sharp(canvas.data(),{raw:{width:W,height:H,channels:4}}).jpeg({quality:94,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(dest)
 await sharp(dest).resize(1220).jpeg({quality:94}).toFile(join(BW,'proofs/album-small.jpg'))
 console.log('Overview',dest,W,H)
}
if(require.main===module)pageGrid(process.argv[2]==='study').catch(e=>{console.error(e);process.exitCode=1})
module.exports={inktools,stampImage,series,index,seal}
