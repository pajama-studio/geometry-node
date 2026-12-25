'use strict'
const fs=require('fs'),p=require('path'),crypto=require('crypto'),zlib=require('zlib'),assert=require('assert')
global.window=global
const out=process.env.MD_OUT,kit=p.join(out,'Town-at-Work'),dir=p.join(kit,'Builder'),scratch=p.join(process.env.MD_WORK,'casts')
fs.mkdirSync(scratch,{recursive:true})
for(const s of ['catalogue.js','cast.js','samples.js'])require(p.join(dir,s))
const bank=new Map(),hash=b=>crypto.createHash('sha256').update(Buffer.from(b)).digest('hex')
for(const role of TownIndex.roles){
 const buf=fs.readFileSync(p.join(kit,role.model))
 assert(hash(buf)===role.sha256)
 const m=TownCast.read(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.length))
 if(TownSamples[role.number])assert(hash(zlib.gunzipSync(Buffer.from(TownSamples[role.number],'base64')))===role.sha256)
 bank.set(role.number,m)
}
const plans={},table=JSON.parse(fs.readFileSync(p.join(out,'Verification/Mixed-cast.json'))).results
function trial(name,recipe){
 const [number,face,hair,coat,lower,tool]=recipe
 const m=TownCast.build(TownIndex,bank,{number,face,hair,coat,lower,tool})
 assert(m.doc.meshes.length===(tool===-1?9:10))
 assert(m.doc.animations.length===2)
 const tris=m.doc.meshes.reduce((acc,mesh)=>acc+mesh.primitives.reduce((v,u)=>v+m.array(u.indices).length/3,0),0)
 fs.writeFileSync(p.join(scratch,name+'.glb'),Buffer.from(m.buffer))
 plans[name]={recipe,triangles:tris,sha256:hash(m.buffer)}
}
for(const {code}of TownIndex.roles)trial(code,table[code].recipe)
for(const [key,recipe]of Object.entries({Bread:[11,3,13,2,4,28],Counselor:[1,54,29,17,92,73],Tulips:[21,18,38,19,15,100],Sound:[6,66,74,68,44,96],Flag:[21,2,4,7,14,54],Signal:[38,22,16,36,28,72],Empty:[6,3,10,4,1,-1]}))trial(key,recipe)
assert.throws(()=>trial('Mismatch',[6,3,10,4,1,28]))
fs.writeFileSync(p.join(scratch,'cases.json'),JSON.stringify(plans,null,1))
console.log('Cast loaded',bank.size,'demos',Object.keys(TownSamples).length,'new combinations',Object.keys(plans).length)

