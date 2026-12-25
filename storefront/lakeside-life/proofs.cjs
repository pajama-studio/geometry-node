// Local contact proofs generated from Blender camera studies for visual inspection.
const path=require('node:path'),fs=require('node:fs'),sharp=require('sharp');
async function run() {
 const [folder,base,w='354',cols='3',...filter]=process.argv.slice(2);
 let imgs=fs.readdirSync(folder).filter(x=>/\.(jpe?g|png)$/i.test(x));
 if(filter.length)imgs=imgs.filter(x=>filter.some(s=>x.toLowerCase().includes(s.toLowerCase())));
 if(!imgs.length)throw Error('No input');
 const x=Number(w),y=Math.ceil(x*.71),n=Math.min(+cols,imgs.length);
 const cells=[];
 for(const [i,k] of imgs.entries()){
    const input=await sharp(path.join(folder,k)).resize(x-4,y-5,{fit:'contain',background:'#e8e5de'}).png().toBuffer();
    const left=i%n*x,top=Math.floor(i/n)*(y+23);
    cells.push({input,left,top});
    cells.push({left,top:top+y-4,input:Buffer.from('<svg width="'+x+'" height="25" xmlns="http://www.w3.org/2000/svg"><text x="8" y="17" font-family="Helvetica" font-size="14" fill="#222">'+k.replaceAll('&','&amp;')+'</text></svg>')})
 }
 await sharp({create:{width:n*x,height:Math.ceil(imgs.length/n)*(y+23),channels:3,background:'#efede9'}}).composite(cells).jpeg({quality:88}).toFile(base);
}
run().catch(e=>{console.error(e);process.exit(1)})
