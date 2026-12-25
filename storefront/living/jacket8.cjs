/* A cast maker's plate, with drawings limited to the emblem. All subjects are Blender photographs. */
const {board,row}=require('./jacket.cjs');
const ink='#162f34',paper='#fff1cf',red='#bc432b',gold='#ffbf62';
function axle(b,x,y,r){
 const g=b.ctx;
 for(let i=0;i<12;i++){
  g.save();g.translate(x,y);g.rotate(i*Math.PI/6);
  b.fill(-.11*r,0,.22*r,r,paper,r*.04);g.restore()
 }
 b.dot(x,y,.819*r,paper);b.dot(x,y,.578*r,ink);
 for(let i=0;i<5;i++){
  g.save();g.translate(x,y);g.rotate(i*Math.PI*2/5);b.fill(-.055*r,0,.11*r,.64*r,paper);g.restore()
 }
 b.dot(x,y,.331*r,paper);b.dot(x,y,.24*r,red);b.dot(x,y,.118*r,gold)
}
function rail(b,w,h){
 b.fill(0,h-7,w,7,gold);
 for(let k of [32,w-32]){b.dot(k,h*.5,10,gold);b.fill(k-6,h*.5-1.4,12,2.8,ink)}
}
async function cover(p,w,h,name){
 const b=board(w,h,ink),{words,image,dot,fill}=b;
 if(w===h){
  await image(p.file('Square'),0,171,w,829,'cover',1);
  axle(b,104,83,65);words('Clockwork',211,124,131,paper,'Heavy','left',691);
  fill(0,166,w,9,gold);
 }else if(w===1260){
  const top=172;
  await image(p.file('Floor'),0,top,w,727,'cover');
  rail(b,w,top);axle(b,141,85,63);
  words('Clockwork',238,125,126,paper,'Heavy','left',680);
  fill(942,26,236,118,red,15);
  words('25',1060,98,79,paper,'Heavy','center');words('MACHINES',1060,131,29,paper,'Mono','center');
  fill(0,893,w,6,gold);
  words('ANIMATED 3D',46,965,43,gold,'Mono','left',314);dot(388,947,8,red);
  words('BUILD A LINE',626,965,43,paper,'Mono','center');dot(854,947,8,red);
  words('BLENDER + GLB',1217,965,43,gold,'Mono','right',315);
 }else{
  let side=353;
  await image(p.file('Floor'),side,0,w-side,766,'cover');
  await image(p.file('Clear'),0,0,side,369,'cover');
  await image(p.file('Drivers'),0,370,side,396,'cover');
  fill(side-4,0,8,766,ink);fill(0,367,side,8,ink);fill(0,762,w,6,gold);
  axle(b,103,854,63);
  words('Clockwork',193,891,121,paper,'Heavy','left',647);
  words('25 ANIMATED 3D MACHINES',925,849,44,gold,'Mono','left',712);
  words('LINE BUILDER   /   BLENDER + GLB',925,905,37,paper,'Mono','left',712)
 }
 await p.toShop(b.data(),name)
}
async function sheet(p){
 const side=369,w=side*5+72,h=172+side*5;
 let b=board(w,h,ink);
 axle(b,96,79,54);b.words('Clockwork',179,109,88,paper);
 b.words('25 ANIMATED 3D MACHINES',w-41,97,42,gold,'Mono','right');
 for(let i=0;i<25;i++){
  const x=40+(i%5)*side,y=141+Math.floor(i/5)*side,a=p.m.items[i];
  await b.image(p.file(String(i+1).padStart(3,'0')),x,y,side-8,side-41,'contain',1);
  b.words(String(i+1).padStart(3,'0'),x+22,y+side-15,20,gold,'Mono');
  b.words(a.title,x+75,y+side-14,24,paper,'Display','left',side-99)
 }
 await p.toShop(b.data(),'11-All-25',2060,95)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await cover(p,1260,1000,'01-Itch-cover');await cover(p,1680,945,'02-Gumroad-cover');await cover(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [i,k]of ['Floor','Testing','Floor2','Floor3'].entries()){
  await p.toShop(k,'0'+(4+i)+'-'+['Bluebird','Sorting-desk','Weigh-house','Last-shift'][i]);await p.toGuide(k,k)
 }
 for(let [keys,captions,key,num,ratio]of [
  [['Visit0','Visit1','Visit2'],['Take the tin','Press the seal','Meet the finch'],'Journey','08',.501],
  [['Steps0','Steps1','Steps2'],['At roller level','Rising','Inspection stop'],'Steps','09',.696],
  [['LOD0','LOD1'],Object.values(p.m.items[0].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10',.878],
  [['Slide0','Slide1','Slide2'],['Turn through 360°','Cross the join','Visit the red stop'],'Slide','30',.697],
  [['Stamp','Beak'],['011  •  The seal','025  •  The brass finch'],'Checking','31',.87]]){
   const data=await row(p,keys,captions,1770,ratio,ink);
   await p.toShop(data,num+'-'+key);await p.toGuide(data,key)
 }
 await sheet(p);
 for(let [k,v]of [['UI/03-Pool','12-Line-builder'],['UI/01-Editor','13-Motion-editor'],['Drivers','14-Reduction'],['Geneva','15-Indexing'],['Arms','16-Regulator'],['Rollers','17-Moving-treads'],['Wax','18-Polisher'],['Scales','19-Scales'],['Clear','20-Signal'],['Bell','21-Bell'],['Beak','22-Finch'],['UI/09-Blue','23-Follow-the-tin']])await p.toShop(k,v);
 for(let [k,v]of [['UI/01-Editor','Editor'],['UI/03-Pool','Line'],['UI/09-Blue','Follow'],['native','Library']])await p.toGuide(k,v,1552,93)
}

