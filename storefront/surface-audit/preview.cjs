const {W,QA}=process.env,fs=require('fs'),sharp=require('sharp'),esbuild=require('esbuild')
const {chromium}=require('playwright'),{join,resolve,dirname}=require('path')
const folder=QA+'/Evidence/Draw-order',out=W+'/gpu'
const stream=k=>fs.readFileSync(W+'/'+k+'.jsonl','utf8').trim().split('\n').map(x=>JSON.parse(x))
const mode=process.argv[2]||'restore'
const orig=stream('game'),pass=stream(mode)
fs.mkdirSync(out,{recursive:true});fs.mkdirSync(folder,{recursive:true})
const read=p=>fs.readFileSync(p).toString('base64')
const opts={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']}
if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
async function go(){
 const t=esbuild.buildSync({entryPoints:['preview.mjs'],platform:'browser',format:'iife',write:false,minify:true,bundle:true,nodePaths:[dirname(dirname(dirname(require.resolve('three'))))]})
 const b=await chromium.launch(opts)
 try{
 const p=await b.newPage({offline:true})
 await p.setContent('<!doctype html><html lang="en"><title>Render order</title><body></body></html>')
 await p.addScriptTag({content:t.outputFiles[0].text})
 const results=[]
 let subjects=[['market/Stand-Tea','Far'],['market/Stand-Orchard','Far'],['bell/Lake-Bay','Far'],['house/07-*','Far'],['d2','Far'],['rail/Post','Near'],['boat','Near'],['market/Coffee-Mill','Far'],['qb/Pavement-3x3','Near'],['d15','Far']]
 for(let [n,l] of subjects){
  for(let [i,arr] of [orig,pass].entries()){
   const r=arr.find(x=>x.aliases.includes(n)&&x.level===l)
   const a=read(W+'/meshes/'+r.id+'.flat'),c=read(W+'/colors/'+r.id+'.paint')
   const name=n.replace(/[^a-zA-Z0-9-]/g,'-')+'-'+l+'-'+(i?mode:'original')
   let views=[]
   for(let [angle,vec] of [[.42,.722,1],[-.77,1.22,.46],[.18,.408,-1.21],[.925,.213,.28]].entries()){
    const [s,t,bits]=await p.evaluate(q=>window.draw(q),{source:a,ink:c,angle:vec})
    const [u,v]=[s,t].map(x=>Buffer.from(x.split(',')[1],'base64'))
    const [x,y]=await Promise.all([u,v].map(z=>sharp(z).removeAlpha().raw().toBuffer()))
    let different=0
    const mask=Buffer.alloc(x.length)
    for(let j=0;j<x.length;j+=3){
     const e=Math.max(...[0,1,2].map(k=>Math.abs(x[j+k]-y[j+k])))
     if(e>5){different++;mask[j]=111;mask[j+1]=61;mask[j+2]=180}
     else for(let k=0;k<3;k++)mask[j+k]=Math.round(x[j+k]*.32+168)
    }
    views.push({angle:vec,bits,different})
    if(!angle){
     fs.writeFileSync(out+'/'+name+'-forward.png',u)
     fs.writeFileSync(out+'/'+name+'-reverse.png',v)
     await sharp(mask,{raw:{width:832,height:744,channels:3}}).png().toFile(out+'/'+name+'-marked.png')
    }
   }
   console.log(name,views.map(x=>x.different).join('/'))
   results.push({model:n,lod:l,mode:i?mode:'original',faces:r.faces,sha256:r.sha256,views})
  }
 }
 fs.writeFileSync(out+'/'+mode+'-test.json',JSON.stringify(results,null,2))
 }finally{await b.close()}
}
go().catch(e=>{console.error(e);process.exitCode=1})
