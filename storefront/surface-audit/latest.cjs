// Reuse the original placement harness and the local runtime, including its RNG consumption.
// Retain procedural architecture and fittings, not particles, scenery grass or crops.
const fs=require('fs'),{MW,W}=process.env,crypto=require('crypto'),esbuild=require('esbuild')
const pass=process.argv[2]||'mainland',updated=pass!=='mainland'&&pass!=='site0',focus=process.env.FOCUS
const sources=JSON.parse(fs.readFileSync(W+'/latest-source.json')).sha256
const sha=t=>crypto.createHash('sha256').update(t).digest('hex')
for(let [p,s] of Object.entries(sources))if(!process.env.FROZEN&&sha(fs.readFileSync(MW+'/'+p))!==s)throw Error('Input changed: '+p)
const web=MW+'/web/'
const text=p=>fs.readFileSync(web+p,'utf8')
const original=fs.readFileSync('placements.cjs','utf8')
let source=original.replace('islands.bin','latest.bin').replace('complete.json',updated?'after-mainland.json':'latest.json').replace('harbour.json',pass+'-harbour.json')
 .replace("between(land,'  const city = address(isle)','  const pts =')","between(land,'function islandRandom','// Build the grass')+between(land,'  const city = address(isle)','  if (isle.upland)')+between(land,'  const rng = islandRandom(isle)','  const pts =')")
 .replace(' placeModels(isle,g,g,place,cultivar,groveTree,library,address,coastal,mechanical)',`
 isle.province=[null,'farm','fir','glen','salt','rail'][map[i++]]
 if(map[i++]){
    isle.upland=[]
    for(let e=0;e<4;e++){const len=map[i++];isle.upland.push(Array.from(map.slice(i,i+len)));i+=len}
 }
 if(isle.upland||address(isle)==='1,1'){
   const extra=extraWorks(isle,place,cultivar,library,fit,land,between,address)
   if(extra){db.push(extra);main.push(extra);summary.batches=(summary.batches||0)+1}
 }else placeModels(isle,g,g,place,cultivar,groveTree,library,address,coastal,mechanical)`)
source=source.replace(" if(isle.upland||", " if(process.env.FOCUS && address(isle)!==process.env.FOCUS)continue; if(isle.upland||")
 .replace(" check();summary.islands++", " if(process.env.FOCUS)fs.writeFileSync(W+'/site-'+process.env.SITE+'.json',JSON.stringify(db));check();summary.islands++")
