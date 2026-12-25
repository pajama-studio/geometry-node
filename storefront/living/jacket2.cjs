const {board,batch,row,sheet,paper,ink,purple,lime}=require('./jacket.cjs');
const path=require('path'),fs=require('fs');
const dark='#113c3f',drop='#84c9c6',sun='#ffd15c',cream='#fff8e7';
function drops(b,x,y,n,s=1){
 for(let j=0;j<n;j++){
  let u=x+j*44*s,v=y+(j%2)*22*s;
  const g=b.ctx;g.fillStyle=j===2?sun:drop;g.beginPath();g.moveTo(u,v-15*s);
  g.bezierCurveTo(u-4*s,v-6*s,u-12*s,v+3*s,u-11*s,v+8*s);g.bezierCurveTo(u-8*s,v+22*s,u+9*s,v+17*s,u+10*s,v+6*s);g.bezierCurveTo(u+9*s,v,u+3*s,v-9*s,u,v-15*s);g.fill()
 }
}
async function cover(p,w,h,file){
 const sq=w===h,wide=w/h>1.5;
 let b=board(w,h,dark),{words,image,ctx,fill,dot}=b;
 let x=w*.045,L=w*(wide?.398:sq?.36:.392),F=w*(wide?.113:.124);
 if(sq){
  await image(p.file('Paw'),0,192,w,h-192);
  drops(b,757,71,5,.978);words('Rainy Day',43,145,146,cream,'Heavy','left',655)
  fill(32,215,212,57,sun,29);words('25 LOOPS',138,255,34,dark,'Mono','center');
 }else{
  let bar=wide?81:76;
  let line=w*(wide?.392:.398);
  await image(p.file('Paw'),line,0,w-line,h-bar,'cover',1);
  fill(0,0,line,h-bar,dark);
  words('PAJAMA MINIATURES',x,72,wide?23:21,drop,'Mono');
  drops(b,x+9,wide?152:168,5,wide?1.06:1.11);
  words('Rainy',x-6,wide?378:398,F,cream,'Heavy','left',L-x*1.42);
  words('Day',x-5,wide?555:552,F,cream,'Heavy','left',L-x*1.42);
  let cy=wide?692:709,sz=wide?105:98;
  dot(x+sz,cy,sz,sun);words('25',x+sz,cy+sz*.33,sz*.983,dark,'Heavy','center');
  for(let [j,t] of ['animated','3D scenes'].entries())words(t,x+sz*2+20,cy-4+48*j,43,cream,'Display','left',L-2*sz-x-15);
  fill(0,h-bar,w,bar,sun);
  words('BLENDER + GLB',x,h-25,wide?28:24,dark,'Mono');
  words('4 EXAMPLES',w/2,h-25,wide?28:24,dark,'Mono','center');
  words('OFFLINE EDITOR',w-x,h-25,wide?28:24,dark,'Mono','right');
 }
 await p.toShop(b.data(),file)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await cover(p,1260,1000,'01-Itch-cover');await cover(p,1680,945,'02-Gumroad-cover');await cover(p,1000,1000,'03-Square');
 }
 if(mode==='covers')return;
 for(let [j,k] of ['Tram','Yard','Garden','Cafe'].entries()){
  await p.toShop(k,'0'+(4+j)+'-'+k);await p.toGuide(k,k)
 }
 const lines=[[['Flap0','Flap1','Flap2'],['Ready to open','Halfway out','Under cover'],'Awning'],[['Welly0','Welly1','Welly2'],['Soles down','On the pivot','Draining'],'Boots'],[['Reach0','Reach1','Reach2'],['Not sure','One little tap','Up again'],'Bench']];
 for(let [q,[s,l,n]] of lines.entries()){
  let shot=await row(p,s,l,1680,.89,dark);await p.toShop(shot,String(q+8).padStart(2,'0')+'-'+n);
  if(q!==1)await p.toGuide(shot,n)
 }
 const all=Array.from({length:25},(_,i)=>p.file(String(i+1).padStart(3,'0')));
 await sheet(path.join(p.l,'11-All-25.jpg'),all,5,385,385,5,dark);
 await p.toShop('UI/01-Editor','12-Motion-editor',1590,94);await p.toGuide('UI/01-Editor','Editor',1410,94);
 await p.toGuide('native','Library',1620);
 await p.toShop('Paw','13-Testing-the-water');await p.toShop('News','14-Last-edition');await p.toShop('Shake','15-Doorway');await p.toShop('Dip','16-Duckling');
 await p.toShop('Boat','17-Packet-boat');
};

