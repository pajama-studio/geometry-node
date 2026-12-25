const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),esbuild=require('esbuild'),sharp=require('sharp');
const {join,resolve}=path, {readFileSync:read,writeFileSync:save}=fs;
const K=join(process.env.H,'Tidemarch'),G=join(K,'Guide'),W=process.env.W||'build';
const shared=resolve(process.env.SHARED||'../pajama-ui');
const fonts=resolve(process.env.FONTS||'../boardwalk/build/type');
const threePath=path.dirname(path.dirname(require.resolve('three')));
const info=p=>JSON.parse(read(p));
const allowDraft=process.argv.includes('--preview');
const modelFiles=['Tidemarch','Tidemarch-Travel','Tidemarch-Parked','Walker','Low-Water-Wharf','Great-Light','Tide-Drive','Short-Pier'];
const compressed=p=>zlib.deflateSync(read(join(K,p)),{level:6}).toString('base64');
const opening=read('web/guide.html','utf8');
function dims(data){
 const n=data.readUInt32LE(12),doc=JSON.parse(data.toString('utf8',20,20+n));
 let min=[1e6,1e6,1e6],max=[-1e6,-1e6,-1e6];
 for(const node of doc.nodes){
  const m=doc.meshes[node.mesh];if(!m)continue;
  const [x,y,z,w]=node.rotation,[dx,dy,dz]=node.translation;
  for(const prim of m.primitives){
   const a=doc.accessors[prim.attributes.POSITION],b=doc.bufferViews[a.bufferView];
   for(let i=0;i<a.count;i++){
    const o=28+n+b.byteOffset+i*12;
    const X=data.readFloatLE(o),Y=data.readFloatLE(o+4),Z=data.readFloatLE(o+8);
    let sx=2*(y*Z-z*Y),sy=2*(z*X-x*Z),sz=2*(x*Y-y*X);
    const ps=[X+w*sx+y*sz-z*sy+dx,-(Z+w*sz+x*sy-y*sx+dz),Y+w*sy+z*sx-x*sz+dy];
    for(let j=0;j<3;j++){min[j]=Math.min(min[j],ps[j]);max[j]=Math.max(max[j],ps[j])}
   }
  }
 }
 return {min,max}
}
async function build(){
 fs.mkdirSync(join(G,'Parts'),{recursive:true});
 require(join(shared,'bundle.cjs')).buildTokens(G,fonts);
 for(const x of ['styles.css','beacon.svg'])fs.copyFileSync(join('web',x),join(G,x));
 save(join(K,'START.html'),read('web/START.html','utf8').replace('<!-- FIELD GUIDE -->',opening));
 const parts=info(join(K,'Parts.json')),paints=info(join(W,'paint.json'));
 const sources={},archive={},examples=info(join(K,"Placement.json")).examples;
 for(const key of modelFiles){
  const name='GLB/'+key+'.glb';
  archive[key]=compressed(name);
  if(examples[key])sources[key]={...dims(read(join(K,name))),pivot:examples[key].title};
  else if(key==='Low-Water-Wharf')sources[key]={...dims(read(join(K,name))),pivot:'At zero on the ground, midway across the first row of landing squares.'};
  else {
   const rec=info(join(W,(key==='Tidemarch-Parked'?'Tidemarch':key)+'-three.json'));
   const [a,b]=rec.rest;
   sources[key]={min:[a[0],-b[2],a[1]],max:[b[0],-a[2],b[1]],pivot:key==='Walker'?'Ground directly below the hip pin. The leg extends along local +X.':'Ground below the centre of the deck. Dimensions are for the rest pose.'};
  }
 }
 for(const p of parts){
  archive[p.name]=compressed(p.path);
  const file=p.id.toString().padStart(3,'0');
  const dest=join(G,'Parts',file+'.webp');
  if(!allowDraft||!fs.existsSync(dest))await sharp(join(W,'portraits',file+'.png')).resize(268,268).webp({quality:91,alphaQuality:98}).toFile(dest);
 }
 const guideImages=['full','night','shop0','wharf','walker','plan','legs','drive','beacon','entry','tea','tender','lantern','rear','shop2'];
 for(const key of guideImages){
  const src=join(W,'photos',key+'.png');
  if(allowDraft&&!fs.existsSync(src))continue;
  await sharp(src).resize({width: ['full','wharf'].includes(key)?1250:900}).webp({quality:89}).toFile(join(G,key+'.webp'))
 }
 if(allowDraft){
  await sharp(join(W,'photos','lantern.png')).resize({width:780}).webp({quality:88}).toFile(join(G,'tower.webp'));
 }else{
  const names=['Great-Light-1','Great-Light-2'];
  const layers=[];
  for(const [i,key] of names.entries()){
   const image=await sharp(join(W,'photos',key+'.png')).resize({height:560}).png().toBuffer();
   const m=await sharp(image).metadata();
   layers.push({input:image,left:Math.round((i+.5)*430-m.width/2),top:0})
  }
  await sharp({create:{width:860,height:560,channels:3,background:'#f4f3ed'}}).composite(layers).webp({quality:92}).toFile(join(G,'tower.webp'))
 }
 save(join(G,'library.js'),'window.harbour='+JSON.stringify({parts,paints,sources,examples,archive})+';\n');
 await esbuild.build({entryPoints:['web/worktable.mjs'],minify:true,bundle:true,legalComments:'inline',format:'iife',target:'es2022',outfile:join(G,'worktable.js'),nodePaths:[path.dirname(threePath)],define:{'process.env.NODE_ENV':'"production"'}});
 fs.copyFileSync('web/ART-LICENCE.txt',join(K,'ART-LICENCE.txt'));
 save(join(K,'SOFTWARE-LICENCE.txt'),read('web/SOFTWARE-LICENCE.txt','utf8')+'\n\nThree.js r180, OrbitControls and GLTFLoader\n\n'+read(join(threePath,'LICENSE'),'utf8'));
 console.log('Worktable',Object.keys(archive).length,'models',paints.length,'finishes',sources['Low-Water-Wharf']);
}
build().catch(e=>{console.error(e);process.exitCode=1})
