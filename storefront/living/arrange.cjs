const fs=require('fs'),path=require('path'),crypto=require('crypto'),zlib=require('zlib'),validator=require('gltf-validator');
const {combine,decode,plan}=require('./merge.cjs');
function product(n){
 const prefix='LW'+('0'+n).slice(-2)+'-',parent=process.env.BELL||path.resolve('build/stage'),folder=fs.readdirSync(parent).find(f=>f.startsWith(prefix));
 if(!folder)throw Error('Build the models before creating the library.');
 const root=path.join(parent,folder),job=path.join(root,folder.slice(5));
 const manifest=JSON.parse(fs.readFileSync(path.join(root,'Verification/Index.json'),'utf-8'));
 return {root,job,manifest,dir:folder.slice(5)}
}
function setup(n){
 const {job,manifest}=product(n);
 const data=(id,level=0)=>(n===7||n===8)&&typeof id==="string"?fs.readFileSync("build/temp/"+n+"bases/"+id+level+".glb"):fs.readFileSync(path.join(job,manifest.items.find(x=>x.id===id).files[level].path));
 return {data,wall:(ids,opt)=>combine(plan(ids,opt).map(p=>({...p,data:data(p.id,opt.level??0)})),{...opt,name:ids.length>1?'WindowWall':'Window'+String(ids[0]).padStart(3,'0'),clip:'AfterDark'})}
}
function examples(n){
 if(n===1)return [
 {title:'Quay at twilight',name:'Quay-at-twilight',ids:[1,13,81,51,65,34],opt:{columns:3,hour:19,lights:100,active:100,level:0,stagger:true}},
 {title:'The night shift',name:'The-night-shift',ids:[61,21,11,88,57,32,6,41,95,96,93,100],opt:{columns:4,hour:22,lights:75,active:67,level:1,stagger:true}},
 {title:'Day shift',name:'Day-shift',ids:[55,38,53,73],opt:{columns:4,hour:11,lights:25,active:75,level:1,stagger:true}}];
 return require('./layouts'+n+'.cjs').map(e=>({...e,ids:e.places.map(p=>p[0]),opt:{level:e.level}}));
}
function digest(data){return crypto.createHash('sha256').update(data).digest('hex')}
async function build(n){
 let {root,job,manifest}=product(n),{wall,data}=setup(n),notes=[];
 fs.mkdirSync(path.join(job,'Examples'),{recursive:true});
 for(let e of examples(n)){
  let slots=n===1?plan(e.ids,e.opt):e.places.map(([id,x,z,yaw=0,phase=0,size=1,h=e.seat??0,l=e.level])=>({id,offset:[x,h,z],rotate:yaw*Math.PI/180,phase,size,level:l}));
  let parts=n===1?null:slots.map(s=>({...s,data:data(s.id,s.level)}));
  if(e.base)parts.push({id:'Base',data:fs.readFileSync('build/temp/'+n+'bases/'+e.base+'.glb'),active:false});
  let raw=n===1?wall(e.ids,e.opt):n===8?require("./conveyor.cjs").bake(e.route,parts,e.name):combine(parts,{name:e.name,clip:e.name}),f='Examples/'+e.name+'.glb';
  let check=await validator.validateBytes(raw,{maxIssues:1000});
  let v=check.issues,doc=decode(raw).doc;
  let note={...e,file:f,slots,bytes:raw.length,sha256:digest(raw),nodes:doc.nodes.length,lights:doc.extensions?.KHR_lights_punctual?.lights?.length||0,channels:doc.animations?.[0].channels.length||0,errors:v.numErrors,warnings:v.numWarnings,infos:v.numInfos};
  console.log(e.name,raw.length,note.nodes,note.channels,v.numErrors,v.numWarnings,v.numInfos);
  if(v.numErrors+v.numWarnings)throw Error(JSON.stringify(v.messages.filter(x=>x.severity<2).slice(0,2)));
  fs.writeFileSync(path.join(job,f),raw);
  fs.writeFileSync(path.join(job,'Examples/'+e.name+'.json'),JSON.stringify(n===1?{pack:manifest.id,version:1,ids:e.ids,...e.opt}:{pack:manifest.id,version:1,title:e.title,...(e.route?{...e.route,columns:1,hour:19,lights:100,active:100,stagger:true}:{}),axis:'Y up, +Z front. Metres. Rotation in radians about +Y. Phase in 48ths of a cycle.',plinth:e.base||null,slots},null,2));
  notes.push(note)
 }
 fs.writeFileSync(path.join(root,'Verification/Examples.json'),JSON.stringify(notes,null,2));
}
module.exports={product,setup,examples,build,digest}
if(require.main===module)build(+process.argv[2]).catch(err=>{console.error(err);process.exitCode=1})
