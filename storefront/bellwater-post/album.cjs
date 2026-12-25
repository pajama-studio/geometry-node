const fs=require('fs'),p=require('path'),sharp=require('sharp')
const {buildTokens}=require('../pajama-ui/bundle.cjs')
const {BW,POST,LIB}=process.env
const {join}=p
const proof=process.argv[2]==='proof',target=proof?join(BW,'album'):POST
const kit=join(target,'References')
fs.mkdirSync(kit,{recursive:true})
buildTokens(kit,join(LIB,'type'))
const cat=JSON.parse(fs.readFileSync(join(BW,'catalogue.json')))
async function run(){
 if(proof){
   // All working previews are kept outside the delivery directory.
   const {stampImage}=require('./overview.cjs')
   const dir=join(target,'Masters')
   fs.mkdirSync(dir,{recursive:true})
   fs.copyFileSync(join(BW,'proofs/album-check.jpg'),join(target,'overview.jpg'))
   for(let i=1;i<=100;i++){
      const name=String(i).padStart(3,'0')
      const prog=join(POST,name+'.webp'),edition=join(target,name+'.webp')
      const shot=join(BW,'shots',name+'.png')
      fs.copyFileSync(fs.existsSync(join(BW,'shots',name+'.json'))?shot:join(BW,'stage',name+'.png'),join(dir,name+'.png'))
      if(fs.existsSync(prog))fs.copyFileSync(prog,edition)
      else if(!fs.existsSync(edition)){
         const x=await stampImage(i,true)
         await sharp(x.toBuffer('image/png')).webp({quality:78,alphaQuality:100,effort:1}).toFile(edition)
      }
   }
 }else{
    if(JSON.stringify(cat.index)!==JSON.stringify(JSON.parse(fs.readFileSync(join(target,'index.json')))))throw Error('Viewer index out of sync')
    for(let e of cat.index){
      let n=String(e.id).padStart(3,'0')
      for(let f of [n+'.webp','Masters/'+n+'.png'])if(!fs.existsSync(join(target,f)))throw Error('Missing '+f)
    }
 }
 let shell=fs.readFileSync('album.html','utf8').replace('__CATALOGUE__',JSON.stringify(cat).replace(/</g,'\\u003C'))
 if(proof)shell=shell.replace('PAJAMA MINIATURES','COMPOSITION STUDY')
 fs.writeFileSync(join(target,'Album.html'),shell)
 console.log('Built',join(target,'Album.html'))
}
run().catch(e=>{console.error(e);process.exitCode=1})
