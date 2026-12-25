/* Enamel ferry ticket and lockkeeper's wheel. Photos are the original shipping models. */
const {board,row}=require('./jacket.cjs');
const deep='#123e3e',ink='#132b33',light='#ffeecd',red='#bd452b',brass='#ffc575';
function mark(b,x,y,r){
 const g=b.ctx;b.dot(x,y,r,light);
 for(let j=0;j<8;j++){
  g.save();g.translate(x,y);g.rotate(j*Math.PI/4);
  b.fill(-r*.048,0,r*.096,r*.926,deep,r*.045);b.dot(0,r*.884,r*.067,red);g.restore()
 }
 for(let [a,c]of[[.65,deep],[.51,light],[.222,deep],[.113,red]])b.dot(x,y,a*r,c);
 for(let j=0;j<8;j++){
  g.save();g.translate(x,y);g.rotate(j*Math.PI/4);
  b.fill(-r*.039,r*.189,r*.078,r*.37,deep);g.restore()
 }
}
async function cover(p,w,h,file){
 let b=board(w,h,deep),{fill,image,words,dot}=b;
 if(w===h){
  await image(p.file('Gate'),0,168,w,h-168,'cover');
  mark(b,105,84,69);words('Canal Town',208,124,122,light,'Heavy','left',747);
  fill(0,162,w,8,brass);
 }else if(w>1300){
  let side=391;
  await image(p.file('Bread'),side,0,w-side,824,'cover');
  fill(side,824,w-side,121,light);
  for(let [s,k] of [['10 BOATS',.148],['5 BUILDINGS',.485],['4 LAYOUTS',.842]])words(s,side+k*(w-side),900,41,deep,'Mono','center');
  for(let k of [.292,.683])dot(side+k*(w-side),885,10,red)
  fill(0,0,side,h,deep);fill(16,16,side-32,h-32,light,17);fill(19,19,side-38,h-38,deep,15);
  let x=side/2;
  words('PAJAMA MINIATURES',x,88,31,light,'Mono','center',side-78);
  mark(b,x,249,126);
  words('Canal',x,520,149,light,'Heavy','center',side-64);words('Town',x,634,147,light,'Heavy','center',side-62);
  fill(63,684,side-126,104,brass,12);
  words('25 ANIMATED 3D',x,729,32,ink,'Mono','center');words('MINIATURES',x,768,31,ink,'Mono','center');
  words('CANAL BUILDER',x,838,29,light,'Mono','center');words('BLENDER + GLB',x,881,29,light,'Mono','center')
 }else{
  await image(p.file('Bread'),0,151,w,752,'cover');
  fill(0,0,w,148,deep);mark(b,95,74,61);
  words('Canal Town',178,111,119,light,'Heavy','left',638);
  fill(867,17,359,111,brass,17);
  words('25 ANIMATED',1046,67,41,ink,'Heavy','center',328);words('3D MINIATURES',1046,110,35,ink,'Mono','center',338);
  fill(0,146,w,7,brass);fill(0,896,w,6,brass);
  words('BUILD A WATERWAY',42,964,38,light,'Mono','left',477);
  words('4 SCENES',655,964,39,brass,'Mono','center',254);
  words('BLENDER + GLB',w-42,964,38,light,'Mono','right',375)
 }
 await p.toShop(b.data(),file)
}
async function sheet(p){
 const side=371,w=side*5+72,height=177+side*5;
 let b=board(w,height,deep);
 mark(b,96,81,55);b.words('Canal Town',179,109,88,light);
 b.words('25 ANIMATED MINIATURES',w-40,97,42,brass,'Mono','right');
 for(let i=0;i<25;i++){
  const x=40+(i%5)*side,y=141+Math.floor(i/5)*side,a=p.m.items[i];
  await b.image(p.file(String(i+1).padStart(3,'0')),x,y,side-8,side-41,'contain',1);
  b.words(String(i+1).padStart(3,'0'),x+20,y+side-15,19,brass,'Mono');
  b.words(a.title,x+73,y+side-14,23,light,'Display','left',side-94)
 }
 await p.toShop(b.data(),'11-All-25',2060,95)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await cover(p,1260,1000,'01-Itch-cover');await cover(p,1680,945,'02-Gumroad-cover');await cover(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [i,k]of ['Bread','Mills','Flood','Home'].entries()){
  await p.toShop(k,'0'+(4+i)+'-'+k);await p.toGuide(k,k)
 }
 for(let [names,titles,key,num,ratio]of [
  [['Steps0','Steps1','Steps2'],['Lower gate','Lift the skiff','Upper gate'],'Steps','08',.802],
  [['Diving0','Diving1','Diving2'],['Watch','Strike','Wait'],'Diving','09',.805],
  [['Bakery0','Bakery1'],Object.values(p.m.items[5].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10',.811],
  [['Raising0','Raising1','Raising2'],['Cross the canal','Lift the deck','Clear the channel'],'Raising','31',.98],
  [['Signal','Watch'],['On watch','Keys to the lock'],'Keeper','32',.85]]){
   const data=await row(p,names,titles,1680,ratio,deep);
   await p.toShop(data,num+'-'+key);if(key!=='Keeper')await p.toGuide(data,key)
 }
 await sheet(p);
 for(let [k,v]of [['UI/03-Pool','12-Canal-builder'],['UI/01-Editor','13-Motion-editor'],['Orchids','14-Glasshouse'],['Tug','15-Tug'],['Evening','16-Keeper'],['Flour','17-Mill'],['Dip','18-Heron'],['Bell','19-Bellhouse-rear'],['Nets','20-Loft'],['Ferry','21-Bicycle-ferry'],['Dutch','22-Balance'],['Walls','23-Skiff']])await p.toShop(k,v);
 await p.toGuide('UI/01-Editor','Editor',1440,95);await p.toGuide('UI/03-Pool','Canal',1492,93);await p.toGuide('native','Library',1700,91)
}
