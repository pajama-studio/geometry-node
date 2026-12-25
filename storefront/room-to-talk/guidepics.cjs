const path=require('node:path'),sharp=require('sharp'),fs=require('node:fs');
const w=process.env.MD_WORK,d=path.join(process.env.MD_OUT,'Room-to-Talk','Guide','Photos');
fs.mkdirSync(d,{recursive:true});
(async()=>{
 const shots={'Listening':1480,'First-Visit':1000,'Kit':1000,'Willow-House@Inside':1060,'Garden-Practice':1060,'Garden-Practice@Top':800,'Willow-House@Top':1200,
 'Individual@Parts':896,'Individual@Case':800,'Hand':800,'Palm':800,'Individual@Open':560,'Individual@Front':560,'Individual@Lift':560,'Individual@Cut':560,
 'Gallery':930,'Blocks':920,'Palette':750,'Signal':750,'GardenEntry':900};
 for(const [s,size] of Object.entries(shots)){
   await sharp(path.join(w,'shoot',s+'.png')).resize(size).jpeg({quality:87,mozjpeg:true}).toFile(path.join(d,s+'.jpg'));
 }
 for(const key of ['Studio','Plan'])await sharp(path.join(w,'UI',key+'.png')).jpeg({quality:92,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(path.join(d,key+'.jpg'));
})();
