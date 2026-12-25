/* A dark green cloth-bound pocket guide. The spine shows three field plates. */
const {row,board,paper,ink}=require('./jacket.cjs');
const leaf='#183e35',calico='#fff3d5',honey='#ffce68',ochre='#ef8142',trim='#5d8368';
function bud(b,x,y,r){
 const g=b.ctx;
 g.save();g.translate(x,y);
 for(let i=0;i<5;i++){
  g.rotate(2*Math.PI/5);g.beginPath();g.fillStyle=calico;g.ellipse(0,-r*.49,r*.309,r*.459,0,0,Math.PI*2);g.fill()
 }
 b.dot(0,0,r*.326,honey);b.dot(0,0,r*.136,ochre);g.restore()
}
async function jacket(p,w,h,file){
 let b=board(w,h,leaf),{words,fill,image,dot}=b;
 const sq=w===h,wide=w/h>1.4;
 if(!sq){
  let mid=wide?586:444,pad=wide?53:39,right=w-mid,gap=7;
  const H=wide?643:724,cut=wide?331:0;
  await image(p.file('Takeoff'),mid,0,right-cut-(wide?gap:0),H,'cover',1);
  if(wide)await image(p.file('Azure'),mid+right-cut,0,cut,H*.5-gap*.5,'cover',1.004);
  if(wide)await image(p.file('Silk'),mid+right-cut,H*.5+gap*.5,cut,H*.5-gap*.5,'cover',1);
  let y=H+gap;
  for(const [k,id]of (wide?['Worker','Orchid','Sapphire']:['Azure','Orchid','Silk']).entries()){
   let x=mid+(right+gap)*k/3;
   await image(p.file(id),x,y,(right-2*gap)/3,h-y,'cover',1)
  }
  for(let x of [pad-13,mid-pad+12])fill(x,32,2,h-64,trim);
  for(let y0 of [32,h-34]){
   fill(pad-13,y0,mid-2*pad+26,2,trim);
   for(let x of [pad-13,mid-pad+12])dot(x,y0,6,honey)
  }
  const centre=mid/2,t=mid-2*pad-9;
  words('PAJAMA MINIATURES',centre,112,wide?29:26,calico,'Mono','center',t);
  bud(b,centre,207,55);
  for(let k of [-1,1]){dot(centre+86*k,207,5,honey);fill(centre+100*k,206,k*(t*.5-122),2,trim)}
  words('Underleaf',centre,wide?380:372,wide?132:104,calico,'Heavy','center',t);
  words('100',centre,wide?576:587,wide?215:207,honey,'Heavy','center',t);
  words('3D Insects',centre,wide?660:675,wide?88:82,calico,'Heavy','center',t);
  words('RIGGED + ANIMATED',centre,wide?728:751,wide?41:35,honey,'Mono','center',t);
  fill(pad+24,h-153,mid-pad*2-48,2,trim);
  words('GLB  /  BLENDER',centre,h-86,wide?33:31,calico,'Mono','center',t)
 }else{
  await image(p.file('Takeoff'),0,191,w,h-191,'cover',1);
  bud(b,98,91,61);words('Underleaf',193,115,127,calico,'Heavy','left',w-241);
  words('100 RIGGED 3D INSECTS',198,164,31,honey,'Mono','left',w-246);
  fill(0,183,w,8,honey)
 }
 await p.toShop(b.data(),file)
}
async function sheet(p,first,last,count,key){
 const tall=last-first>70;
 const size=tall?211:396,pad=24,gutter=tall?5:7,w=pad*2+size*count;
 const h=133+(last-first+1)/count*(size+27)+pad;
 const b=board(w,h,leaf);
 bud(b,80,65,48);
 b.words(tall?'Underleaf':'Underleaf  /  '+(first===1?'I':'II'),158,93,68,calico);
 b.words(tall?'100 RIGGED INSECTS':(first===1?'001 TO 050':'051 TO 100'),w-33,89,43,honey,'Mono','right');
 for(let i=first;i<=last;i++){
  const id=String(i).padStart(3,'0'),x=pad+((i-first)%count)*size,y=133+Math.floor((i-first)/count)*(size+27);
  await b.image(p.file(id),x,y,size-gutter,size-gutter,'cover',1.01);
  b.words(id,x+3,y+size+15,tall?14:17,honey,'Mono');
  b.words(p.m.items[i-1].title,x+(tall?35:48),y+size+15,tall?16:21,calico,'Display','left',size-(tall?46:61))
 }
 await p.toShop(b.data(),key,w,93)
}
module.exports=async(p,mode)=>{
 if(mode!=='guide'){
  await jacket(p,1260,1000,'01-Itch-cover');await jacket(p,1680,945,'02-Gumroad-cover');await jacket(p,1000,1000,'03-Square')
 }
 if(mode==='covers')return;
 for(let [j,n]of ['Orchard','Pond','Nest','Field'].entries()){
  await p.toShop(n,'0'+(4+j)+'-'+n);await p.toGuide(n,n)
 }
 for(let [names,titles,key,num,ratio]of [
  [['Opening0','Opening1','Opening2'],['At rest','Covers open','Wings out'],'Opening','08',.91],
  [['Reach0','Reach1','Reach2','Reach3'],['Watch','Open','Reach','Close'],'Grasp','09',.79],
  [['Detail0','Detail1'],Object.values(p.m.items[20].files).map((f,j)=>['Near','Mid'][j]+'  /  '+f.triangles.toLocaleString('en-US')+' triangles'),'Detail','10',.94]]){
  const data=await row(p,names,titles,1800,ratio,leaf);
  await p.toShop(data,num+'-'+key);await p.toGuide(data,key)
 }
 await sheet(p,1,100,10,'11-All-100');
 await sheet(p,1,50,5,'30-Beetles-to-wasps');await sheet(p,51,100,5,'31-Flies-to-lace-bugs');
 for(let [k,v]of [['UI/03-Pool','12-Garden-builder'],['UI/08-Joints','13-Joint-map'],['UI/09-Grasp','14-Mantis-rig'],['Takeoff','15-Takeoff'],['Atlas','16-Atlas'],['Sapphire','17-Emperor'],['Carry','18-Leafcutter'],['Orchid','19-Orchid'],['Leaf','20-Leaf-insect'],['Worker','21-Honey-bee'],['Silk','22-Luna'],['Azure','23-Morpho'],['Lace','32-Lace'],['Antlers','33-Stag'],['Velvet','34-Bumblebee'],['Paint','35-Peacock'],['native','36-Blender']])await p.toShop(k,v);
 await p.toGuide('UI/01-Editor','Editor',1440,94);await p.toGuide('UI/08-Joints','Joints',1440,94);await p.toGuide('UI/03-Pool','Garden',1510,93);await p.toGuide('native','Library',1730,91)
}
