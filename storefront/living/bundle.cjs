const fs=require('fs'),path=require('path'),zlib=require('zlib'),esbuild=require('esbuild'),sharp=require('sharp');
const {examples,product,digest}=require('./arrange.cjs');
function buildTokens(d){for(let f of ['FONT-LICENCES.txt','Pajama.css'])fs.copyFileSync(path.join('templates/type',f),path.join(d,f))}
function write(p,data){fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,data)}
function read(p){return fs.readFileSync(p,'utf8')}
async function run(n,mode='full'){
 const {root,job,manifest:m}=product(n),d=path.join(job,'Tool'),g=path.join(job,'Guide'),sig=path.join(root,'Verification/Embedded.json');
 fs.mkdirSync(d,{recursive:true});fs.mkdirSync(g,{recursive:true});
 buildTokens(d);fs.renameSync(path.join(d,'FONT-LICENCES.txt'),path.join(g,'FONT-LICENCES.txt'));
 fs.copyFileSync('studio.css',path.join(d,'Studio.css'));
 const folder=path.dirname(path.dirname(require.resolve('three')));
 write(path.join(g,'THIRD-PARTY.txt'),'THREE.JS r'+require('three').REVISION+'\n\nThe offline viewer includes portions of Three.js and its OrbitControls and GLTFLoader modules. They are covered by the licence below.\n\n'+read(path.join(folder,'LICENSE'))+'\n\nThe bundled interface fonts are documented in FONT-LICENCES.txt.\n');
 const extra=n>=4&&fs.existsSync('./station'+n+'.cjs')?require('./station'+n+'.cjs'):null;
 let shell=read('studio.html'),sourceText=read('studio.js');
 if(n===10)({shell,sourceText}=require('./wind-shell.cjs').build(shell,sourceText,read,d,write));
 if(extra){
  const word=extra.word,heading=word[0].toUpperCase()+word.slice(1);
  shell=shell.replace('>Pool<','>'+heading+'<').replace('Pool starting',heading+' starting').replace('a creature','a model');
  sourceText=sourceText.replace("import * as tray from './tray.cjs';","const tray=require('./station.cjs')(require('./station"+n+".cjs'));")
   .replace('Tide pool',heading).replace('Build a pool',extra.title).replaceAll("'Pool'","'Stand'").replace('-pool.json','-'+word+'.json').replace("'-Pool'","'-"+heading+"'")
   .replaceAll(' in pool ',' in place ').replace('TidePool',extra.base).replace('My pool','My '+word).replace('Save pool','Save '+word).replace('Load pool','Load '+word).replace('Export pool GLB','Export '+word+' GLB');
 }
 if(n===7){
  shell=shell.slice(0,shell.indexOf('  <div class="tools" id="poolControls"'))+read('studio7.html')+shell.slice(shell.indexOf('  <div class="tools" id="windowControls"'));
  sourceText=(sourceText.slice(0,sourceText.indexOf('function selectBed('))+read('studio7.js')+sourceText.slice(sourceText.indexOf('try{heading()')))
   .replace("import * as tray from './tray.cjs';","import * as tray from './channel.cjs';")
   .replace("id==='Pool'?book.pool.bytes","typeof id==='string'?book.supports[id][level].bytes")
   .replace('state.ids[slot]=info.id;', 'if(state.beds){chooseItem(info.id);return}state.ids[slot]=info.id;')
   .replace('s.beds?6:1','s.beds?18:1').replace('-pool.json','-canal.json').replace("'-Pool'","'-Canal'")
   .replace('if(book.pool){renderer.shadowMap.enabled=', 'if(book.pool){const L=lights.key,dist=state.beds?Math.max(8,3.42*state.ids.length/3):6;L.position.set(-dist,dist*1.8,dist*1.166);L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-dist,right:dist,top:dist,bottom:-dist,near:.1,far:5*dist});L.shadow.normalBias=.013;L.shadow.camera.updateProjectionMatrix();renderer.shadowMap.enabled=')
   .replace('v.set(.027,.891,1)','v.set(.24,.774,1)').replace('.522*sz.x/camera.aspect','(.532*sz.x+.123*sz.z)/camera.aspect');
 }
 if(n===8){
  shell=shell.slice(0,shell.indexOf('  <div class="tools" id="poolControls"'))+read('studio8.html')+shell.slice(shell.indexOf('  <div class="tools" id="windowControls"'));
  shell=shell.replace('>Reverse action</label>', '><span>Reverse action</span></label>');
  sourceText=(sourceText.slice(0,sourceText.indexOf('function selectBed('))+read('studio8.js')+sourceText.slice(sourceText.indexOf('try{heading()')))
   .replace("import * as tray from './tray.cjs';","import * as tray from './conveyor.cjs';")
   .replace("id==='Pool'?book.pool.bytes","typeof id==='string'?book.supports[id][level].bytes")
   .replace('state.ids[slot]=info.id;', 'if(state.beds){chooseItem(info.id);return}state.ids[slot]=info.id;')
   .replace('const localTiming=()=>state.beds?state.beds[slot]:state;', 'const localTiming=()=>state;')
   .replace('tray.initial(i),level:state.level,cycle:state.cycle','tray.initial(i),level:i===3?1:state.level')
   .replace('cycle:state.cycle,phase,reverse','cycle:6,phase:0,reverse:false')
   .replace('s.cycle>18','s.cycle>(s.beds?60:18)')
   .replace('-pool.json','-line.json').replace("'-Pool'","'-Line'")
   .replace('mixer.setTime(cursor);dirty','mixer.setTime(cursor);followTin();dirty')
   .replace('camera.updateProjectionMatrix();focus();dirty=true;', 'camera.updateProjectionMatrix();if(following&&state.beds)followTin(true);else focus();dirty=true;')
   .replace('if(book.pool){renderer.shadowMap.enabled=', 'if(book.pool){anchor=null;tail=null;group.traverse(o=>{if(o.userData?.payload)anchor=o});const L=lights.key,dist=state.beds?Math.max(6,1.75*state.ids.length):6;L.position.set(-dist,dist*1.8,dist*1.166);L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-dist,right:dist,top:dist,bottom:-dist,near:.1,far:5*dist});L.shadow.normalBias=.009;L.shadow.camera.updateProjectionMatrix();renderer.shadowMap.enabled=')
   .replace('v.set(.027,.891,1)','v.set(-.23,.522,1)').replace('.522*sz.x/camera.aspect','(.548*sz.x+.137*sz.z)/camera.aspect')
 }
 if(n===9){
  shell=shell.replace('<button id="fit">Fit view</button>','<button id="detailFit">Fit pose</button><button id="fit">Fit loop</button>').replace('  <div class="tools" id="windowControls"',read('studio9.html')+'  <div class="tools" id="windowControls"')
   .replace('>Export GLB</button>','>Export loop GLB</button>');
  write(path.join(d,'Studio.css'),read('studio.css')+'\n'+read('studio9.css'));
  sourceText=sourceText.replace("try{heading();renderCards();bind();",read('studio9.js')+"\ntry{heading();renderCards();bind();bindRepair();")
   .replace('function focus(){','function focus(){zoomPose=false;')
   .replace('function play(enabled){','function play(enabled){if(enabled&&zoomPose)focus();')
   .replace("dispose(group);group=gltf.scene","clearFigure();dispose(group);group=gltf.scene")
   .replace('if(book.pool)syncPool();','updateRepair();')
   .replace('cursor=t;','cursor=t;markPose(t);')
   .replace('by(\'saveImage\').disabled=true;','by(\'saveImage\').disabled=true;repairReady(false);')
   .replace("by('saveImage').disabled=false;","by('saveImage').disabled=false;repairReady(true);")
   .replace("by('download').disabled=true;drawRefresh", "by('download').disabled=true;repairReady(false);drawRefresh")
   .replace("rigging=false;by('example')", "rigging=false;chosenID=-1;by('example')");
 }
 write(path.join(job,'START.html'),shell.replaceAll('@@TITLE@@',m.name.replaceAll('&','&amp;')).replace('@@SUB@@',m.subtitle.replaceAll('&','&amp;')));
 let light={...m,examples:examples(n),items:m.items.map(r=>({...r,files:Object.fromEntries(Object.entries(r.files).map(([l,rec])=>[l,{path:rec.path,bytes:rec.bytes,triangles:rec.triangles,seconds:rec.seconds,...(n===6||n===10?{sweep:rec.sweep,joints:rec.joints?.length||0}:n>=7?{sweep:rec.sweep}:{})}]))}))};
 if(n===10)require('./wind-shell.cjs').extras(light,root,d,read,write);
 if(n===9){
  let states=JSON.parse(read(path.join(root,'Verification/Resting.json')));
  for(let it of light.items)it.fittings=states.find(r=>r.id===it.id&&r.level===0&&r.pose===.5).anchors
 }
 if(n===7||n===8){
  light.supports={};light.pool=true;
  for(const id of (n===8?['RedTin','BlueTin']:['Basin','Plinth'])){
   light.supports[id]=[];
   for(const level of [0,1]){
    const code=id+'-'+level,buf=fs.readFileSync('build/temp/'+n+'bases/'+id+level+'.glb');
    write(path.join(d,'Data/'+code+'.js'),'window.storyFiles["'+code+'"]="'+zlib.gzipSync(buf,{level:8}).toString('base64')+'";\\n'.replace('\\n','\n'));
    const D=require('./merge.cjs').decode(buf).doc;
    light.supports[id][level]={bytes:buf.length,triangles:D.meshes.reduce((n,v)=>n+v.primitives.reduce((t,f)=>t+D.accessors[f.indices].count/3,0),0)}
   }
  }
 }
 if(n===3||extra){
  const code=extra?'Stand-0':'Pool-0';
  let base=fs.readFileSync('build/temp/'+n+'bases/'+(extra?.base||'StudyPool')+'.glb');
  let compressed=zlib.gzipSync(base,{level:8});
  write(path.join(d,'Data/'+code+'.js'),'window.storyFiles["'+code+'"]="'+compressed.toString('base64')+'";\n');
  let D=require('./merge.cjs').decode(base).doc;
  light.pool={bytes:base.length,triangles:D.meshes.reduce((n,v)=>n+v.primitives.reduce((t,f)=>t+D.accessors[f.indices].count/3,0),0)};
  for(let [j,it] of light.items.entries()){
   let files=Object.values(m.items[j].files);
   it.radius=Math.max(...files.map(f=>{
    let [a,b]=f.sweep||f.bounds;
    return Math.hypot(Math.max(Math.abs(a[0]),Math.abs(b[0])),Math.max(Math.abs(a[2]),Math.abs(b[2])))
   }));
  }
 }
 write(path.join(d,'Collection.js'),'window.PAJAMA='+JSON.stringify(light)+';\n');
 let source=await esbuild.build({stdin:{contents:sourceText,resolveDir:process.cwd(),sourcefile:'studio.js'},format:'iife',bundle:true,write:false,charset:'ascii',minify:true,legalComments:'inline',nodePaths:process.env.NODE_PATH.split(':'),platform:'browser',target:['es2020']});
 write(path.join(d,'Studio.js'),source.outputFiles[0].contents);
 if(mode==='ui')return;
 const report=[];
 for(let item of m.items){
  let id=String(item.id).padStart(3,'0');
  let picture=path.resolve('build/shots',n===1?'window':'set'+n,id+'.png');
  if(fs.existsSync(picture)){
   let dest=path.join(g,'Thumbs',id+'.jpg');fs.mkdirSync(path.dirname(dest),{recursive:true});
   await sharp(picture).flatten({background:n===1?'#192737':'#efece2'}).resize(247,247,{fit:'contain'}).jpeg({quality:87,mozjpeg:true}).toFile(dest);
  }else if(mode==='full')throw Error('Missing thumbnail '+picture);
  for(let [l,r] of Object.entries(item.files)){
   let key=id+'-'+l,src=fs.readFileSync(path.join(job,r.path));
   if(digest(src)!==r.sha256)throw Error('Bad master '+key);
   const compressed=zlib.gzipSync(src,{level:7});
   let file='Tool/Data/'+key+'.js',data='window.storyFiles['+JSON.stringify(key)+']="'+compressed.toString('base64')+'";\n';
   let dest=path.join(job,file);write(dest,data);
   report.push({file,bytes:data.length,sha256:digest(data),decodedSHA:digest(zlib.gunzipSync(compressed))})
  }
 }
 write(sig,JSON.stringify(report,null,2));console.log(n,report.length,'Embedded GLBs. Total',report.reduce((s,f)=>s+f.bytes,0));
}
if(require.main===module)run(+process.argv[2],process.argv[3]).catch(e=>{console.error(e);process.exitCode=1})
module.exports={run,write,read}
