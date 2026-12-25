/* Serve the local decoder to an isolated headless test with no external routes. */
const fs=require('fs'),{chromium}=require('playwright'),esbuild=require('esbuild'),path=require('path'),zlib=require('zlib'),crypto=require('crypto')
const {MW,QA,W}=process.env,base=MW+'/web',folder=QA+'/Candidates/Mini-World'
const json=k=>JSON.parse(fs.readFileSync(k)),registry=json(base+'/library.json').registry,updates=json(folder+'/registry-changes.json')
let seen=new Set(),jobs=[]
for(let [key,m] of Object.entries(registry)){
 if(m.native||seen.has(m.file))continue
 seen.add(m.file)
 const revised=updates[key]||m
 if(revised.file!==m.file)throw Error('Unstable name')
 for(let candidate of [false,true]){
  let file=(candidate&&updates[key]?folder:base+'/public')+'/scene/'+m.file
  let meta=candidate?revised:m
  const src=fs.readFileSync(file)
  jobs.push({key,candidate,meta,src,sha256:crypto.createHash('sha256').update(src).digest('hex')})
 }
}
const bundle=opts=>esbuild.buildSync({bundle:true,platform:'browser',format:'iife',target:'chrome120',write:false,logLevel:'silent',...opts}).outputFiles[0].text
const worker=bundle({entryPoints:[base+'/decode-worker.js']})
const main=bundle({stdin:{contents:`import { treeBuffers } from './grow.js'
import { cultivar } from './arboretum.js'
import { unpack } from './decode.js'
window.syncGeometry={unpack,treeBuffers,cultivar}`,resolveDir:base,loader:'js'}})
async function run(){
 const opts={headless:true,args:['--no-first-run','--disable-background-networking']}
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
 const browser=await chromium.launch(opts)
 try{
 const page=await browser.newPage({serviceWorkers:'block'}),bad=[],errors=[]
 page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='log')console.log(m.text())})
 let requests=0
 await page.route('**/*',async route=>{
  let u=new URL(route.request().url())
  if(u.host==='audit.invalid'){
   if(u.pathname==='/')return route.fulfill({contentType:'text/html',body:'<!doctype html><meta charset="utf-8"><title>Local worker test</title><script src="main.js"></script>'})
   if(u.pathname==='/main.js')return route.fulfill({contentType:'application/javascript',body:main})
   if(u.pathname==='/decoder.js')return route.fulfill({contentType:'application/javascript',body:worker})
   let match=u.pathname.match(/^\/input\/(\d+)$/)
   if(match){requests++;return route.fulfill({contentType:'application/octet-stream',body:zlib.gunzipSync(jobs[+match[1]].src)})}
  }
  bad.push(u.pathname);return route.abort()
 })
 await page.goto('https://audit.invalid/')
 const logs=await page.evaluate(async jobs=>{
  const worker=new Worker('/decoder.js',{type:'module'}),pending=new Map()
  worker.onmessage=({data})=>{const promise=pending.get(data.id);pending.delete(data.id);data.error?promise.reject(Error(data.error)):promise.resolve(data.result)}
  worker.onerror=e=>{for(const p of pending.values())p.reject(Error(e.message));pending.clear()}
  async function compare(id,meta,bytes,source){
    const original=bytes?.slice(0)
    const response=new Promise((resolve,reject)=>{pending.set(id,{resolve,reject});worker.postMessage({id,meta,bytes},bytes?[bytes]:[])})
    if(bytes&&bytes.byteLength)throw Error('Transfer not detached')
    let expected=meta.type?window.syncGeometry.treeBuffers(meta):await window.syncGeometry.unpack(meta,original)
    const got=await response
    let fields=Object.keys(expected);if(Object.keys(got).length!==fields.length)throw Error('Field count')
    let total=0
    for(let k of fields){
     if(!got[k]&&!expected[k])continue
     if(got[k]?.constructor!==expected[k]?.constructor||got[k].length!==expected[k].length)throw Error(k)
     let a=new Uint8Array(expected[k].buffer),b=new Uint8Array(got[k].buffer)
     for(let i=0;i<a.length;i++)if(a[i]!==b[i])throw Error('Byte mismatch '+source+' '+k+' '+i)
     total+=a.length
    }
    const levels=meta.type?[got.index.length,got.ranges[1],got.ranges[0]]:[got.near.length,...(got.far?[got.far.length]:[])]
    if(!levels.every((m,i)=>m>0&&m%3===0&&(!i||m<=levels[i-1])))throw Error('Range mismatch '+source)
    if(!meta.type&&(got.near.length!==meta.near*3||got.far&&got.far.length!==meta.far*3))throw Error('Registry mismatch')
    return {source,bytes:total,triangles:levels.map(v=>v/3)}
  }
  const out=[]
  for(let j=0;j<jobs.length;j+=3){
   let group=jobs.slice(j,j+3)
   out.push(...(await Promise.all(group.map(async ({key,meta,candidate,sha256},i)=>{
     let b=await (await fetch('/input/'+(j+i))).arrayBuffer()
     return {...await compare(j+i,meta,b,key),candidate,sha256}
   }))))
  }
  console.log('Model transfers matched',out.length)
  for(let k=0;k<100;k++)for(let v of [0,1]){
   let t
   for(let q=0;q<100;q++){let m=window.syncGeometry.cultivar('grove/'+k,q*.2734,0);if(m.variant===v){t=m;break}}
   if(!t)throw Error('Missing cultivar')
   out.push(await compare(out.length,t,undefined,t.file))
  }
  if(pending.size)throw Error('Not finished')
  worker.terminate()
  return out
 },jobs.map(({src,...v})=>v))
 if(requests!==jobs.length||bad.length||errors.length||logs.length!==714)throw Error(JSON.stringify([requests,bad,errors,logs.length]).slice(0,280))
 const result={browser:browser.version(),date:new Date().toISOString(),requests,models:jobs.length,trees:logs.length-jobs.length,external:bad.length,errors:errors.length,totalBuffers:logs.reduce((n,x)=>n+x.bytes,0),compared:logs.length,logs}
 fs.writeFileSync(QA+'/Evidence/Breakdown/Worker-transport.json',JSON.stringify(result,null,1)+'\n')
 console.log('Success',logs.length,result.totalBuffers,result.browser)
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
