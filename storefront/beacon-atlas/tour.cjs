// Render a deterministic camera tour from the packaged offline viewer.
// No stock footage, photos or image-based camera moves.
const path=require('path'),url=require('url'),fs=require('fs'),{chromium}=require('playwright'),{spawn}=require('child_process');
const K=process.env.K,OUT=process.env.OUT,W=process.env.W;
const dest=path.join(OUT,'Listing','Preview');fs.mkdirSync(dest,{recursive:true});
const dir=path.join(W,'tour');fs.mkdirSync(dir,{recursive:true});
const test=process.argv.includes('test');
const w=test?960:1920,h=test?540:1080,rate=24;
const html='<!doctype html><html lang="en"><meta charset="utf-8"><title>Beacon Atlas · Camera</title><body style="margin:0"><canvas id="sky" width="'+w+'" height="'+h+'" style="width:'+w+'px;height:'+h+'px"></canvas>'+['index','viewer','geometry'].map(id=>'<script src="'+url.pathToFileURL(path.join(K,'Guide',id+'.js')).href+'"></script>').join('')+'</body></html>';
fs.writeFileSync(path.join(dir,'tour.html'),html);
async function boot(){
 const v=window.v=new Island(document.querySelector("#sky"),window.BEACON_INDEX,()=>{},msg=>console.error(msg));
 await v.start();
 let film=window.film=document.createElement("canvas");film.width=innerWidth;film.height=innerHeight;
 const ctx=film.getContext('2d',{alpha:false});ctx.imageSmoothingQuality='high';
 const seq=window.seq=[
 {time:5.0,track:0,name:'Beacon Atlas',eyebrow:'PAJAMA MINIATURES',copy:'100 miniature lighthouses',start:[-.274,.588,.979,0,16,15],end:[.192,.673,.866,0,11,18]},
 {time:3.25,track:0,name:'West Jetty',eyebrow:'AT THE WATERLINE',copy:'Along the timber walk',start:[-.22,.345,.156,-90,-111,6.12],end:[.203,.457,.121,-88,-105,7.03]},
 {time:3.0,track:2,name:'Cranberry Sound',eyebrow:'002    /    IN TOWN',copy:'Cottage Bend',start:[1.016,.378,.883],end:[1.407,.391,.665]},
 {time:3.0,track:2,solo:true,name:'Cranberry Sound',eyebrow:'002    /    SOLO',copy:'Each light has its own GLB',start:[1.407,.391,.831],end:[2.049,.335,.797]},
 {time:2.25,track:12,solo:true,name:'Fig Pier',eyebrow:'012    /    SOLO',copy:'Six piles and a keeper’s ladder',start:[.041,.269,.781],end:[.772,.359,.824]},
 {time:2.25,track:91,solo:true,name:'Tide Palace',eyebrow:'091    /    SOLO',copy:'A stepped stone tower',start:[-.554,.276,.828],end:[.325,.429,.842]},
 {time:3.25,track:0,name:'Town Clock',eyebrow:'086    /    AT DUSK',copy:'Up the hill from the ferry',night:true,start:[-.317,.38,.081,6,2,8.86],end:[.215,.461,.103,9,4,8.29]},
 {time:5.0,track:0,name:'Beacon Hill',eyebrow:'THE COMPLETE ISLAND',copy:'100 lights  ·  50 harbour pieces',night:true,start:[.182,.458,.834,0,10,20],end:[-.18,.613,.964,0,16,16]}];
 const scale=innerWidth/1920;
 let current=-1;
 window.frameAt=(chapter,u)=>{
  const e=seq[chapter],solo=!!e.solo,dark=!!e.night;
  if(chapter!==current){v.see(e.track,solo);current=chapter;v.night=dark}
  const t=u+.022*(Math.sin(2*Math.PI*u)*-1);
  const [a,el,zoom,x,y,z]=e.start.map((c,i)=>c+(e.end[i]-c)*t);
  v.az=a;v.el=el;v.zoom=zoom;
  if(e.track===0)v.center=[x,y,z];
  else{
   const m=v.meta.catalog[e.track-1],wd=v.width(),r=v.dirs()[0];v.center=m.centre.map((n,i)=>n-r[i]*wd*(solo?.068:.05) - (i===2&&e.track===2?wd*.014:0));
  }
  v.render();
  ctx.setTransform(scale,0,0,scale,0,0);
  let wash=ctx.createRadialGradient(1000,387,50,960,540,1194);
  wash.addColorStop(0,dark?'#284b60':'#fbf6e7');wash.addColorStop(1,dark?'#082338':'#e6dcca');
  ctx.fillStyle=wash;ctx.fillRect(0,0,1920,1080);ctx.drawImage(v.canvas,0,0,1920,1080);
  const main=chapter===0 || chapter===seq.length-1;
  let cap=main?71:54;const light=dark?'#fff4d6':'#14383c',accent=dark?'#f4bf72':'#ac402c';
  ctx.font=cap+'px Georgia';
  let bw=Math.max(ctx.measureText(e.name).width,410)+76;
  const bx=62,by=main?58:820,bh=main?210:196;
  ctx.fillStyle=dark?'rgba(8,35,56,.91)':'rgba(255,252,240,.935)';
  ctx.beginPath();ctx.roundRect(bx,by,bw,bh,17);ctx.fill();
  ctx.fillStyle=accent;
  ctx.font='bold 17px Arial';ctx.letterSpacing='3px';ctx.fillText(e.eyebrow,bx+32,by+43);
  ctx.fillStyle=light;ctx.letterSpacing='-1.8px';ctx.font=cap+'px Georgia';ctx.fillText(e.name,bx+30,by+(main?125:115));
  ctx.letterSpacing='0px';ctx.font='25px Arial';ctx.fillText(e.copy,bx+33,by+(main?171:158));
  if(main){
   ctx.fillStyle=light;ctx.letterSpacing='1.6px';ctx.font='bold 18px Arial';ctx.textAlign='right';ctx.fillText('BEACON ATLAS    /    BLENDER  +  GLB',1850,1024);ctx.textAlign='left';ctx.letterSpacing='0px';
  }
  return film.toDataURL('image/jpeg',.963).split(',')[1];
 };
 return seq.map(e=>e.time)
}
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.BROWSER_EXE||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking','--enable-unsafe-swiftshader']});let ff=null;
 try{
 const p=await b.newPage({offline:true,viewport:{width:w,height:h}});
 p.on('pageerror',e=>console.error('ERROR',e.message));p.on('console',e=>{if(e.type()==='error')console.error(e.text())});
 await p.goto(url.pathToFileURL(path.join(dir,'tour.html')).href);
 const durations=await p.evaluate(boot);
 if(!test){
  ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',String(rate),'-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','4','-preset','veryfast','-tune','animation','-crf','16','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',path.join(dir,'Beacon-Atlas-Tour.mp4')],{stdio:['pipe','ignore','inherit']});
 }
 let total=0;
 for(let i=0;i<durations.length;i++){
  let n=test?3:Math.round(durations[i]*rate);
  for(let j=0;j<n;j++){
    const raw=await p.evaluate(([i,t])=>window.frameAt(i,t),[i,j/(n-1)]);const bytes=Buffer.from(raw,'base64');
    if(test)fs.writeFileSync(path.join(dir,'Part-'+(1+i)+'-'+j+'.jpg'),bytes);
    else if(!ff.stdin.write(bytes))await require('node:events').once(ff.stdin,'drain');
    total++;
  }
  console.log('Take',i+1,total,new Date().toISOString());
 }
 if(!test){
  ff.stdin.end();let code=await new Promise(r=>ff.on('close',r));if(code!==0)throw Error('Encoder exit '+code);
  fs.copyFileSync(path.join(dir,'Beacon-Atlas-Tour.mp4'),path.join(dest,'Beacon-Atlas-Tour.mp4'))
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)})
