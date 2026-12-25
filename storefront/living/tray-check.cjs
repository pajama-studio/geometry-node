/* Check dynamic pool envelopes against the real pedestal and all exported placements. */
const assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),zlib=require('zlib');
const set=Number(process.argv[2]||3),config=set===3?{base:'StudyPool',radius:.398}:require('./station'+set+'.cjs');
const {product,digest}=require('./arrange.cjs'),{rows,initial,prepare,check}=set===3?require('./tray.cjs'):require('./station.cjs')(config);
const {root,job,manifest}=product(set);
const doc=path.join(root,'Verification'),read=p=>fs.readFileSync(p,'utf8');
const info=JSON.parse(read(path.join(doc,'Plinths.json'))),floor=JSON.parse(read(path.join(doc,'Footprints.json')));
const base=fs.readFileSync('build/temp/'+set+'bases/'+config.base+'.glb');
const assets=process.env.READER||job;
assert(zlib.gunzipSync(Buffer.from(read(path.join(assets,'Tool/Data/'+(set===3?'Pool':'Stand')+'-0.js')).split('="')[1].split('"')[0],'base64')).equals(base));
for(let v of floor.assemblies)assert.equal(v.positiveIntersections.length,0);
for(let v of info.bases){assert.equal(v.components,1);assert.equal(v.open+v.selfHits+v.pairs.length+Object.keys(v.decoration).length,0)}
const collection=JSON.parse(read(path.join(assets,'Tool/Collection.js')).split('window.PAJAMA=')[1].trim().slice(0,-1));
const refs=new Map(collection.items.map(i=>[i.id,i]));
let lowestGap=Infinity,margin=Infinity,trials=0;
for(let it of manifest.items){
 const s=initial();s.ids.fill(it.id);check(s);
 let layout=prepare(s,refs);
 for(let [j,slot]of layout.entries()){
  for(let f of Object.values(it.files)){
   let corners=f.sweep.flatMap(a=>f.sweep.map(b=>Math.hypot(a[0],b[2])));
   const bound=Math.max(...corners)*slot.size;
   margin=Math.min(margin,info.slotDistance[j][0]-bound);
   for(let [i,pt]of rows.entries())if(i!==j)lowestGap=Math.min(lowestGap,Math.hypot(pt[0]-rows[j][0],pt[1]-rows[j][1])-bound-config.radius);
   assert(bound<=config.radius+.00000001&&slot.size>0);trials++
  }
 }
}
assert(margin>.02&&lowestGap>.09);
const report={trials,items:manifest.items.length,method:'A circle enclosing all signed corners of each measured 49-key sweep. Per-model uniform scale limits. All yaw angles. Both LODs.',minimumPlanGapMetres:lowestGap,minimumDecorativeMarginMetres:margin,baseSHA256:digest(base)};
fs.writeFileSync(path.join(doc,'Tray.json'),JSON.stringify(report,null,2));console.log(trials,margin,lowestGap)

