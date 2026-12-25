// Test the local-only, self-authored performance directory in a fresh, offline context.
'use strict';
const fs=require('fs'),assert=require('node:assert/strict'),join=require('path').join,url=require('url'),{chromium}=require('playwright');
const dest=join(process.env.TV,'Review'),file=join(process.env.TEST_PAIR||join(dest,'In-Motion'),'Index.html'),rolls=Number(process.env.ROLLS||20),work=join(process.env.TW,'reel');
const cast=JSON.parse(fs.readFileSync(join(process.env.TW,'Readback/Town-at-Work/Catalogue.json'))).roles;
async function run(){
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 let consoleIssues=[],remote=[],frames=[],sizes=[],video=[];
 try{
  const c=await b.newContext({viewport:{width:1440,height:1090},reducedMotion:'reduce',offline:true});
  const page=await c.newPage();
  page.on('pageerror',e=>consoleIssues.push(String(e)));
  page.on('console',e=>{if(e.type()==='error')consoleIssues.push(e.text())});
  page.on('request',r=>{if(!r.url().startsWith('file:'))remote.push(r.url())});
  await page.goto(url.pathToFileURL(file).href,{waitUntil:'domcontentloaded'});
  const loaded=()=>page.waitForFunction(()=>document.querySelector('#film').readyState>=2 && document.querySelector('#screen').getAttribute('aria-busy')==='false',{},{timeout:10000});
  await loaded();
  assert.equal(await page.locator('#people button').count(),100);
  await page.locator('#search').fill('journal');
  assert((await page.locator('#people button[data-number="1"]').count())===1);
  await page.locator('#search').fill('no-genuine-match');assert(await page.isVisible('#empty'));
  await page.locator('#reset').click();
  await page.locator('#team').selectOption('Health & care');
  assert.equal(await page.locator('#people button').count(),10);
  await page.locator('#reset').click();
  await page.locator('#pose').click();
  await page.waitForFunction(()=>!document.querySelector('video').seeking);
  assert.equal(Number(await page.locator('#scrub').inputValue()),cast[0].frame);
  const dimensions=async(mode)=>{
   for(let width of [1512,1224,960,900,665,576,414,360,320]){
    await page.setViewportSize({width,height:width>900?1100:882});
    await page.evaluate(()=>window.scrollTo(0,0));
    const stats=await page.evaluate(()=>{const s=document.querySelector('#screen').getBoundingClientRect(),v=document.querySelector('#film').getBoundingClientRect();return {overflow:document.documentElement.scrollWidth-innerWidth,vidRatio:v.width/s.width,staged:s.height,dx:v.left-s.left,cutLabels:[...document.querySelectorAll('#names button,#people button')].filter(x=>x.clientWidth&&x.scrollWidth>x.clientWidth+1).map(x=>x.innerText).slice(0,8)}});
    assert(stats.overflow<=1,JSON.stringify({width,mode,stats}));
    assert(Math.abs(stats.vidRatio-(mode==='solo'?5:1))<.001);
    assert(!stats.cutLabels.length,JSON.stringify({width,mode,stats}));
    sizes.push({mode,width,...stats});
    if([1512,414,320].includes(width))await page.screenshot({path:join(work,'screen-'+mode+'-'+width+'.jpg'),quality:94});
   }
   await page.setViewportSize({width:1280,height:1100});
  }
  await dimensions('group');
  await page.locator('#people button[data-number="3"]').click();assert(await page.isVisible('#nextname'));
  assert.equal(await page.locator('#title').textContent(),'Nurse');
  await dimensions('solo');
  await page.locator('#solo').click();assert(!await page.isVisible('#nextname'));
  await page.locator('#speed').selectOption('0.5');
  await page.locator('#play').click();
  await page.waitForFunction(()=>{const m=document.querySelector('#film');return m.currentTime>2.02&&!m.paused&&m.playbackRate===.5},{},{timeout:5000});
  await page.locator('#play').click();
  await page.locator('#speed').selectOption('1');
  const step=Number(await page.locator('#scrub').inputValue());
  await page.locator('#forward').click();assert.equal(Number(await page.locator('#scrub').inputValue()),step+1);
  await page.locator('#back').click();assert.equal(Number(await page.locator('#scrub').inputValue()),step);
  for(let k=0;k<rolls;k++){
    await page.locator('#group').selectOption(String(k));await loaded();
    let text=await page.locator('#names strong').allTextContents();
    assert.deepEqual(text,cast.slice(k*5,k*5+5).map(x=>x.job));
    let data=await page.evaluate(()=>{const v=document.querySelector('video');return [v.videoWidth,v.videoHeight,v.duration,v.readyState,v.error?.message??null]});
    assert.deepEqual(data.slice(0,3),[1920,632,4]);assert.equal(data[4],null);video.push(data);
    for(let j=0;j<5;j++){
      let p=cast[k*5+j];
      await page.locator('#people button[data-number="'+p.number+'"]').click();await loaded();
      assert.equal(await page.locator('#title').textContent(),p.job);
      assert.equal(await page.locator('#story').textContent(),p.moment);
      assert.equal(await page.locator('#note').textContent(),p.note);
      await page.locator('#pose').click();
      await page.waitForFunction(()=>!document.querySelector('video').seeking);
      let data=await page.evaluate(()=>{const v=document.querySelector('video'),s=document.querySelector('#screen');return [Number(document.querySelector('#scrub').value),Math.round((s.getBoundingClientRect().left-v.getBoundingClientRect().left)/s.getBoundingClientRect().width)]});
      assert.deepEqual(data,[p.frame,j]);frames.push([p.number,p.frame,j]);
    }
    await page.locator('#solo').click();
  }
  if(rolls===20){
    await page.locator('#next').click();await loaded();assert.equal(await page.locator('#group').inputValue(),'0');
    await page.locator('#prev').click();await loaded();assert.equal(await page.locator('#group').inputValue(),'19');
    await page.locator('#all').click();
    await page.waitForFunction(()=>document.querySelector('video')?.duration===80);
  }
  console.log('RESULT',frames.length,video.length,sizes.length,consoleIssues,remote);
  assert.deepEqual(consoleIssues,[]);assert.deepEqual(remote,[]);
  const report={browser:b.version(),extracted:!!process.env.TEST_PAIR,offline:true,errors:consoleIssues,remote,frames,video,sizes,controls:['play','pause','frame step','half speed','key pose','filter','reset','solo','group']};
  fs.writeFileSync(rolls===20?join(dest,process.env.TEST_PAIR?'Motion-interface-extracted.json':'Motion-interface.json'):join(work,'Motion-pilot.json'),JSON.stringify(report,null,1));
 }catch(e){console.error({consoleIssues,remote});throw e}finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
