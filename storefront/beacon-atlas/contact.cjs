// Inspect unmodified model renders and private references side by side. No source edits.
const fs = require('fs'), path=require('path'), sharp=require('sharp');
const [dest,size,files,...more]=process.argv.slice(2), [cols,w,h]=size.split('x').map(Number);
const names=[files,...more].filter(f=>f && fs.existsSync(f));const frame=h+24, n=Math.ceil(names.length/cols)
async function make(){
let panels=[],caps='';
for(let i=0;i<names.length;i++){
 let f=names[i], x0=w*(i%cols), y0=frame*Math.floor(i/cols);
 let {data,info}=await sharp(f).rotate().resize(w-2,h-2,{fit:'inside'}).png().toBuffer({resolveWithObject:true});
 panels.push({input:data,left:x0+Math.floor((w-info.width)/2),top:y0+Math.floor((h-info.height)/2)});
 let nm=path.basename(f,path.extname(f)).replaceAll('&','&amp;');
 caps+='<text text-anchor="middle" x="'+(x0+w/2)+'" y="'+(y0+h+16)+'" fill="#384340" font-family="Arial" font-weight="bold" font-size="14">'+nm+'</text>';
}
panels.push({input:Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+cols*w+'" height="'+n*frame+'">'+caps+'</svg>'),left:0,top:0});
await sharp({create:{width:cols*w,height:n*frame,channels:3,background:'#f1eddd'}}).composite(panels).jpeg({quality:93}).toFile(dest);}
make().catch(e=>{console.error(e);process.exit(1)})
