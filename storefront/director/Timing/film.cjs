'use strict';
// Make three four-second chapters. No motion interpolation, optical flow, retouching or novel viewpoints.
const fs=require('node:fs'),sharp=require('sharp'),p=require('path').join,cp=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{once}=require('node:events');
const dir=p(process.env.SW,'conduct'),original=p(process.env.SW,'two/01'),alternate=p(dir,'alternate');
const n3=i=>String(i).padStart(3,'0'),file=(n,i)=>p(n?alternate:original,n3(i)+'.png');
const sha=buf=>crypto.createHash('sha256').update(buf).digest('hex');
sharp.concurrency(2);
const boards=[0,1,2].map(i=>fs.readFileSync(p(dir,'Board-'+i+'.png')));
const sources=JSON.parse(fs.readFileSync(p(dir,'Export.json')));
const menu=['Luc leads','Ana leads','Watch Ana’s heel'];
function spot(where,x,y){
 return {left:x-11,top:y-11,input:Buffer.from('<svg width="22" height="22" xmlns="http://www.w3.org/2000/svg"><circle cx="11" cy="11" r="10" fill="#fcf6e9" stroke="#163e36" stroke-width="2"/><circle cx="11" cy="11" r="6.6" fill="'+(where===56?'#183e36':'#ae4d29')+'"/></svg>')};
}
function halo(frame,where,x,y){
 const warm=where===56?'#183e36':'#954329';
 const intensity=frame-where;
 if(intensity<0||intensity>7)return [];
 const rad=11+intensity*2;
 return [{left:x-29,top:y-29,input:Buffer.from('<svg width="58" height="58" xmlns="http://www.w3.org/2000/svg"><circle cx="29" cy="29" r="'+rad+'" fill="none" stroke="'+warm+'" stroke-width="2.5" opacity="'+(1-intensity/8)+'"/></svg>')}];
}
async function draw(j,f){
 const blend=[],t=(f-1)/95;
 if(j!==2){
  blend.push({input:file(j,f),left:44,top:58});
  for(const m of sources[j].marks)blend.push(...halo(f,m,44+Math.round(1120*(m-1)/95),871));
  blend.push(spot(f,44+Math.round(1120*t),871));
 }else{
  for(const [i,x]of [46,814].entries()){
   blend.push({input:await sharp(file(i,f)).resize(740,518).png({compressionLevel:1}).toBuffer(),left:x,top:243});
   for(const m of sources[i].marks)blend.push(...halo(f,m,x+Math.round(740*(m-1)/95),795));
   blend.push(spot(f,x+Math.round(740*t),795));
  }
 }
 const img=await sharp(boards[j]).composite(blend).removeAlpha().raw().toBuffer({resolveWithObject:true});
 if(img.info.channels===4)return sharp(img.data,{raw:img.info}).removeAlpha().raw().toBuffer();
 assert.equal(img.info.channels,3);return img.data;
}
async function save(j,f,buf){await sharp(buf,{raw:{width:1600,height:900,channels:3}}).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(p(dir,'Check-'+j+'-'+f+'.jpg'))}
async function processFrames(){
 if(process.argv.includes('preview')){for(const j of [0,1,2])await save(j,35,await draw(j,35));return}
 let h=[];
 for(const n of [0,1]){
  const list=[];for(let f=1;f<=96;f++){
   const path=file(n,f);const hash=sha(fs.readFileSync(path));
   assert.equal(hash,fs.readFileSync(path.replace(/\.png$/,'.sha256'),'utf-8').trim());list.push(hash);
  }
  assert(new Set(list).size>=89);h.push(sha(list.join('')));
 }
 fs.writeFileSync(p(dir,'inputs.json'),JSON.stringify({source:h,graphics:boards.map(sha),music:sha(fs.readFileSync(p(dir,'Who-leads.wav')))},null,1));
 let meta=';FFMETADATA1\ntitle=Who leads? | Town at Work\nartist=Pajama Miniatures\n';
 for(const [i,s]of menu.entries())meta+='[CHAPTER]\nTIMEBASE=1/24\nSTART='+96*i+'\nEND='+(96*i+96)+'\ntitle='+s+'\n';
 fs.writeFileSync(p(dir,'timing.ffmeta'),meta);
 const proc=cp.spawn('ffmpeg',['-hide_banner','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','24','-i','pipe:0','-i',p(dir,'Who-leads.wav'),'-i',p(dir,'timing.ffmeta'),'-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2','-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','fast','-threads','3','-pix_fmt','yuv420p','-g','24','-keyint_min','24','-sc_threshold','0','-r','24','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-c:a','aac','-b:a','224k','-ar','48000','-ac','2','-movflags','+faststart',p(dir,'Who-leads.mp4')],{stdio:['pipe','inherit','inherit']});
 const done=once(proc,'close');
 try{
 for(const j of [0,1,2])for(let f=1;f<=96;f++){
  const pic=await draw(j,f);assert.equal(pic.length,4320000);
  if([1,35,56,67,96].includes(f))await save(j,f,pic);
  if(!proc.stdin.write(pic))await once(proc.stdin,'drain');
  if(f===96)console.log('CHAPTER',j+1,menu[j]);
 }
 }finally{proc.stdin.end()}
 assert.equal((await done)[0],0);
}
processFrames().catch(e=>{console.error(e);process.exitCode=1});

