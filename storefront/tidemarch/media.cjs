/* Render plates from the release photography and the catalogued assets. */
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');
const {join}=require('path'),fs=require('fs'),sharp=require('sharp');
const W=process.env.W||'build',K=join(process.env.H,'Tidemarch'),M=join(process.env.H,'Listing/Media');
const F=process.env.COVERFONTS||'../shop-cats/build/temp';
for(const [file,label] of [['nunito-950','Head'],['nunito-820','Body'],['jetbrains-mono-750','Type']]){
 if(!GlobalFonts.registerFromPath(join(F,file+'.ttf'),label))throw Error('Missing font '+label)
}
const theme={ink:'#121212',paper:'#fffef8',base:'#f4f3ed',line:'#dedbd2',lime:'#c4db22',purple:'#6f3db4',quiet:'#4e4b55'};
const {ink,paper,base,line,lime,purple,quiet}=theme;
const pic=k=>join(W,'photos',k+'.png');
async function save(img,slug,width,quality=94){
 const out=join(M,slug+'.jpg');let p=sharp(img.toBuffer('image/png'));
 if(width)p=p.resize({width});await p.jpeg({quality,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(out)
}
function text(c,t,x,y,size,type='Body',color=ink,align='left',width=1e4){
 c.font=size+'px '+type;c.fillStyle=color;c.textAlign=align;c.textBaseline='alphabetic';
 const w=c.measureText(t).width;if(w>width){size=size*width/w;c.font=size+'px '+type}
 c.fillText(t,x,y);return c.measureText(t).width
}
function rect(c,x,y,w,h,r,fill,stroke='',px=2){
 c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=fill;c.fill();if(stroke){c.strokeStyle=stroke;c.lineWidth=px;c.stroke()}
}
function dot(c,x,y,r,color,stroke){
 c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fillStyle=color;c.fill();if(stroke){c.strokeStyle=ink;c.lineWidth=r*.22;c.stroke()}
}
function studio(c,x,y,z=1){
 dot(c,x+9*z,y-8.5*z,9.5*z,lime,true);text(c,'PAJAMA MINIATURES',x+30*z,y,22*z,'Type')
}
function brand(c,x,y,size,width){
 const dx=text(c,'Tidemarch',x,y,size,'Head',ink,'left',width);
 dot(c,x+dx+size*.078,y-size*.077,size*.072,purple)
}
function badge(c,x,y,k=1){
 c.save();c.translate(x,y);c.rotate(-.062);c.scale(k,k);
 rect(c,-123,-85,254,178,19,ink);rect(c,-128,-91,251,176,18,lime,ink,4);
 text(c,'100',-3,18,121,'Head',ink,'center',216);
 text(c,'MODULAR PARTS',-3,58,24,'Type',ink,'center',204);c.restore()
}
function empty(w,h,color=base){const page=createCanvas(w,h),c=page.getContext('2d');c.fillStyle=color;c.fillRect(0,0,w,h);return [page,c]}
async function covers(){
 for(const [key,slug,resize] of [['cover','01-Itch-cover',1260],['wide','02-Gumroad-cover',1920],['square','03-Square',1200]]){
  const image=await loadImage(pic(key));const [page,c]=empty(image.width,image.height);c.drawImage(image,0,0);
  if(key==='cover'){
   studio(c,61,56,.92);brand(c,54,188,148,804);badge(c,1315,135,1.03);
   text(c,'A walking lighthouse city',64,245,40,'Body');
  }else if(key==='square'){
   studio(c,57,66,1);brand(c,50,214,157,850);badge(c,1168,157,1.012);
   text(c,'A walking lighthouse city',60,278,45);
   text(c,'BLENDER   /   GLB   /   OFFLINE WORKTABLE',680,1304,24,'Type',ink,'center');
  }else{
   studio(c,68,143,1.1);brand(c,60,391,120,603);
   text(c,'A walking lighthouse city',67,464,45,'Body',ink,'left',594);
   rect(c,70,558,389,69,11,ink);rect(c,66,554,389,69,11,lime,ink,3);
   text(c,'100 MODULAR PARTS',260,598,28,'Type',ink,'center');
   text(c,'Four beacons, six moving legs',68,742,33);
   text(c,'and a town above the tide.',68,790,33);
   text(c,'BLENDER   /   GLB   /   OFFLINE WORKTABLE',68,986,22,'Type')
  }
  await save(page,slug,resize,96)
 }
}
function header(c,w,label,caption){
 studio(c,46,49,.84);text(c,label,42,131,70,'Head',ink,'left',w*.62);
 text(c,caption,w-42,125,23,'Type',quiet,'right',w*.36)
}
async function shelf(){
 const parts=JSON.parse(fs.readFileSync(join(K,'Parts.json')));
 const width=2500,cell=206,left=340;
 const [page,c]=empty(width,2350);header(c,width,'100 parts. Ten families.','Individual scales  /  All GLB + Blender');
 for(let j=0;j<10;j++){
  const y=168+j*215;
  rect(c,40,y,width-80,206,16,paper);
  text(c,parts[j*10].group,64,y+99,36,'Head',ink,'left',251);
  text(c,String(10*j+1).padStart(3,'0')+' – '+String(10*j+10).padStart(3,'0'),65,y+138,20,'Type',purple);
  for(let i=0;i<10;i++){
   const part=parts[j*10+i],k=String(part.id).padStart(3,'0');
   const img=await loadImage(join(W,'portraits',k+'.png'));let x=left+i*cell;
   c.drawImage(img,x+16,y+4,174,174);
   text(c,k,x+103,y+194,18,'Type',quiet,'center')
  }
 }
 await save(page,'11-100-parts',2500,94)
}
async function single(){
 for(const [src,name] of [['full','04-Walking-city'],['night','05-Night-watch'],['wharf','06-Low-Water-Wharf'],['plan','07-Deck-plan'],['rear','08-Return-side'],['walker','09-Single-leg'],['drive','10-Tide-drive'],['tender','17-Boat-on-blocks'],['tea','18-Tea-terrace'],['legs','21-Shoe-and-cylinder'],['entry','22-Keeper-stairs']]){
  if(!fs.existsSync(pic(src)))continue;
  await sharp(pic(src)).jpeg({quality:95,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(join(M,name+'.jpg'))
 }
}
async function plate(c,file,x,y,w,h){
 const buf=await sharp(file).resize(Math.round(w),Math.round(h),{fit:'cover',position:'center'}).png().toBuffer();
 c.drawImage(await loadImage(buf),x,y,w,h)
}
async function series(){
 const names=['Sunrise bakery','Clock repair','Pilot office','Tea loft','Lamp foundry','Sailmaker'];
 const [page,c]=empty(2036,1248);header(c,2036,'Along the high street','Six recessed shop windows');
 for(let i=0;i<6;i++){
  let x=40+i%3*658,y=173+Math.floor(i/3)*528;
  await plate(c,pic('shop'+i),x,y,640,457);
  text(c,'0'+(41+i),x,y+496,21,'Type',purple);text(c,names[i],x+60,y+497,28,'Body')
 }
 await save(page,'12-Shop-windows',2036,94)
}
async function gait(){
 const [page,c]=empty(1830,1252);header(c,1830,'One step in six frames','4 seconds  /  24 fps  /  Fixed camera');
 for(let i=0;i<6;i++){
  const x=39+(i%3)*590,y=172+Math.floor(i/3)*530;
  const frame=String(i*16+1).padStart(2,'0');
  await plate(c,pic('phase-'+frame),x,y,572,470);
  text(c,'FRAME '+frame,x,y+508,22,'Type',purple)
 }
 await save(page,'13-Walking-cycle',1830,94)
}
async function paired(){
 const [page,c]=empty(1840,979);header(c,1840,'The keeper’s light','Day  /  Night watch');
 for(let i=0;i<2;i++)await plate(c,pic(['lantern','beacon'][i]),40+i*890,168,870,754);
 await save(page,'16-Day-and-night',1840,94)
}
async function studies(){
 const [page,c]=empty(1970,1320);header(c,1970,'How the parts fit','Three studies  /  Separated views');
 const list=[['Great-Light',40,592,'Tower stack'],['Tide-Drive',650,607,'Gear train'],['Short-Pier',1275,655,'Pier steps']];
 for(const [key,x,w,label] of list){
  if(key==='Great-Light')await plate(c,pic(key+'-2'),x,170,w,1065);
  else for(let j=0;j<2;j++)await plate(c,pic(key+'-'+(j+1)),x,170+j*540,w,525);
  text(c,label,x,1280,30,'Body')
 }
 await save(page,'14-Assembly-studies',1970,95)
}
(async()=>{for(const arg of process.argv.slice(2)){console.log(arg);await ({covers,single,shelf,series,gait,paired,studies})[arg]()}})().catch(e=>{console.error(e);process.exitCode=1})
