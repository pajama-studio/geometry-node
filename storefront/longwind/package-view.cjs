/* Build a local-file viewer. A small script holds each compressed GLB so
   no fetch, web server, add-on, network request or browser flags are needed. */
const fs=require('fs'),path=require('path'),zlib=require('zlib'),crypto=require('crypto')
const {join}=path,{K,R,W}=process.env,G=join(K,'Guide'),D=join(G,'Data'),P=join(G,'Pictures')
const sharp=require('sharp'),source='web',esbuild=require('esbuild')
const read=f=>JSON.parse(fs.readFileSync(f,'utf8'))
for(const target of [G,D,P])fs.mkdirSync(target,{recursive:true})
const hash=x=>crypto.createHash('sha256').update(x).digest('hex')
const project=read(join(R,'Engineering/catalogue.json')),scenes=read(join(K,'Route-layouts.json'))
const zones=Array.from(new Set(project.library.map(r=>r.region)))
const stories=[
 'Collect resin beside the post house. Follow the little brass spout from the bark to the waiting pail.',
 'Follow the windpump from the drying pans to the scales. A shallow punt waits at the boardwalk.',
 'Cross the ravine to the relay house, where a timber flume turns the wheel beside the sorting room.',
 'Open the farm gate and look past the hay wagon to the rows of carrots, cabbages and beans.',
 'A postal car noses onto the trestle. Watch the semaphore rise and the hand trolley lever rock.'
]
const displays=zones.map((name,i)=>{
 const levels=project.displayFiles.filter(e=>e.file.endsWith(scenes[i].scene+'.glb')).map(({file,detail,triangles,bytes,sha256})=>({url:file,detail,triangles,bytes,sha256}))
 const ids=new Set(scenes[i].placements.map(m=>m.id))
 const moving=project.library.filter(r=>ids.has(+r.id)&&Object.values(r.pivots).some(q=>q.motion))
 const roofs=project.library.filter(r=>ids.has(+r.id)&&'Roof' in r.pivots)
 return {id:'D'+(i+1),name,region:name,file:scenes[i].scene,base:'display',size:scenes[i].size,bottom:scenes[i].bottom,description:stories[i],levels,roofs:roofs.length,actions:moving.map(m=>m.name)}
})
const parts=project.library.map(({id,name,region,description,levels,base,pivots,extras,blender})=>({id,name,region,description,levels,base,extras,blender,roofs:Number('Roof'in pivots),actions:Object.entries(pivots).filter(([k,v])=>v.motion).map(([k,v])=>k)}))
function bundle(){
 for(const f of fs.readdirSync(source)){
  if(/\.(css|html|svg|txt)$/.test(f))fs.copyFileSync(join(source,f),join(['START.html','README.txt','SOFTWARE-LICENCE.txt','ART-LICENCE.txt'].includes(f)?K:G,f))
 }
 fs.writeFileSync(join(G,'catalogue.js'),'window.Longwind='+JSON.stringify({parts,displays})+';\n')
 esbuild.buildSync({entryPoints:[source+'/desk.mjs'],minify:true,bundle:true,legalComments:'none',format:'iife',platform:'browser',target:['es2020'],charset:'utf8',nodePaths:process.env.NODE_PATH.split(path.delimiter),outfile:join(G,'desk.js')})
}
async function disk(){
 let bytes=0,glbs=0
 const rows=[]
 for(const r of [...parts,...displays]){
  const scene=r.id[0]==='D'
  await sharp(scene?join(W,'photos',r.file+'.png'):join(W,'plates',r.id+'.png')).resize({width:scene?1250:528,withoutEnlargement:true}).webp({quality:91,effort:5}).toFile(join(P,r.id+'.webp'))
  for(let i=0;i<3;i++){
   const f=r.levels[i],raw=fs.readFileSync(join(K,f.url)),code=r.id+'-'+i
   if(hash(raw)!==f.sha256||raw.byteLength!==f.bytes)throw Error(f.url)
   const gz=zlib.gzipSync(raw,{level:8})
   const file=join(D,code+'.js')
   const text='window.LWData["'+code+'"]="'+gz.toString('base64')+'";\n'
   if(!zlib.gunzipSync(Buffer.from(text.split('"')[3],'base64')).equals(raw))throw Error(code)
   fs.writeFileSync(file,text)
   bytes+=text.length;glbs++;rows.push({code,raw:f.url,sha256:f.sha256,script:hash(text),n:text.length})
  }
 }
 fs.writeFileSync(join(W,'embedded.json'),JSON.stringify(rows,null,1))
 console.log(glbs+' files · '+bytes+' encoded bytes')
}
async function plates(){
 for(const name of ['Balance','Trestle','Paddles','Relay-Open','Desk']){
  const isScreen=name==='Desk'
  const out=join(P,name+'.webp')
  await sharp(join(W,isScreen?'screen':'photos',name+'.png')).resize({width:isScreen?1512:1060,withoutEnlargement:true}).webp({quality:isScreen?97:92,effort:5,smartSubsample:true}).toFile(out)
 }
}
if(process.argv[2]!=='data')bundle()
if(!['data','web'].includes(process.argv[2]))plates().catch(e=>{console.error(e);process.exitCode=1})
if(!['web','notes'].includes(process.argv[2]))disk().catch(e=>{console.error(e);process.exitCode=1})

