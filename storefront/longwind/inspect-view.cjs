const path=require('path'),fs=require('fs'),{chromium}=require('playwright'),esbuild=require('esbuild'),sharp=require('sharp')
const {W,H,K,NODE_PATH}=process.env
async function preview(files,views,destination){
 const code=esbuild.buildSync({entryPoints:['inspect-view.mjs'],bundle:true,write:false,nodePaths:NODE_PATH.split(path.delimiter),minify:true}).outputFiles[0].text
 const opts={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']}
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
 const browser=await chromium.launch(opts)
 try{
  const page=await browser.newPage({offline:true});page.on('pageerror',e=>console.error(e.message))
  await page.addScriptTag({content:code})
  for(let [id,file] of files){
   let input=fs.readFileSync(file).toString('base64')
   for(let [name,options] of (typeof views==='function'?views(id):views)){
    let png=await page.evaluate(async ([data,options])=>await window.draw(data,options),[input,options])
    input=null
    let out=destination+'/'+id+name+'.png'
    fs.writeFileSync(out,Buffer.from(png,'base64'))
   }
  }
 }finally{await browser.close()}
}
async function start(){
 let [_a,_b,idlist='1,28,41,53,61,81',name='houses',lod='Near',cols='3',span=314,opt='{}']=process.argv
 const place=W+'/preview/'+name
 fs.mkdirSync(place,{recursive:true})
 let f=K+'/GLB/'+lod
 let files=idlist.split(',').flatMap(x=>{let [a,b]=x.split('-').map(Number);return Array.from({length:(b||a)-a+1},(_,i)=>a+i)}).map(v=>{
  const id=String(v).padStart(3,'0'),match=fs.readdirSync(f).find(t=>t.startsWith(id))
  if(!match)throw Error('Missing '+id+' in '+f)
  return [id,f+'/'+match]
 })
 let views=JSON.parse(opt);views=Array.isArray(views)?views:[views]
 let list=views.map((v,i)=>[i?'_'+i:'',v])
 await preview(files,list,place)
 let q=[],n=0
 span=Number(span);cols=Number(cols)
 for(let [id] of files)for(let [suffix] of list){
  q.push({left:n%cols*span,top:Math.floor(n/cols)*span,input:await sharp(place+'/'+id+suffix+'.png').resize(span,span,{fit:'contain'}).png().toBuffer()})
  n++
 }
 await sharp({create:{width:cols*span,height:Math.ceil(n/cols)*span,channels:3,background:'#f4f3ed'}}).composite(q).jpeg({quality:94}).toFile(W+'/preview/'+name+'.jpg')
}
if(require.main===module)start().catch(e=>{console.error(e.stack);process.exitCode=1})
module.exports=preview
