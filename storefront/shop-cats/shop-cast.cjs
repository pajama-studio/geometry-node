// Landscape product sheet from the original 100 actor renders, capped at 2160 pixels high.
const {plate,ink,paper,cream,lime,plum,dust,cats}=require('./plates.cjs')
const {W}=process.env
const join=require('path').join
async function display(){
 const width=2550,height=2150,left=50,span=(width-2*left)/10
 const {box,head,txt,rule,mark,image,jpg}=plate(width,height)
 head('Meet the whole cast',left+8,103,93)
 await mark(1972,82,48)
 rule(left+6,135,width-left-6,135,ink,3)
 for(let i=0;i<100;i++){
   const cat=cats[i],x=left+(i%10)*span,y=152+Math.floor(i/10)*191
   await image(join(W,'thumbs',cat.id+'.png'),x+3,y,span-9,151,'contain',18)
   let t=txt(cat.id,x+23,y+172,20,'Mono',plum)
   let w=txt(cat.name,x+span-23,y+172,cat.name.length>10?22:25,'Fat',ink,'right',-.72)
   if(t+w+49>=span)throw Error('Label too wide: '+cat.id)
 }
 rule(left+6,2068,width-left-6,2068,ink,2)
 txt('10 coat families   /   10 builds in each family   /   100 individual cats',left+9,2120,30,'Body')
 txt('SHOP CATS   •   01 — 100',width-left-8,2120,27,'Mono',plum,'right')
 await jpg('04-Shop-Cats-100-landscape',94)
}
display().catch(e=>{console.error(e);process.exitCode=1})
