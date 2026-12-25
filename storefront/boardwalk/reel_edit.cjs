// Silent 20-second editorial reel. Animation clips come from reevaluated 3D transforms.
const fs=require('fs'),p=require('path'),url=require('url'),sharp=require('sharp'),cp=require('child_process'),{chromium}=require('playwright');
const {M,W,K,R}=process.env;
const root=p.join(W,'reel'),templates=p.join(root,'layout'),exportDir=p.join(M,'..','Preview');
const width=1440,height=810,output=p.join(exportDir,'Boardwalk-20s.mp4');
for(const d of [templates,exportDir])fs.mkdirSync(d,{recursive:true});
const htmlStyles=fs.readFileSync(p.join(K,'Guide/Pajama.css'),'utf8')+`
*{box-sizing:border-box;padding:0;margin:0}
body{color:var(--ink);width:1440px;height:810px;overflow:hidden;font:590 24px/1.4 var(--font-sans)}
main{width:100%;height:100%;background-color:var(--bg);background-image:var(--work-grid);background-size:32px 32px;display:grid;grid-template-columns:353px 1fr;gap:35px;padding:38px 42px;align-items:center}
section{display:flex;flex-direction:column;align-items:flex-start;gap:24px}
section span,aside span{font:740 17px/1.4 var(--font-mono);text-transform:uppercase;letter-spacing:.06em;background:var(--brand-lime);border:2px solid var(--ink);border-radius:9px;padding:6px 12px;box-shadow:2px 3px var(--ink)}
h1{font-family:var(--font-display);font-weight:935;font-size:68px;line-height:1.03;letter-spacing:-.039em}
em{color:var(--accent);font-style:normal}
p{font:660 26px/1.3 var(--font-sans);color:var(--text-secondary)}
img{border:2.4px solid var(--ink);border-radius:13px;box-shadow:3px 4px var(--ink);display:block;max-height:724px;max-width:100%;justify-self:end}
main.big{grid-template-columns:284px 1fr;padding:30px 32px;gap:19px}
main.big h1{font-size:52px}
main.big p{font-size:22px}
main.end{grid-template-columns:407px 1fr;gap:30px}
main.end h1{font-size:71px}
aside{position:absolute;display:flex;align-items:center;gap:17px;top:27px;left:45px;font-weight:860;font-size:26px}
aside span{font-size:15px;background:var(--bg-card);box-shadow:none}
aside.roll{bottom:19px;top:auto;right:36px;left:auto;font-size:20px;gap:12px}
aside.roll span{font-size:15px;background:var(--brand-lime);padding:4px 9px}
`;
const cuts=[
 ['cover',48],['turn',72],['parts',72],['stock',36],['reprint',36],['roll',49],['store',55],['trail',50],['end',62]
];
const boards={
 stock:['Workshop','Start with<br><em>Night Ferry.</em>','Choose a complete board in the offline editor.','16-Workshop.jpg','big'],
 reprint:['Workshop','Swap the<br><em>print.</em>','Same deck. New artwork and fresh hardware colours.','19-Edition.jpg','big'],
 store:['Shop scene','Set up<br><em>shop.</em>','Nine boards, a repair bench and a window on the lake.','05-Store.jpg',''],
 trail:['090 &amp; 100','Take the<br><em>long way.</em>','Go off the pavement with foot straps, treaded wheels and electric drive covers.','10-Hill-road.jpg',''],
 end:['Boardwalk','100 boards.<br><em>20 shapes.</em>','Blender, individual GLBs and editable artwork.<br><br><b>Pajama Miniatures</b>','04-Entire-collection.jpg','end']
};
const uri=f=>url.pathToFileURL(f).href;
const sheet=async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.BW_CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking']});
 try{
  const t=await b.newPage({offline:true,viewport:{width,height}});
  for(const [key] of cuts){
   if(key==='turn')continue;
   let out=p.join(templates,key+'.png');
   if(key==='cover'){await sharp(p.join(M,'02-Boardwalk-wide.jpg')).resize(width,height).png().toFile(out);continue}
   let s='';
   if(key==='parts')s='<aside><span>023 · Cassette Club</span> Separate trucks, wheels and slide rails</aside>';
   else if(key==='roll')s='<aside class="roll"><span>Roll study</span> 1 metre in 2 seconds</aside>';
   else {
    const [label,title,text,pic,cl]=boards[key];
    s='<main class="'+cl+'"><section><span>'+label+'</span><h1>'+title+'</h1><p>'+text+'</p></section><img src="'+uri(p.join(M,pic))+'"></main>';
   }
   fs.writeFileSync(p.join(templates,'frame.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><style>'+htmlStyles+'</style><body>'+s+'</body></html>');
   await t.goto(uri(p.join(templates,'frame.html')));
   await t.evaluate(async()=>{await document.fonts.ready;await Promise.all(Array.from(document.images,im=>im.decode()))});
   await t.screenshot({path:out,omitBackground:true});
  }
 }finally{await b.close()}
};
async function encode(){
 const sink=cp.spawn('ffmpeg',['-loglevel','error','-y','-f','rawvideo','-s:v',width+'x'+height,'-r','24','-pix_fmt','rgb24','-i','-','-c:v','libx264','-crf','16','-preset','medium','-profile:v','high','-pix_fmt','yuv420p','-movflags','+faststart','-an','-metadata','title=Boardwalk | 100 miniature skateboards','-metadata','artist=Pajama Miniatures',output],{stdio:['pipe','ignore','inherit']});
 const done=new Promise((ok,no)=>sink.on('exit',n=>n?no(Error('ffmpeg exit '+n)):ok()));
 const bounds={};
 const emit=async data=>{if(!sink.stdin.write(data))await new Promise(resolve=>sink.stdin.once('drain',resolve))};
 let frame=0;
 try{
  for(const [key,count] of cuts){
   console.log('Edit',frame,key,count);let panel=p.join(templates,key+'.png');
   if(['turn','roll','parts'].includes(key)){
    const limits=JSON.parse(fs.readFileSync(p.join(root,key,'frame-bounds.json')));
    bounds[key]={samples:limits.length,min:Math.min(...limits.flatMap(x=>x[1])),max:Math.max(...limits.flatMap(x=>x[2]))};
    for(let i=1;i<=count;i++){
     let path=p.join(root,key,String(i).padStart(4,'0')+'.jpg');
     const pic=sharp(path).removeAlpha();
     if(key!=='turn')pic.composite([{input:panel}]);
     const data=await pic.raw().toBuffer();
     // Composite can add alpha. Copy only RGB into the encoded master.
     const flat=data.length===width*height*3?data:await sharp(data,{raw:{width,height,channels:4}}).removeAlpha().raw().toBuffer();
     await emit(flat);
    }
   }else{
    const flat=await sharp(panel).removeAlpha().raw().toBuffer();for(let i=0;i<count;i++)await emit(flat);
   }
   frame+=count;
  }
 }finally{sink.stdin.end()}
 await done;
 const meta=JSON.parse(cp.execFileSync('ffprobe',['-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration,avg_frame_rate','-of','json',output],{encoding:'utf8'}));
 if(frame!==480||meta.streams.length!==1||Number(meta.streams[0].nb_frames)!==480||Number(meta.streams[0].duration)!==20)throw Error('Invalid reel');
 cp.execFileSync('ffmpeg',['-v','error','-i',output,'-f','null','-']);
 let shots=[];
 for(const [i,n] of [12,83,156,210,246,288,341,393,447].entries()){
  const input=cp.execFileSync('ffmpeg',['-v','error','-ss',String(n/24),'-i',output,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],{maxBuffer:8e6});
  shots.push({input:await sharp(input).resize(490,276).png().toBuffer(),left:i%3*493,top:Math.floor(i/3)*279})
 }
 await sharp({create:{width:1476,height:834,channels:3,background:'#fffef8'}}).composite(shots).jpeg({quality:94}).toFile(p.join(R,'Checks','Reel-review.jpg'));
 fs.writeFileSync(p.join(R,'Checks','Reel.json'),JSON.stringify({file:p.basename(output),bytes:fs.statSync(output).size,frames:frame,cuts,bounds,...meta},null,2))
}
(async()=>{await sheet();if(!process.argv.includes('--test'))await encode()})().catch(e=>{console.error(e);process.exit(1)})

