// Re-encode release renders without private metadata. Preserve aspect ratio.
const fs=require('fs'),path=require('path'),sharp=require('sharp');
const {W,K,M,R}=process.env;
const indexed=JSON.parse(fs.readFileSync(path.join(W,'atlas-index.json'))).catalog;
const cards=path.join(K,'Guide/Cards');
fs.mkdirSync(cards,{recursive:true});
async function write(){
for(const m of indexed){
 const fn=path.join(W,m.id<=100?'towers':'harbour',m.label+'.png');
 await sharp(fn).jpeg({quality:90,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(path.join(cards,m.code+'.jpg'));
}
for(const f of fs.readdirSync(path.join(W,'plates')).filter(n=>/^\d\d-.*\.png$/.test(n)).sort()){
 const src=path.join(W,'plates',f);
 const name=path.basename(f,'.png'),num=parseInt(name,10);
 const dest=path.join(M,name+'.jpg');
 await sharp(src).jpeg({quality:95,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(dest);
 const sizes={1:1500,3:1150,6:1050,7:1920,9:1480,10:1200,14:1500,16:860,19:1500};
 if(sizes[num])await sharp(src).resize(sizes[num]).jpeg({quality:90,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(path.join(K,'Guide',num===14?'Island-panorama.jpg':name.slice(3)+'.jpg'))
}
}
write().catch(e=>{console.error(e);process.exit(1)})
