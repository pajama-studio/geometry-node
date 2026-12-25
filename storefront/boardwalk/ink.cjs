const fs=require('fs'),path=require('path'),sharp=require('sharp');
const W=process.env.W||path.join(__dirname,"build");
const ids=process.argv.slice(2).map(Number);
(async()=>{
for (const type of ['prints','tops']){
 let dir=path.join(W,type),files=fs.readdirSync(dir).filter(f=>f.endsWith('.svg')&&(!ids.length||ids.includes(parseInt(f))));
 let size=0;
 for(let i=0;i<files.length;i+=6){
  await Promise.all(files.slice(i,i+6).map(async f=>{
    let target=path.join(dir,f.replace(/svg$/,'png'))
    let b=await sharp(path.join(dir,f),{density:144}).flatten({background:'#ffffee'}).resize({width:type==='prints'?600:320}).png({compressionLevel:9,palette:true,effort:5,colours:type==='prints'?64:32,dither:0}).toFile(target);size+=b.size;
  }))
 }
 console.log(type,files.length,Math.round(size/1024)+" kB")
}
})().catch(e=>{console.error(e);process.exit(1)})
