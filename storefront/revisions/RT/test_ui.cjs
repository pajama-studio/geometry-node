// Local engineering checks only. Restrict every browser request to packaged files.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('node:url');
const dir=path.join(process.env.MD_OUT,'Room-to-Talk'),base=pathToFileURL(dir+'/').href,work=path.join(process.env.MD_WORK,'UI');
fs.mkdirSync(work,{recursive:true});
const out=path.join(process.env.MD_OUT,'Verification');
let browser;
(async()=>{
 browser=await chromium.launch({executablePath:process.env.MD_CHROMIUM,headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--ignore-gpu-blocklist']});
 const page=await browser.newPage({viewport:{width:1440,height:950},acceptDownloads:true}),problems=[],outside=[],reports=[];
 await page.route('**/*',async route=>{const url=route.request().url();if(url.startsWith(base)||url.startsWith('blob:'))return route.continue();outside.push(url);return route.abort()});
 page.on('pageerror',e=>{problems.push(e.message);console.error(e.message)});
 page.on('console',e=>{if(e.type()==='error'){problems.push(e.text());console.error(e.text())}});
 page.setDefaultTimeout(25000);
 const capture=async name=>{
   await page.evaluate(()=>document.fonts.ready);
   await page.waitForFunction(()=>[...document.images].filter(x=>x.loading!=='lazy').every(x=>x.complete));
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   await page.screenshot({path:path.join(work,name+'.png')});
   const data=await page.evaluate(()=>({title:document.title,width:innerWidth,height:innerHeight,overflow:document.documentElement.scrollWidth>innerWidth+2,
     stats:document.querySelector('#stats')?.innerText||'',warning:document.querySelector('#error')?.textContent||'',
     missingImages:[...document.images].filter(x=>x.complete&&!x.naturalWidth).map(x=>x.alt)}));
   reports.push({name,...data});console.log(name,JSON.stringify(data));assert(!data.overflow&&!data.missingImages.length);return data;
 };
 const load=async (id='')=>{
   await page.goto(base+'Builder/index.html'+id);
   await page.waitForSelector('#wait',{state:'hidden'});
   if(await page.isVisible('#error'))throw Error(await page.innerText('#error'));
   await page.waitForSelector('#glb:enabled');
 };
 const download=async id=>{
   const [d]=await Promise.all([page.waitForEvent('download'),page.click('#'+id)]);
   const filename=path.join(work,d.suggestedFilename());
   await d.saveAs(filename);
   const buf=fs.readFileSync(filename);assert(buf.length>87);
   if(id==='glb'){assert.equal(buf.readUInt32LE(8),buf.length);assert.equal(buf.subarray(0,4).toString(),'glTF')}
   else assert(buf.toString().startsWith('ID,Module,'));
   return filename;
 };
 await load();
 await capture('Studio');
 if(!process.argv.includes('quick')){
  await page.click('[data-room=Art]');await page.click('[data-cut=lift]');await page.check('#doors');
  await page.click('#rotate');await page.uncheck('#people');
  await capture('Enclosure');await download('glb');await download('csv');
  await page.click('#reset');await page.click('[data-mode=practice]');await page.click('#planMode');
  await page.locator('#positions select').nth(0).selectOption('Play');
  await capture('Plan');await page.selectOption('#preset','Row2');
  await page.click('#liveMode');await page.click('#topView');await capture('Row');
  await page.selectOption('#preset','Garden-Practice');await page.click('[data-cut=open]');await capture('Garden');
  await page.click('[data-mode=tray]');await page.fill('#query','hand');await page.selectOption('#kinds','People');
  await page.fill('#query','');await page.click('#addShown');await capture('Tray');await download('glb');
  await page.click('#clear');await page.click('#items button:first-child');await capture('One');
  await page.setViewportSize({width:375,height:812});await page.click('[data-mode=room]');await capture('Mobile');
  await page.click('[data-mode=practice]');await page.click('#planMode');await capture('Mobile-plan');
  await page.setViewportSize({width:1200,height:750});await load('#part=Alma-Counselor');await capture('Linked');
  await page.goto(base+'Builder/index.html#practice=First-Visit');await page.waitForSelector('#positions select');await capture('First');
 }
 if(fs.existsSync(path.join(dir,'START.html'))&&!process.argv.includes('quick')){
  await page.goto(base+'START.html');await capture('Guide');
  await page.setViewportSize({width:375,height:812});await capture('Guide-mobile');
 }
 assert.equal(outside.length,0);assert.equal(problems.length,0);
 fs.writeFileSync(path.join(out,'Studio-interface.json'),JSON.stringify({browser:browser.version(),reports,externalRequests:outside.length,errors:problems},null,2)+'\n');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>browser?.close());

