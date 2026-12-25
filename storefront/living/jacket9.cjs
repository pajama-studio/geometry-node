/* Pressed repair tickets. All figures on these cards are lit GLB renders. */
const fs=require('fs'),path=require('path'),{board,row,sheet}=require('./jacket.cjs');
const plum='#4a2530',paper='#fff1d3',brass='#ffbe69',wine='#783632';
function ferrule(b,x,y,s){
 const g=b.ctx;
 g.save();g.translate(x,y);g.scale(s,s);g.rotate(-.52);
 b.fill(-38,-10,80,20,brass,7);
 b.dot(-32,0,22,brass);b.dot(-32,0,10,plum);
 b.dot(37,0,33,brass);
 b.dot(39,0,17,plum);b.fill(37,-17,44,34,plum);g.restore()
}
function tag(b,x,y){
 b.fill(x,y,221,126,brass,18);b.dot(x,y+63,11,plum);b.dot(x+221,y+63,11,plum);
 b.words('100',x+110,y+79,90,plum,'Heavy','center');
 b.words('3D PROPS',x+110,y+109,27,plum,'Mono','center');
}
function title(b,w,h){
 ferrule(b,117,h*.54,1.23);
 b.words('Repair Shop',232,h*.705,129,paper,'Heavy','left',w-524);tag(b,w-263,h*.5-63)
}
async function covers(p){
 for(let [w,h,name] of [[1260,1000,'01-Itch-cover'],[1920,1080,'02-Gumroad-cover'],[1000,1000,'03-Square']]){
  const b=board(w,h,plum),{image,words,fill,dot}=b;
  if(w===1000){
   await image(p.file('Window'),0,169,w,831,'contain');
   ferrule(b,121,93,1.33);
   words('Repair Shop',230,122,121,paper,'Heavy','left',709);
   fill(0,164,w,7,brass)
  }else if(w===1260){
   title(b,w,188);
   fill(0,183,w,7,brass);
   await image(p.file('MorningGlory'),0,190,633,684);
   await image(p.file('Robot1'),640,190,620,684,'cover');
   fill(0,874,w,6,brass);
   words('ANIMATED',48,954,48,brass,'Mono');
   dot(345,936,8,paper);
   words('3 STATES EACH',584,954,46,paper,'Mono','center');
   dot(812,936,8,paper);
   words('BLENDER + GLB',1212,954,46,brass,'Mono','right')
  }else{
   for(let [j,pic] of ['Robot0','Robot1','Robot2'].entries()){
    await image(p.file(pic),j*642,0,636,636);
    b.fill(j*642,636,636,90,wine);
    words(['01    BROKEN','02    SEPARATED','03    REPAIRED'][j],318+j*642,696,39,brass,'Mono','center');
   }
   fill(0,726,w,8,brass);
   ferrule(b,152,894,1.85);words('Repair Shop',309,956,172,paper,'Heavy','left',923);
   fill(1286,802,4,196,wine);
   words('100 ANIMATED',1354,864,57,brass,'Mono');
   words('3D PROPS',1354,926,57,paper,'Mono');
   words('BLENDER + GLB',1354,993,41,paper,'Mono')
  }
  await p.toShop(b.data(),name)
 }
}
module.exports=async(p,mode)=>{
 if(mode!=='guide')await covers(p);
 if(mode==='covers')return;
 fs.mkdirSync(path.join(p.g,'States'),{recursive:true});
 for(let i=1;i<=100;i++){
  let k=String(i).padStart(3,'0'),kinds=['Fault'+k,'Parts'+k,k];
  let a=await row(p,kinds,['Broken','Separated','Repaired'],1175,1,plum);
  await p.toGuide(a,'States/'+k,1175,86)
 }
 for(let [name,num,tag] of [['Clock','04','Clock'],['Camera','05','Folding-camera'],['Diver','06','Salvage'],['Robot','07','Robot']]){
  const data=await row(p,[name+'0',name+'1',name+'2'],['Broken','Separated','Repaired'],1910,1,plum);
  await p.toShop(data,num+'-'+tag);await p.toGuide(data,name,1590,91)
 }
 for(let [i,k] of ['Counter','Hospital','Harbour','Cloth'].entries()){
  await p.toShop(k,String(8+i).padStart(2,'0')+'-'+['Counter','Toy-hospital','Slipway','Tailor'][i]);await p.toGuide(k,k)
 }
 const tri=Object.values(p.m.items[80].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles');
 let detail=await row(p,['LOD0','LOD1'],tri,1636,.951,plum);
 await p.toGuide(detail,'Detail');await p.toShop(detail,'12-Detail');
 await sheet(path.join(p.l,'13-All-100.jpg'),p.m.items.map(it=>p.file(String(it.id).padStart(3,'0'))),10,240,240,3,plum);
 for(let [k,v]of [['UI/09-Exploded','14-Bench'],['UI/10-Single','15-Take-a-part'],['MorningGlory','16-Gramophone'],['Map','17-Globe'],['Window','18-Brass'],['Needle','19-Sewing'],['Basket','20-Desk-fan'],['Recovery','21-Playtime'],['Face','22-Brass-rim'],['Hood','23-Pram'],['Best','31-Gumball'],['native','32-Blender']])await p.toShop(k,v);
 for(let [k,v]of [['UI/09-Exploded','Editor'],['UI/10-Single','Single'],['native','Library']])await p.toGuide(k,v,1552,93)
}
