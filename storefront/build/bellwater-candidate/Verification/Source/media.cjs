// Media and local illustrations for Bellwater. Rendered pixels only. No stock artwork or synthetic backplates.
'use strict';
const path=require('node:path'),fs=require('node:fs'),sharp=require('sharp'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const {O,W,K}=process.env,src=__dirname;
const M=path.join(O,'Listing','Media'),V=path.join(O,'Verification'),R=path.join(W,'renders'),G=path.join(K,'Guide'),C=path.join(W,'checks'),I=path.join(W,'icons');
const proof=JSON.parse(fs.readFileSync(path.join(R,'Proof.json'))),book=JSON.parse(fs.readFileSync(path.join(V,'Build.json')));
const hash=x=>crypto.createHash('sha256').update(fs.readFileSync(x)).digest('hex');
const HOUSES=['Engine-Hall','Lake-Bay','Watch-Tower','Dry-Store','Mess-House'];
const TRUCKS=['Day-Watch','South-Sound','Ridge-Runner','Mill-Brook','Footpath','Quay-Truck'];
const fmt=x=>x.replaceAll('-',' '),list={},seen=new Set(),JPEG={quality:94,chromaSubsampling:'4:4:4',optimiseCoding:true};
const sheetBG='#F7F3E7',ink='#193B43',rust='#9F3929';
const checkImage=async k=>{
 const file=path.join(R,k+'.png');
 const p=proof[k];
 assert(p,'No final camera record for '+k);
 if(!seen.has(k)){
  const {width:w,height:h}=await sharp(file).metadata();
  assert.deepEqual([w,h],p.pixels);
  assert.equal(p.output_sha256,hash(file));
  assert.equal(p.camera_script_sha256,hash(path.join(src,'photos.py')));
  assert.equal(p.source_sha256,hash(path.join(K,'Scenes',p.source)));
  seen.add(k);
 }
 return file;
};
async function fileFor(k){
 if(k.startsWith('card:')){
   const key=k.slice(5);assert(book.library[key]);
   return path.join(I,key+'.png');
 }
 if(k.startsWith('check:'))return path.join(C,k.slice(6)+'.png');
 return await checkImage(k);
}
async function checkIcons(){
 const labels=Object.keys(book.library);
 assert.equal(labels.length,68);
 const byName={};
 for(const key of labels){
   const file=path.join(I,key+'.png');
   const {width,height}=await sharp(file).metadata();assert.deepEqual([width,height],[480,480]);
   byName[key]=hash(file);
 }
 return byName;
}
async function illustrations(onlyCards=false){
 const P=path.join(G,'Parts');
 fs.mkdirSync(P,{recursive:true});
 const icons=await checkIcons();
 for(const k of Object.keys(icons))await sharp(path.join(I,k+'.png')).resize(320,320).jpeg({quality:90,chromaSubsampling:'4:4:4'}).toFile(path.join(P,k+'.jpg'));
 fs.writeFileSync(path.join(V,'Icon-sources.json'),JSON.stringify(icons,null,1));
 if(onlyCards)return;
 const refs=new Set(['Map-Through-Shift']);
 for(const html of ['START','Plans']){
  const s=fs.readFileSync(path.join(K,html+'.html'),'utf8');
  for(const m of s.matchAll(/Guide\/([\w-]+)\.jpg/g))refs.add(m[1]);
 }
 assert.equal(refs.size,23);
 const row={};
 for(const key of refs){
  const file=await fileFor(key==='Studio'?'check:Studio-Parking':key==='Tutorial'?'check:Tutorial':key);
  const max=key.startsWith('Map-')?1320:key==='Studio'?1610:key.startsWith('Detail-')?840:key.startsWith('Match')?930:1160;
  const dest=path.join(G,key+'.jpg');
  await sharp(file).resize({width:max,withoutEnlargement:true}).jpeg({quality:key.startsWith('Map-')?94:90,chromaSubsampling:'4:4:4'}).toFile(dest);
  row[key]={source:path.basename(file),source_sha256:hash(file),output_sha256:hash(dest)};
 }
 fs.writeFileSync(path.join(V,'Illustrations.json'),JSON.stringify(row,null,1));
 console.log('Illustrations',refs.size,'and 68 module cards.');
}
function txt(w,h,x,y,text,size,weight=500,colour=ink,font='Helvetica',spacing=0){
 let plain=String(text).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
 return Buffer.from('<svg width="'+w+'" height="'+h+'" xmlns="http://www.w3.org/2000/svg"><text x="'+x+'" y="'+y+'" font-family="'+font+'" font-size="'+size+'" font-weight="'+weight+'" letter-spacing="'+spacing+'" fill="'+colour+'">'+plain+'</text></svg>');
}
async function record(name,keys,note,desc){
 const file=path.join(M,name);
 const {width:w,height:h,format}=await sharp(file).metadata();
 assert(['png','jpeg'].includes(format));
 const meta=list[name]={width:w,height:h,caption:note,alt:desc,bytes:fs.statSync(file).size,sha256:hash(file),from:{}};
 for(const key of keys)meta.from[key]=hash(await fileFor(key));
 console.log(name,w,h);
}
async function full(name,key,note,alt){
 const file=await fileFor(key);
 const dest=path.join(M,name);
 if(name.endsWith('.png')){
   // Blender writes its local project filename into PNG metadata. Retain the
   // exact pixel stream and colour information, without text or camera records.
   const source=fs.readFileSync(file),chunks=[source.subarray(0,8)];
   assert.equal(source.toString('hex',0,8),'89504e470d0a1a0a');
   let pos=8,kind;
   while(pos<source.length){
     const end=pos+12+source.readUInt32BE(pos);
     assert(end<=source.length);
     kind=source.toString('ascii',pos+4,pos+8);
     if(!['tEXt','zTXt','iTXt','eXIf','tIME'].includes(kind))chunks.push(source.subarray(pos,end));
     pos=end;
   }
   assert.equal(kind,'IEND');
   fs.writeFileSync(dest,Buffer.concat(chunks));
   const original=await sharp(file).raw().toBuffer();
   assert(original.equals(await sharp(dest).raw().toBuffer()),'PNG pixel change');
 }
 else await sharp(file).jpeg(JPEG).toFile(dest);
 await record(name,[key],note,alt);
}
async function board(name,title,small,entries,cols,cw,ch,alt,opts={}){
 assert.equal(entries.length%cols,0);
 const gap=opts.gap||18,pad=opts.pad||42,cap=opts.cap||64,top=opts.top||151;
 const w=cols*cw+(cols-1)*gap+pad*2;
 const h=top+pad/2+(entries.length/cols)*(ch+cap);
 const overlays=[
  {left:pad,top:18,input:txt(w-2*pad,40,0,30,'BELLWATER     /     007      •      '+small.toUpperCase(),22,700,rust,'Helvetica',3)},
  {left:pad-2,top:55,input:txt(w-2*pad,85,0,66,title,61,600,ink,'Georgia',-.6)}];
 for(const [i,[key,caption]] of entries.entries()){
  const x=pad+(i%cols)*(cw+gap),y=top+Math.floor(i/cols)*(ch+cap);
  const f=await fileFor(key);
  const scale=.996;
  const im=await sharp(f).resize({width:cw,height:ch,fit:'inside'}).png().toBuffer({resolveWithObject:true});
  overlays.push({left:x+Math.floor((cw-im.info.width)/2),top:y+Math.floor((ch-im.info.height)/2),input:im.data});
  overlays.push({left:x,top:y+ch,input:txt(cw,cap,0,Math.min(37,cap-16),caption,opts.label||26,600,ink)});
 }
 await sharp({create:{width:w,height:h,channels:3,background:sheetBG}}).composite(overlays).jpeg(JPEG).toFile(path.join(M,name));
 await record(name,entries.map(([k])=>k),title,alt);
}
async function proofs(){
 for(const k of Object.keys(proof))await checkImage(k);
 const group=[proof['Match-Short'],proof['Match-Watch'],proof['Match-Long']];
 for(const t of group){
    for(const key of ['target','delta','span','pixels'])assert.deepEqual(t[key],group[0][key]);
    assert.equal(t.addon_config.body,'PUMP');
 }
 assert.deepEqual(group.map(t=>t.addon_config.base),['SHORT','MID','LONG']);
 assert.equal(Object.keys(proof).length,76);
 fs.copyFileSync(path.join(R,'Proof.json'),path.join(V,'Camera-sources.json'));
}
async function store(){
 fs.mkdirSync(M,{recursive:true});
 await proofs();
 await full('01-Itch-cover-1260x1000.png','Cover','Bellwater · Lakeside Fire & Rescue','A red pumper and two crew members working a loose hose beside the doors of Bellwater station.');
 await full('02-Square-cover-1480x1480.jpg','CoverSquare','Station No. 7','The crew and the red pumper under the enamel Bellwater sign.');
 await full('03-Wide-cover-2208x1242.jpg','CoverWide','A pause at the reel','Inez raises a hand as Robin frees the line, next to Day Watch on the garage apron.');
 await full('04-Clock-tower-and-garage.jpg','EngineHouse','The station on dispatch day','Oblique street view with the clock tower, two open garage lanes, a brick arch and the adjacent boat store.');
 await full('05-Roll-Call.jpg','Block-Roll-Call','Roll Call · 45 × 45 m','The fire station faces south onto a sheltered forecourt with a return lane and a separate garage.');
 await full('06-Through-Shift.jpg','Block-Through-Shift','Through Shift · 45 × 45 m','A second arrangement with the twin garage across the block and an open path between two streets.');
 await board('07-Plans.jpg','Two ways through the yard','3 m grid  /  45 × 45 m',[
  ['Map-Roll-Call','01   Roll Call   /   South entrance'],['Map-Through-Shift','02   Through Shift   /   West and east entrances']],2,1100,1100,
  'Two overhead plans show the continuous streets, four corner crossings, pavement and different paths through the station grounds.');
 await full('08-First-Out.jpg','First-Out','First Out · 12 × 15 m','Small starter scene with a pumper outside and the rescue boat carrier parked inside.');
 await full('09-First-Out-inside.jpg','Inside-First-Out','Two bays open at both ends','Twin garage with its roof and pendants hidden. Racks, bench and tools occupy the narrow divider between the parking lanes.');
 await full('10-Crew-on-duty.jpg','Shift','One more turn','Inez keeps hold of the crank while signalling a pause. Robin checks the loose brown strap beside a boot.');
 await board('11-Four-hands.jpg','A moment at the reel','Last Turn   /   fixed poses',[
   ['Detail-Crank','Inez   /   Reel handle'],['Detail-Pause','Inez   /   Hold there'],['Detail-Nozzle','Robin   /   Nozzle'],['Detail-Palm','Robin   /   Feeding the line']],2,940,749,
   'Four close views of sculpted thumbs and fingers on the handle, the signal, the nozzle and the hose.');
 await full('12-Last-Turn.jpg','Last-Turn','Last Turn · 3 × 3 m','A self-contained vignette with both figures, a hand reel, a line and a field chest.');
 await board('13-Six-vehicles.jpg','Six starting vehicles','Fleet   /   individual models',TRUCKS.map((key,i)=>[key+'-Near',fmt(key)+'   /   '+['Pumper','Boat carrier','Ladder van','Tanker','Utility','Empty tray'][i]]),3,747,535,
   'Six different equipment bodies including a boat carrier, ladder van and open tray. Each of these preset trucks has its own GLB.');
 await board('14-Wheelbase-comparison.jpg','One pump body, three wheelbases','Fixed camera   /   front axle held in place',[
  ['Match-Short','2.70 m   /   Marigold'],['Match-Watch','3.12 m   /   Day Watch'],['Match-Long','3.54 m   /   Pine']],3,860,580,
  'Three generated pumpers from one camera at fixed scale. The short one omits guard and lights. Wheelbase and equipment positions change.');
 await full('15-Fleet-Studio.jpg','check:Studio-Parking','Fleet Studio · offline GLB export','The supplied local viewer shows a boat carrier parked in Lake Bay with the roof hidden, and controls for axle spacing, paint, fittings and parking position.');
 await board('16-Pump-and-cab.jpg','Details of Day Watch','Controls   /   cab   /   working surfaces',[
  ['Pump-Dials','Pressure dials and couplings'],['Pump-Cab','Wipers and mirror brackets'],['Pump-Rear','Pump reel and stowed hose'],['Pump-Step','Worn step edge and grab rail']],2,930,681,
  'Four close views show the gauges, glass cab, roof drum and small chips along the step of the red pumper.');
 await full('17-Parts-library.jpg','Gallery','All 68 models in the library','The complete module layout including five buildings, six vehicles, two figures, equipment, furnishings and street pieces.');
 await board('18-Equipment.jpg','Take one piece at a time','Twelve of the 68 individual models',
  ['Skiff','Slip-trolley','Winder','Pump-desk','Air-set','Storm-lamp','Portable-pump','Locker','Dispatch','Return-rack','Call-box','Hose-dryer'].map(k=>['card:'+k,fmt(k)]),4,421,421,
  'Twelve individually exportable models, including the skiff and trolley, portable pump, turnout locker and dispatch desk.');
 await board('19-Five-buildings.jpg','Front, rear, roof and open rooms','Five separate buildings',HOUSES.flatMap(h=>['Front','Rear','Roof','Open'].map((a,j)=>[h+'-'+a,[fmt(h),'Rear','Roof','Ground floor'][j]])),4,530,438,
   'All five buildings viewed from the front, rear and roof, then with the roof hidden to reveal the ground floor.',{cap:52,label:23});
 await board('20-Furnished-rooms.jpg','Between calls','Ground floor   /   separate furnishings',[
  ['Engine-Hall-Inside','Engine Hall   /   Turnout locker'],['Watch-Tower-Inside','Watch Tower   /   Dispatch desk'],['Lake-Bay-Inside','Lake Bay   /   Return rack'],['Mess-House-Inside','Mess House   /   Lunch for two']],2,980,702,
  'A helmet on a locker shelf, the wall map in dispatch, a hose return rack and two cups set out for lunch.');
 await board('21-Launch-trolley.jpg','Two places for the skiff','Dry Store   /   build the yard from the guide',[
  ['Dry-Store-Inside','Dry Store   /   Original interior'],['check:Tutorial','Lake Bay   /   Assembled from separate GLBs']],2,990,786,
  'The skiff stowed in Dry Store and the small assembly exercise with a skiff on a separate launch trolley, outside an occupied garage.');
 await full('22-Ladder-van.jpg','Roadway','Ridge Runner on the east street','Three-quarter view of the ladder van with a rooftop pair of extending ladders and rescue cabinets.');
 await full('23-Through-lanes.jpg','Through','Both lanes, viewed from the roof','Two vehicles in the open garage with equipment and people outside on the west side.');
 const names=fs.readdirSync(M).filter(n=>!n.startsWith('.')).sort();
 assert.deepEqual(names,Object.keys(list).sort());
 fs.writeFileSync(path.join(V,'Listing-sources.json'),JSON.stringify(list,null,1));
 fs.writeFileSync(path.join(O,'Listing','Gallery.tsv'),['File\tWidth\tHeight\tCaption\tAlt text',...Object.entries(list).map(([k,v])=>[k,v.width,v.height,v.caption,v.alt].join('\t'))].join('\n')+'\n');
}
(async()=>{
 const cmd=process.argv[2]||'all';
 if(cmd==='cards')return await illustrations(true);
 if(['all','guide'].includes(cmd))await illustrations();
 if(['all','listing'].includes(cmd))await store();
})().catch(e=>{console.error(e);process.exitCode=1});
