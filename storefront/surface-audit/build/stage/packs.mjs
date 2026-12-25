// Run from build/stage with copied model tools. Inputs are never changed.
import fs from 'node:fs'
import path from 'node:path'
import { createHash } from 'node:crypto'
import { build } from './tools/emit.mjs'
import { native } from './tools/native.mjs'
import { NodeIO, Logger } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { MeshoptEncoder } from 'meshoptimizer'
import { gzipSync, gunzipSync } from 'node:zlib'
import { createRequire } from 'node:module'
const {MW,W,QA}=process.env
const req=createRequire(import.meta.url)
const {unpack}=req(W+'/snapshot-read.cjs')
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).setLogger(new Logger(Logger.Verbosity.ERROR))
const rows=p=>fs.readFileSync(W+'/'+p+'.jsonl','utf8').trim().split('\n').map(x=>JSON.parse(x))
const {registry}=JSON.parse(fs.readFileSync(MW+'/web/library.json'))
const input=rows('game').filter(r=>r.source.startsWith('scene/'))
const repairs=new Map([...rows('gallery'),...rows('sign')].map(g=>[g.aliases[0],g]))
const sha=b=>createHash('sha256').update(b).digest('hex')
const opaque=process.env.OPAQUE==='1'
const target=opaque?W+'/depth-pass':QA+'/Candidates/Mini-World'
fs.mkdirSync(target+'/scene',{recursive:true})
const adjusted={},hist=[]
const buf=a=>Buffer.from(a.buffer,a.byteOffset,a.byteLength)
function clean(pos,set,weights){
 if(!set)return {same:0,degenerate:0,set}
 const ids=new Map(),remap=[]
 for(let i=0;i<pos.length;i+=3){
  const k=pos[i]+','+pos[i+1]+','+pos[i+2]+(weights?','+weights[2*i/3]+','+weights[2*i/3+1]:'')
  if(!ids.has(k))ids.set(k,ids.size)
  remap.push(ids.get(k))
 }
 const seen=new Set(),keep=[]
 let same=0,degenerate=0
 for(let i=set.length-3;i>=0;i-=3){
  const a=set[i],b=set[i+1],c=set[i+2]
  const p=remap[a],q=remap[b],r=remap[c]
  if(p===q||p===r||q===r){degenerate++;continue}
  const e=3*a,f=3*b,g=3*c
  const x=pos[f]-pos[e],y=pos[f+1]-pos[e+1],z=pos[f+2]-pos[e+2],u=pos[g]-pos[e],v=pos[g+1]-pos[e+1],w=pos[g+2]-pos[e+2]
  if(Math.hypot(y*w-z*v,z*u-x*w,x*v-y*u)<2e-13){degenerate++;continue}
  const key=opaque?[p,q,r].sort((a,b)=>a-b):p<q&&p<r?[p,q,r]:q<r?[q,r,p]:[r,p,q]
  const label=key.join(',')
  if(seen.has(label)){same++;continue}
  seen.add(label);keep.push(c,b,a)
 }
 return {same,degenerate,set:Uint32Array.from(keep.reverse())}
}
for(const [name,old]of Object.entries(registry)){
 const r=input.find(d=>d.aliases[0]===name)
 if(!r)continue
 const b=fs.readFileSync(MW+'/web/public/'+r.source)
 if(sha(b)!==r.sha256)throw Error('Input changed '+r.source)
 let packet=b,meta={...old}
 const key=r.aliases.find(a=>repairs.has(a)),action=key?'Rebuilt from corrected source':'Packed index hygiene'
 if(key){
  const f=repairs.get(key);const glb=fs.readFileSync(QA+'/'+f.source)
  if(sha(glb)!==f.sha256)throw Error('Changed candidate')
  const doc=await io.readBinary(new Uint8Array(glb.buffer,glb.byteOffset,glb.byteLength))
  meta=old.native?await native(doc,old.file.slice(0,-6)):build(doc,old.file,name)
  if(meta.file!==old.file)throw Error('name '+meta.file+' / '+old.file)
  packet=fs.readFileSync('web/public/scene/'+meta.file)
 }
 if(!key&&old.native)continue
 let status
 if(!old.native){
   const raw=gunzipSync(packet),bin=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)
   const {pos,near,far,weights}=await unpack(meta,bin)
   const a=clean(pos,near,weights),c=clean(pos,far,weights)
   if(a.same+a.degenerate+c.same+c.degenerate===0&&!key)continue
   const head=new Uint32Array(bin,0,6)
   const v=raw.subarray(24,24+head[4])
   const u=MeshoptEncoder.encodeIndexBuffer(buf(a.set),a.set.length,4)
   const w=c.set?MeshoptEncoder.encodeIndexBuffer(buf(c.set),c.set.length,4):Buffer.alloc(0)
   const h=Uint32Array.from([head[0],head[1],a.set.length,c.set?.length||0,v.length,u.length])
   packet=gzipSync(Buffer.concat([buf(h),v,u,w]),{level:7})
   meta.near=h[2]/3;meta.far=(h[3]||h[2])/3
   status={near:a.same,far:c.same,degenerate:a.degenerate+c.degenerate}
 }
 fs.writeFileSync(target+'/'+r.source,packet)
 for(let alias of r.aliases)adjusted[alias]=meta
 hist.push({source:r.source,sha256:r.sha256,afterSHA256:sha(packet),aliases:r.aliases,action,status,original:old,revised:meta})
 console.log(name,action,old.near||0,meta.near||0)
}
function save(p,d){fs.writeFileSync(target+'/'+p,JSON.stringify(d,null,2)+'\n')}
save('registry-changes.json',adjusted);save('packet-checks.json',hist)
console.log('finished',hist.length,Object.keys(adjusted).length)
