'use strict';
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const base=process.env.MD_OUT,work=process.env.MD_WORK,dest=path.join(base,'Room-to-Talk','Guide');
const r=JSON.parse(fs.readFileSync(path.join(base,'Verification','Recipes.json'),'utf8'));
async function batch(section,dir,keys,w,q){
  const folder=path.join(dest,section);
  fs.mkdirSync(folder,{recursive:true});
  const queue=keys.slice();
  async function one(){
    while(queue.length){
      const k=queue.shift();
      await sharp(path.join(work,dir,k+'.png')).resize(w).flatten({background:'#eee9da'}).jpeg({quality:q,mozjpeg:true}).toFile(path.join(folder,k+'.jpg'));
    }
  }
  await Promise.all([one(),one(),one()]);
  console.log(section,keys.length);
}
(async()=>{
 await batch('Rooms','shoot',r.themes,810,87);
 await batch('Parts','icons',Object.keys(r.parts),228,86);
})();

