// Assemble evidence from unretouched rendered frames. Keep metadata out of customer media.
const path=require('path'),fs=require('fs'),sharp=require('sharp');
const {W,O}=process.env,V=path.join(O,'Verification'),kit=path.join(O,'Wheelhouse'),M=path.join(O,'Listing','Media');
const R=path.join(W,'renders'),frames=name=>path.join(R,name+'.png');
const base=JSON.parse(fs.readFileSync(path.join(V,'Build.json'),'utf-8'));
const JPG={quality:94,chromaSubsampling:'4:4:4',mozjpeg:true};
async function image(source,save,folder=M) {
  const f=path.join(folder,save);
  const pipeline=sharp(frames(source)).toColourspace('srgb');
  if(save.endsWith('.png'))await pipeline.png({compressionLevel:9}).toFile(f);
  else await pipeline.jpeg(JPG).toFile(f);
}
async function cover(){
 await image('Bell-front','01-Itch-cover-1260x1000.png');
 await image('Title-square','02-Square-cover-1470x1470.jpg');
 await image('Bell-wide','03-Wide-cover-2208x1242.jpg');
}
if(process.argv[2]==='covers')cover().catch(e=>{console.error(e);process.exitCode=1});

const G=path.join(kit,'Guide'), small=path.join(G,'Parts');
async function row(names,size=450){
 const parts=await Promise.all(names.map(n=>sharp(frames(n)).resize({width:size}).png().toBuffer()));
 const meta=await sharp(parts[0]).metadata();
 return sharp({create:{width:size*names.length+4*(names.length-1),height:meta.height,channels:3,background:'#f7f3e8'}})
    .composite(parts.map((input,i)=>({input,left:i*(size+4),top:0}))).png().toBuffer();
}
async function guide(){
 fs.mkdirSync(small,{recursive:true});
 for(const code in base.library)await sharp(path.join(W,'icons',code+'.png')).resize(320,320).jpeg({quality:90,mozjpeg:true}).toFile(path.join(small,code+'.jpg'));
 const pics={'Bell-front':1060,'Open-Bay':845,'First-Ring':830,'Fleet':835,'Campus-Test-Loop':830,'Campus-Hire-Row':830,'Gallery':864,
  'Service-1':1100,'Detail-Axle-under':605,'Detail-Press':605,'Breakdown':1168,'Open-Bay-room':1152,'Cycle-Works-Open':626,
  'Ferry-Hire-Open':626,'Colour-Lab-Open':626,'Route-Club-Open':626,'Map-Test-Loop':1320,'Map-Hire-Row':1320};
 for(const [name,width] of Object.entries(pics)){
  await sharp(frames(name)).resize({width}).jpeg({quality:91,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(path.join(G,name+'.jpg'));
 }
 await sharp(path.join(W,'checks','Studio-Deck.png')).resize(1300).jpeg(JPG).toFile(path.join(G,'Studio.jpg'));
 for(const n of ['Refit','Haul'])await sharp(await row([n+'-1',n+'-2',n+'-3'])).jpeg(JPG).toFile(path.join(G,n+'.jpg'));
 console.log('Guide',Object.keys(base.library).length,'catalogue previews and',Object.keys(pics).length+3,'illustrations');
}
if(process.argv[2]==='guide')guide().catch(e=>{console.error(e);process.exitCode=1});

const assert=require('node:assert/strict'),crypto=require('node:crypto');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const join=path.join;
const check=n=>join(W,'checks',n+'.png');
const icon=n=>join(W,'icons',n+'.png');
const detail=n=>join(W,'inspection',n+'.png');
const pairs=(n,t)=>join(W,'pairs',n+'-'+t+'.png');
const panels=join(V,'Visual-checks');
const crc=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const esc=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const paper='#f8f4e9',ink='#173f3a',green='#274d45',rust='#9a411f',rule='#babdac';
const bike=fs.readFileSync(join(__dirname,'builder.html'),'utf8').split('<svg')[1].split('</svg>')[0];
const mark=(x,y,w)=>'<svg x="'+x+'" y="'+y+'" width="'+w+'" height="'+Math.round(w*4/7)+'" '+bike.replace(/currentColor/g,ink)+'</svg>';
const svg=(w,h,inside)=>Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+inside+'</svg>');
const label=(t,x,y,sz,fc=ink,style='Georgia',weight=400,ls=0,anchor='start')=>'<text x="'+x+'" y="'+y+'" font-family="'+style+'" font-size="'+sz+'" font-weight="'+weight+'" fill="'+fc+'" letter-spacing="'+ls+'" text-anchor="'+anchor+'">'+esc(t)+'</text>';
const line=(x1,x2,y)=>'<path d="M'+x1+' '+y+' H'+x2+'" stroke="'+rule+'" stroke-width="1.8"/>';
const under=(n,w,h,background=paper)=>sharp({create:{width:w,height:h,channels:3,background}});
const textLayer=(w,h,strings)=>({left:0,top:0,input:svg(w,h,strings.join(''))});
const insert=async(file,x,y,w,h,fit='cover',bg=paper)=>({left:x,top:y,input:await sharp(file).resize(w,h,{fit,background:bg,position:'centre'}).png().toBuffer()});
const cycling=['Day-Bell','Ridgeline','Pocket-Ferry','Deckhand','Porter','Last-Light'];
const homes=['Cycle-Works','Ferry-Hire','Colour-Lab','Route-Club'];
const titleCase=s=>s.replaceAll('-',' ');
const pad=i=>String(i).padStart(2,'0');

async function page(file,number,h1,strap,items,n,cw,ch,{inset=49,gap=17,lh=85,face=34,header=167,foot=25,caption=23,cols=true,dest=M,micro=false,fit='contain'}={}){
 const rows=Math.ceil(items.length/n),width=2*inset+n*cw+(n-1)*gap,height=header+rows*(ch+lh+gap)+foot-gap;
 const letters=[],layers=[];
 letters.push(mark(inset,29,76),label('WHEELHOUSE    /    PLATE '+number,inset+96,61,22,rust,'Menlo',600,1.7));
 letters.push(label('PAJAMA MINIATURES',width-inset,61,21,green,'Menlo',500,1.1,'end'));
 letters.push(label(h1,inset-1,132,micro?47:56,ink,'Georgia',400,-1.1));
 if(strap)letters.push(label(strap,width-inset,129,25,green,'Helvetica',400,0,'end'));
 for (const [i,[file,title,info]] of items.entries()){
  const left=inset+(i%n)*(cw+gap),top=header+Math.floor(i/n)*(ch+lh+gap);
  layers.push(await insert(file,left,top,cw,ch,fit,paper));
  const v=top+ch+face+8;
  if(cols){
     letters.push(label(title,left+1,v,face,ink,'Georgia',400,-.25));
     if(info)letters.push(label(info,left+2,v+caption+10,caption,green,'Helvetica'));
  }
 }
 layers.push(textLayer(width,height,letters));
 await under('',width,height).composite(layers).jpeg(JPG).toFile(join(dest,file+'.jpg'));
}
async function jacket(){
 const w=1920,h=1080;
 const inset=72,left=757;
 const a=[mark(inset,66,114),label('PAJAMA MINIATURES',inset+143,110,29,rust,'Menlo',600,2.6),
   line(inset,left-55,176),label('Wheelhouse',inset-4,348,119,ink,'Georgia',400,-4),
   label('Lakeside Cycle Works',inset,419,51,green,'Georgia',400,-.9),
   label('Build a bicycle',inset,596,50),label('Open a repair shop',inset,668,50),label('Lay out a town block',inset,740,50),
   line(inset,left-55,850),label('80 MODULES     /     6 CYCLES',inset,912,28,rust,'Menlo',600,1.9),
   label('Blender  ·  GLB  ·  Offline cycle builder',inset,981,33,green,'Helvetica')];
 const layers=[await insert(frames('Bell-front'),left,0,w-left,h,'cover'),textLayer(w,h,a)];
 await under('',w,h).composite(layers).jpeg(JPG).toFile(join(M,'23-Wheelhouse-banner-1920x1080.jpg'));
}
async function listing(){
 await cover();
 for(const [source,file] of Object.entries({'Open-Bay':'04-Open-Bay','Breakdown':'08-Deckhand-exploded','Campus-Test-Loop':'09-Test-Loop','Campus-Hire-Row':'10-Hire-Row',
   'First-Ring':'14-First-Ring','Open-Bay-room':'18-Cycle-Works-cutaway','Gallery':'20-Modules','Fleet':'21-Fleet','Deckhand-Hero':'24-Deckhand',
   'Gate':'25-Practice-lap','Workshop-front':'26-Workshop-front'}))await image(source,file+'.jpg');
 await page('05-Six-frames','01','Six bicycle frames','Stock builds   /   Drive side',cycling.map((code,i)=>[frames(code+'-Drive'),titleCase(code),
   ['Low step and reed basket','Touring frame with panniers','Small wheels and a folding hinge','Front loader with steering linkage','Long rack and side rails','Narrow tyres and drop bars'][i]]),3,590,370);
 await sharp(check('Studio-Deck')).jpeg(JPG).toFile(join(M,'06-Cycle-Studio.jpg'));
 await page('07-Refit-and-load','02','Fit the frame. Change the load.','One camera per row',[
   ['Refit-1','Bare frame','1.080 m wheelbase   /   94% wheels'],['Refit-2','Day Bell','1.128 m wheelbase   /   100% wheels'],['Refit-3','Longer with panniers','1.208 m wheelbase   /   105% wheels'],
   ['Haul-1','Flatbed','Inkwell enamel'],['Haul-2','Open box','Persimmon enamel'],['Haul-3','Covered box','Garden pea enamel']
  ].map(([n,...rest])=>[frames(n),...rest]),3,620,386);
 await page('11-Block-plans','03','Two complete blocks','45 × 45 metres each   /   3 m grid',[
   [frames('Map-Test-Loop'),'Test Loop','Four shopfronts around a small practice track.'],
   [frames('Map-Hire-Row'),'Hire Row','A two-way cycle lane, parking bays and lowered kerbs.']
 ],2,934,934);
 const ext=['Repair bay · 9 × 6 m','Rental desk · 6 × 6 m','Enamel workshop · 6 × 6 m','Tea and maps · 6 × 6 m'];
 const inside=['Jig, workbench, parts bins and display cycle','Key rack, counter, helmet stand and hire bike','Worktop, paint supplies and drying rack','Route chart, reading tables and member boxes'];
 await page('12-Four-shopfronts','04','Four shopfronts','Each building stands on its own',homes.map((code,i)=>[frames(code+'-Street'),titleCase(code),ext[i]]),2,780,612);
 await page('13-Interiors','05','Lift off a roof','Furnished ground floors',homes.map((code,i)=>[frames(code+'-Open'),titleCase(code),inside[i]]),2,780,612);
 await page('15-Hands-at-work','06','The bell test','Mae and Otis   /   Fixed poses',[
   ['Detail-Press','One finger on the lever'],['Detail-Ear','One hand over an ear'],
   ['Detail-Rest','Steadying the rear guard'],['Detail-Axle-under','A socket on the axle']
 ].map(([n,t])=>[frames(n),t]),2,804,664,{lh:60});
 await page('16-Workshop-details','07','The service bench','A truing jig, a patch tin and traces of wear',[
   ['Worktable','A wheel on the jig'],['Bench-wear','Patches and lubricant'],['Detail-Seatwear','A worn saddle'],['Detail-Rail-scuffs','Chips in the enamel']
 ].map(([n,t])=>[frames(n),t]),2,824,611,{lh:61,fit:'cover'});
 await page('17-Cycle-park','08','On the way to the shops','Hire Row and Test Loop',[
   ['Kerb','The lane meets the street'],['Parking','Three slots per dock'],['Hire-desk','Ferry Hire in Test Loop'],['Tea-stop','The Route Club in Test Loop']
 ].map(([n,t])=>[n==='Parking'?detail(n):frames(n),t]),2,841,617,{lh:61,fit:'cover'});
 const sample=['Tool-board','Truing-jig','Bench-vice','Puncture-tin','Hex-keys','Paint-cart','Post-stand','Delivery-trailer','Floor-pump','Frame-rail','Helmet','Tea-cup','Wicker-basket','Spanner','Socket-ratchet','Spare-tyre','Enamel-tin','Pannier','Desk-bell','Keeper'];
 assert(sample.every(n=>base.library[n]));
 await page('19-Parts-tray','09','Off the shelf','20 of the 80 individual models',sample.map(n=>[icon(n),titleCase(n)]),5,346,346,{lh:54,face:31,inset:47,gap:17});
 await sharp(check('Page-Plans')).jpeg(JPG).toFile(join(M,'22-Plan-inspector.jpg'));
 await jacket();
 const detailLog=read(join(V,'Detail-provenance.json'));
 assert.equal(Object.keys(detailLog).length,13);
 for(const [n,z] of Object.entries(detailLog)){
    assert.equal(crc(detail(n)),z.output_sha256);
    assert.equal(crc(join(__dirname,'inspection.py')),z.script_sha256);
    assert.equal(crc(join(process.env.WH_TEST_KIT||kit,'Scenes',z.source)),z.source_sha256);
 }
 await page('27-Inside-the-shops','10','Inside the shops','From a workbench to a cup of tea',[
   ['Shop-floor','The repair bench'],['Ferry-Hire-Inside','The hire desk'],['Colour-Lab-Inside','Finishes and swatches'],['Route-Club-Inside','Notes at the club']
 ].map(([n,t])=>[detail(n),t]),2,930,688,{lh:64});
 await page('28-Mechanical-details','11','Follow the chain','Front loader and town bike',[
   ['Drive','Chain and crank'],['Brake','Rear brake drum'],['Linkage','Steering link'],['Side-hitch','Day Bell with the trailer hitch']
 ].map(([n,t])=>[detail(n),t]),2,902,666,{lh:63});
 await page('29-Cycle-Works-details','12','A closer look','The workshop   /   Windows, walls and roof',[
   ['Corner-glass','Stock behind glass'],['Doorway','The open repair bay'],['Roof-joint','Two banks of roof lights'],['Shop-floor','Tools within reach']
 ].map(([n,t])=>[detail(n),t]),2,919,679,{lh:64});
 await sharp(detail('Trailer-cat')).jpeg(JPG).toFile(join(M,'30-Keeper.jpg'));
 console.log('Staged',fs.readdirSync(M).filter(n=>/\.(png|jpg)$/.test(n)).length,'gallery images');
}
if(process.argv[2]==='listing')listing().catch(e=>{console.error(e);process.exitCode=1});

async function proof(){
 fs.mkdirSync(panels,{recursive:true});
 const all=read(join(R,'Proof.json')),evidence=read(join(V,'Comparison.json')),extracted=process.env.WH_TEST_KIT||kit;
 assert.equal(Object.keys(all).length,117);
 for(const [k,r] of Object.entries(all)){
    assert.equal(r.camera_script_sha256,crc(join(__dirname,'photos.py')));
    assert.equal(r.output_sha256,crc(frames(k)));
    const source=join(extracted,r.source.endsWith('.blend')?'Scenes':'Add-on',r.source);
    assert.equal(r.source_sha256,crc(source));
    const dim=await sharp(frames(k)).metadata();assert.deepEqual(r.resolution,[dim.width,dim.height]);
 }
 for(const pre of ['Refit','Haul']){
    const lens=i=>{const {view,euler,ortho_scale,resolution}=all[pre+'-'+i];return {view,euler,ortho_scale,resolution}};
    assert.deepEqual(lens(1),lens(2));assert.deepEqual(lens(2),lens(3));
 }
 fs.copyFileSync(join(R,'Proof.json'),join(V,'Render-provenance.json'));
 const groups={},stats={};
 for(const [name,data] of Object.entries(evidence)){
   assert.equal(crc(join(extracted,'Scenes',name+'.blend')),data.blend_sha256);
   assert.equal(crc(join(extracted,'GLB',name+'.glb')),data.glb_sha256);
   for(const [angle,obs] of Object.entries(data.shots)){
     const l=pairs(angle,'Blender'),r=pairs(angle,'GLB');
     assert.equal(crc(l),obs.native_render_sha256);assert.equal(crc(r),obs.glb_render_sha256);
     const a=await sharp(l).removeAlpha().raw().toBuffer(),b=await sharp(r).removeAlpha().raw().toBuffer();
     assert.equal(a.length,b.length);assert.equal(a.length,obs.setup.pixels.reduce((x,y)=>x*y)*3);
     const dif=new Uint32Array(256);let sum=0;
     for(let i=0;i<a.length;i++){const d=Math.abs(a[i]-b[i]);sum+=d;dif[d]++;}
     let d95=0,total=dif[0];while(total<a.length*.95&&d95<255)total+=dif[++d95];
     stats[angle]={scene:name,mean_abs_srgb_byte:+(sum/a.length).toFixed(4),p95_abs_srgb_byte:d95};
   }
 }
 assert.equal(Object.keys(stats).length,29);
 fs.writeFileSync(join(V,'Image-comparison.json'),JSON.stringify(stats,null,2)+'\n');
 const compare=[
   ['Service-1','Service-2','Detail-Knees','Detail-Hips'],['Detail-Press','Detail-Ear','Detail-Axle-under','Detail-Rest'],
   ['Detail-Mae-sole','Detail-Otis-sole','Worktable'],['Open-Bay','Open-Bay-room','Fleet'],
   ['Deckhand-Hero','Deckhand-Brake','Day-Bell-Drive','Last-Light-Drive'],['Cycle-Works-Street','Cycle-Works-Back','Cycle-Works-Entry','Cycle-Works-Open'],
   ['Ferry-Hire-Street','Colour-Lab-Entry','Route-Club-Street'],['Campus-Test-Loop','Bell-front','Campus-Hire-Row','Kerb']
 ];
 assert.deepEqual(compare.flat().sort(),Object.keys(stats).sort());
 for(const [i,list] of compare.entries()){
   const items=list.flatMap(n=>['Blender','GLB'].map(t=>[pairs(n,t),titleCase(n)+(t==='Blender'?'   /   Native':'   /   Imported GLB')]));
   await page('Format-pairs-'+pad(i+1),'P'+pad(i+1),'Same camera and lights','Native on the left     /     GLB on the right',items,2,928,766,{lh:52,face:28,dest:panels});
 }
 const review=async(name,caption,subtitle,files,n,cw,ch)=>{
   const renderlist=files.map(k=>[frames(k),titleCase(k)]);
   await page(name,'QA',caption,subtitle,renderlist,n,cw,ch,{lh:53,face:27,dest:panels});
 };
 await review('Cast','Mae and Otis','Front, back and both sides',['Mae','Otis'].flatMap(n=>[1,2,3,4].map(i=>'Figure-'+n+'-'+i)),4,533,533);
 await review('Service','Seven placement roots','Four sides and a plan view',[1,2,3,4,5].map(i=>'Service-'+i).concat('First-Ring'),2,916,679);
 await review('Hands','Working hands','Trigger, ear, guard and socket',['Press','Bell-eye','Ear','Ear-back','Rest','Clamp','Grip','Axle-under','Thumb','Axle'].map(k=>'Detail-'+k),2,823,680);
 await review('Contact','Seams and contact','Seat, boots and clothing',['Hips','Cross','Knees','Otis-sole','Mae-sole','Seatwear'].map(k=>'Detail-'+k),2,827,683);
 await review('Cycle-sides','Six frames','Drive, brake and top',cycling.flatMap(n=>['Drive','Brake','Top'].map(k=>n+'-'+k)),3,730,458);
 await review('Exterior','The four shops and the shelter','Front, rear, side and roof',[...homes,'Cycle-shelter'].flatMap(n=>['Street','Back','Left','Top'].map(k=>n+'-'+k)),4,623,489);
 await review('Interior','From the threshold','Doorway, floor and open roof',homes.flatMap(n=>['Entry','Room','Open'].map(k=>n+'-'+k)),3,779,622);
 await review('Blocks','Both layouts','Front, reverse and plan',['Test-Loop','Hire-Row'].flatMap(n=>['Campus','Return','Map'].map(k=>k+'-'+n)),3,850,850);
 const joins=['Quayside','Market-Day'].flatMap(p=>['Test-Loop','Hire-Row'].map(q=>[check('Join-'+p+'-'+q),titleCase(p)+' + '+titleCase(q)]));
 if(joins.every(i=>fs.existsSync(i[0])))await page('Shared-streets','QA','Shared streets','Internal test only. West blocks are sold separately.',joins,2,1058,579,{lh:65,dest:panels});
 const codes=Object.keys(base.library);
 for(let j=0;j<2;j++){
   const models=codes.slice(j*40,j*40+40).map(code=>[icon(code),titleCase(code)]);
   await page('Module-sheet-'+(j+1),'QA','Individual parts · '+(j+1)+' of 2','Rendered collection previews',models,5,430,430,{lh:51,face:30,dest:panels});
 }
 for(const n of ['Studio-Phone','Page-Library','Page-Plans-Phone','Page-START','Page-START-Phone','Studio-Default']){
   await sharp(check(n)).jpeg(JPG).toFile(join(panels,n+'.jpg'));
 }
 console.log('Verified',Object.keys(all).length,'render origins and',Object.keys(stats).length,'A/B pairs');
}
if(process.argv[2]==='proof')proof().catch(e=>{console.error(e);process.exitCode=1});

module.exports={W,V,M,O,frames,kit,join,read,under,crc,paper,ink,green,rust,svg,label,line,mark,insert,textLayer,page,JPG,check};
