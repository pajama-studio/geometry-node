// Typeset shop images and plates using real Blender photography.
const {createCanvas,GlobalFonts,loadImage}=require('@napi-rs/canvas')
const fs=require('fs'),p=require('path'),sharp=require('sharp')
const join=p.join,read=f=>fs.readFileSync(f),json=f=>JSON.parse(read(f))
const {W,SG,ST}=process.env
const mkdir=d=>fs.mkdirSync(d,{recursive:true})
const M=join(SG,'Media','Boards')
mkdir(M)
const edit=join(ST,'edit')
mkdir(edit)
for(const [n,file]of [['Fat','nunito-950'],['Body','nunito-820'],['Mono','jetbrains-mono-750']])GlobalFonts.registerFromPath(join(W,'temp',file+'.ttf'),n)
const ink='#121212',paper='#f4f3ed',cream='#fffef8',lime='#c4db22',plum='#6f3db4',dust='#4e4b55'
function plate(w,h,bg=paper,grid=0){
 const canvas=createCanvas(w,h),c=canvas.getContext('2d')
 function box(x,y,a,b,r=0,fill=paper,edge=null,lw=1){
    c.beginPath();c.roundRect(x,y,a,b,r);if(fill){c.fillStyle=fill;c.fill()}
    if(edge){c.strokeStyle=edge;c.lineWidth=lw;c.stroke()}
 }
 function rule(x,y,x1,y1,col=ink,width=1){
    c.beginPath();c.moveTo(x,y);c.lineTo(x1,y1);c.lineWidth=width;c.strokeStyle=col;c.stroke()
 }
 function txt(str,x,y,size,fam='Fat',color=ink,align='left',ls=0){
   c.textBaseline='alphabetic';c.textAlign=align;c.font=size+'px '+fam;c.letterSpacing=ls+'px'
   c.fillStyle=color;c.fillText(str,x,y)
   return c.measureText(str).width
 }
 function head(str,x,y,size){
    const w=txt(str,x,y,size,'Fat',ink,'left',-size*.044)
    txt('.',x+w+.004*size,y,size,'Fat',plum)
 }
 function dot(x,y,r,color=plum){
   c.fillStyle=color;c.beginPath();c.arc(x,y,r,0,2*Math.PI);c.fill()
 }
 async function mark(x,y,s){
   const svg=await sharp('studio/mark.svg',{density:780}).resize(Math.ceil(s*1.67)).png().toBuffer()
   let im=await loadImage(svg)
   c.drawImage(im,x,y-s*.7,s,s)
   txt('PAJAMA MINIATURES',x+s*1.22,y,s*.494,'Mono',ink,'left',s*.032)
 }
 async function jpg(name,q=95){
    const file=join(M,name+'.jpg')
    await sharp(canvas.toBuffer('image/png')).jpeg({quality:q,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(file)
    console.log(name,w,h)
    return file
 }
 function png(name){fs.writeFileSync(join(edit,name+'.png'),canvas.toBuffer('image/png'))}
 async function image(file,x,y,a,b,fit='contain',r=0){
   const im=await loadImage(file),z=(fit==='cover'?Math.max:Math.min)(a/im.width,b/im.height)
   const X=im.width*z,Y=im.height*z
   c.save()
   c.beginPath();c.roundRect(x,y,a,b,r);c.clip();c.drawImage(im,x+(a-X)/2,y+(b-Y)/2,X,Y);c.restore()
 }
 if(bg)box(0,0,w,h,0,bg)
 if(grid>0){
  for(let i=grid/2;i<w;i+=grid)rule(i,0,i,h,'rgba(18,18,18,.038)',Math.max(1,w/1480))
  for(let i=grid/2;i<h;i+=grid)rule(0,i,w,i,'rgba(18,18,18,.038)',Math.max(1,w/1480))
 }
 return {canvas,c,box,rule,txt,head,dot,mark,jpg,png,image}
}

const rows=require('./stories.json'),{shots}=require('./story_exports.cjs')
const shot=k=>join(SG,'Media','Stills',shots.find(([src,stem])=>stem.startsWith(k))[1]+'.jpg')
const aspect=async file=>{let {width,height}=await sharp(file).metadata();return width/height}
const note='The cats and their actions come from Shop Cats. Extra sets and prop motion were staged for these pictures.'
const pairs=['bc','cb','cb','cb','bc','cb','bc']
async function summary(){
 const w=3200,left=60,gap=22
 const slices=[rows.slice(0,3),rows.slice(3)]
 let y=195
 const blocks=[]
 for(let line of slices){
   let a=await Promise.all(line.map(q=>aspect(shot(q.id+'a')))),h=(w-2*left-(a.length-1)*gap)/a.reduce((x,y)=>x+y,0),x=left
   line.forEach((q,i)=>{blocks.push({q,x,y,h,w:a[i]*h});x+=a[i]*h+gap})
   y+=h+118
 }
 const h=Math.ceil(y+62),{box,head,dot,txt,rule,mark,jpg,image}=plate(w,h)
 head('A day with Shop Cats',left-3,140,126)
 await mark(w-710,98,62)
 for(const b of blocks){
   await image(shot(b.q.id+'a'),b.x,b.y,b.w,b.h,'contain',12)
   let x=b.x+3,y=b.y+b.h+67
   x+=txt(b.q.time,x,y,33,'Mono',plum)+28
   let sz=Math.min(45,(b.x+b.w-x)/(.497*b.q.short.length))
   const n=txt(b.q.short,x,y+1,sz,'Fat',ink,'left',-sz*.031)
   if(x+n>b.x+b.w)throw Error('overflow '+b.q.short+' by '+(x+n-b.x-b.w))
 }
 rule(left,y-17,w-left,y-17,ink,2)
 txt(note,left,y+33,31,'Body',dust)
 txt('11 CATS   /   7 MOMENTS',w-left,y+33,28,'Mono',ink,'right')
 return jpg('00-A-Day-with-Shop-Cats',94)
}
async function triptych(i){
 const row=rows[i],w=2460,left=49,gap=17
 const files=['a',...pairs[i]].map(v=>shot(row.id+v))
 const [m,a,b]=await Promise.all(files.map(aspect))
 const amount=w-left*2-gap,r=1/a+1/b
 const R=(amount-gap*m)/(m*r+1),L=amount-R,H=L/m,top=182
 const y=Math.round(top+H)
 const {box,head,txt,dot,rule,mark,image,jpg}=plate(w,y+216)
 head(row.title,left-4,127,108)
 txt('SHOP CATS',w-left,78,34,'Mono',plum,'right',2)
 txt(row.id+' / 07',w-left,126,31,'Mono',ink,'right',2)
 await image(files[0],left,top,L,H,'contain',11)
 await image(files[1],left+L+gap,top,R,R/a,'contain',11)
 await image(files[2],left+L+gap,top+R/a+gap,R,R/b,'contain',11)
 let x=left
 let edge=txt(row.time,x,y+90,39,'Mono',plum,'left')+x+39
 const n=txt(row.phrase,edge,y+92,49,'Fat',ink,'left',-1.16)
 if(edge+n>w-left-4)throw Error('text too long for '+row.scene)
 rule(left,y+135,w-left,y+135,ink,1.7)
 await mark(left,y+184,38)
 txt(note,w-left,y+185,24,'Body',dust,'right')
 return jpg(row.id+'-'+row.scene,94)
}
if(require.main===module)(async()=>{
 if(process.argv.length===2||process.argv.includes('overview'))await summary()
 if(process.argv.length===2||process.argv.includes('detail'))for(let i in rows)await triptych(i)
})().catch(e=>{console.error(e);process.exitCode=1})
module.exports={plate,ink,paper,cream,lime,plum,dust,edit,rows,aspect,shot,join,note}

