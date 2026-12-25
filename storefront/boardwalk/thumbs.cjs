const fs=require('fs'),path=require('path'),sharp=require('sharp')
const W=process.env.W,K=process.env.K,out=path.join(K,'Guide','Views'),lib=path.join(W,'thumbnails'),all=JSON.parse(fs.readFileSync(path.join(W,'catalog.json')));
fs.mkdirSync(out,{recursive:true});fs.mkdirSync(lib,{recursive:true})
async function main(){
 let total=0;
 for(let i=0;i<100;i+=5){
  for(const [src,k] of [['under','print'],['grip','grip'],['side','edge'],['alpha','tile']]){
   const tile=path.join(W,'strips',src+'-'+all[i].id+'.png');
   if(!fs.existsSync(tile)){if(process.argv.includes('--partial'))continue;throw Error('Missing strip '+tile)}
   const data=await sharp(tile).metadata(),w=data.width/5,h=data.height;
   if(!Number.isInteger(w))throw Error('Horizontal crop');
   await Promise.all(all.slice(i,i+5).map(async(q,j)=>{
    let file=path.join(out,q.id+'-'+k+'.webp');
    const raw=await sharp(tile).extract({left:w*j,top:0,width:w,height:h}).png().toBuffer();
    let image=sharp(raw);
    if(k==='edge')image=image.rotate(90);
    await image.resize(k==='edge'?840:null,k==='edge'?null:738,{fit:'inside'}).webp({quality:86,effort:3}).toFile(file);
    if(k==='tile'){
     await sharp(raw).rotate(39,{background:'#00000000'}).resize({width:240,height:240,fit:'contain',background:'#00000000'}).png().toFile(path.join(lib,q.id+'.png'));
    }
   }));total+=5;
  }
 }
 console.log(total,'catalog views')
}
main().catch(e=>{console.error(e);process.exit(1)})
