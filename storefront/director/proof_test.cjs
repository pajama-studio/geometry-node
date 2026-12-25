'use strict';
const {chromium}=require('playwright'),fs=require('node:fs'),url=require('node:url'),p=require('node:path').join,assert=require('node:assert/strict'),crypto=require('node:crypto');
const file=p(process.env.SQA,'A-beat-apart.html'),root=process.env.ARENA;
const report={sha256:crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'),offline:true,external:[],errors:[],widths:[],filters:[]};
async function run(){
const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM});
try{
 const ctx=await b.newContext({offline:true,reducedMotion:'reduce',viewport:{width:1350,height:983}});
 const page=await ctx.newPage();page.setDefaultTimeout(14000);
 page.on('pageerror',e=>report.errors.push(e.message));page.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))report.external.push(r.url())});
 await page.goto(url.pathToFileURL(file).href);
 const counts=await page.evaluate(async()=>{
  let list=Array.from(document.images);
  for(const img of list)img.loading='eager';
  await Promise.all(list.map(img=>img.decode()));
  return list.filter(img=>img.naturalWidth===640&&img.naturalHeight>515).length;
 });
 assert.equal(counts,200);report.poses=counts;
 const hrefs=await page.locator('article a').evaluateAll(items=>items.map(i=>i.href));
 assert.equal(hrefs.length,50);hrefs.forEach((s,i)=>assert.equal(s,url.pathToFileURL(p(root,'Duets/START.html')).href+'?scene='+(i+1)));
 const q=page.locator('#q'),visible=page.locator('article:visible');
 for(const [s,n]of [['spare wheel',28],['meteor nomatch',null],['Astronomer',17],['013/045',1],['On the air',16],['A useful wave',15],['dentist',17],['',0]]){
  await q.fill(s);if(n)assert(await page.locator('#pair-'+n).isVisible());
  assert.equal(await visible.count(),n?1:n===0?50:0,s);report.filters.push(s);
 }
 for(const w of [1440,1280,1060,880,761,760,720,436,390,320]){
  await page.setViewportSize({width:w,height:w>900?960:865});
  const v=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth-innerWidth,bad:[...document.querySelectorAll('article,figure,p,figcaption,h2,a,code,div')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,70))}));
  assert(v.overflow<=0&&!v.bad.length,JSON.stringify(v));report.widths.push(w);
  if([1440,390].includes(w))await page.screenshot({path:p(process.env.SQA,'Rehearsal-'+w+'.jpg'),type:'jpeg',quality:94});
 }
 await page.setViewportSize({width:1366,height:980});
 await q.fill('spare wheel');await visible.locator('a').click();
 await page.waitForFunction(()=>!document.getElementById('save').disabled);
 assert.equal(await page.locator('#title').textContent(),'A spare wheel');
 assert.equal(await page.locator('#scene').inputValue(),'27');
 report.reopened=28;
 assert.deepEqual(report.external,[]);assert.deepEqual(report.errors,[]);report.links=hrefs.length;report.passed=true;
 fs.writeFileSync(p(process.env.SQA,'Blocking-viewer.json'),JSON.stringify(report,null,1));console.log('CHECKED',counts,report.links,report.widths.length,report.reopened);
}finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});

