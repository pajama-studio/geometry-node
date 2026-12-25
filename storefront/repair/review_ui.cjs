// Private print and screen index. Run with R pointing to the local quality directory.
'use strict';
const fs=require('fs'),assert=require('node:assert/strict'),p=require('path'),url=require('url'),{chromium}=require('playwright');
const root=process.env.R, index=p.join(root,'Review.html'), manifest=JSON.parse(fs.readFileSync(p.join(root,'Quality-summary.json')));
async function run(){
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 const errors=[],external=[],sizes=[];
 try {
  const c=await b.newContext({offline:true,viewport:{width:1512,height:1000}}),page=await c.newPage();
  page.on('request',r=>{if(!/^(file:|data:|blob:)/.test(r.url()))external.push(r.url())});
  page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>errors.push(r.url()+' '+r.failure()?.errorText));
  await page.goto(url.pathToFileURL(index).href,{waitUntil:'load'});
  const links=await page.locator('a').evaluateAll(aa=>aa.map(x=>x.getAttribute('href')));
  for(const row of manifest.editions){
     for(const item of [row.zip,row.guide,...row.portraits])assert(links.map(decodeURI).includes(item),item);
  }
  const detail=page.locator('details'),n=await detail.count();
  for(let i=0;i<n;i++)if(!await detail.nth(i).evaluate(e=>e.open))await detail.nth(i).locator('summary').first().click();
  const pics=await page.evaluate(async()=>{await Promise.all(Array.from(document.images,x=>x.decode()));return Array.from(document.images).map(i=>({w:i.naturalWidth,h:i.naturalHeight,alt:i.alt}))});
  assert(pics.length>=12&&pics.every(i=>i.w>0&&i.h>0&&i.alt));
  for(const w of [1512,1200,1024,810,600,414,360,320]){
     await page.setViewportSize({width:w,height:930});
     await page.evaluate(()=>document.fonts.ready);
     const stats=await page.evaluate(()=>({client:document.documentElement.clientWidth,width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,
        outside:Array.from(document.querySelectorAll('img,summary,a,h1,h2,h3,figure')).filter(el=>el.getBoundingClientRect().right>window.innerWidth+1||el.getBoundingClientRect().left< -1).map(x=>(x.alt||x.innerText||x.tagName).slice(0,64))}));
     console.log('width',w,stats.width,stats.height,stats.outside.slice(0,3));sizes.push(stats);
  }
  assert(sizes.every(s=>s.width<=s.client+1&&!s.outside.length));
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
  const record={browser:b.version(),source:'Review.html',offline:true,pages:manifest.editions.length,link_count:links.length,pictures:pics.length,details:n,sizes,errors,external};
  fs.writeFileSync(p.join(root,'Review-interface.json'),JSON.stringify(record,null,2)+'\n'); console.log('Local review index passed',links.length,pics.length);
 } finally {await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
