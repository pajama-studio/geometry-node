// Record paired inspection views of the final extracted package.
'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const sheet=require('./sheet.cjs'),sharp=require('sharp');
const {W,O,BW_TEST_KIT,K}=process.env,kit=BW_TEST_KIT||K;
const join=path.join,read=x=>JSON.parse(fs.readFileSync(join(O,'Verification',x+'.json')));
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const root=join(O,'Verification','Review'),checks=join(W,'checks');
fs.mkdirSync(root,{recursive:true});
const photos={},notes={},all=new Set();
function register(entries){
 for(const [key,v] of Object.entries(entries)){
    if(key==='file')continue;
    assert(!photos[key],key);
    photos[key]=v;
    const f=join(checks,key+'.png');
    assert.equal(v.sha256,sha(f),key);
 }
}
const lenses=['target','delta','span','pixels'];
function twins(name,topics){
 return topics.flatMap(t=>{
   const pair=['Blend','GLB'].map(format=>name+'-'+format+'-'+t);
   for(const fld of lenses)assert.deepEqual(photos[pair[0]][fld],photos[pair[1]][fld],name+t+fld);
   return pair;
 });
}
async function add(slug,description,keys,n,w,asp=1.31){
 const files=keys.map(k=>join(checks,k+'.png'));
 const output=join(root,slug+'.jpg');
 assert(keys.length>0);
 for(const k of keys)if(k in photos){assert(!all.has(k),k);all.add(k)}
 await sheet(files,n,w,output,asp);
 const {width,height}=await sharp(output).metadata();
 notes[slug]={description,sha256:sha(output),size:[width,height],count:keys.length,images:Object.fromEntries(keys.map((k,i)=>[k,sha(files[i])]))};
 console.log(slug,keys.length,width,height);
}
async function main(){
 const people=read('Crew-lenses');
 for(const fmt of ['Blend','GLB']){
   const file=fmt==='Blend'?'Scenes/Last-Turn.blend':'GLB/Last-Turn.glb';
   assert.equal(people[fmt].file,sha(join(kit,file)));
   register(people[fmt]);
 }
 for(const key of ['Building-fleet-lenses','Street-lenses','Kerb-photos','Edge-photos'])register(read(key));
 register(read('Keel-fit').photos);
 await add('01-Crew','The complete two-person gesture. The native scene is on the left of each pair, with its reimported GLB on the right.',twins('Crew',['Face','Left','Right','Back','Work']),2,888,1.326);
 await add('02-Hands','Both sides of the working grips and the open hand. Each consecutive pair uses identical light and lens settings.',twins('Crew',['Crank','Wrist','Pause','Thumb','Grip','Opposition','Feed','Return']),4,618,1.201);
 await add('03-Bends-and-support','Seated weight, knee bends, shoes, heels and sleeve junctions. Contact distances appear in Reopened.json.',twins('Crew',['Seated','Knees','Heel','Seat','Boots','Elbow']),4,606,1.201);
 const models=['Engine-Hall','Lake-Bay','Watch-Tower','Dry-Store','Mess-House'];
 await add('04-Buildings','Every building is shown on all four sides across the first two columns, then from above, then with the roof hidden.',models.flatMap(k=>['Left','Rear','Roof','Open'].map(side=>'Model-'+k+'-'+side)),4,550,1.21);
 await add('05-Fleet','Six truck bodies, both sides and load view.', ['Day-Watch','South-Sound','Ridge-Runner','Mill-Brook','Footpath','Quay-Truck'].flatMap(k=>['Near','Far','Load'].map(side=>'Model-'+k+'-'+side)),3,637,1.21);
 for(const [i,key] of ['Roll-Call','Through-Shift'].entries()){
  await add('0'+(6+i)+'-'+key,'South, east, north and west by row. The same camera is used on the imported copy. Materials vary with the renderer.',twins(key,['South','East','North','West']),2,1080,1224/725);
 }
 await add('08-Eaves','Four corrected roof junctions with a native and imported view at each target.',twins('Edge',['Front-corner','Tower-corner','Folds','Flue']),2,848,980/754);
 await add('09-Kerbs','Both ends of a driveway where the sloped apron meets the pavement.',twins('Kerb',['Left','Right']),2,764,876/628);
 await add('10-Skiff-support','Individual meshes placed at the documented height, a forward timber saddle, and the roof-mounted boat cradle.',twins('Keel',['Trolley','Chine','Carrier']),2,920,1180/865);
 assert.equal(all.size,Object.keys(photos).length);assert.equal(all.size,110);
 const joins=join(O,'Verification','Shared-streets.json');
 if(fs.existsSync(joins)){
  const pairs=[];
  for(const r of read('Shared-streets')){
    if(!r.proof.sha256)continue;
    const stem='Join-'+r.west.split(' / ')[0]+'-'+r.east;
    assert.equal(sha(join(checks,stem+'.png')),r.proof.sha256);
    pairs.push(stem);
  }
  assert.equal(pairs.length,6);
  await add('11-Shared-streets','Compatibility only. Previous products are on the west side. None of their files are part of the new download.',pairs,2,1136,1760/963);
 }
 await add('12-Assembly','The 6 × 12 m yard assembled from separate files using the measurements in Chapter 04. The garage roof is hidden.', ['Tutorial'],1,1300,1450/1150);
 await add('13-Desktop','Local guide, picker, placement list and reference page in the verification browser.', ['Page-START','Page-Library','Page-Plans','Page-Pick'],2,946,1360/930);
 await add('14-Mobile','Layout checks at a 390 px CSS viewport. Desktop Chrome is the tested browser.', ['Page-START-Phone','Page-Library-Phone','Page-Plans-Phone'],3,482,390/792);
 await add('15-Studio','Vehicle only, roof open, roof visible and narrow screen.', ['Studio-Default','Studio-Parking','Studio-Closed','Studio-Phone'],2,956,1.284);
 const arrival=read('First-render').scenes;
 for(const [name,shot] of Object.entries(arrival)){
   assert.equal(shot.sha256,sha(join(kit,'Scenes',name+'.blend')));
   const f=join(checks,'Opened-'+name+'.png');
   assert.equal(shot.render_sha256,sha(f));
   const image=sharp(f),{width,height}=await image.metadata();
   assert.deepEqual(shot.size,[width,height]);
   const {channels}=await image.stats();
   assert(channels.slice(0,3).every(c=>c.stdev>10),name);
 }
 assert.equal(Object.keys(arrival).length,6);
 await add('16-First-render','All six files as opened. These are the stored cameras and full render settings in the extracted Blender scenes, before moving anything.', Object.keys(arrival).map(k=>'Opened-'+k),2,962,4/3);
 const transom=read('Transom');
 const keys=['Stern-Control-Flush','Stern-Blend-Shipped','Stern-GLB-Shipped'];
 const pp={...transom.Blend.proofs,...transom.GLB.proofs};
 for(const name of keys){
   const f=join(checks,name+'.png');
   assert.equal(sha(f),pp[name].sha256);
   for(const field of lenses)assert.deepEqual(pp[name][field],pp[keys[0]][field]);
 }
 await add('17-Transom-control','The first panel deliberately recreates the fault on a disposable copy. The next two panels show the actual recessed timber transom in Blender and GLB.',keys,3,793,828/648);
 fs.writeFileSync(join(O,'Verification','Panels.json'),JSON.stringify({lenses:all.size,panels:notes},null,1));
}
main().catch(e=>{console.error(e);process.exitCode=1});
