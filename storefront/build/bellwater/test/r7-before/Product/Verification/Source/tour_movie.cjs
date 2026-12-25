// Local, silent product inspection movie rendered from Blender shots and real page states.
const {W,O,K:kit}=process.env;
const paper='#F7F3E8',ink='#183B43',green='#435C5B',rust='#9B3524';
const fs=require('fs'),path=require('path'),sharp=require('sharp'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {spawnSync}=require('node:child_process'),sheet=require('./sheet.cjs');
const join=path.join,V=join(O,'Verification'),read=p=>JSON.parse(fs.readFileSync(p)),crc=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const under=(_,width,height)=>sharp({create:{width,height,channels:3,background:paper}});
const svg=(w,h,text)=>Buffer.from('<svg width="'+w+'" height="'+h+'" xmlns="http://www.w3.org/2000/svg">'+text+'</svg>');
const label=(s,x,y,size,colour,font,weight,space=0)=>'<text x="'+x+'" y="'+y+'" font-size="'+size+'" font-family="'+font+'" font-weight="'+weight+'" fill="'+colour+'" letter-spacing="'+space+'">'+s.replaceAll('&','&amp;')+'</text>';
const insert=async(f,left,top,width,height,fit)=>({left,top,input:await sharp(f).resize(width,height,{fit}).png().toBuffer()});
const line=(left,y,limit)=>'<path d="M'+left+' '+y+'H'+(480-left)+'" stroke="#849083" stroke-width="1.4"/>';
const textLayer=(w,h,items)=>({left:0,top:0,input:svg(w,h,items.join(''))});
const truck=fs.readFileSync(join(__dirname,'builder.html'),'utf8').split('<svg')[1].split('</svg>')[0].split('><path')[1];
const mark=(x,y,w,colour=ink)=>'<g transform="translate('+x+' '+y+') scale('+(w/70)+')" fill="none" stroke="'+colour+'" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path'+truck+'</g>';
const screen=join(W,'screen-tour'),trial=process.argv[2]==='trial',work=join(W,trial?'cut-tiny':'cut');
const raw=join(W,trial?'tour-tiny':'tour'),archive=process.env.BW_TEST_KIT||kit,where=join(O,'Listing','Preview');
const story=read(join(screen,'Record.json')),shots=trial?{}:read(join(raw,'Shots.json'));
const digest=things=>crypto.createHash('sha256').update(things.join('')).digest('hex');
const caption=(s,x,y,size,c=ink,w=400,ls=0)=>label(s,x,y,size,c,'Helvetica',w,ls);
const mono=(s,x,y,size=21,c=rust)=>label(s,x,y,size,c,'Menlo',550,1.24);
const fnum=i=>String(i).padStart(4,'0'),dest=i=>join(work,'frame-'+fnum(i)+'.jpg');
const smooth=x=>x*x*(3-2*x);
const left=39;
const scenes={
 Signal:['Bellwater','Lakeside Fire & Rescue','Inez stops the reel.','Robin spots a strap','by his boot.','68 individual models','Blender and GLB'],
 Outside:['First Out','12 × 15 m yard','Two through lanes.','One crew on duty.','','Five buildings','Furnished ground floors'],
 Inside:['Under the roof','Engine Hall','Lift the roof.','Clear the room.','','Separate roof layers','Removable furniture'],
 'Roll-Call':['Roll Call','45 × 45 m block','A sheltered yard','by the clock tower.','','Layout 01 of 02','3 m construction grid'],
 'Through-Shift':['Through Shift','45 × 45 m block', 'A garage open','at both ends.','','Layout 02 of 02','Six editable scenes']
};
const fill='#153B43',leaf='#E1EBDD',gold='#FFBD74';
function panel(which,k=0){
 const studio=which==='Studio',body=which.startsWith('Body');
 const [title,sub,...words]=studio?['Fleet Studio','Offline vehicle builder']:body?['Day Watch','One pump body']:scenes[which];
 const col=studio?paper:ink,key=studio?gold:rust;
 const t=[studio?'<rect width="480" height="900" fill="'+fill+'"/>':'',mark(left,48,79,col),label('PAJAMA MINIATURES',143,79,19,key,'Menlo',650,1.5),line(left,135)];
 const heading=title.length>=13?52:title.length>=11?59:67;
 t.push(label(title,left-1,255,heading,col,'Georgia',500,-1.5),caption(sub,left,316,30,studio?leaf:green),line(left,376));
 if(studio||body){
   const data=studio?['Choose a vehicle','Set the wheelbase','Pick the paint','Add the garage','Export one GLB']:['2.70 m    Marigold','3.12 m    Vermilion','3.54 m    Pine'];
   data.forEach((text,i)=>{
     const y=455+i*58;
     const hot=(studio?k===i+1:k===i);
     if(hot)t.push('<circle cx="23" cy="'+(y-10)+'" r="5.5" fill="'+key+'"/>');
     t.push(mono(pad2(i+1),left,y,21,hot?key:studio?leaf:green),caption(text,left+55,y,28,hot?key:col,hot?700:400));
   });
   if(studio)t.push(mono('WORKS OFFLINE',left,786,19,leaf));
   else t.push(line(left,675),caption('Three wheelbases',left,737,29,ink,650),caption('One front axle position',left,783,25,green));
 }else{
   words.slice(0,3).forEach((s,i)=>t.push(caption(s,left,461+i*49,30,green)));
   t.push(line(left,675),caption(words[3],left,737,29,ink,650),caption(words[4],left,783,25,green));
 }
 t.push(mono('BELLWATER    /    007',left,862,18,key));
 return {left:0,top:0,input:svg(480,900,t.join(''))};
}
function pad2(n){return String(n).padStart(2,'0')}
fs.mkdirSync(work,{recursive:true});
const store=async (k,layers)=>under('',1600,900).composite(layers).jpeg({quality:97,chromaSubsampling:'4:4:4'}).toFile(dest(k));
async function renderSeries(section,offset,count,part){
 const text=panel(section,part),all=[],numbers=trial?[1,Math.floor(count/2),count]:Array.from({length:count},(_,i)=>i+1);
 for(const i of numbers){
   const file=join(raw,section+'-'+fnum(i)+'.png');
   const shot=await insert(file,480,0,1120,900,'fill');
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
 const keys=[0,24,54,82,110,140],points=[[642,274],...story.scenes.slice(1).map(e=>e.pos)];
 const all=[];
 for(const s of story.scenes){
   const file=join(screen,'Choice-'+s.id+'.png');
   assert.equal(crc(file),s.sha256);
   all.push(await insert(file,480,0,1120,900,'fill'));
 }
 assert.equal(crc(join(screen,'South-Sound-in-Lake-Bay.glb')),story.download.sha256);
 for(let i=0;i<168;i++){
   const k=keys.findLastIndex(n=>i>=n);
   if(trial&&![0,27,56,85,112,142,167].includes(i))continue;
   let [x,y]=points[k];
   if(k+1<keys.length){
     const r=Math.max(0,Math.min(1,1-(keys[k+1]-i)/17));
     const u=smooth(r),[bx,by]=points[k+1];x+=(bx-x)*u;y+=(by-y)*u+15*Math.sin(Math.PI*r);
   }
   const u=(i-keys[k])/11;
   const ring=(k>0&&u<=1)?'<circle r="'+(13+22*u)+'" fill="none" stroke-width="4" stroke="#c9691f" opacity="'+(1-u)+'"/>':'';
   const pointer='<g transform="translate('+(480+x)+' '+y+')">'+ring+'<path d="M0 0 4 32 11 24 18 36 24 32 17 21 29 20 Z" fill="#162820" stroke="#fffcf3" stroke-width="2.2" stroke-linejoin="round"/></g>';
   await store(73+i,[all[k],panel('Studio',k),textLayer(1600,900,[pointer])]);
 }
}
async function cut(){
 await renderSeries('Signal',0,72);
 await controls();
 for(let i=0;i<3;i++)await renderSeries('Body'+(i+1),240+32*i,32,i);
 await renderSeries('Outside',336,42);
 await renderSeries('Inside',378,54);
 await renderSeries('Roll-Call',432,48);
 await renderSeries('Through-Shift',480,48);
 const indexes=trial?fs.readdirSync(work).filter(n=>n.endsWith('.jpg')).sort().map(n=>join(work,n)):Array.from({length:528},(_,i)=>dest(i+1));
 if(trial){
   await sheet(indexes,3,451,join(W,'checks','Tour-preview.jpg'),16/9,true,'.jpg');
   return;
 }
 assert(indexes.every(i=>fs.existsSync(i)));
 fs.mkdirSync(where,{recursive:true});
 const file=join(where,'Bellwater-22s.mp4');
 function run(cmd,params){
   const res=spawnSync(cmd,params,{encoding:'utf8'});
   assert.equal(res.status,0,res.stderr);return res.stdout;
 }
 run('ffmpeg',['-loglevel','error','-y','-framerate','24','-start_number','1','-i',join(work,'frame-%04d.jpg'),
      '-frames:v','528','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-threads','4','-preset','slow','-movflags','+faststart',
      '-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-metadata','title=Bellwater | Lakeside Fire and Rescue','-metadata','artist=Pajama Miniatures',file]);
 const info=JSON.parse(run('ffprobe',['-v','quiet','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,pix_fmt,r_frame_rate,nb_read_frames,duration','-of','json',file]));
 const primary=info.streams[0];
 assert.equal(info.streams.length,1);assert.equal(primary.nb_read_frames,'528');
 assert.equal(primary.width,1600);assert.equal(primary.height,900);assert.equal(+primary.duration,22);
 const decoded=join(W,'tour-samples');fs.mkdirSync(decoded,{recursive:true});
 const marked=[1,36,72,73,103,131,164,187,220,240,241,256,272,273,288,304,305,320,336,337,357,378,379,405,432,433,457,480,481,505,528];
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
 await sheet(samples,4,559,join(panels,'Tour-frames.jpg'),16/9,true);
 const result={filename:path.basename(file),sha256:crc(file),bytes:fs.statSync(file).size,stream:primary,scenes:shots,web:story,
    note:'Blender inspection cameras and product options. The UI sequence uses recorded offline states with a pointer overlay. The models have no animation data.',
    decoded_spot_checks:verification};
 fs.writeFileSync(join(V,'Tour.json'),JSON.stringify(result,null,2)+'\n');
 console.log(primary,result.bytes,Math.max(...verification.map(i=>i.decoded_mean_abs_channel_difference)));
}
const panels=join(V,'Review');fs.mkdirSync(panels,{recursive:true});
cut().catch(e=>{console.error(e);process.exitCode=1});

