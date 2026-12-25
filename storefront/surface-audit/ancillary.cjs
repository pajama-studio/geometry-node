// Derive the quay's real rounded blocks and two boarding ladders using the game geometry generator.
const fs=require('fs'),es=require('esbuild'),{MW,W}=process.env
module.exports=async function({record,buffer,fromScene,sha,packArrays}){
 const root=MW+'/web/'
 const path=root+'scenery.js',ladder=root+'tidemarch.js'
 const code=fs.readFileSync(path,'utf8'),steps=fs.readFileSync(ladder,'utf8')
 const m=code.slice(code.indexOf('  function boxes('),code.indexOf('  function boxes(')+1800)
 const pick=m.slice(m.indexOf('function boxes'),m.indexOf('    const mesh = new T.Mesh('))+'    return pieces\n  }'
 const bar=steps.slice(steps.indexOf('function ladder('),steps.indexOf('export function walker('))
 if(!pick.includes('new RoundedBoxGeometry')||!bar.includes('new T.BoxGeometry'))throw Error('Changed generator')
 const bundle="import * as T from 'three'\nimport {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'\nconst reveal=()=>{},glow=()=>new T.Group()\n"+bar+'\n'+pick+'\nexport {boxes,ladder}'
 es.buildSync({stdin:{contents:bundle,resolveDir:root,loader:'js'},outfile:W+'/ancillary-output.cjs',bundle:true,platform:'node',format:'cjs'})
 const local=require(W+'/ancillary-output.cjs')
 function merged(pieces,source,tag,hash){
  let counts=pieces.map(x=>x.length/9)
  const n=counts.reduce((a,b)=>a+b,0)
  let {b,f,u}=buffer(n),cursor=0
  pieces.forEach((p,i)=>{
   for(let m=0;m<p.length;m+=9){
    for(let j=0;j<9;j++)f[cursor+j]=p[m+j]
    u[cursor+9]=i;cursor+=10
   }
  })
  record(b,{source,sha256:hash,aliases:[tag],level:'Generated',faces:n,objects:counts.map((_,i)=>tag+' '+i),ranges:counts})
 }
 const quay=fs.readFileSync(root+'quay.json'),rows=JSON.parse(quay).blocks
 if(process.argv[2]==='extras'){
   if(rows[0][3]!==84||rows[0][6]!=='977768')throw Error('Changed quay')
   rows[0][3]=83.96
  }
 const cover=local.boxes(rows).map(g=>(g.index?g.toNonIndexed():g).attributes.position.array)
 merged(cover,'web/quay.json#blocks','Quay blocks',process.argv[2]==='extras'?sha(Buffer.from(JSON.stringify(rows))):sha(quay))
 const cl=[]
 for(let k of [-1,1]){
  const q=local.ladder(k)
  q.updateMatrixWorld(true)
  q.traverse(m=>{
   if(m.isMesh)cl.push(m.geometry.toNonIndexed().applyMatrix4(m.matrixWorld).attributes.position.array)
  })
 }
 merged(cl,'web/tidemarch.js#ladder','Boarding ladders',sha(Buffer.from(steps)))
 const z=require('zlib')
 for(let k=0;k<5;k++){
  const file='art/prop'+k+'.mw',b=fs.readFileSync(k===3&&process.argv[2]==='extras'?process.env.QA+'/Candidates/Harbour/art/prop3.mw':root+'public/'+file)
  await fromScene(z.gunzipSync(b),{source:file,level:'Native prop',sha256:sha(b),aliases:[file]})
 }
}
