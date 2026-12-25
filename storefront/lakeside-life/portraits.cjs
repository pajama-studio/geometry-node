// Blender camera strips, assembled in one plate.
const sharp=require('sharp'),path=require('path');
async function main(){
 let cells=[];
 for(let i=0;i<4;i++){
    const input=await sharp(path.join(process.env.W,'studies','Town-Cast-'+i+'.png')).resize(1460).png().toBuffer();
    cells.push({input,left:20+1477*(i%2),top:20+672*Math.floor(i/2)})
 }
 await sharp({create:{width:2977,height:1367,background:'#F6F0E4',channels:3}}).composite(cells).jpeg({quality:93,chromaSubsampling:'4:4:4'}).toFile(path.join(process.env.O,'Verification','Studies','Sixteen-residents.jpg'))
}
main().catch(e=>{console.error(e);process.exit(1)})
