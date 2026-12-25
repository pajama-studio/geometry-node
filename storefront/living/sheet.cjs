const sharp=require('sharp'),fs=require('fs');
async function sheet(target,files,col,w,h,g=3,color='#152330'){
 let base=sharp({create:{width:col*(w+g)+g,height:Math.ceil(files.length/col)*(h+g)+g,channels:3,background:color}});
 let tiles=[];
 for(let [i,x] of files.entries())if(x&&fs.existsSync(x)){
  let tile=await sharp(x).resize(w,h,{fit:'contain',background:color}).flatten({background:color}).png().toBuffer();
  tiles.push({input:tile,left:g+(i%col)*(w+g),top:g+Math.floor(i/col)*(h+g)})
 }
 await base.composite(tiles).jpeg({quality:93}).toFile(target);
}
module.exports={sheet};
if(require.main===module){const [,,file,c,w,h,...files]=process.argv;sheet(file,files,+c,+w,+h)}
