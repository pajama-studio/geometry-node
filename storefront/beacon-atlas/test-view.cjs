// Local offline tests. Uses an ephemeral, unconnected test profile and no user account.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),url=require('url'),assert=require('assert').strict;
const {chromium}=require('playwright');
const K=path.resolve(process.argv[2]||process.env.K),W=process.env.W,out=path.join(W,process.argv[2]?'reopened':'trial');
const manifest=JSON.parse(fs.readFileSync(path.join(W,'atlas-index.json'))),entries=manifest.catalog;
fs.mkdirSync(out,{recursive:true});const images=path.join(out,'Browser');fs.mkdirSync(images,{recursive:true});
let issues=[],remote=[],files=[],tests=[],versions={},samples=[];
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const href=p=>url.pathToFileURL(path.join(K,p)).href;
const check=(i,title)=>{assert(i,title);tests.push(title);console.log('OK',title)};
const actions=async (page,u,tag)=>{
 let v=await page.evaluate(()=>[document.documentElement.scrollWidth,innerWidth,document.documentElement.lang]);check(v[0]<=v[1]+1&&v[2]==='en',tag+' page width and language');
 await page.waitForTimeout(150);
 await page.screenshot({path:path.join(images,tag+'.jpg'),quality:92});
};
async function takeDownload(pg,loc,name){
 const pending=pg.waitForEvent('download',{timeout:8500});await loc.click();
 const f=await pending,fn=await f.path(),src=path.join(K,name);
 assert.equal(f.suggestedFilename(),path.basename(src));
 let code=sha(fn);assert.equal(code,sha(src));
 files.push({file:name,bytes:fs.statSync(fn).size,sha256:code});
}
(async()=>{
const exec=process.env.BROWSER_EXE||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const browser=await chromium.launch({executablePath:exec,headless:true,args:['--disable-background-networking','--enable-unsafe-swiftshader']});
try{
 versions.chromium=browser.version();versions.playwright=require("playwright/package.json").version;
 const pg=await browser.newPage({offline:true,acceptDownloads:true,viewport:{width:1430,height:905}});
 pg.setDefaultTimeout(12000);pg.on('pageerror',e=>{issues.push(e.message);console.log('Page error',e.message.slice(0,160))});
 pg.on('console',m=>{if(m.type()==='error'){let s=m.text();issues.push(s);console.log('Console error',s.slice(0,170))}});
 pg.on('request',r=>{if(!r.url().startsWith('file:') && !r.url().startsWith('data:')&&!r.url().startsWith('blob:'))remote.push(new URL(r.url()).hostname)});
 const e=s=>pg.locator(s);const click=s=>e(s).click();const hash=async s=>{console.log('hash',s,pg.url().split('#').pop().split('/').slice(-2).join('/'));await pg.waitForFunction(s=>location.hash===s,s)};
 await pg.goto(href('START.html'));await e('.stage.ready').waitFor({timeout:45000});
 check(await e('.result').count()===100,'100 lights in offline explorer');
 await actions(pg,0,'01-Island');
 await click('#night');await actions(pg,0,'02-Night');await click('#day');
 await click('#mapmode');await hash('#map');await e('.mapPin').nth(1).waitFor();
 check(await e('.mapPin').count()===100,'North-up markers');
 await actions(pg,0,'03-Map');
 await click('.mapPin[aria-label="Visit Cranberry Sound"]');await hash('#town/002');
 check(await e('#place').textContent()==='Cranberry Sound','Marker opens correct station');
 await actions(pg,0,'04-In-town');
 await click('#solo');await hash('#solo/002');
 await actions(pg,0,'05-Solo');
 await click('#night');await actions(pg,0,'06-Dusk');
 await pg.keyboard.press('d');await pg.keyboard.press('s');await hash('#town/002');
 await pg.keyboard.press('ArrowRight');await hash('#town/003');
 await pg.keyboard.press('ArrowLeft');await hash('#town/002');
 const bbox=await e('#model').boundingBox(),x=bbox.x+bbox.width*.5,y=bbox.y+bbox.height*.48;
 let s0=await e('#model').screenshot();await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x+56,y-28,{steps:4});await pg.mouse.up();await pg.mouse.wheel(0,-176);
 await pg.waitForTimeout(235);let s1=await e('#model').screenshot();check(Buffer.compare(s0,s1)!==0,'Camera drag and zoom');
 await pg.keyboard.down('Shift');await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x-55,y+33,{steps:3});await pg.mouse.up();await pg.keyboard.up('Shift');
 await click('#fit');await click('#exit');await hash('#explore');
 // Test actual WebGL picking with projected points away from silhouette edges.
 const pt=await pg.evaluate(()=>{
  let box=document.getElementById('model').getBoundingClientRect(),a=.17,t=.652,p=window.BEACON_INDEX.catalog[1];
  let [x,y,z]=p.at;x-=0;y-=17;z+=p.lens-2-11;
  let s=box.width/Math.max(543,421*box.width/box.height);
  return [box.x+box.width/2+s*(Math.cos(a)*x+Math.sin(a)*y),box.y+box.height/2-s*(-Math.sin(a)*Math.sin(t)*x+Math.cos(a)*Math.sin(t)*y+Math.cos(t)*z)]
 });
 await pg.waitForTimeout(100);await pg.mouse.click(pt[0],pt[1]);await pg.waitForTimeout(210);
 check(await pg.evaluate(()=>location.hash)==='#town/002','Mesh hit selects the correct tower');
 await takeDownload(pg,e('#details a[download]'),entries[1].file);
 await takeDownload(pg,e('.mainlink'),'Beacon-Hill.glb');
 await e('#quick').fill('cape hatteras');check(await e('.result').count()===1 && (await e('.result').getAttribute('data-id'))==='1','Photo-name lookup');
 await e('#quick').fill('');await e('#family').selectOption({label:'Round towers'});await e('#district').selectOption({label:'Crown Walk'});
 check(await e('.result[data-id="1"]').count()===1,'Combined family and street filters');
 await e('#quick').fill('no matches here');check(await e('#results .empty').isVisible(),'Empty result');
 await click('#clear');await click('#shelf button[data-group="extras"]');check(await e('.result').count()===50,'50 harbour results');
 await e('#quick').fill('H46');await click('.result[data-id="146"]');await hash('#solo/H46');
 await takeDownload(pg,e('#details a[download]'),entries[145].file);check(files.length===3,'Downloads match individual and complete GLB hashes');
 await click('#nav-catalogue');await click('#clearAll');check(await e('.entry').count()===50,'Harbour catalogue');
 await click('#catalogue button[data-group="towers"]');check(await e('.entry').count()===100,'Lighthouse catalogue');
 await actions(pg,0,'07-Catalogue');
 await e('#searchAll').fill('teignmouth');await click('button[data-visit="86"]');await hash('#town/086');check(await e('#place').textContent()==='Town Clock','Direct catalogue visit');
 await click('#nav-guide');await actions(pg,0,'08-Guide');
 check(await pg.evaluate(()=>[...document.querySelectorAll('#guide img')].every(x=>x.complete&&x.naturalWidth>0)),'All four guide images');
 await pg.goto(href('Guide/Chart.html'));check(await e('figure a').count()===100,'Static chart has 100 destinations');
 await click('a[href$="town/003"]');await e('.stage.ready').waitFor();check(await e('#place').textContent()==='Kite Point','Standalone chart reopens atlas');
 await pg.goto(href('Guide/Gallery.html'));check(await e('.entry').count()===150,'Static contact gallery');
 await pg.goto(href('START.html')+'#explore');await e('.stage.ready').waitFor();await pg.setViewportSize({width:390,height:844});await actions(pg,0,'09-Phone');
 await click('.result[data-id="12"]');await hash('#town/012');await actions(pg,0,'10-Phone-site');
 await click('#nav-catalogue');await actions(pg,0,'11-Phone-grid');
 await click('#nav-guide');await actions(pg,0,'12-Phone-guide');
 await pg.setViewportSize({width:320,height:568});await actions(pg,0,'13-Compact-guide');await click('#nav-explore');await actions(pg,0,'14-Compact');
 await pg.setViewportSize({width:1480,height:942});
 // Catalogue and visitor geometry agreement across all deep links.
 const sync=await pg.evaluate(async()=>{
  const m=window.BEACON_INDEX.catalog,faults=[];
  for(const r of m){
    location.hash='#solo/'+r.code;
    await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve())));
    const p=document.getElementById('place').textContent,link=document.querySelector('#details a[download]'),photo=document.querySelector('#details a.source');
    if(p!==r.name||!link||link.getAttribute('href')!==r.file||(r.id<=100&&(!photo||photo.href!==r.photo)))faults.push(r.code);
  }
  return {n:m.length,faults};
 });
 console.log('Route test',sync);check(sync.n===150&&!sync.faults.length,'Every solo route matches file, title and photo record');
 const alt=await browser.newPage({offline:true,viewport:{width:1000,height:720}});
 await alt.addInitScript(()=>{const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(v,...args){return v==='webgl2'?null:get.call(this,v,...args)}});
 await alt.goto(href('START.html')+'#solo/029');await alt.locator('.stage.no3d').waitFor();check((await alt.locator('#place').textContent())==='Breakwater Inn' && await alt.locator('#details a[download]').count()===1,'WebGL-off fallback shows selected static card and file link');
 check(remote.length===0 && issues.length===0,'No external network requests or browser console errors');
 fs.writeFileSync(path.join(out,'Browser.json'),JSON.stringify({versions,tests,downloads:files,routes:sync,remote:remote,issues},null,2));
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)})
