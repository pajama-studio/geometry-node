const sharp=require('sharp'),path=require('path');
const dir=path.join(process.env.LAUNCH,'Quayside','Studio');
(async()=>{
for(const name of ['Wide-dusk','Social-dusk','Front-dusk','Vista-dusk','Bird-dusk']){
 const src=path.join(dir,name);
 const v=await sharp(src+'.png').jpeg({quality:93,chromaSubsampling:'4:4:4',optimiseCoding:true}).toFile(src+'.jpg');
 if(v.size>1000000)throw Error('Gallery upload budget exceeded')
 console.log(name,v.size,v.width,v.height)
}
})()
