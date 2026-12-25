// Local, silent product inspection movie rendered from Blender shots and real page states.
const {W,V,M,O,frames,kit,join,read,under,crc,paper,ink,green,rust,svg,label,line,mark,insert,textLayer}=require('./media.cjs');
const fs=require('fs'),path=require('path'),sharp=require('sharp'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {spawnSync}=require('node:child_process'),sheet=require('./sheet.cjs');
const screen=join(W,'screen-tour'),trial=process.argv[2]==='trial',work=join(W,trial?'cut-tiny':'cut');
const raw=join(W,trial?'tour-tiny':'tour'),archive=process.env.WH_TEST_KIT||kit,where=join(O,'Listing','Preview');
const story=read(join(screen,'Record.json')),shots=trial?{}:read(join(raw,'Shots.json'));
const digest=things=>crypto.createHash('sha256').update(things.join('')).digest('hex');
const caption=(s,x,y,size,c=ink,w=400,ls=0)=>label(s,x,y,size,c,'Helvetica',w,ls);
const mono=(s,x,y,size=21,c=rust)=>label(s,x,y,size,c,'Menlo',550,1.24);
const fnum=i=>String(i).padStart(4,'0'),dest=i=>join(work,'frame-'+fnum(i)+'.jpg');
const smooth=x=>x*x*(3-2*x);
const progress=[0,60,192,300,384,480];
const yline=802,left=43;
fs.mkdirSync(work,{recursive:true});
const glossary={
 Bell:['Wheelhouse','Lakeside Cycle Works','Mae tests the bell.','Otis holds the guard','steady at the rear hub.','80 modular models','Blender and GLB'],
 Studio:['Cycle Studio','Offline bike builder','Pick a frame','Fit a load','Choose enamel','Download your GLB',''],
 Exterior:['Open Bay','9 × 9 m workshop yard','Place the whole shop','or pick up a single','bench, wheel or tool.','Four furnished shops','Separate roofs'],
 Interior:['Inside the bay','Roof layer hidden','Open the workspace.','Keep the fitted room','or clear its furniture.','Four furnished shops','Separate roofs'],
 'Test-Loop':['Test Loop','45 × 45 m block','Four shopfronts face','a practice circuit','in the central yard.','Layout 01 of 02','3 m construction grid'],
 'Hire-Row':['Hire Row','45 × 45 m block','Two kerb ramps lead','to the rental stands','and covered docks.','Layout 02 of 02','3 m construction grid']
};
const backdrop='#173f3a',leaf='#d6e6d8',bright='#ffc974';
function panel(which,k=0){
  const [h1,h2,a,b,c,d,e]=glossary[which],v=which==='Studio';
  const shade=v?paper:ink,olive=v?bright:rust;
  const t=[v?'<rect width="480" height="900" fill="'+backdrop+'"/>':'',mark(left,55,82).replaceAll(ink,shade),label('PAJAMA MINIATURES',147,86,19,olive,'Menlo',600,1.25),line(left,438,144)];
  const size=({Bell:71,Studio:70,Exterior:73,Interior:59,'Test-Loop':72,'Hire-Row':72})[which];
  t.push(label(h1,left-2,275,size,shade,'Georgia',500,-1.8),caption(h2,left,331,30,v?leaf:green));
  if(v){
    [a,b,c,d].forEach((s,i)=>{
     const active=i===k-1;
     const y=465+i*67;
     t.push(label(pad2(i+1),left,y,21,active?bright:leaf,'Menlo',500,1),caption(s,left+60,y,28,active?bright:paper,active?650:400));
     if(active)t.push('<circle cx="25" cy="'+(y-10)+'" r="5" fill="'+bright+'"/>');
    });
    t.push(line(left,436,743),mono('NO SERVER NEEDED',left,803,20,leaf));
  }else{
    [a,b,c].forEach((s,i)=>t.push(caption(s,left,463+i*45,30,green)));
    t.push(line(left,436,687),caption(d,left,755,29,ink,600),caption(e,left,yline,26,green));
  }
  t.push(mono('WHEELHOUSE    /    006',left,862,18,olive));
  return {left:0,top:0,input:svg(480,900,t.join(''))};
}
function pad2(n){return String(n).padStart(2,'0')}
function strip(part){
 const names=['Flatbed','Open box','Covered box'],paints=['Inkwell','Persimmon','Garden pea'];
 const t=[mark(45,50,85),label('Deckhand',155,97,57,ink,'Georgia',500,-1.3),mono('CARGO OPTIONS',461,66,20,green),caption('One frame',461,104,28)];
 for(let j=0;j<3;j++){
   const active=j===part,x=741+287*j,shade=active?rust:green;
   if(active)t.push('<rect x="'+(x-22)+'" y="25" width="256" height="102" rx="6" fill="#f1e5d0"/>');
   t.push(caption(names[j],x,66,30,shade,active?660:400),caption(paints[j],x,103,25,shade));
 }
 return {left:0,top:750,input:svg(1600,150,t.join(''))};
}
const store=async (k,layers)=>under('',1600,900).composite(layers).jpeg({quality:97,chromaSubsampling:'4:4:4'}).toFile(dest(k));
async function renderSeries(section,offset,count,part){
 const bike=part!==undefined;
 const text=bike?strip(part):panel(section),all=[],numbers=trial?[1,Math.floor(count/2),count]:Array.from({length:count},(_,i)=>i+1);
 for(const i of numbers){
   const file=join(raw,section+'-'+fnum(i)+'.png');
   const shot=await insert(file,bike?0:480,0,bike?1600:1120,bike?750:900,'fill');
   await store(offset+i,[shot,text]);all.push(crc(file));
 }
 if(!trial){
   const record=shots[section];
   const source=join(archive,record.source.endsWith('.py')?'Add-on':'Scenes',record.source);
   assert.equal(record.source_sha256,crc(source));
   assert.equal(record.camera_script_sha256,crc(join(__dirname,'tour.py')));
   assert.equal(record.clip_sha256,digest(all));
   assert.equal(record.frames,count);
 }
 console.log(section,numbers.length);
}
async function controls(){
 assert.equal(crc(join(archive,story.source)),story.sha256);
 const keys=[0,17,44,71,99],points=[[642,274],...story.scenes.slice(1).map(e=>e.pos)];
 const all=[];
 for(const s of story.scenes){
   const file=join(screen,'Choice-'+s.id+'.png');
   assert.equal(crc(file),s.sha256);
   all.push(await insert(file,480,0,1120,900,'fill'));
 }
 assert.equal(crc(join(screen,'Covered-Deckhand.glb')),story.download.sha256);
 for(let i=0;i<132;i++){
   const k=keys.findLastIndex(n=>i>=n);
   if(trial&&![0,21,49,75,102,130].includes(i))continue;
   let [x,y]=points[k];
   if(k+1<keys.length){
     const r=Math.max(0,Math.min(1,1-(keys[k+1]-i)/17));
     const u=smooth(r),[bx,by]=points[k+1];x+=(bx-x)*u;y+=(by-y)*u+15*Math.sin(Math.PI*r);
   }
   const u=(i-keys[k])/11;
   const ring=(k>0&&u<=1)?'<circle r="'+(13+22*u)+'" fill="none" stroke-width="4" stroke="#c9691f" opacity="'+(1-u)+'"/>':'';
   const pointer='<g transform="translate('+(480+x)+' '+y+')">'+ring+'<path d="M0 0 4 32 11 24 18 36 24 32 17 21 29 20 Z" fill="#162820" stroke="#fffcf3" stroke-width="2.2" stroke-linejoin="round"/></g>';
   await store(61+i,[all[k],panel('Studio',k),textLayer(1600,900,[pointer])]);
 }
}
async function cut(){
 await renderSeries('Bell',0,60);
 await controls();
 for(let i=0;i<3;i++)await renderSeries('Load'+(i+1),192+36*i,36,i);
 await renderSeries('Exterior',300,36);
 await renderSeries('Interior',336,48);
 await renderSeries('Test-Loop',384,48);
 await renderSeries('Hire-Row',432,48);
 const indexes=trial?fs.readdirSync(work).filter(n=>n.endsWith('.jpg')).sort().map(n=>join(work,n)):Array.from({length:480},(_,i)=>dest(i+1));
 if(trial){
   await sheet(indexes,3,451,join(W,'checks','Tour-preview.jpg'),16/9,true,'.jpg');
   return;
 }
 assert(indexes.every(i=>fs.existsSync(i)));
 fs.mkdirSync(where,{recursive:true});
 const file=join(where,'Wheelhouse-20s.mp4');
 function run(cmd,params){
   const res=spawnSync(cmd,params,{encoding:'utf8'});
   assert.equal(res.status,0,res.stderr);return res.stdout;
 }
 run('ffmpeg',['-loglevel','error','-y','-framerate','24','-start_number','1','-i',join(work,'frame-%04d.jpg'),
      '-frames:v','480','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-threads','4','-preset','slow','-movflags','+faststart',
      '-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-metadata','title=Wheelhouse | Lakeside Cycle Works','-metadata','artist=Pajama Miniatures',file]);
 const info=JSON.parse(run('ffprobe',['-v','quiet','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,pix_fmt,r_frame_rate,nb_read_frames,duration','-of','json',file]));
 const primary=info.streams[0];
 assert.equal(info.streams.length,1);assert.equal(primary.nb_read_frames,'480');
 assert.equal(primary.width,1600);assert.equal(primary.height,900);assert.equal(+primary.duration,20);
 const decoded=join(W,'tour-samples');fs.mkdirSync(decoded,{recursive:true});
 const marked=[1,28,60,61,83,109,134,168,192,193,214,228,229,251,264,265,283,300,301,323,336,337,363,384,385,413,432,433,459,480];
 run('ffmpeg',['-v','error','-y','-i',file,'-vf','select='+marked.map(n=>'eq(n\\,'+(n-1)+')').join('+'),'-fps_mode','passthrough',join(decoded,'%03d.png')]);
 const samples=marked.map((n,i)=>join(decoded,String(i+1).padStart(3,'0')+'.png'));
 const verification=[];
 for(let j=0;j<samples.length;j++){
    const original=await sharp(dest(marked[j])).raw().toBuffer(),sample=await sharp(samples[j]).raw().toBuffer();
    assert.equal(original.length,sample.length);let diff=0;
    for(let i=0;i<sample.length;i++)diff+=Math.abs(original[i]-sample[i]);
    const d=+(diff/sample.length).toFixed(4);
    assert(d<7,[marked[j],d].join(' '));verification.push({frame:marked[j],decoded_mean_abs_channel_difference:d});
 }
 await sheet(samples,3,633,join(panels,'Tour-frames.jpg'),16/9,true);
 const result={filename:path.basename(file),sha256:crc(file),bytes:fs.statSync(file).size,stream:primary,scenes:shots,web:story,
    note:'Blender inspection cameras and product options. The UI sequence uses recorded offline states with a pointer overlay. The models have no animation data.',
    decoded_spot_checks:verification};
 fs.writeFileSync(join(V,'Tour.json'),JSON.stringify(result,null,2)+'\n');
 console.log(primary,result.bytes,Math.max(...verification.map(i=>i.decoded_mean_abs_channel_difference)));
}
const panels=join(V,'Visual-checks');
cut().catch(e=>{console.error(e);process.exitCode=1});

