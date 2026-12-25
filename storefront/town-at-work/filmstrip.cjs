const sharp=require('sharp'),p=require('path').join;
const a=process.env.MD_WORK,out=p(process.env.MD_OUT,'Verification/Visual/Playback-strip.jpg');
(async()=>{
 let parts=[];
 for(const [i,n] of [14,52,75,97,126,162].entries()){
  const img=await sharp(p(a,'towpath','Take-'+String(n).padStart(3,'0')+'.png')).resize(876,493).png().toBuffer();
  parts.push({input:img,left:22+898*(i%2),top:22+515*Math.floor(i/2)})
 }
 await sharp({create:{width:1818,height:1567,channels:3,background:'#fbf5e9'}}).composite(parts).jpeg({quality:94,mozjpeg:true}).toFile(out);
})().catch(e=>{console.error(e);process.exitCode=1})
