// Assemble presentation plates from unaltered Cycles renders and the shipped offline interface.
const fs=require('fs'),p=require('path'),url=require('url'),sharp=require('sharp'),{chromium}=require('playwright');
const {W,K,M}=process.env,viewer=p.join(W,'trial','Viewer'),img=p.join(W,'campaign'),board=p.join(W,'alpha-cards'),cat=JSON.parse(fs.readFileSync(p.join(W,'catalog.json'))),urlOf=f=>url.pathToFileURL(f).href;
const styles=fs.readFileSync(p.join(K,'Guide','Pajama.css'),'utf8');
for(const f of [board,M,p.join(K,'Guide','Plates')])fs.mkdirSync(f,{recursive:true});
let browser;
async function cells(){
 for(let i=0;i<100;i+=5){
  let file=p.join(W,'strips','alpha-'+cat[i].id+'.png'),dim=await sharp(file).metadata();
  let w=dim.width/5,h=dim.height;
  await Promise.all(cat.slice(i,i+5).map(async(q,j)=>{
   let to=p.join(board,q.id+'.png'),part=await sharp(file).extract({left:w*j,top:0,width:w,height:h}).png().toBuffer();
   await sharp(part).trim({background:'#00000000',threshold:2}).png().toFile(to);
  }))
 }
}
const src=n=>urlOf(p.join(board,cat[n-1].id+'.png'));
const sty=`
*{box-sizing:border-box;margin:0;padding:0}
body{width:100vw;height:100vh;overflow:hidden;color:var(--ink);font-family:var(--font-sans);background-color:var(--bg-100);font-synthesis:none}
.grid{background-image:var(--work-grid);background-size:3vw 3vw}
h1{font-size:12.4vw;line-height:.98;font-weight:920;letter-spacing:-.036em}
.row{display:flex;align-items:center;justify-content:space-between}
.mono{font-family:var(--font-mono);font-weight:700;letter-spacing:.06em;text-transform:uppercase}
mark{background:none;color:var(--accent)}
.top{position:absolute;left:5.4vw;right:5.35vw;top:5.7vh;display:flex;align-items:center;justify-content:space-between}
.signature{display:flex;align-items:center;font-size:1.62vw;gap:.84vw;letter-spacing:.07em;font-family:var(--font-mono);font-weight:750;text-transform:uppercase;margin-left:.4vw;margin-bottom:.93vh}
.signature:before{content:"";display:block;width:1.2vw;height:1.2vw;border-radius:50%;border:.17vw solid;background:var(--brand-lime)}
.badge{background:var(--brand-lime);border:.28vw solid var(--ink);box-shadow:.32vw .36vw 0 var(--ink);border-radius:1.65vw;padding:1.26vw 2.08vw 1.53vw;transform:rotate(-3.5deg);text-align:center;line-height:.9}
.badge .count{font-size:8.4vw;letter-spacing:-.031em;font-weight:925;padding-right:.4vw;margin-bottom:.58vw}
.badge .unit{font-size:1.69vw;letter-spacing:.05em}
.stage{position:absolute;inset:26.5vh 5.3vw 11.4vh;display:grid;grid-template-columns:repeat(var(--n),1fr);align-items:center}
.stage div{position:relative;height:100%}
.stage img{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(10deg);filter:drop-shadow(.64vw .72vw .54vw rgba(18,18,18,.19)) drop-shadow(.08vw .14vw .07vw rgba(18,18,18,.09))}
.foot{position:absolute;bottom:0;left:0;width:100vw;display:flex;align-items:center;justify-content:space-between;background:var(--ink);color:var(--bg-card);height:8.7vh;padding:0 5.7vw;font-size:2.05vw;font-weight:920}
.foot strong{color:var(--brand-lime);font-weight:880}
.foot span{display:flex;align-items:center;gap:1.05vw}
.foot i{background:var(--brand-purple);color:var(--bg-card);display:inline-block;height:1.05vw;width:1.05vw;border-radius:50%}
.square .top{top:6.2vh}
.square .stage{inset:23vh 6.4vw 13vh}
.square h1{font-size:12.6vw}
.square .signature{font-size:2.2vw}
.square .foot{font-size:2.14vw}
.wide .top{top:6.5vh}
.wide h1{font-size:9.45vw}
.wide .signature{font-size:1.23vw;margin-bottom:1vh}
.wide .signature:before{height:.92vw;width:.92vw}
.wide .stage{inset:28vh 4.7vw 11.8vh}
.wide .foot{font-size:1.57vw;padding:0 5.8vw}
.wide .badge{display:flex;gap:1.15vw;align-items:center;transform:rotate(-2deg);padding:1.14vw 1.55vw}
.wide .badge .count{font-size:5.38vw;margin:0;padding-right:0}
.wide .badge .unit{font-size:1.78vw}
.all{background:var(--bg-100);padding:2.6vh 3.3vw;display:grid;grid-template-rows:10.1vh repeat(5,minmax(0,1fr)) 4.45vh;gap:.54vh}
.all .row{align-self:center}
.all h1{font-size:4.85vw}
.all .row .mono{font-size:1.05vw}
.run{display:grid;grid-template-columns:repeat(20,minmax(0,1fr));border-top:.061vw solid var(--border-200);align-items:stretch}
.run>div{display:flex;flex-direction:column;align-items:center;justify-content:space-between;gap:.42vh;text-align:center;min-width:0;min-height:0;padding:.91vh 0 .22vh}
.run figure{position:relative;flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center}
.run img{position:absolute;max-height:100%;max-width:82%;filter:drop-shadow(.15vw .14vw .16vw rgba(18,18,18,.22))}
.run b{font-size:.734vw;color:var(--text-secondary)}
.all .tag{border-top:.12vw solid var(--ink);align-self:stretch;display:flex;justify-content:space-between;align-items:center;font-size:1.07vw;padding-top:1vh;font-weight:800}
.all .tag span{font:700 .9vw var(--font-mono)}
`;
async function print(name,w,h,cl,body,also=false){
 const page=await browser.newPage({viewport:{width:w,height:h},offline:true,deviceScaleFactor:1});
 const html='<!doctype html><html lang="en"><meta charset="utf-8"><style>'+styles+sty+'</style><body class="'+cl+'">'+body+'</body></html>';
 const f=p.join(W,'presentation.html');fs.writeFileSync(f,html);
 await page.goto(urlOf(f));await page.evaluate(async()=>{await document.fonts.ready;await Promise.all(Array.from(document.images,i=>i.decode()))});
 const keys=await page.evaluate(()=>[...document.images].map(el=>{let v=el.getBoundingClientRect();return [v.x,v.y,v.width,v.height].map(Math.round)}));
 const bytes=await page.screenshot({type:'png'});
 await sharp(bytes).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(p.join(M,name+'.jpg'));
 if(also)await sharp(bytes).resize(2400).webp({quality:91}).toFile(p.join(K,'Guide/Plates','Overview.webp'));
 console.log(name,w,h,keys.length<10?JSON.stringify(keys):keys.length+' real renders');
 await page.close();
}
async function cover(name,w,h,kind,ns){
 const html=`<div class="top"><div><div class="signature">Pajama Miniatures</div><h1>Boardwalk<mark>.</mark></h1></div><div class="badge"><div class="count">100</div><div class="unit mono">Skateboards</div></div></div>`+
 '<div class="stage" style="--n:'+ns.length+'">'+ns.map(([n,h,l])=>'<div><img src="'+src(n)+'" style="height:'+h+'%;top:'+(50+l)+'%"></div>').join('')+
 '</div><div class="foot"><span><strong>3D</strong> Miniature collection</span><i></i><span>Offline editor</span><i></i><span>Blender + GLB</span></div>';
 await print(name,w,h,'grid '+kind,html);
}
async function overview(){
 const html='<div class="row"><h1>Boardwalk<mark>. All 100 boards</mark></h1><div class="mono">Pajama Miniatures</div></div>'+
 Array.from({length:5},(_,j)=>'<div class="run">'+cat.slice(j*20,(j+1)*20).map(q=>'<div><figure><img src="'+src(q.n)+'"></figure><b class="mono">'+q.id+'</b></div>').join('')+'</div>').join('')+
 '<div class="tag"><div>20 deck shapes &nbsp; / &nbsp; 5 builds per shape &nbsp; / &nbsp; 100 original prints</div><span>FITTED TO FRAME &nbsp; • &nbsp; SEE COMPARE FOR SCALE</span></div>';
 await print('04-Entire-collection',3800,3040,'all',html,true);
}
async function plates(){
 const srcs=['Store','Racks','Counter','Hanger-001','Hanger-054','Hill-road','Hanger-100','Rolling-stock','Weekend','Grip','Profiles'];
 const apps=['01-Workshop','02-Compare','06-Parts','05-Edition','03-Collection'];
 for(let i=0;i<srcs.length;i++){
   let q=srcs[i],file=p.join(img,q+'.png');
   await sharp(file).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(p.join(M,String(i+5).padStart(2,'0')+'-'+q+'.jpg'));
   if(['Store','Racks','Counter','Hanger-001','Hill-road','Rolling-stock','Profiles'].includes(q))await sharp(file).resize(1480).webp({quality:88}).toFile(p.join(K,'Guide','Plates',q+'.webp'));
 }
 for(let i=0;i<apps.length;i++){
   let q=apps[i],file=p.join(viewer,q+'.jpg'),key=q.slice(3);
   fs.copyFileSync(file,p.join(M,String(i+16)+'-'+key+'.jpg'));
   if(i<4)await sharp(file).webp({quality:91}).toFile(p.join(K,'Guide/Plates',key+'.webp'));
 }
}
(async()=>{
 if(process.argv.includes('--plates')){await plates();return}
 if(!process.argv.includes("--recapture"))await cells();
 browser=await chromium.launch({headless:true,executablePath:process.env.BW_CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking']});
 await cover('01-Boardwalk-itch',1260,1000,'itch',[[1,91,-2],[19,91,2],[23,86,-2],[46,79,3],[93,96,0]]);
 await cover('02-Boardwalk-wide',2560,1440,'wide',[[1,92,0],[19,94,2],[46,85,-3],[23,91,2],[52,92,-1],[12,94,1],[93,101,0]]);
 await cover('03-Boardwalk-square',1600,1600,'square',[[1,83,-3],[19,82,3],[23,77,-2],[46,74,4],[93,90,0]]);
 await overview();await plates();
})().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close()});

