// Round-trip the portable planner logic without a web server.
'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const output=process.env.MD_OUT||path.join(__dirname,'Output'),kit=path.join(output,'Lakeside-Life');
const dst=path.join(process.env.MD_WORK,'Exports');
fs.mkdirSync(dst,{recursive:true});
const folder=path.join(kit,'Builder');
require(path.join(folder,'atlas.js'));
require(path.join(folder,'scene.js'));
let binary=fs.readFileSync(path.join(kit,'Library/Catalogue.glb'));
let model=LLScene.unpack(binary.buffer.slice(binary.byteOffset,binary.byteOffset+binary.byteLength));
let catalogue=JSON.parse(fs.readFileSync(path.join(output,'Verification/Build.json'))),records={};
let chosen=new Set();
for(let [name,layout] of Object.entries(LL_DATA.presets)){
  const p=LLScene.prepare('town',layout);
  assert.equal(LLScene.write(LLScene.read(layout)),layout);
  let expected=catalogue[name],s=LLScene.stats(p);
  assert.equal(s.placed,expected.parts);assert.equal(s.triangles,expected.placed_triangles);
  assert.equal(s.unique,expected.stored_triangles);
  let csv=fs.readFileSync(path.join(kit,'Town',name+'.csv'),'utf8').trim().split(/\r?\n/).slice(1);
  for(let [i,s] of p.entries()){
    let row=csv[i].split(',');
    assert.equal(s.key,row[1]);
    assert.ok([s.x,s.y,s.z,s.deg].every((n,j)=>Math.abs(n-Number(row[j+3]))<.00001));
  }
}
for(const bad of ['NOPE','LL1-X2','LL1-A4','LL1-T4','LL1-','LL1-R0-P1P1','LL1-R0--T2','LL1-R1G1F2V0','LL1-R1-T0-P1-F0']){
  assert.throws(()=>LLScene.read(bad));
}
const turns=Object.keys(LL_DATA.blocks).flatMap(k=>[0,1,2,3].map(i=>k+i));
let pairs=0;
for(const a of turns){
 const p=LLScene.plan('LL1-'+a);
 for(const b of turns){
   let n=p.length+LLScene.plan('LL1-'+b).length-13;
   for(let sep of ['','-']){
     let l=LLScene.plan('LL1-'+a+sep+b);
     assert.equal(l.length,n);pairs++;
   }
 }
}
function sample(title,kind,name,opts={}){
  const rows=LLScene.prepare(kind,name,opts);
  const stats=LLScene.stats(rows);
  const raw=LLScene.glb(model,rows,title);
  const f=title+'.glb';
  fs.writeFileSync(path.join(dst,f),raw);
  records[title]={kind,name,opts,stats,rows,bytes:raw.length};
  console.log('Trial',title,stats.placed,stats.triangles,raw.length);
}
sample('Primary','town',LL_DATA.presets['Lakeside-Town']);
sample('Alternate','town',LL_DATA.presets['Weekend-by-Rail']);
sample('Clockwise','town','LL1-V3I1R0-B2T2G3',{figures:false,traffic:false,cut:'ground'});
sample('Repeat','town','LL1-F3F2',{cut:'open'});
sample('Alley','town','LL1-G0-P3');
sample('Signaller','part','Silas-Signal',{turn:1});
sample('Roll','part','Map-Roll',{turn:3});
for(const [n,id] of Object.keys(LL_DATA.rooms).entries())sample('Room-'+id,'rooms',id,{turn:n%4});
for(const [n,id] of Object.keys(LL_DATA.sets).entries())sample('Set-'+id,'sets',id,{turn:n%4});
sample('Lobby','rooms','Lakeside-Inn',{turn:2,cut:'ground'});
let liftTests=0;
for(const [n,id] of Object.keys(LL_DATA.rooms).entries()){
 const preset=LL_DATA.rooms[id];
 for(const lift of [0,.25,2.75,4.5,6]){
   const rows=LLScene.prepare('rooms',id,{lift});
   assert.equal(rows.length,preset.length);
   rows.forEach((r,i)=>{
     const upper=id==='Lakeside-Inn'&&preset[i][4]>=LL_DATA.upper-.0001;
     assert.ok(Math.abs(r.z-preset[i][4]-(upper?lift:0))<.000001);
     assert.equal(r.lift||0,i===0?lift:0);
   });
   assert.equal(LLScene.rise(rows[0],'Roof'),lift*(id==='Lakeside-Inn'?2:1));
   if(id==='Lakeside-Inn')assert.equal(LLScene.rise(rows[0],'Ceiling lights'),lift);
   assert.equal(LLScene.rise(rows[0],'Walls'),0);
   liftTests++;
 }
 sample('Raised-'+id,'rooms',id,{turn:(n+1)%4,lift:[.25,3.75,4.5,6][n%4]});
}
for(const x of [-.25,6.25,4.2,Infinity,NaN,'4.5',null]){
 assert.throws(()=>LLScene.prepare('rooms','Lakeside-Inn',{lift:x}));
}
assert.throws(()=>LLScene.prepare('rooms','Lakeside-Inn',{lift:1,cut:'ground'}));
assert.throws(()=>LLScene.prepare('town','LL1-R0',{lift:3}));
sample('Pavilion','rooms','Concert-Pavilion',{figures:false,cut:'open'});
sample('Darkroom','rooms','Silverlight',{cut:'open'});
// Consume the exact bytes saved by the browser. Compare each binary to a
// reconstruction using its actual scene title as well as the expected poses.
const allKeys=Object.keys(LL_DATA.parts);
for(const bad of ['','q','**','zz','0000','00zz','00'.repeat(401)])assert.throws(()=>LLScene.trayKeys(bad));
assert.throws(()=>LLScene.trayCode([]));assert.throws(()=>LLScene.trayCode(['no-file']));assert.throws(()=>LLScene.trayCode(['Jules-Sorting','Jules-Sorting']));
const traySample=['Ada-Boarding','Postal-Van','Tag-Suitcase','Letter-Pillar','Signal-Hut','Potted-Palm'];
let trayCount=0,trayPairs=0;
function checkTray(keys){
 const code=LLScene.trayCode(keys);
 assert.deepEqual(LLScene.trayKeys(code),keys);
 const {rows,gap,size}=LLScene.tray(code);
 const placed=rows.map(([id,x,y,turn,z])=>{
   let {minimum:m,maximum:M}=LL_DATA.items[id];
   assert.ok(Math.abs(z+m[2])<1e-5);
   assert.ok(x+m[0]>=-size[0]/2-1e-4&&x+M[0]<=size[0]/2+1e-4&&y+m[1]>=-size[1]/2-1e-4&&y+M[1]<=size[1]/2+1e-4);
   return [x+m[0],x+M[0],y+m[1],y+M[1]];
 });
 for(const [i,a] of placed.entries())for(const b of placed.slice(i+1)){
    trayPairs++;
    assert.ok(Math.max(a[0]-b[1],b[0]-a[1],a[2]-b[3],b[2]-a[3])>=gap-.0001);
 }
 trayCount++;return code;
}
for(let [id] of Object.entries(LL_DATA.labels))checkTray(allKeys.filter(k=>LL_DATA.parts[k][0]===id));
for(let label of new Set(allKeys.map(k=>LL_DATA.parts[k][1])))checkTray(allKeys.filter(k=>LL_DATA.parts[k][1]===label));
sample('All-parts','tray',checkTray(allKeys));
sample('Tray-with-turn','tray',checkTray(traySample),{turn:3,cut:'open'});
sample('Tray-people','tray',checkTray(LL_DATA.people),{turn:2});
sample('Tray-rail','tray',checkTray(['Station-track-3x3','Leat-3x3','Sidewalk-3x3','Lake-Railcar','Street-3x6','Rowing-Skiff']),{turn:1});
sample('Tray-tiny','tray',checkTray(['Return-Tickets']));
const ui=path.join(process.env.MD_WORK,'UITest');
function download(title,kind,name,opts={}){
 const f=title+'.glb', file=path.join(ui,f);
 const bytes=fs.readFileSync(file);
 const header=JSON.parse(bytes.subarray(20,20+bytes.readUInt32LE(12)).toString('utf8'));
 const rows=LLScene.prepare(kind,name,opts),stats=LLScene.stats(rows);
 const rebuilt=Buffer.from(LLScene.glb(model,rows,header.scenes[0].name));
 // ECMAScript permits platform-specific last bits for sin and cos.
 const decoded=JSON.parse(rebuilt.subarray(20,20+rebuilt.readUInt32LE(12)).toString('utf8'));
 const body=b=>b.subarray(28+b.readUInt32LE(12));
 assert.ok(body(bytes).equals(body(rebuilt)),title+' geometry is inconsistent');
 let deviation=0;
 for(const [i,node] of header.nodes.entries()){
   if(!node.rotation)continue;
   const expected=decoded.nodes[i].rotation;
   for(const [j,v] of node.rotation.entries())deviation=Math.max(deviation,Math.abs(v-expected[j]));
   node.rotation=expected;
 }
 assert.ok(deviation<1e-12,title+' rotations differ');
 assert.deepStrictEqual(header,decoded,'Complete glTF metadata differs for '+title);
 const id='Download-'+title;
 fs.copyFileSync(file,path.join(dst,id+'.glb'));
 if(title==='Custom'||title==='Separated')assert.equal(fs.readFileSync(path.join(ui,title+'.csv'),'utf8'),LLScene.csv(rows));
 if(title==='Separated'){
  const first=LLScene.csv(rows).split('\r\n')[1].split(',');
  assert.equal(first[9],'4.5');assert.equal(first[10],'4.5');assert.equal(first[11],'9');
 }
 records[id]={kind,name,opts,stats,rows,bytes:bytes.length,source:'browser',deviation};
 console.log('Verified download bytes',title,bytes.length);
}
download('Separated','rooms','Lakeside-Inn',{lift:4.5});
download('Lobby','rooms','Lakeside-Inn',{cut:'ground'});
download('Passenger','part','Ada-Boarding',{turn:2});
download('Glasshouse','sets','V',{cut:'open',figures:false});
download('Custom','town','LL1-R1V2-B3P0',{figures:false,traffic:false});
download('Town','town',LL_DATA.presets['Lakeside-Town']);
download('Selection','tray',LLScene.trayCode(traySample),{turn:1,cut:'open'});
download('Waterfront','sets','H',{cut:'ground'});
const data={pairs,liftTests,rejectedLifts:9,invalid:9,trays:trayCount,trayPairs,invalidTrays:10,samples:records};
fs.writeFileSync(path.join(dst,'Samples.json'),JSON.stringify(data));
console.log('Prepared',Object.keys(records).length,'raw GLB exports');
