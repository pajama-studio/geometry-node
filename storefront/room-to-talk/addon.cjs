'use strict';
const fs=require('node:fs'),path=require('node:path');
const base=process.env.MD_OUT,dir=path.join(base,'Room-to-Talk'),out=path.join(dir,'Add-on');
for(const k of ['atlas','scene'])require(path.join(dir,'Builder',k+'.js'));
const d=RT_DATA,s=RTScene;
const records=JSON.parse(fs.readFileSync(path.join(base,'Verification','Items.json'),'utf8')).library;
const lights=Object.fromEntries(Object.entries(records).filter(([,v])=>v.lights.length>0).map(([k,v])=>[k,v.lights]));
const programmes={};
for(const id of [...d.themes,'First-Visit','Willow-House','Garden-Practice','Kit']){
 const o=s.options(id),p=id==='Willow-House'?'closed':o.cut;
 const rows=s.prepare({...o,cut:'closed',doors:true}).map(r=>[r.key,r.x,r.y,r.deg,r.z,r.plot<0?'':String(r.plot+1).padStart(2,'0')+' '+r.area,r.area]);
 programmes[id]={rows,default:p==='studio'?'cut':'whole'};
}
const data={labels:d.labels,parts:d.parts,programmes,lights};
const template=fs.readFileSync(path.join(__dirname,'room_to_talk.template.py'),'utf8');
fs.mkdirSync(out,{recursive:true});
const script=template.replace('DATA={}','DATA='+JSON.stringify(data,null,1));
fs.writeFileSync(path.join(out,'room_to_talk.py'),script);
fs.copyFileSync(path.join(__dirname,'GPL-3.0-or-later.txt'),path.join(out,'GPL-3.0-or-later.txt'));
fs.copyFileSync(path.join(__dirname,'ART-LICENCE.txt'),path.join(dir,'ART-LICENCE.txt'));
console.log('Presets',Object.keys(programmes).length,'local lamps',Object.keys(lights).length,'source length',script.length);

