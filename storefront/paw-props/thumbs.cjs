"use strict"
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto')
const sharp=require('sharp')
sharp.concurrency(1)
const base=path.resolve("build/press/Paw-Island"),thumbs=path.join(base,"Guide/Thumbnails")
fs.mkdirSync(thumbs,{recursive:true})
async function create(){
 const content=JSON.parse(fs.readFileSync(path.join(base,"index.json")))
 const generated=[]
 for(const r of content){
  const name=String(r.id).padStart(3,"0")+".jpg"
  const input=path.join(base,r.preview)
  const src=fs.readFileSync(input),sha=crypto.createHash("sha256").update(src).digest('hex')
  const dst=path.join(thumbs,name),meta=await sharp(src).metadata()
  if(!(meta.width===896&&meta.height===896))throw Error(name)
  await sharp(src).resize(414,414).jpeg({quality:90,mozjpeg:false}).toFile(dst)
  generated.push({asset:r.key,id:r.id,sha256:sha,name})
 }
 fs.writeFileSync("build/thumb-check.json",JSON.stringify(generated,null,2))
 console.log(generated.length,"source renders indexed at 414 pixels")
}
create().catch(e=>{console.error(e);process.exitCode=1})
