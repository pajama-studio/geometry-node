const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const fs=require('fs'),sharp=require('sharp'),root=process.env.QA+'/Evidence/Tea-House-Lane/'
for(let [name,key] of [['nunito-950','Head'],['nunito-820','Label'],['jetbrains-mono-750','Type']])
 GlobalFonts.registerFromPath('../shop-cats/build/temp/'+name+'.ttf',key)
async function draw(level){
 let c=createCanvas(1800,1478),q=c.getContext('2d')
 const rect=(x,y,w,h,k)=>{q.fillStyle=k;q.fillRect(x,y,w,h)}
 const type=(x,y,t,n,f='Label',ink='#121212')=>{q.fillStyle=ink;q.font=n+'px '+f;q.fillText(t,x,y)}
 rect(0,0,1800,1478,'#f4f3ed');rect(52,51,12,20,'#c4db22');type(79,68,'PAJAMA MINIATURES    /    BELLWATER    /    SURFACE REVIEW',20,'Type')
 type(50,143,'Tea house lane',69,'Head')
 type(1435,128,level.toUpperCase()+'    /    1 : 1 SCALE',21,'Type','#6f3db4')
 rect(52,181,1696,2,'#121212')
 for(let [i,state,h]of [[0,'original','Original placement'],[1,'revised','Proposed placement']]){
  let x=52+i*859
  type(x,236,h,33,'Head')
  const p=await loadImage(root+level+'-Street-'+state+'.png');q.drawImage(p,x,260,837,555)
  let crop=await sharp(root+level+'-Plan-'+state+'.png').resize(837,425,{fit:'cover',position:'centre'}).png().toBuffer()
  q.drawImage(await loadImage(crop),x,829)
  type(x,1307,i?'4.22 m clear to the next facade':'2.66 m inside the tea house footprint',31,'Head',i?'#6f3db4':'#121212')
  type(x,1344,i?'90° turn    /    0.84 scale    /    0.265 m wall gap':'0° turn    /    1.00 scale    /    original mesh',22,'Type','#4e4b55')
 }
 rect(52,1381,1696,2,'#dedbd2')
 type(52,1428,'Reconstructed from the game meshes. Only nearby paving, rails, buildings and trellis shown. The live map is unchanged.',24)
 await sharp(c.toBuffer('image/png')).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(root+level+'-comparison.jpg')
}
draw('Near').then(()=>draw('Far'))
