/* Penny Pier. Die-cut admission ticket, enamel star and the actual fair. */
const {board,row}=require('./jacket.cjs');
const dark='#193043',cream='#ffedc9',red='#cd4232',brass='#f7b848',aqua='#95d6ce';
function mark(b,x,y,r){
 const g=b.ctx;
 b.dot(x,y,r,red);b.dot(x,y,r*.887,cream);b.dot(x,y,r*.833,red);
 g.save();g.fillStyle=cream;g.beginPath();
 for(let j=0;j<10;j++){
  let d=j%2?.312:.698,angle=(j/5-.5)*Math.PI;
  g[j?'lineTo':'moveTo'](x+r*d*Math.cos(angle),y+r*d*Math.sin(angle))
 }
 g.fill();g.restore()
}
async function jacket(p,w,h,file){
 let b=board(w,h,dark),{fill,image,words,dot}=b;
 const square=w===h,wide=w/h>1.4;
 if(square){
  await image(p.file('Sunset'),0,111,w,889,'cover',1);
  fill(0,0,w,117,cream);fill(0,111,w,7,red);
  mark(b,105,56,46);mark(b,w-105,56,46);
  words('Penny Pier',w*.5,91,111,dark,'Heavy','center',646)
 }else{
  let base=wide?860:827,edge=wide?734:377,mid=edge*.5;
  await image(p.file('Sunset'),edge,0,w-edge,base,'cover',1);
  fill(0,0,edge,base,cream);
  const t=wide?65:35;
  for(let y of [36,base-44])for(let x=0;x<2;x++)fill(t,y+8*x,edge-t*2,x?2:4,red);
  for(let n=0;n<=24;n++)dot(edge,base*n/24,7,cream);
  for(let y of [base*.5,0,base])dot(0,y,23,dark);
  words('PAJAMA MINIATURES',mid,wide?113:98,wide?36:24,dark,'Mono','center',edge-2*t);
  mark(b,mid,wide?213:194,wide?75:68);
  for(let k of [-1,1])for(let j of [0,1,2])dot(mid+k*(wide?112+35*j:94+22*j),wide?213:194,wide?10:6,red);
  words('Penny',mid,wide?444:391,wide?197:127,dark,'Heavy','center',edge-1.5*t);
  words('Pier',mid,wide?603:523,wide?196:157,dark,'Heavy','center',edge-1.6*t);
  let y=wide?660:586;
  fill(t-5,y,edge-t*2+10,wide?110:153,red,21);
  if(wide)words('25 animated rides & props',mid,y+71,44,cream,'Heavy','center',edge-2*t-31);
  else{
   words('25 animated',mid,y+59,43,cream,'Heavy','center',edge-2*t-13);
   words('rides & props',mid,y+115,43,cream,'Heavy','center',edge-2*t-13)
  }
  fill(0,base,w,h-base,dark);
  for(let [s,u,max]of [['BLENDER + GLB',.175,.267],['4 SCENES',.492,.244],['PIER BUILDER',.82,.297]]){
   words(s,u*w,base+(h-base)/2+(wide?11:15),wide?34:39,cream,'Mono','center',w*max)
  }
  for(let u of [.35,.642])mark(b,u*w,base+(h-base)*.5,wide?20:26);
 }
 await p.toShop(b.data(),file)
}
async function sheet(p){
 const side=369,w=side*5+80,height=171+side*5;
 let b=board(w,height,dark);
 mark(b,81,79,42);
 b.words('Penny Pier',158,111,82,cream);
 b.words('25 ANIMATED RIDES & PROPS',w-45,100,39,brass,'Mono','right');
 for(let i=0;i<25;i++){
  const x=40+(i%5)*side,y=136+Math.floor(i/5)*side;
  const a=p.m.items[i];
  await b.image(p.file(String(i+1).padStart(3,'0')),x,y,side-7,side-39,'cover',.94);
  b.words(String(i+1).padStart(3,'0'),x+9,y+side-13,19,brass,'Mono');
  b.words(a.title,x+65,y+side-13,23,cream,'Display','left',side-75)
 }
 await p.toShop(b.data(),'11-All-25',1990,94)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await jacket(p,1260,1000,'01-Itch-cover');await jacket(p,1680,945,'02-Gumroad-cover');await jacket(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [i,k]of ['Ferry','Arcade','Cape','Fair'].entries()){
  await p.toShop(k,'0'+(4+i)+'-'+k);
  await p.toGuide(k,k)
 }
 for(let [names,titles,key,num,ratio]of [
  [['Prize0','Prize1','Prize2'],['Line up','Grip','Lift'],'Prize','08',1.237],
  [['Drop0','Drop1','Drop2'],['Board','Climb','Land'],'Drop','09',1.464],
  [['Teacups0','Teacups1'],Object.values(p.m.items[2].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10',.736]]){
   const data=await row(p,names,titles,1680,ratio,dark);
   await p.toShop(data,num+'-'+key);await p.toGuide(data,key)
 }
 await sheet(p);
 for(let [k,v]of [['UI/03-Pool','12-Pier-builder'],['UI/01-Editor','13-Motion-editor'],['Sunset','14-Sunset'],['Claw','15-Moon-catcher'],['Fish','16-Carousel'],['Rail','17-Coaster'],['Pond','18-Duck-pond'],['Shilling','19-Penny'],['Beacon','20-Pinball'],['Seal','21-Seal'],['Ticket','22-Tickets'],['Ship','23-Ship']])await p.toShop(k,v);
 await p.toGuide('UI/01-Editor','Editor',1440,95);await p.toGuide('UI/03-Pool','Pier',1492,93);await p.toGuide('native','Library',1700,91)
}