if(focus){process.env.SITE=pass;source=source.replace(updated?'after-mainland.json':'latest.json',pass+'-focus.json')}
const injection=text('joinery.js').replace('mesh.castShadow = type', 'mesh.userData.mold = type;mesh.castShadow = type')
let src=updated?fs.readFileSync(W+'/revision/country.js','utf8'):text('country.js')
const joined=`export * from './reach.js';export * from './meadow.js';export * as T from 'three';`+src.replace("import { kit, addPart } from './joinery.js'","import { kit, addPart } from '"+W+"/casts-"+pass+".cjs'")
fs.writeFileSync(W+'/casts-'+pass+'.cjs',esbuild.buildSync({stdin:{contents:injection,resolveDir:web},platform:'node',bundle:true,format:'cjs',write:false,external:['three','three/*']}).outputFiles[0].contents)
const b=esbuild.buildSync({stdin:{contents:joined,resolveDir:web},platform:'node',bundle:true,format:'cjs',external:['three','three/*'],write:false}).outputFiles[0].contents
fs.writeFileSync(W+'/snapshot-'+pass+'.cjs',b)
const {T,country,heightAt,plains,understory,growMeadow,meadowCover}=require(W+'/snapshot-'+pass+'.cjs')
const types={},meta=[],details={},cache=new Set(),stats={upland:0,meadow:0},modes=['Motion 0.330','Motion 2.720','Motion 4.980','Motion 9.110']
function capture(g,id,prov,time=0){
 const label='works/'+id, key=label+(time?'@'+time:'')
 let X=Infinity,Y=X,Z=X,R=-X,U=R,V=R,N=0,parts=[]
 for(let node of g.children)if(node.userData.tick)node.userData.tick(time)
 g.position.set(0,0,0);g.updateMatrixWorld(true)
 for(let m of g.children){
   const t=m.userData.mold
   if(!t||['grain','leaf','stone','cliff','pot'].includes(t))continue
   const geo=m.geometry,ix=geo.index?.array,pts=geo.attributes.position,n=(ix?ix.length:pts.count)/3
   for(let j=0;j<m.count;j++){
     const matrix=new T.Matrix4();m.getMatrixAt(j,matrix);matrix.premultiply(m.matrixWorld)
     if(t==='timber'&&matrix.elements[0]<0.026)continue
     const rgb=new T.Color();m.getColorAt(j,rgb)
     parts.push([matrix,pts,ix,n,t+'#'+j+' '+rgb.getHexString()])
     N+=n
   }
 }
 if(!N)return
 const buffer=Buffer.alloc(N*40),f=new Float32Array(buffer.buffer,buffer.byteOffset,N*10),u=new Uint32Array(buffer.buffer,buffer.byteOffset,N*10)
 let off=0,v=new T.Vector3(),objects=[],info=[]
 for(let [matrix,pts,ix,n,name]of parts){
   const np=pts.count,points=new Float32Array(np*3)
   for(let j=0;j<np;j++){
     v.fromBufferAttribute(pts,j).applyMatrix4(matrix);v.toArray(points,j*3)
     X=Math.min(X,v.x);R=Math.max(R,v.x);Y=Math.min(Y,v.y);U=Math.max(U,v.y);Z=Math.min(Z,v.z);V=Math.max(V,v.z)
   }
   let k=objects.length;objects.push(name)
   info.push([name,...matrix.elements.slice(12,15).map(x=>+x.toFixed(6))])
   for(let i=0;i<n;i++){
     for(let j=0;j<3;j++){
      let a=(ix?ix[i*3+j]:i*3+j)*3,w=off+j*3
      f[w]=points[a];f[w+1]=points[a+1];f[w+2]=points[a+2]
     }
     u[off+9]=k;off+=10
   }
 }
 const h=sha(buffer).slice(0,24),file=W+'/meshes/'+h+'.flat'
 if(!fs.existsSync(file))fs.writeFileSync(file,buffer)
 meta.push({id:h,level:time?'Motion '+time.toFixed(3):'Shared',source:label,aliases:[label],province:prov,faces:N,objects})
 details[key]=info
 return {key:label,x:0,y:0,z:0,turn:0,scale:1,x0:X,x1:R,z0:Z,z1:V,y0:Y,y1:U,building:true,live:false}
}
function extraWorks(isle,place,cultivar,library,fit,land,between,address){
 const id=address(isle),prov=isle.province
 const g=new T.Group(),[cx,cz]=isle.center
 g.position.set(cx,0,cz)
 const rng=new Function('isle',between(land,'function islandRandom','// Build the grass')+';return islandRandom(isle)')(isle)
 const models=new Function('place','parent','cultivar','library',fit+';return {place,fit}')(place,g,cultivar,library)
 const cover=new T.Group()
 for(const step of (isle.upland?plains:meadowCover)(cover,isle,rng)){}
 for(const m of cover.children){m.geometry?.dispose();m.material?.dispose()}
 cover.clear()
 const y=isle.upland?(x,z)=>heightAt(isle,x+cx,z+cz):undefined
 if(prov)country(g,models,isle,rng,y,understory(g,rng))
 else growMeadow(g,models,isle,rng,y)
 if(isle.upland)stats.upland++;else stats.meadow++
 types[prov||'meadow']=(types[prov||'meadow']||0)+1
 const extra=capture(g,id,prov)
 if(id==='3,-2'||id==='4,-2')for(const t of modes)capture(g,id,prov,+t.split(' ')[1])
 for(const m of g.children){m.geometry?.dispose();m.material?.dispose()}
 g.clear()
 return extra
}
new Function('require','extraWorks',source)(require,extraWorks)
if(!focus&&(stats.upland!==576||stats.meadow!==1))throw Error('Unexpected coverage')
fs.writeFileSync(W+'/'+pass+'.jsonl',meta.map(m=>JSON.stringify(m)).join('\n')+'\n')
fs.writeFileSync(W+'/'+pass+'-parts.json',JSON.stringify(details))
console.log({types,stats,records:meta.length,unique:new Set(meta.map(m=>m.id)).size,faces:meta.reduce((n,m)=>n+m.faces,0)})
