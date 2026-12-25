'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('node:url');
const dir=process.env.MD_KIT||path.join(process.env.MD_OUT,'Room-to-Talk'),base=pathToFileURL(dir+'/').href,work=path.join(process.env.MD_WORK,'UI');
fs.mkdirSync(work,{recursive:true});
const report={errors:[],blocked:[],screens:[],all:[],downloads:[]};
let browser;
(async()=>{
 browser=await chromium.launch({executablePath:process.env.MD_CHROMIUM,headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--ignore-gpu-blocklist']});
 const page=await browser.newPage({viewport:{width:1440,height:940},acceptDownloads:true});
 await page.route('**/*',async route=>{const url=route.request().url();if(url.startsWith(base)||url.startsWith('blob:'))return route.continue();report.blocked.push(url);return route.abort()});
 page.on('pageerror',e=>{report.errors.push(e.message);console.error(e.message)});
 page.on('console',e=>{if(e.type()==='error'){report.errors.push(e.text());console.error(e.text())}});
 page.setDefaultTimeout(35000);
 await page.goto(base+'START.html');
 const capture=async name=>{
   await page.evaluate(()=>document.fonts.ready);
   await page.evaluate(async()=>Promise.all([...document.images].filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&r.top<innerHeight&&r.bottom>0}).map(x=>x.decode())));
   await page.screenshot({path:path.join(work,name+'.png')});
   const data=await page.evaluate(()=>({width:innerWidth,height:innerHeight,overflow:document.documentElement.scrollWidth-innerWidth}));
   report.screens.push({name,...data});console.log(name,data.overflow);
   assert(data.overflow<=2);
 };
 await capture('Guide');
 await page.click('nav a[href="#parts"]');
 assert.equal(await page.locator('.part').count(),30);
 await capture('Guide-index');
 for(let i=0;i<14;i++){
  const names=await page.locator('.part').evaluateAll(async tiles=>{
   for(const tile of tiles)tile.querySelector('img').loading='eager';
   await Promise.all(tiles.map(tile=>tile.querySelector('img').decode()));
   return tiles.map(tile=>tile.dataset.code);
  });
  report.all.push(...names);
  if(i<13)await page.click('#next');
 }
 assert.equal(new Set(report.all).size,400);assert.equal(report.all.length,400);
 assert(await page.isDisabled('#next'));await page.click('#prev');await page.click('#resetFilters');
 await page.selectOption('#category','People');assert.equal(await page.locator('.part').count(),24);
 await page.fill('#query','Alma');assert.equal(await page.locator('.part').count(),1);
 await page.locator('.part .miniature').click();assert.match(await page.innerText('#open'),/1/);
 const [dl]=await Promise.all([page.waitForEvent('download'),page.locator('.part a[download]').click()]);
 assert.equal(dl.suggestedFilename(),'Alma-Counselor.glb');
 const f=await dl.path();assert.deepEqual(fs.readFileSync(f),fs.readFileSync(path.join(dir,'Sets/02-The-Listening-Room/Parts/Alma-Counselor.glb')));
 report.downloads.push(dl.suggestedFilename());await page.click('#clear');
 await page.click('#resetFilters');await page.selectOption('#sort','low');
 await page.click('#select');assert.match(await page.innerText('#open'),/400/);
 await page.click('#clear');await page.click('.quick button:first-child');
 assert.match(await page.innerText('#open'),/6/);
 await capture('Guide-selection');
 await page.setViewportSize({width:375,height:812});await page.evaluate(()=>scrollTo(0,0));await capture('Guide-mobile');
 for(const id of ['rooms','build','blender','parts','files']){await page.evaluate(id=>document.getElementById(id).scrollIntoView(),id);await capture('Mini-'+id)}
 await page.setViewportSize({width:1280,height:850});await page.click('#open');await page.waitForSelector('#wait',{state:'hidden'});
 assert.equal(await page.locator('#stats b').first().textContent(),'6');await capture('Guide-to-Studio');
 assert.equal(await page.isVisible('#error'),false);
 const [file]=await Promise.all([page.waitForEvent('download'),page.click('#glb')]);
 const out=path.join(work,file.suggestedFilename());await file.saveAs(out);
 const buf=fs.readFileSync(out),j=JSON.parse(buf.subarray(20,20+buf.readUInt32LE(12)).toString());
 assert.equal(j.scenes[0].nodes.length,6);
 assert.deepEqual(j.scenes[0].nodes.map(i=>j.nodes[i].extras.rt_code).sort(),['Myrtle-Chair','Alma-Counselor','Button-Table','Linen-Tissues','Butternut-Chair','Ben-Reflecting'].sort());
 report.downloads.push(file.suggestedFilename());
 await page.click('aside a');
 assert.equal(page.url(),base+'START.html');
 assert.equal(report.errors.length,0);assert.equal(report.blocked.length,0);report.browser=browser.version();
 fs.writeFileSync(path.join(process.env.MD_OUT,'Verification','Guide-interface.json'),JSON.stringify(report,null,2)+'\n');
 console.log('Guide tested',report.all.length,report.downloads.join(' '));
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>browser?.close());

