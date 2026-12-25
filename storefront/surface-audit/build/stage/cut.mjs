// Correct only the two-sided packed render mesh. Leave all original sources as read-only inputs.
import fs from 'node:fs'
import {gzipSync,gunzipSync} from 'node:zlib'
import {createRequire}from'node:module'
import crypto from 'node:crypto'
import {MeshoptEncoder as E,MeshoptDecoder as D} from 'meshoptimizer'
const {W,MW}=process.env, source=W+'/reinstate',target=W+'/planar',read=f=>JSON.parse(fs.readFileSync(f)),req=createRequire(import.meta.url)
const {unpack}=req(W+'/snapshot-read.cjs'),buf=a=>Buffer.from(a.buffer,a.byteOffset,a.byteLength)
const sha=b=>crypto.createHash('sha256').update(b).digest('hex')
await Promise.all([E.ready,D.ready])
const dir=W+'/cuts';fs.mkdirSync(dir,{recursive:true})
const rewrite=process.argv[2]==='build'
if(rewrite)fs.cpSync(source,target,{recursive:true})
const changes=read(source+'/registry-changes.json'),history=read(source+'/packet-checks.json'),registry=read(MW+'/web/library.json').registry
const rows=fs.readFileSync(W+'/restore.jsonl','utf8').trim().split('\n').map(r=>JSON.parse(r))
let count=0,ncreated=0,removed=0,rewritten=0
for(let r of rows){
 if(!['Near','Shared'].includes(r.level))continue
 let key=r.aliases[0],file=r.source
 let meta={...(changes[key]||registry[key])}
 let src=fs.existsSync(source+'/'+file)?source+'/'+file:MW+'/web/public/'+file
 let packet=fs.readFileSync(src);if(sha(packet)!==r.sha256)throw Error(src)
 const raw=gunzipSync(packet),bin=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength),h=new Uint32Array(bin,0,6)
 const {near,far}=await unpack(meta,bin)
 let bytes=Buffer.alloc(h[1]*16)
 D.decodeVertexBuffer(bytes,h[1],16,raw.subarray(24,24+h[4]))
 const arr=[near,far].filter(Boolean),labels=[r,rows.find(x=>x.source===file&&x.level==='Far')]
 if(!rewrite) {
   for(let i=0;i<arr.length;i++){
    let path=dir+'/'+labels[i].id
    fs.writeFileSync(path+'.refs',buf(Uint32Array.from(arr[i])))
    fs.writeFileSync(path+'.ints',bytes)
   }
   count++
   continue
 }
 let out=[],newv=[],stats=[],loc=new Map()
 for(let k=0;k<arr.length;k++){
  const path=dir+'/'+labels[k].id+'.json'
  const indices=arr[k]
  if(!fs.existsSync(path)){out.push(indices);stats.push(null);continue}
  const {replace,vertices,deltaArea}=read(path)
  const base=[]
  for (let [ix,position,bary] of vertices){
   let pts=Array.from(indices.slice(3*ix,3*ix+3),i=>bytes.subarray(i*16,i*16+16))
   let extra=Buffer.alloc(16)
   for(let n=0;n<3;n++)extra.writeUInt16LE(position[n],2*n)
   for(let n=6;n<16;n++){
    let v=0
    for(let j=0;j<3;j++)v+=bary[j]*pts[j][n]
    extra[n]=Math.max(0,Math.min(255,Math.round(v)))
   }
   if(extra[15]!==pts[0][15]||!pts.every(p=>p[15]===extra[15]))throw Error('weight change')
   let look=extra.toString('hex')
   if(!loc.has(look)){loc.set(look,h[1]+newv.length);newv.push(extra)}
   base.push(loc.get(look))
  }
  let set=[]
  let skip=0
  for(let i=0;i<indices.length;i+=3){
   let patch=replace[i/3]
   if(!patch)set.push(indices[i],indices[i+1],indices[i+2])
   else{
    skip++
    for(let a of patch)set.push(a<0?base[-a-1]:a)
   }
  }
  if(set.length%3!==0||!set.length||set.some(q=>q===undefined))throw Error('broken replacement')
  rewritten+=skip;removed+=(indices.length-set.length)/3
  out.push(Uint32Array.from(set));stats.push({level:labels[k].level,replaced:skip,from:indices.length/3,to:set.length/3,deltaArea})
 }
 if(!stats.some(Boolean))continue
 let packed=Buffer.concat([bytes,...newv])
 let v=E.encodeVertexBuffer(packed,packed.length/16,16)
 let u=E.encodeIndexBuffer(buf(Uint32Array.from(out[0])),out[0].length,4)
 let w=far?E.encodeIndexBuffer(buf(Uint32Array.from(out[1])),out[1].length,4):Buffer.alloc(0)
 let head=Uint32Array.from([h[0],packed.length/16,out[0].length,far?out[1].length:0,v.length,u.length])
 let made=gzipSync(Buffer.concat([buf(head),v,u,w]),{level:7})
 fs.writeFileSync(target+'/'+file,made);count++;ncreated+=newv.length
 meta.near=out[0].length/3;meta.far=(out[1]?.length||out[0].length)/3
 for(let alias of r.aliases)changes[alias]=meta
 let prev=history.find(x=>x.source===file)
 if(!prev){prev={source:file,aliases:r.aliases,sha256:r.sha256,original:registry[key],action:'Planar clipping'};history.push(prev)}
 prev.revised=meta;prev.afterSHA256=sha(made);prev.planar=stats.filter(Boolean)
}
if(rewrite)for(let [f,d]of [['registry-changes.json',changes],['packet-checks.json',history]])fs.writeFileSync(target+'/'+f,JSON.stringify(d,null,2)+'\n')
console.log({count,ncreated,removed,rewritten})
