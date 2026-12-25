const {board,batch,row,sheet,paper,ink,purple,lime}=require('./jacket.cjs');
const path=require('path');
const deep='#0d3843',coral='#ff8f69',cream='#fff2d3',sand='#ffd77a',mint='#9bdbcc';
function star(b,x,y,r,a,col){
 const c=b.ctx;
 c.save();c.translate(x,y);c.rotate(a);c.beginPath();
 c.lineJoin='round';c.lineWidth=r*.21;c.strokeStyle=col;c.fillStyle=col;
 for(let i=0;i<10;i++){
  let angle=i*Math.PI/5,length=r*(i%2?.455:.98);
  c.lineTo(Math.sin(angle)*length,-Math.cos(angle)*length)
 }
 c.closePath();c.fill();c.stroke();c.restore();
}
function wave(b,x,y,width,c){
 const g=b.ctx;
 g.save();g.beginPath();g.lineWidth=width*.029;g.strokeStyle=c;g.lineCap='round';
 g.moveTo(x,y);
 for(let i=0;i<4;i++){
  let u=x+i*width*.25,w=width*.25;
  g.bezierCurveTo(u+w*.14,y+w*.34,u+w*.84,y+w*.34,u+w,y)
 }
 g.stroke();g.restore();
}
async function cover(p,w,h,file){
 let wide=w/h>1.4,sq=w===h;
 let b=board(w,h,deep),{ctx,fill,words,image,dot}=b;
 if(sq){
  await image(p.file('Cup'),0,132,w,868,'cover',1);
  fill(0,0,w,159,deep);words('Low Tide',38,122,144,cream,'Heavy','left',695);
  star(b,832,151,115,.171,sand);
  dot(832,151,73,sand);words('100',832,177,74,deep,'Heavy','center',134);
 }else{
  const x=wide?68:55,L=wide?639:471,hh=h-(wide?98:93);
  const f=wide?201:169;
  await image(p.file('Cup'),L,0,w-L,hh,'cover',1);
  words('PAJAMA MINIATURES',x,wide?82:73,wide?28:24,mint,'Mono');
  wave(b,x+4,wide?139:139,wide?196:145,coral);
  star(b,L-94,wide?149:154,wide?40:35,.384,coral);
  words('Low',x-7,wide?356:363,f,cream,'Heavy','left',L-x*1.83);
  words('Tide',x-9,wide?522:515,f,cream,'Heavy','left',L-x*1.72);
  let cy=wide?687:712;
  words('100',x-2,cy,wide?128:117,sand,'Heavy','left',wide?234:196);
  words('animated',wide?316:263,cy-54,wide?46:35,cream,'Display','left',wide?293:185);
  words('creatures',wide?316:263,cy-4,wide?46:35,cream,'Display','left',wide?293:185);
  words('A miniature sea in motion',x,wide?763:803,wide?33:26,mint,'Display','left',L-1.83*x);
  fill(0,hh,w,h-hh,sand);
  const line=wide?32:26,base=h-35;
  words('3D  /  GLB + BLENDER',x,base,line,deep,'Mono','left',w*.315);
  words('2 DETAIL LEVELS',w*.535,base,line,deep,'Mono','center',w*.26);
  words('POOL BUILDER',w-x,base,line,deep,'Mono','right',w*.24);
 }
 await p.toShop(b.data(),file)
}
async function grid(p){
 const cols=10,r=224,w=r*cols+80,h=80+10*r;
 const b=board(w,h,deep);
 b.words('Low Tide',36,53,44,cream);
 b.words('100 MOVING MINIATURES   /   001 TO 100',w-39,51,29,mint,'Mono','right');
 for(let i=0;i<100;i++){
  const x=40+i%10*r,y=72+Math.floor(i/10)*r;
  await b.image(p.file(String(i+1).padStart(3,'0')),x,y,r-5,r-5);
  b.fill(x,y,52,29,deep,0);
  b.words(('00'+(i+1)).slice(-3),x+24,y+21,18,cream,'Mono','center');
 }
 await p.toShop(b.data(),'11-All-100',2530,91)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await cover(p,1260,1000,'01-Itch-cover');await cover(p,1680,945,'02-Gumroad-cover');await cover(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [i,k]of ['Finders','Arch','Blue','Nursery'].entries()){
  await p.toShop(k,'0'+(4+i)+'-'+k);
  await p.toGuide(k,k)
 }
 for(let [names,titles,key,num]of [
 [['Shell0','Shell1','Shell2'],['Keep out','Going up','Home sweet home'],'Shell','08'],
 [['Inflate0','Inflate1','Inflate2'],['At ease','Every spine out','Full puff'],'Inflate','09'],
 [['Blue0','Blue1'],Object.values(p.m.items[14].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10']]){
  let data=await row(p,names,titles,1690,names.length===2?.829:.885,deep);
  await p.toShop(data,num+'-'+key);if(num==='08')await p.toGuide(data,key)
 }
 await grid(p);
 for(let [src,out]of [['UI/03-Pool','12-Pool-builder'],['UI/01-Editor','13-Motion-editor'],['Jar','14-An-old-jar'],['Wing','15-First-glide'],['Pom','16-Pom-pom'],['Leaf','17-Leaf-sheep'],['Lid','22-Coconut-cabin'],['Claw','23-Fiddler'],['Globe','24-Puffer'],['Cup','25-Broken-china']])
  await p.toShop(src,out);
 await p.toGuide('UI/01-Editor','Editor',1450,94);await p.toGuide('UI/03-Pool','Pool',1492,93);await p.toGuide('native','Library',1700,92)
};

