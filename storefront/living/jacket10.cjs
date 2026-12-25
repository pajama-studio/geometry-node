/* Ensign colours taken from the post boat. All photography comes from the release meshes. */
const fs=require('fs'),path=require('path'),{board,sheet}=require('./jacket.cjs');
const lake='#113339',gold='#ffcb78',paper='#fff1d8',vermilion='#e5623f';
function flag(b,x,y,s){
 const g=b.ctx;
 g.save();g.translate(x,y);g.scale(s,s);
 b.fill(-4,-48,8,111,paper,4);
 b.dot(0,-54,8,gold);
 g.save();
 g.beginPath();g.moveTo(4,-43);g.bezierCurveTo(49,-58,68,-27,123,-43);g.lineTo(93,-5);
 g.lineTo(123,30);g.bezierCurveTo(70,44,51,16,4,30);g.closePath();g.fillStyle=vermilion;g.fill();
 g.clip();b.dot(42,-11,14,gold);
 g.beginPath();g.moveTo(0,19);g.bezierCurveTo(56,6,80,35,124,18);g.strokeStyle=paper;g.lineWidth=6;g.stroke();g.restore();
 g.restore()
}
function headline(b,w,h){
 const s=h/190;
 flag(b,68*s,95*s,1.03*s);
 b.words('Windward',226*s,143*s,140*s,paper,'Heavy','left',w-549*s);
 b.fill(w-280*s,h*.5-55*s,2*s,110*s,'#416261');
 b.words('25',w-143*s,h*.5+17*s,106*s,gold,'Heavy','center');
 b.words('3D PROPS',w-143*s,h*.5+60*s,32*s,paper,'Mono','center')
}
async function covers(p){
 for(const [w,h,name]of [[1260,1000,'01-Itch-cover'],[1920,1080,'02-Gumroad-cover'],[1000,1000,'03-Square']]){
  const b=board(w,h,lake);
  if(w===1260){
   headline(b,w,174);
   await b.image(p.file('Mill'),0,174,629,729);
   await b.image(p.file('Carps'),631,174,629,729);
   b.fill(0,170,w,5,gold);
   b.words('ANIMATED',49,967,42,gold,'Mono');
   b.dot(331,952,6,paper);
   b.words('WIND EDITOR',552,967,42,paper,'Mono','center');
   b.dot(786,952,6,paper);
   b.words('BLENDER + GLB',w-51,967,42,gold,'Mono','right')
  }else if(w===1000){
   await b.image(p.file('Mill'),138,161,724,839);
   const pic=await require('sharp')(p.file('Mill')).resize({width:724,height:839}).toBuffer();
   for(const side of [0,1]){
    const stripe=await require('sharp')(pic).extract({left:side?723:0,top:0,width:1,height:839}).resize({width:140,height:839,fit:'fill'}).png().toBuffer();
    await b.image(stripe,side?862:-2,161,140,839)
   }
   b.fill(0,0,w,163,lake);headline(b,w,152);b.fill(0,158,w,5,gold)
  }else{
   const gap=6;
   for(const [j,key]of ['Mill','Carps','Ferry'].entries()){
    await b.image(p.file(key),j*642,0,642-gap,737,'cover');
   }

   b.fill(0,735,w,8,gold);
   flag(b,86,904,1.35);
   b.words('Windward',314,976,197,paper,'Heavy','left',980);
   b.fill(1330,806,3,198,'#476267');
   b.words('25 ANIMATED',1394,873,61,gold,'Mono');
   b.words('3D PROPS',1394,941,61,paper,'Mono');
   b.words('BLENDER + GLB',1397,1006,42,gold,'Mono')
  }
  await p.toShop(b.data(),name)
 }
}
async function strip(p,names,labels,w,h,head){
 const gap=5,dx=(w-gap*(names.length-1))/names.length;
 const b=board(w,h+186,lake);
 b.words(head,45,71,51,paper,'Heavy','left',w-225);
 b.words('WINDWARD',w-39,66,26,gold,'Mono','right');
 b.fill(0,100,w,4,gold);
 for(const [j,i] of names.entries()){
  const x=j*(dx+gap);
  await b.image(p.file(i),x,104,dx,h);
  b.words(labels[j],x+dx/2,h+156,32,paper,'Display','center',dx*.93)
 }
 return b.data()
}
async function contents(p){
 const b=board(1678,1968,lake);
 flag(b,43,55,.646);
 b.words('The wind collection',156,80,69,paper);
 b.words('25 ANIMATED MODELS',1640,70,35,gold,'Mono','right');
 for(const r of p.m.items){
  const x=(r.id-1)%5*330+16,y=Math.floor((r.id-1)/5)*366+118, id=String(r.id).padStart(3,'0');
  await b.image(p.file(id),x,y,325,325);
  b.words(id,x+6,y+352,22,gold,'Mono');
  b.words(r.title,x+63,y+353,25,paper,'Display','left',253)
 }
 await p.toShop(b.data(),'08-All-25')
}
module.exports=async(p,mode)=>{
 if(mode!=='guide')await covers(p);
 if(mode==='covers')return;
 for(let [i,key]of ['Meadow','Slip','Yard','News'].entries()){
  await p.toShop(key,['04-Mill-garden','05-Last-ferry','06-Sewing-court','07-Morning-post'][i]);
  await p.toGuide(key,key,1450,91)
 }
 await contents(p);
 for(const [file,source] of [['09-Wind-row','UI/10-Row'],['10-Signal-rig','UI/08-Seams'],['11-Boatyard','UI/11-Pier'],['12-Koi','Goldfish'],['13-Mechanism','Crank'],['14-Woodpecker','Bird'],['15-Picnic','Berries'],['16-Gull','Wings'],['17-Chime','Poppy'],['18-Laundry','Line'],['19-Blender','native']])await p.toShop(source,file);
 for(const [file,source] of [['Editor','UI/01-Editor'],['Wind-row','UI/10-Row'],['Joints','UI/08-Seams'],['Library','native'],['Crank','Crank'],['Fish','Goldfish']])await p.toGuide(source,file,1540,92);
 const tri=Object.values(p.m.items[7].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles');
 for(const [file,label,args] of [
  ['20-Map','Map',[['Map0','Map1','Map2'],['0.00 s','2.38 s','4.63 s'],1912,522,'A parcel holds the map in place']],
  ['21-Detail','Detail',[['lod0','lod1'],tri,1753,879,'One rig at two levels of detail']],
  ['22-Bells','Bells',[['Pipe','Poppy','Shell'],['Copper tubes','Painted glass','Shell strings'],1855,721,'The chime stand']],
  ['23-Workshop','Workshop',[['Form','Sash'],['An apron on its dress form','Curtains on their rings'],1545,912,'Behind the tailor’s']]
 ]){
  const im=await strip(p,...args);await p.toShop(im,file);
  if(['Detail','Map'].includes(label))await p.toGuide(im,label,1542,92)
 }
}

