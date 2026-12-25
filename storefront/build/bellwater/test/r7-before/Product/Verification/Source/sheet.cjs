// Local proofing montage. Raster sources are actual scene renders.
const path=require('path'), fs=require('fs'), sharp=require('sharp');
async function sheet(files,n,width,dest,asp=1.34,titles=true,extension='.png'){
 let height=Math.round(width/asp),dy=height+(titles?19:0),layers=[];
 for(const [i,f] of files.entries()){
  const top=Math.floor(i/n)*dy,left=i%n*width;
  const input=await sharp(f).resize(width-3,height-3,{fit:'contain',background:'#e2e4d9'}).png().toBuffer();
  layers.push({input,left,top});
  if(titles){
    const name=path.basename(f,extension).replace('&','and');
    layers.push({left,top:top+height,input:Buffer.from('<svg width="'+width+'" height="19"><text x="6" y="13" font-size="12" font-family="Helvetica" fill="#1e3933">'+name+'</text></svg>')});
  }
 }
 if(layers.length)await sharp({create:{width:width*n,height:Math.ceil(files.length/n)*dy,channels:3,background:'#f4f3e8'}}).composite(layers).jpeg({quality:93,chromaSubsampling:'4:4:4'}).toFile(dest);
}
if(require.main===module){
 const [dir,pattern,n,width,dest,asp]=process.argv.slice(2);
 const files=fs.readdirSync(dir).filter(s=>s.match(/\.(png|jpg)$/i)&&new RegExp(pattern).test(s)).sort().map(s=>path.join(dir,s));
 console.log(files.length);
 sheet(files,+n,+width,dest,+(asp||1.34)).catch(e=>{ console.error(e);process.exitCode=1});
}
module.exports=sheet;
