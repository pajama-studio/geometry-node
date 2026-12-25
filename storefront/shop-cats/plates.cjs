// Typeset shop images and plates using real Blender photography.
const {createCanvas,GlobalFonts,loadImage}=require('@napi-rs/canvas')
const fs=require('fs'),p=require('path'),sharp=require('sharp')
const join=p.join,read=f=>fs.readFileSync(f),json=f=>JSON.parse(read(f))
const {W,K,F,M,V}=process.env
const mkdir=d=>fs.mkdirSync(d,{recursive:true})
const out=join(K,'Guide'),small=join(F,'Guide')
for(const d of [M,out,small,join(W,'plates')])mkdir(d)
for(const [n,file]of [['Fat','nunito-950'],['Body','nunito-820'],['Mono','jetbrains-mono-750']])GlobalFonts.registerFromPath(join(W,'temp',file+'.ttf'),n)
const ink='#121212',paper='#f4f3ed',cream='#fffef8',lime='#c4db22',plum='#6f3db4',dust='#4e4b55'
const items=json(join(W,'props.json'))
const fmt=i=>String(i).padStart(3,'0')
const cats=Array.from({length:100},(_,i)=>json(join(W,'meta',fmt(i+1)+'.json')))
const moves=['Double take','Window watch','Counter walk','Arrive','Take a seat','Sitting','Back to work','Make biscuits','Ear to the door','Morning bow','Box inspection','Paper chase']
const scenes=['Double-Take','If-It-Fits','Side-A','Special-Delivery','Make-Biscuits']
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
    await sharp(canvas.toBuffer('image/png')).jpeg({quality:q,chromaSubsampling:'4:4:4'}).toFile(file)
    console.log(name,w,h)
    return file
 }
 function png(name){fs.writeFileSync(join(W,'plates',name+'.png'),canvas.toBuffer('image/png'))}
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
async function cover(w,h,kind,name){
 const wide=kind==='wide',square=kind==='square'
 const {c,box,txt,mark,head,dot,jpg,png}=plate(w,h,paper,w*.034)
 const left=.054*w,y=wide?.225*h:square?.219*h:.243*h
 const label=wide?.029*w:.042*w
 await mark(left,.081*h,label)
 head('Shop Cats',left-.006*w,y,w*(wide?.105:square?.136:.138))
 const r=wide?.012*w:.016*w,A=(wide?.244:.19)*w,B=wide?.085*w:.161*w
 c.save();c.translate(w*.942-A/2,wide?.151*h:square?.137*h:.149*h);c.rotate(-.064)
 box(-A/2+.003*w,-B/2+.004*w,A,B,r,ink,ink,.003*w)
 box(-A/2,-B/2,A,B,r,lime,ink,.003*w)
 if(wide){
   txt('100',-.046*w,.023*w,.063*w,'Fat',ink,'center',-.003*w)
   txt('RIGGED',.058*w,-.003*w,.0177*w,'Mono',ink,'center')
   txt('CATS',.058*w,.022*w,.0177*w,'Mono',ink,'center')
 }else{
   txt('100',-.002*w,.021*w,.094*w,'Fat',ink,'center',-.005*w)
   txt('RIGGED CATS',0,.055*w,.0201*w,'Mono',ink,'center',.00058*w)
 }
 c.restore()
 const path=join(W,'posters','final-'+(wide?'6':'5')+'.png')
 // Matte control for the shadows on the graphic background. Opaque geometry is unmodified.
 const {data,info}=await sharp(path).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 for(let off=3;off<data.length;off+=4){
    const a=data[off]/255
    if(a<.992)data[off]=Math.floor(data[off]*(.38+.62*a*a*a*a*a))
 }
 const portrait=await sharp(data,{raw:info}).png().toBuffer()
 if(!wide)await guide(portrait,out,'Cast',1630)
 const image=await loadImage(portrait)
 const a=w*(wide?1.027:square?1.139:1.101),b=a*image.height/image.width
 const cy=h*(wide?.568:square?.552:.573)
 c.drawImage(image,(w-a)/2,cy-b/2,a,b)
 const bar=Math.round(h*(square?.099:.093))
 box(0,h-bar,w,bar,0,ink)
 const sz=(square?.025:wide?.0185:.0235)*w
 const line=h-bar/2+.34*sz
 txt('12 actions',left,line,sz,'Fat',lime)
 txt('Offline editor',.45*w,line,sz,'Body',cream,'center')
 txt('Blender  /  GLB  /  FBX',w-left,line,sz*.94,'Body',cream,'right')
 dot((wide?.252:.26)*w,h-bar/2,w*.0059,'#a678e6');dot((wide?.648:.622)*w,h-bar/2,w*.0059,'#a678e6')
 if(wide)png('end')
 await jpg(name,97)
}
async function guide(src,base,filename,width=1390){await sharp(src).resize({width,withoutEnlargement:true}).webp({quality:90,smartSubsample:true}).toFile(join(base,filename+'.webp'))}
async function cast(){
 const width=3050,height=3630,gap=13,left=95,cell=(width-2*left-9*gap)/10
 const {box,mark,txt,head,jpg,image,rule}=plate(width,height)
 head('Meet the whole cast',left,160,136);await mark(2210,125,74)
 for(let i=0;i<cats.length;i++){
  const cat=cats[i],x=left+(cell+gap)*(i%10),y=235+Math.floor(i/10)*327
  await image(join(W,'thumbs',cat.id+'.png'),x,y,cell,cell,'contain',18)
  txt(cat.id,x+7,y+cell+36,24,'Mono',plum)
  txt(cat.name,x+cell-5,y+cell+36,30,'Fat',ink,'right',-.75)
 }
 rule(left,height-106,width-left,height-106,ink,2)
 txt('10 coat families   /   10 builds in each family   /   100 individual cats',left,height-41,37,'Body')
 txt('SHOP CATS     •     01 — 100',width-left,height-44,33,'Mono',plum,'right')
 await jpg('04-All-100-cats',93)
}
async function motion(){
 const width=2130,height=1680
 const {box,mark,txt,head,jpg,image}=plate(width,height)
 head('Pip in motion',80,136,118);await mark(1518,97,54)
 for(let i=0;i<12;i++){
  const x=80+497*(i%4),y=198+Math.floor(i/4)*474
  box(x,y,477,452,26,cream)
  await image(join(W,'moves',String(i).padStart(2,'0')+'.png'),x+10,y+8,457,371)
  txt(String(i+1).padStart(2,'0'),x+30,y+417,27,'Mono',plum)
  txt(moves[i],x+242,y+417,35,'Fat',ink,'center',-.6)
 }
 const src=await jpg('05-12-actions')
 for(const dir of [out,small])await guide(src,dir,'Pip-in-motion',1540)
}
async function fittings(){
 const w=2870,h=2034
 const {box,mark,txt,head,jpg,image}=plate(w,h)
 head('32 little props',80,149,124);await mark(w-660,110,58)
 for(let i=0;i<32;i++){
  const k=items[i],x=80+341*(i%8),y=219+Math.floor(i/8)*435
  await image(join(W,'art','lib-'+k.name+'.png'),x,y,326,330,'cover',20)
  txt(k.name.replaceAll('-',' '),x+163,y+375,30,'Fat',ink,'center',-.7)
 }
 const src=await jpg('06-32-props')
 await guide(src,out,'Fittings',1780)
}
async function scenesAndTools(){
 const caps=[56,76,25,39,29]
 for(const [i,n] of scenes.entries()){
   const src=join(W,'high',n,fmt(caps[i])+'.png')
   await sharp(src).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(join(M,String(7+i).padStart(2,'0')+'-'+n+'.jpg'))
   await guide(src,out,n,1380)
 }
 for(const [i,key] of ['Colour','Shape','Moves','Pick'].entries()){
   const src=join(W,'screens','Shop-Cats-'+key+'.jpg')
   fs.copyFileSync(src,join(M,(i+12)+'-Studio-'+key+'.jpg'))
   await guide(src,out,'Studio-'+key,1500)
 }
 for(const [i,j] of [36,94].entries()){
   const f=join(W,'high','Double-Take',fmt(j)+'.png')
   await sharp(f).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(join(M,(i+16)+'-Mug-'+j+'.jpg'))
 }
 const first=join(W,'moves','00.png')
 await guide(first,small,'Pip',560)
 for(const b of [out,small])await guide(join(W,'study','browser-cup-0-56.png'),b,'Exported',900)
 await guide(join(W,'study','default-cup-0-36.png'),small,'Paw',980)
}
module.exports={plate,guide,ink,paper,cream,lime,plum,dust,items,cats,moves,scenes,fmt}
if(require.main===module)(async()=>{
 const all=process.argv.slice(2)
 if(!all.length||all.includes('cover')){
  await cover(1260,1000,'itch','01-Shop-Cats-itch')
  await cover(2240,1260,'wide','02-Shop-Cats-wide')
  await cover(1260,1260,'square','03-Shop-Cats-square')
 }
 if(!all.length||all.includes('other')){await motion();await cast();await fittings();await scenesAndTools()}
})().catch(e=>{console.error(e);process.exitCode=1})
