// Final art is composed from an actual rendered camera view and vector stationery.
const fs=require('fs'),p=require('path'),sharp=require('sharp')
const {GlobalFonts,createCanvas,loadImage,Path2D}=require('@napi-rs/canvas')
const {token,colors}=require('./engraving.cjs')
const {POST,BW}=process.env
const fnum=n=>String(n).padStart(3,'0'),join=p.join
const sys='/System/Library/Fonts/Supplemental'
GlobalFonts.registerFromPath(join(sys,'Georgia Bold.ttf'),'BwpSerif')
GlobalFonts.registerFromPath(join(sys,'DIN Alternate Bold.ttf'),'BwpNum')
const unit=3
function paperTexture(size){
 const board=createCanvas(size,size),c=board.getContext('2d')
 let seed=22945123
 function noise(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 for(let i=0;i<170000;i++){
   const x=noise()*size,y=noise()*size,r=noise()
   if(x>31*unit&&x<481*unit&&y>31*unit&&y<431*unit)continue
   c.fillStyle=noise()>.56?'rgba(121,71,23,0.078)':'rgba(255,249,220,0.123)'
   c.fillRect(x,y,1+r*5,1+noise()*1.9)
 }
 return board
}
let texture
function draw(c,id,img,mode){
 const series=Math.ceil(id/10)
 const [ink,gold,paper]=colors[series-1]
 const reverse=mode!=='plain'
 const accent=reverse?gold:ink,fg=reverse?paper:ink
 c.save()
 c.scale(unit,unit)
 c.fillStyle=paper;c.fillRect(4,4,504,504)
 function rect(x,y,w,h,fill,lw){
    if(lw){c.strokeStyle=fill;c.lineWidth=lw;c.strokeRect(x,y,w,h)}
    else{c.fillStyle=fill;c.fillRect(x,y,w,h)}
 }
 function line(x1,y1,x2,y2,col,pen){
    c.strokeStyle=col;c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.lineWidth=pen;c.stroke()
 }
 function diamond(x,y,r,col){
   c.save();c.translate(x,y);c.rotate(Math.PI/4);rect(-r/2,-r/2,r,r,col);c.restore()
 }
 function text(s,x,y,sz,font,col,sp=0,align='left'){
   c.fillStyle=col;c.textBaseline='alphabetic';c.textAlign=align;c.font=sz+'px '+font;c.letterSpacing=sp+'px'
   c.fillText(s,x,y);return c.measureText(s).width
 }
 function fit(s,x,y,sz,font,col,wide){
   c.font=sz+'px '+font;c.letterSpacing='0px'
   const base=c.measureText(s).width,space=(wide-base)/(s.length-1)
   let off=x
   for(const letter of s){let adv=text(letter,off,y,sz,font,col);off+=adv+space}
 }
 // Two nested rules sit inside the die cuts. A small lozenge ties each corner.
 rect(22.4,22.4,467.2,467.2,ink,1.65)
 rect(26,26,460,460,ink,2.35)
 rect(28,28,456,456,reverse?ink:paper)
 rect(29,29,454,404,ink)
 c.drawImage(img,31,31,450,400)
 rect(31,31,450,400,ink,1.25)
 if(reverse)rect(31,434.7,450,46,ink)
 line(30,433.8,482,433.8,reverse?gold:ink,1.38)
 for(let x of [25,487])for(let y of [25,487]){diamond(x,y,6.1,ink);diamond(x,y,2.74,paper)}
 token(c,series,55.35,458.75,40.6,fg,accent)
 line(83,441.6,83,475.64,accent,1.29);line(388.7,441.6,388.7,475.64,accent,1.29)
 fit('BELLWATER POST',96.5,468.4,26.25,'BwpSerif',fg,278.4)
 fit(fnum(id),404.5,470.6,34.8,'BwpNum',fg,62.2)
 for(let x of [83,388.7]){diamond(x,458.67,7,reverse?ink:paper);diamond(x,458.67,4.9,accent)}
 if(!texture)texture=paperTexture(512*unit)
 c.drawImage(texture,0,0,512,512)
 // The thin inner edge holds the cut against a warm white inventory page.
 c.strokeStyle='rgba(122,78,36,.42)'
 c.lineWidth=1.98
 c.strokeRect(6,6,500,500)
 punches(c,()=>c.stroke())
 // The alpha silhouette is independent of subject, palette and texture.
 c.restore()
}
function punches(c,paint){
 const r=7.65
 for(let side=0;side<4;side++){
   for(let j=0;j<20;j++){
     let x=6+j*25,y=6
     for(let k=0;k<side;k++){let tmp=x;x=512-y;y=tmp}
     c.beginPath();c.arc(x,y,r,0,Math.PI*2);paint()
   }
 }
}
// Subpixel area coverage, separate from the colour downsample. This avoids
// dark RGB fringes and Lanczos ripples in the transparent scallops.
function cutMask(){
 const mask=Buffer.alloc(512*512)
 const rad=7.65,aa=16
 for(let y=6;y<506;y++) for(let x=6;x<506;x++){
   const dx=Math.min(x-6,505-x),dy=Math.min(y-6,505-y),ix=y*512+x
   if(dx>=8&&dy>=8){mask[ix]=255;continue}
   const xm=x-6-Math.round((x-5.5)/25)*25,ym=y-6-Math.round((y-5.5)/25)*25
   let count=0
   for(let a=0;a<aa;a++)for(let b=0;b<aa;b++){
     const u=(a+.5)/aa,v=(b+.5)/aa
     const xr=Math.min(x+u-6,506-x-u),yr=Math.min(y+v-6,506-y-v)
     if(xr*xr+(ym+v)**2>=rad*rad&&yr*yr+(xm+u)**2>=rad*rad)count++
   }
   mask[ix]=Math.round(count*255/(aa*aa))
 }
 return mask
}
const cuts=cutMask()
async function print(id,mode='final'){
 const n=fnum(id),final=mode==='final'
 let folder=join(BW,'shots'),src=join(folder,n+'.png')
 if(!fs.existsSync(src)&&!final)src=join(BW,'stage',n+'.png')
 if(!fs.existsSync(src))throw Error('Shot not ready '+id)
 const sheet=createCanvas(512*unit,512*unit),c=sheet.getContext('2d')
 const img=await loadImage(src)
 if(final&&img.width<480)throw Error('Resolution not high enough '+n)
 if(Math.abs(img.width/img.height-1.125)>.001)throw Error('Incorrect aperture '+n)
 draw(c,id,img,mode)
 const pixels=await sharp(sheet.toBuffer('image/png')).resize(512,512,{kernel:'lanczos3'}).ensureAlpha().raw().toBuffer()
 for(let p=0;p<cuts.length;p++){
   pixels[p*4+3]=cuts[p]
   if(!cuts[p])pixels[p*4]=pixels[p*4+1]=pixels[p*4+2]=0
 }
 const target=final?join(POST,n+'.webp'):join(BW,'proofs',mode+'-'+n+'.webp')
 const swap=target+'.pending'
 const written=await sharp(pixels,{raw:{width:512,height:512,channels:4}}).webp({quality:95,alphaQuality:100,smartSubsample:true,effort:5}).toFile(swap)
 fs.renameSync(swap,target)
 return written
}
function indices(r){
 return r.flatMap(t=>{let [a,b]=t.split('-').map(Number);return b?Array.from({length:b-a+1},(_,i)=>i+a):[a]})
}
if(require.main===module)(async()=>{for(let i of indices(process.argv.slice(3))){
 let info=await print(i,process.argv[2]);console.log(i,info.size)
}})().catch(e=>{console.error(e);process.exitCode=1})
module.exports={print,fnum,indices,draw,cuts,unit}
