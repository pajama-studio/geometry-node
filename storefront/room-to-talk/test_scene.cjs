'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),zlib=require('node:zlib'),crypto=require('node:crypto');
const work=path.join(process.env.MD_WORK,'Exports'),dir=path.join(process.env.MD_OUT,'Room-to-Talk'),app=path.join(dir,'Builder');
fs.mkdirSync(work,{recursive:true});
for(const k of ['atlas.js','scene.js','Models/library.js'])require(path.join(app,k));
const d=RT_DATA,s=RTScene,source=fs.readFileSync(path.join(dir,'Library','Catalogue.glb'));
assert.deepEqual(source,zlib.gunzipSync(Buffer.from(globalThis.RT_BINARY,'base64')));
assert.equal(crypto.createHash('sha256').update(source).digest('hex'),d.catalogueSHA);
const lib=s.unpack(source.buffer.slice(source.byteOffset,source.byteOffset+source.length));
const keys=Object.keys(d.parts),themes=d.themes;
const allKey=s.trayCode(keys),report={version:d.version,samples:{},native:[],individualGLBs:0,changed:0,options:0,parts:0};
assert.deepEqual(s.trayKeys(allKey),keys);
for(const bad of [()=>s.trayKeys(''),()=>s.trayKeys('zz'),()=>s.trayKeys('0000'),()=>s.trayCode([]),()=>s.trayCode(['missing']),()=>s.prepare({part:'__proto__'}),()=>s.prepare({id:'Row5'}),()=>s.prepare({id:'Welcome',cut:'bad'}),()=>s.prepare({id:'Welcome',rotate:45})])assert.throws(bad);
function verify(data,stats){
 const b=Buffer.from(data.buffer,data.byteOffset,data.byteLength);
 assert.equal(b.readUInt32LE(0),0x46546c67);assert.equal(b.readUInt32LE(8),data.byteLength);
 const size=b.readUInt32LE(12),base=size+28;
 const j=JSON.parse(b.subarray(20,20+size).toString());
 const counts=j.meshes.map(m=>m.primitives.reduce((n,p)=>n+j.accessors[p.indices].count/3,0));
 assert.equal(j.scenes[0].nodes.length,stats.placed);
 assert.equal(j.buffers[0].byteLength,b.length-base);
 assert(j.bufferViews.every(v=>v.buffer===0&&v.byteOffset%4===0&&v.byteOffset+v.byteLength<=b.length-base));
 assert.equal(counts.reduce((a,c)=>a+c,0),stats.unique);
 assert.equal(j.nodes.reduce((a,n)=>a+(counts[n.mesh]||0),0),stats.triangles);
 assert(!j.images&&!j.buffers[0].uri);
 assert.equal(j.meshes.length,stats.meshes);
 return j;
}
function sample(key,state){
 const rows=s.prepare(state),stats=s.stats(rows),data=s.glb(lib,rows,key);
 verify(data,stats);
 const csv=s.csv(rows);assert.equal(csv.trim().split('\n').length,rows.length+1);
 fs.writeFileSync(path.join(work,key+'.glb'),data);
 fs.writeFileSync(path.join(work,key+'.csv'),csv);
 const hash=crypto.createHash('sha256').update(data).digest('hex');
 report.samples[key]={state,stats,bytes:data.length,hash};
}
function matching(o){
 const rows=s.prepare(o),base=d.files[o.id],tot=s.stats(rows);
 assert.equal(base.drawn,tot.triangles);assert.equal(base.stored,tot.unique);
 const expected=fs.readFileSync(path.join(dir,base.path+'.csv'),'utf8').trim().split('\n').slice(1).map(row=>{
   const i=row.split(',');return [i[1],+i[3],+i[4],+i[5],+i[6]];
 });
 for(const r of rows){
   const tolerance=.000006;
   const n=expected.findIndex(([k,x,y,z,t])=>r.key===k&&Math.abs((((r.deg-t+180)%360+360)%360)-180)<=tolerance&&Math.max(Math.abs(x-r.x),Math.abs(y-r.y),Math.abs(z-r.z))<=tolerance);
   assert(n>=0,JSON.stringify(r));
   const [,x,y,z]=expected[n];
   report.maximumDiscrepancyM=Math.max(report.maximumDiscrepancyM||0,Math.abs(x-r.x),Math.abs(y-r.y),Math.abs(z-r.z));
   expected.splice(n,1);
 }
 assert.equal(expected.length,0);
 report.native.push(o.id);
}
const groups=[...themes,...Object.keys(d.presets),'Row1','Row2','Row3','Row4'];
for(const group of groups){
 const opt=s.options(group);
 if(!group.startsWith('Row'))matching({...opt,cut:group==='Willow-House'?'closed':opt.cut});
 for(const cut of ['studio','open','closed','lift']){
  if(group==='Kit'&&cut!=='closed')continue;
  sample(group+'-'+cut,{...opt,cut});
  for(const rotate of [0,90,180,270])for(let i=0;i<16;i++){
    const o={...opt,cut,rotate,furnished:!!(i&1),people:!!(i&2),contents:!!(i&4),doors:!!(i&8)},r=s.prepare(o),stats=s.stats(r);
    assert(stats.placed&&stats.triangles&&stats.placed===r.length);
    assert(r.every(m=>[m.x,m.y,m.z,m.deg].every(Number.isFinite)));
    assert.equal(stats.rooms,o.assignment.length);
    if(!o.people)assert.equal(stats.people,0);
    if(cut!=='studio'&&o.doors)assert.equal(r.filter(m=>d.parts[m.key][1]==='Door').length,o.assignment.length);
    if(cut==='open'||cut==='studio')assert.equal(r.filter(m=>d.parts[m.key][1]==='Roof').length,0);
    if(!o.furnished)assert(!r.some(m=>m.plot>=0&&d.parts[m.key][1]==='People'));
    report.options++;
  }
 }
}
for(const group of ['Willow-House','Garden-Practice','First-Visit','Row1','Row2','Row3','Row4']){
 const o=s.options(group);
 for(let i=0;i<o.assignment.length;i++)for(const theme of themes){
  const a=o.assignment.slice();a[i]=theme;
  const rows=s.prepare({...o,cut:'closed',assignment:a,doors:true});
  const boxes=rows.filter(r=>d.parts[r.key][1]==='Shell');
  assert.equal(boxes[i].key,d.rooms[theme].box);
  assert.equal(new Set(boxes.map(r=>[r.x,r.y].join())).size,a.length);report.changed++;
 }
 sample(group+'-remix',{...o,cut:'closed',assignment:o.assignment.map((v,i)=>themes[(i+2)%8]),rotate:90,doors:true,contents:false});
 sample(group+'-empty',{...o,cut:'open',rotate:270,furnished:false,people:false});
}
const tray=s.prepare({tray:allKey});
for(const [i,r] of tray.entries()){
 const m=d.items[r.key],a=m.minimum,b=m.maximum;
 assert(Math.abs(r.z+a[2])<.00001);
 for(let j=0;j<i;j++){
   const u=tray[j],v=d.items[u.key];
   assert(r.x+a[0]>u.x+v.maximum[0]||r.x+b[0]<u.x+v.minimum[0]||r.y+a[1]>u.y+v.maximum[1]||r.y+b[1]<u.y+v.minimum[1]);
 }
 report.parts++;
}
for(const part of keys){
 const rows=s.prepare({part}),stats=s.stats(rows);
 assert.equal(stats.triangles,d.items[part].triangles);
 const j=verify(s.glb(lib,rows,part),stats);
 assert.deepEqual(j.nodes[0].translation,[0,0,0]);report.individualGLBs++;
}
sample('tray-all',{tray:allKey});sample('tray-people',{tray:s.trayCode(keys.filter(k=>d.parts[k][1]==='People'))});
sample('solo',{part:'Alma-Counselor'});
fs.writeFileSync(path.join(work,'Samples.json'),JSON.stringify(report,null,2)+'\n');
fs.writeFileSync(path.join(process.env.MD_OUT,'Verification','Studio-exports.json'),JSON.stringify(report,null,2)+'\n');
console.log('Matches',report.native.length,'combinations',report.options,'replacements',report.changed,'parts',report.parts,report.individualGLBs,'samples',Object.keys(report.samples).length);


