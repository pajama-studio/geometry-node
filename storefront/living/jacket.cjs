/* Presentation boards built from render outputs. Source files stay untouched. */
const {product}=require('./arrange.cjs'),fs=require('fs'),path=require('path'),sharp=require('sharp');
const {GlobalFonts,createCanvas,loadImage}=require('@napi-rs/canvas');
const {sheet}=require('./sheet.cjs');
const typeset=fs.existsSync('templates/type')?'templates/type':'../shop-cats/build/temp';
for(let [font,file] of [['Heavy','nunito-950'],['Display','nunito-820'],['Mono','jetbrains-mono-750']])if(!GlobalFonts.registerFromPath(path.resolve(typeset,file+'.ttf'),font))throw Error(file);
const ink='#121212',paper='#f4f3ed',lime='#c4db22',purple='#6f3db4',sea='#14273a',mustard='#ffcf77';
function batch(n){
 let {job,root,manifest:m}=product(n),s=path.resolve('build/shots',n===1?'show':'set'+n),g=path.join(job,'Guide'),l=path.join(root,'Listing/Media'),ui=path.resolve('build/shots/UI'+n);
 for(let p of [g,l])fs.mkdirSync(p,{recursive:true});
 const file=name=>name.startsWith('UI/')?path.join(ui,name.slice(3)+'.png'):path.join(s,name+'.png');
 async function jpeg(source,out,w=1760,q=92){
  let image=typeof source==='string'?file(source):source;
  return sharp(image).resize({width:w,withoutEnlargement:true}).flatten({background:paper}).jpeg({quality:q,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(out)
 }
 const toGuide=(src,name,w=1410,q=87)=>jpeg(src,path.join(g,name+'.jpg'),w,q),toShop=(src,name,w=1980,q=93)=>jpeg(src,path.join(l,name+'.jpg'),w,q);
 return {n,s,l,g,file,root,job,m,toGuide,toShop,jpeg}
}
function board(w,h,bg=paper){
 let c=createCanvas(w,h),ctx=c.getContext('2d');ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
 function fill(x,y,width,height,col,r){
  ctx.fillStyle=col;if(!r){ctx.fillRect(x,y,width,height);return}
  ctx.beginPath();ctx.roundRect(x,y,width,height,r);ctx.fill()
 }
 fill(0,0,w,h,bg);
 function dot(x,y,r,c){ctx.beginPath();ctx.arc(x,y,r,0,2*Math.PI);ctx.fillStyle=c;ctx.fill()}
 function words(t,x,y,size,col=ink,style='Heavy',align='left',max=w){
  ctx.fillStyle=col;ctx.textAlign=align;ctx.textBaseline='alphabetic';ctx.font=size+'px '+style;
  let wid=ctx.measureText(t).width;if(wid>max){size*=max/wid;ctx.font=size+'px '+style;wid=ctx.measureText(t).width}
  ctx.fillText(t,x,y);return wid
 }
 async function image(item,x,y,ww,hh,f='cover',zoom=1){
  const pic=await loadImage(item);
  const scale=(f==='cover'?Math.max(ww/pic.width,hh/pic.height):Math.min(ww/pic.width,hh/pic.height))*zoom;
  const ax=pic.width*scale,ay=pic.height*scale;
  ctx.save();ctx.beginPath();ctx.rect(x,y,ww,hh);ctx.clip();
  ctx.drawImage(pic,x+(ww-ax)/2,y+(hh-ay)/2,ax,ay);ctx.restore()
 }
 return {c,ctx,w,h,fill,dot,words,image,data:()=>c.toBuffer('image/png')}
}
async function row(p,names,labels,w=1660,r=1,style=ink){
 const nx=names.length,gap=4,tw=Math.floor((w-(nx-1)*gap)/nx),h=Math.round(tw*r);
 let {words,image,data}=board(w,h+68,style);
 for(let i=0;i<nx;i++){
  let x=i*(tw+gap);await image(p.file(names[i]),x,0,tw,h);
  words(labels[i],x+tw/2,h+45,27,paper,'Display','center',tw*.89)
 }
 return data()
}
async function guide1(p){
 const {toGuide,toShop}=p;
 await toGuide('UI/03-Night-shift','Editor',1420,94);
 await toGuide('late','Arrangements');
 await toGuide('native','Library');
 for(let [name,stems,titles,tag] of [
  ['Section',['side','cut','back'],['Profile','Front hidden','Rear'],'07-Section'],
  ['Light',['noon','night'],['Daylight','After dark'],'08-Same-camera'],
  ['Detail',['level0','level1','level2'],['Near  /  25,236 tris','Mid  /  6,926 tris','Far  /  2,660 tris'],'09-Level-of-detail']]){
  if(name==='Detail')titles=Object.values(p.m.items[0].files).map((f,l)=>['Near','Mid','Far'][l]+'  /  '+f.triangles.toLocaleString('en-US')+' tris');
  let frame=await row(p,stems,titles);
  await toGuide(frame,name);await toShop(frame,tag);
 }
}
function gleam(b,x,y,r,col){
 const {ctx}=b;ctx.beginPath();
 for(let i=0;i<8;i++){
  let a=Math.PI/4*i,v=r*(i%2?.32:1);
  ctx.lineTo(x+Math.cos(a)*v*.84,y+Math.sin(a)*v)
 }
 ctx.closePath();ctx.fillStyle=col;ctx.fill()
}
async function covers1(p){
 for(let [w,h,tag] of [[1260,1000,'01-Itch-cover'],[1680,945,'02-Gumroad-cover'],[1000,1000,'03-Square']]){
  let b=board(w,h,sea),{words,fill,dot,image,data}=b;
  if(w===1260){
   await image(p.file('quay'),0,160,w,840);
   let wd=words('After Dark',31,123,123,paper,'Heavy','left',653);
   dot(99+wd,75,40,mustard);dot(114+wd,60,37,sea);
   gleam(b,wd+147,83,12,paper);gleam(b,wd+172,53,7,mustard);
   words('100',1228,101,94,mustard,'Heavy','right');
   words('ANIMATED 3D WINDOWS',1224,136,25,paper,'Mono','right');
   fill(0,155,w,5,mustard)
  }else if(w===1680){
   await image(p.file('quay'),409,0,1271,945,'contain',1);
   dot(84,109,46,mustard);dot(103,95,44,sea);gleam(b,149,109,16,paper);gleam(b,191,68,9,mustard);
   words('PAJAMA MINIATURES',35,224,24,paper,'Mono');
   words('After',25,371,136,paper,'Heavy');words('Dark',25,491,136,paper,'Heavy');
   words('100 animated',36,606,48,mustard,'Heavy','left',348);words('3D windows',36,660,48,mustard);
   fill(38,739,320,2,'#8294a7');
   words('Offline wall editor',36,807,32,paper,'Display');
   words('Blender  +  GLB',36,860,32,paper,'Display')
  }else{
   await image(p.file('cat'),0,228,w,772);
   words('After Dark',31,140,136,paper,'Heavy');
   words('100 ANIMATED 3D WINDOWS',40,198,33,mustard,'Mono');
   dot(885,114,65,mustard);dot(914,96,62,sea);gleam(b,955,119,18,paper);gleam(b,976,75,9,mustard);
   fill(0,223,w,5,mustard);
  }
  await p.toShop(data(),tag)
 }
}
async function photos1(p){
 await covers1(p);
 for(let [name,title] of Object.entries({quay:'04-At-twilight',late:'05-Twelve-rooms',cat:'06-Not-the-vase','UI/03-Night-shift':'10-Wall-editor',native:'11-Blender-library',baker:'12-First-tray',flowers:'13-The-conservatory',day:'14-Day-shift','UI/04-Cutaway':'15-Cutaway-viewer'}))await p.toShop(name,title);
 await sheet(path.join(p.l,'16-All-100.jpg'),p.m.items.map(it=>path.resolve('build/shots/window',String(it.id).padStart(3,'0')+'.png')),10,216,216,3,sea);
 const pics=['story1','story11','story34','story38','story5','story62','story70','story81','story93'];
 await sheet(path.join(p.l,'17-Nine-stories.jpg'),pics.map(p.file),3,638,518,5,sea);
}
module.exports={board,batch,row,gleam,sheet,paper,ink,purple,lime,sea,mustard};
if(require.main===module)(async()=>{
 let p=batch(Number(process.argv[2])),mode=process.argv[3]||'all';
 if(p.n===1){
  if(['guide','all'].includes(mode))await guide1(p);
  if(['shop','all'].includes(mode))await photos1(p);
  if(mode==='covers')await covers1(p)
 }else await require('./jacket'+p.n+'.cjs')(p,mode)
})().catch(e=>{console.error(e);process.exitCode=1})

