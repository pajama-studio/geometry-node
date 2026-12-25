/* Midnight Diner. The supper bowl above the serving hatch is also the cover mark. */
const {board,row}=require('./jacket.cjs');
const dark='#172e37',cream='#fff2d6',vermilion='#dc4933',gold='#ffc861',light='#9fd4c9';
function mark(b,x,y,r){
 const g=b.ctx;
 b.dot(x,y,r,vermilion);
 g.save();g.translate(x,y);g.scale(r,r);g.strokeStyle=cream;g.lineWidth=.077;g.lineCap='round';
 g.beginPath();g.moveTo(-.665,.022);g.lineTo(.665,.022);
 g.moveTo(-.584,.037);g.bezierCurveTo(-.411,.732,.414,.732,.584,.037);
 for(let u of [-.305,0,.305]){
  g.moveTo(u,-.199);g.bezierCurveTo(u+.162,-.412,u-.132,-.395,u,-.601)
 }
 g.stroke();g.restore();
}
async function jacket(p,w,h,file){
 let b=board(w,h,dark),{fill,image,words}=b;
 const sq=w===h,wide=w/h>1.35;
 if(sq){
  await image(p.file('Noodles'),0,165,w,h-165,'cover',.96);
  fill(0,0,w,173,dark);
  mark(b,91,86,56);
  words('Midnight Diner',178,125,122,cream,'Heavy','left',775)
 }else{
  let l=wide?714:508,x=wide?64:45,base=h-91,f=wide?163:147;
  await image(p.file('Noodles'),l,0,w-l,base,'cover',1);
  fill(0,0,l,base,dark);
  words('PAJAMA MINIATURES',x,wide?80:65,wide?27:22,light,'Mono');
  mark(b,x+(wide?54:46),wide?195:186,wide?56:48);
  for(let i=0;i<3;i++)fill(x+(wide?143:121),wide?178+i*15:170+i*15,l-2*x-(wide?143:121),4,vermilion,2);
  words('Midnight',x-7,wide?438:411,f,cream,'Heavy','left',l-x*1.85);
  words('Diner',x-7,wide?578:553,wide?169:145,cream,'Heavy','left',l-x*1.85);
  words('25',x-4,wide?753:759,wide?134:117,gold,'Heavy','left',wide?177:151);
  words('animated 3D',x+(wide?203:165),wide?701:710,wide?43:36,cream,'Display','left',l-2*x-(wide?203:165));
  words('miniatures',x+(wide?203:165),wide?753:756,wide?43:36,cream,'Display','left',l-2*x-(wide?203:165));
  fill(0,base,w,h-base,vermilion);
  for(let [s,u,m,q]of [['GLB + BLENDER',x,'left',.25],['4 DINER SCENES',w*.472,'center',.27],['COUNTER BUILDER',w-x,'right',.31]]){
   words(s,u,h-34,wide?31:27,cream,'Mono',m,w*q)
  }
 }
 await p.toShop(b.data(),file)
}
async function sheet(p){
 const side=370,w=side*5+80,height=171+side*5;
 let b=board(w,height,dark);
 mark(b,81,79,42);
 b.words('Midnight Diner',158,111,82,cream);
 b.words('25 ANIMATED MINIATURES',w-45,100,39,gold,'Mono','right');
 for(let i=0;i<25;i++){
  const x=40+(i%5)*side,y=136+Math.floor(i/5)*side;
  const a=p.m.items[i];
  await b.image(p.file(String(i+1).padStart(3,'0')),x,y,side-7,side-39,'cover',.963);
  b.words(String(i+1).padStart(3,'0'),x+9,y+side-13,19,gold,'Mono');
  b.words(a.title,x+65,y+side-13,23,cream,'Display','left',side-75)
 }
 await p.toShop(b.data(),'11-All-25',1990,94)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await jacket(p,1260,1000,'01-Itch-cover');await jacket(p,1680,945,'02-Gumroad-cover');await jacket(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [i,k]of ['Ramen','Grill','Express','Cafe'].entries()){
  await p.toShop(k,'0'+(4+i)+'-'+k);
  await p.toGuide(k,k)
 }
 for(let [names,titles,key,num,ratio]of [
 [['Pinch0','Pinch1','Pinch2'],['Rest','Lift','Hold'],'Pinch','08',.906],
 [['Delivery0','Delivery1','Delivery2'],['Shut','Open','Served'],'Delivery','09',.724],
 [['Fritters0','Fritters1'],Object.values(p.m.items[9].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10',.827]]){
  let data=await row(p,names,titles,1736,ratio,dark);
  await p.toShop(data,num+'-'+key);await p.toGuide(data,key)
 }
 await sheet(p);
 for(let [k,v]of [['UI/03-Pool','12-Counter-builder'],['UI/01-Editor','13-Motion-editor'],['Noodles','14-Extra-noodles'],['Fish','15-Red-bean-fish'],['Bun','16-Steam-tower'],['Fryer','17-Golden-shrimp'],['Tea','18-Water-for-tea'],['Ice','19-Strawberry-snow'],['Cake','20-Last-slice'],['Curtain','21-Noren'],['Skewers','22-Last-skewers']])await p.toShop(k,v);
 await p.toGuide('UI/01-Editor','Editor',1440,95);await p.toGuide('UI/03-Pool','Counter',1492,93);await p.toGuide('native','Library',1700,91)
}
