import fs from 'node:fs'
import {gzipSync,gunzipSync} from 'node:zlib'
import {createRequire}from'node:module'
import crypto from 'node:crypto'
import {MeshoptEncoder} from 'meshoptimizer'
const {W,MW}=process.env, source=W+'/depth-pass',target=W+'/reinstate',read=f=>JSON.parse(fs.readFileSync(f)),require=createRequire(import.meta.url)
const {unpack}=require(W+'/snapshot-read.cjs'),buf=a=>Buffer.from(a.buffer,a.byteOffset,a.byteLength)
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
await MeshoptEncoder.ready
fs.cpSync(source,target,{recursive:true})
const changes=read(target+'/registry-changes.json'),history=read(target+'/packet-checks.json'),registry=read(MW+'/web/library.json').registry
for(let task of read(W+'/reinstate.json')){
 let meta={...(changes[task.key]||registry[task.key])}
 let file='scene/'+task.file
 let src=fs.existsSync(source+'/'+file)?source+'/'+file:MW+'/web/public/'+file
 let raw=gzipCopy(src)
 function gzipCopy(p){return gunzipSync(fs.readFileSync(p))}
 const ar=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)
 const {near,far}=await unpack(meta,ar)
 if(near.length!==task.nearCount*3||far.length!==task.farCount*3)throw Error('counts changed')
 const order=[],skip=new Set(task.omit)
 for(let i=0;i<far.length/3;i++)if(!skip.has(i))order.push(far[3*i],far[3*i+1],far[3*i+2])
 for(let i of task.add)order.push(near[3*i],near[3*i+1],near[3*i+2])
 if(order.length>=near.length)throw Error('far is heavier than near')
 const ix=Uint32Array.from(order)
 const h=new Uint32Array(ar,0,6)
 const w=MeshoptEncoder.encodeIndexBuffer(buf(ix),ix.length,4)
 const start=raw.subarray(24,24+h[4]+h[5]);h[3]=ix.length
 const bytes=gzipSync(Buffer.concat([buf(h),start,w]),{level:7})
 fs.writeFileSync(target+'/'+file,bytes)
 meta.far=ix.length/3
 let aliases=Object.keys(registry).filter(k=>registry[k].file===task.file)
 for(let alias of aliases)changes[alias]=meta
 let prev=history.find(x=>x.source===file)
 if(!prev){
  prev={source:file,aliases,sha256:sha(fs.readFileSync(src)),original:registry[task.key],action:'Far detail'};history.push(prev)
 }
 prev.afterSHA256=sha(bytes);prev.revised=meta
 prev.restored={components:task.groups,farRemoved:task.omit.length,nearReused:task.add.length}
}
for(let [f,d]of [['registry-changes.json',changes],['packet-checks.json',history]])fs.writeFileSync(target+'/'+f,JSON.stringify(d,null,2)+'\n')
console.log('Resolved',Object.keys(changes).length,'identifiers')
