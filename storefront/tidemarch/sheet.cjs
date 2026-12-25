const fs=require('fs'),path=require('path'),sharp=require('sharp');
(async()=>{
 const [d,save,w,n,...names]=process.argv.slice(2),x=+w,c=+n,h=Math.round(x*.724);
 let layers=[],total=0;
 for(let name of names){
  const file=path.join(d,name+'.png');
  if(!fs.existsSync(file))continue;
  const l=total%c*x,t=Math.floor(total/c)*h; total++;
  layers.push({input:await sharp(file).resize(x,h,{fit:'contain',background:'#f4f3ed'}).png().toBuffer(),left:l,top:t})
 }
 await sharp({create:{width:x*c,height:Math.ceil(total/c)*h,channels:3,background:'#f4f3ed'}}).composite(layers).png().toFile(save)
})()
