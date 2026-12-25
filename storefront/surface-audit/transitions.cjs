// Exercise the unmodified production district() at both sides of the cutovers.
// Only the transport and optional new catalogue source are substituted.
const fs=require('fs'),path=require('path'),T=require('three'),assert=require('assert/strict'),esbuild=require('esbuild')
const {MW,GH,W,QA}=process.env,root=MW+'/web/',mode=process.argv[2]||'current'
const json=p=>JSON.parse(fs.readFileSync(p,'utf8'))
const reg=json(root+'library.json').registry
const original=fs.readFileSync(root+'scenery.js','utf8')
const loc=W+'/sim-'+mode+'.cjs'
const oldFactory='if (meta.type) return grow(meta)'
const activeFactory='if (meta.type) return assembleTree(await decode(meta))'
const code=mode==='field'?original.replace(original.includes(activeFactory)?activeFactory:oldFactory,'if (meta.type) return globalThis.integration(meta,loader)'):original
if(mode==='field')assert.notEqual(code,original,'Missing tree loader binding')
assert(code.includes('export function district('))
esbuild.buildSync({stdin:{contents:code+'\nexport {cultivar,library};',resolveDir:root,loader:'js'},bundle:true,platform:'node',format:'cjs',external:['three'],outfile:loc,logLevel:'silent'})
global.self=global
const sim=require(loc)
if(['deep','restore','planar'].includes(mode))Object.assign(sim.library.registry,json(W+(mode==='planar'?'/planar/':mode==='restore'?'/reinstate/':'/depth-pass/')+'registry-changes.json'))
if(mode==='candidate') Object.assign(sim.library.registry,json(QA+'/Candidates/Mini-World/registry-changes.json'))
const out=[]
const downloaded=new Set()
let assets=0
global.fetch=async url=>{
 if(!/^\/scene\/[a-zA-Z0-9_.-]+$/.test(url))throw Error('Unexpected URL '+url)
 downloaded.add(url)
 const p=['deep','restore','planar'].includes(mode)&&fs.existsSync(W+(mode==='planar'?'/planar':mode==='restore'?'/reinstate':'/depth-pass')+url)?W+(mode==='planar'?'/planar':mode==='restore'?'/reinstate':'/depth-pass')+url:mode==='candidate'&&fs.existsSync(QA+'/Candidates/Mini-World'+url)?QA+'/Candidates/Mini-World'+url:root+'public'+url
 return new Response(fs.readFileSync(p))
}
let failed
const loud=console.error
console.error=(...xs)=>{failed=xs[0];loud(...xs)}
const broad={intersectsBox:()=>true}
const sight={distanceToPoint:()=>400}
async function one(name,type,variant){
 const parent=new T.Group(),job=sim.district(parent)
 let x=0,z=0
 if(type==='tree'){
   for(let j=0;j<100;j++){x=j*.2734;if(sim.cultivar(name,x,z).variant===variant)break}
   assert.equal(sim.cultivar(name,x,z).variant,variant)
 }
 let d=type==='tree'?sim.cultivar(name,x,z):sim.library.registry[name]
 job.place(name,x,z)
 job.start()
 let baseline=parent.children.length
 job.update(x,z,0,17,sight,broad)
 let stop=Date.now()+15000
 while(!failed&&parent.children.length===baseline&&Date.now()<stop)await new Promise(r=>setImmediate(r))
 if(failed)throw failed
 assert.equal(parent.children.length,baseline+1,name)
 const main=parent.children[baseline]
 assert(main.isMesh,name)
 const frames=[]
 const levels=new Map()
 let prior=true
 const seen=new Set()
 for(let span of [9,17,34]){
  const k=Math.min(1.65,Math.max(.64,span/17))
  const ds=[0,.01,9,12.99,13,13.019,13.021,14.999,15.001,17.999,18.001,22,24.98,25,25.019,25.021,26,31,51]
  for(let i of [...ds,...ds.slice().reverse(),17.98,18.02,17,14.98,14.99,18.05,0]){
   const dist=type==='tree'?i/k:i
   job.update(x+dist,z,frames.length/24,span,sight,broad)
   assert.equal(parent.children.length,baseline+1)
   assert.equal(main,parent.children[baseline])
   assert.equal(main.visible,true)
   assert.equal(main.geometry.groups.length,0)
   assert.equal(main.geometry.drawRange.start,0)
   const count=Math.min(main.geometry.index.count,main.geometry.drawRange.count)/3
   assert(count>0 && Number.isInteger(count))
   let lod
   if(type==='tree'){
    lod=i<13.02?'near':i<25.02?'mid':'far'
    const attr=main.geometry.attributes
    assert.equal(attr.flex.itemSize,2)
    assert.equal(attr.bud.itemSize,4)
    assert(main.customDepthMaterial)
   }else{
    prior=dist<15||dist<18&&prior
    lod=prior?'near':'far'
    assert.equal(d[lod],count,name)
   }
   if(levels.has(lod))assert.equal(main.geometry,levels.get(lod))
   else levels.set(lod,main.geometry)
   seen.add(main.geometry);frames.push(count)
  }
 }
 const expected=type==='tree'?3:d.near===d.far?1:2
 assert.equal(seen.size,expected,'geometry count '+name)
 assert.equal(levels.size,type==='tree'?3:2)
 const released=new Set()
 for(const g of seen)g.addEventListener('dispose',()=>released.add(g))
 job.dispose();await new Promise(r=>setImmediate(r))
 assert.equal(released.size,expected)
 out.push({name,key:d.file,type,frames:frames.length,variant,geometries:seen.size,maxObjectsPerPlacement:1,levels:Object.fromEntries([...levels].map(([key,g])=>[key,Math.min(g.index.count,g.drawRange.count)/3]))})
 assets++
 if(assets%100===0)console.log(mode,assets)
}
async function main(){
 if(mode!=='field'){
  let files=new Set()
  for(const [key,m] of Object.entries(reg)){
   if(m.native||files.has(m.file))continue
   let id=Object.keys(reg).find(k=>reg[k].file===m.file&&!sim.cultivar(k,0,0))
   if(!id){id='archival-test/'+key;sim.library.registry[id]=sim.library.registry[key]}
   await one(id,'model',0)
   files.add(m.file)
  }
 }
 if(mode==='field'){
  const {loadGroveScenes}=await import(require('url').pathToFileURL(GH+'/Integration/grove-adapter.mjs'))
  global.integration=async (meta,loader)=>{
   const b=fs.readFileSync(GH+'/Integration/Trees/'+String(meta.id+1).padStart(3,'0')+'.glb')
   return loadGroveScenes(await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),''),meta)
  }
 }
 if(mode!=='candidate'&&!['deep','restore','planar'].includes(mode))for(let id=0;id<100;id++)for(let v of [0,1])await one('grove/'+id,'tree',v)
 const result={mode,placements:out.length,frames:out.reduce((a,b)=>a+b.frames,0),downloads:downloaded.size,tested:out}
 fs.writeFileSync(W+'/switches-'+mode+'.json',JSON.stringify(result,null,1))
 console.log(mode,'success',result.placements,result.frames)
}
main().catch(e=>{loud(e);process.exitCode=1})
