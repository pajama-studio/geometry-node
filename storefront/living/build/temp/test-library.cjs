/* Private index checks. Playwright remains offline. Exercise file verification on a real transfer
   manifest and on small split ZIP fixtures. The page never receives any real purchase details. */
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('node:assert/strict'),{pathToFileURL}=require('url'),{chromium}=require('playwright');
const base=process.env.BELL,proof=process.argv.includes('--proof');
const expected=proof?9:10;
const sha=buf=>crypto.createHash('sha256').update(buf).digest('hex');
const testPath=path.resolve(proof?'build/temp/Library-proof.html':path.join(base,'Library.html'));
const report={browser:'',sizes:[],errors:[],outbound:[],interactive:[],verified:false};
async function main(){
 const b=await chromium.launch({headless:true});report.browser=b.version();
 try{
 const ctx=await b.newContext({viewport:{width:1408,height:1000},offline:true,acceptDownloads:true});
 const p=await ctx.newPage();p.setDefaultTimeout(35000);
 p.on('pageerror',e=>report.errors.push(e.message.slice(0,156)));
 p.on('request',r=>{if(/^https?:/.test(r.url()))report.outbound.push(new URL(r.url()).host)});
 p.on('console',e=>{if(e.type()==='error')report.errors.push(e.text().slice(0,166))});
 const L=s=>p.locator(s),click=s=>L(s).first().click(),put=async f=>L('#input').setInputFiles(f);
 const status=async state=>{
  await p.waitForFunction(s=>document.querySelector('#verification').dataset.status===s,state);
  return L('#verification').innerText()
 };
 const measure=async (part,w)=>{
  const a=await p.evaluate(async()=>{
   await document.fonts.ready;
   for(const x of document.images)await x.decode();
   return {width:document.documentElement.scrollWidth,screen:innerWidth,missing:[...document.images].filter(im=>!im.naturalWidth).length,bad:[...document.querySelectorAll('a:not([hidden]),code,article,summary,input:not([hidden]),button,small')].filter(el=>el.offsetWidth&&el.scrollWidth>el.clientWidth+2&&getComputedStyle(el).display!=='inline'&&el.type!=='search').map(x=>[x.tagName,x.id,x.innerText?.slice(0,31),x.clientWidth,x.scrollWidth]).slice(0,6)}
  });
  report.sizes.push({part,...a});
  assert(a.width===a.screen&&!a.missing&&!a.bad.length,JSON.stringify({part,...a}));
  if([390,1408].includes(w)&&part==='library'||w===390&&part==='split'){
   await p.screenshot({path:'build/temp/Archive-'+part+w+'.png'});
  }
 };
 await p.goto(pathToFileURL(testPath).href);
 assert.equal(await L('article').count(),expected);
 for(const w of [1408,1080,820,768,648,390,320]){
  await p.setViewportSize({width:w,height:w>700?975:884});await measure('library',w);
 }
 await L('article details').first().evaluate(e=>e.open=true);await measure('open',320);
 await p.setViewportSize({width:1250,height:900});
 const links=await L('article a').evaluateAll(aa=>aa.map(a=>a.href));
 for(const a of links)assert(['pixclay.itch.io','2680755457248.gumroad.com','drive.google.com','docs.google.com'].includes(new URL(a).hostname));
 assert.equal(links.filter(s=>s.includes('gumroad.com/')).length,expected);
 assert.equal(links.filter(s=>s.includes('itch.io/')).length,expected);
 report.links=links.length;
 const source=fs.readFileSync(testPath,'utf8');
 assert(!/(mailto:|@gmail\.com|\/Users\/|s3\.amazonaws|download_ticket|api[_-]?key|access_token)/i.test(source));
 await L('#query').fill('修理');assert.equal(await L('article').count(),1);
 await L('#query').fill('Second-Life');assert.equal(await L('article').count(),1);
 await L('#query').fill('thisoneisnotreal');assert(await L('#empty').isVisible());await L('#query').fill('');
 if(!proof){await L('#query').fill('windward');assert.equal(await L('article').count(),1);
  await click('article details summary');assert((await L('article').innerText()).includes('Windward/START.html'));await measure('windward',1250);
  await L('#query').fill('')}
 await click('article details summary');
 await L('article').first().locator('button.recheck').last().click();
 const real=path.join(base,'Backups/LW01-After-Dark-Transfer.json'),data=fs.readFileSync(real);
 await put(real);assert((await status('good')).includes('SHA-256'));
 report.interactive.push('original transfer manifest');
 const altered=Buffer.from(data);altered[9]^=1;const fixture=(name,b)=>({name,mimeType:'application/octet-stream',buffer:b});
 await put(fixture('same-size.json',altered));assert((await status('bad')).includes('内容'));
 report.interactive.push('modified byte rejected');
 await put(fixture('truncated.json',data.subarray(1)));assert((await status('bad')).includes('大小'));
 await click('#cancel');assert(await L('#hashPanel').isHidden());report.interactive.push('truncated file rejected');
 await click('[data-kind=past]');assert.equal(await L('.past').count(),79);
 if(!proof){
  await L('#query').fill('Boardwalk.check.zip');assert.equal(await L('.past').count(),1);
  await click('.past summary');await click('.past details summary');
  assert((await L('.past').innerText()).includes('boardwalk/build/Boardwalk.check.zip'));await p.setViewportSize({width:320,height:880});await measure('alias',320);
  await L('#query').fill('001-Platform-v2.zip');assert.equal(await L('.past').count(),1);
  await click('.past summary');await click('.past details summary');assert((await L('.past').innerText()).includes('Quayside-Block-v2.0.0.zip'));
  await L('#query').fill('012-Shop-Cats/Shop-Cats');assert.equal(await L('.past').count(),1);
  await click('.past summary');assert((await L('.past').innerText()).includes('1,774'));
  report.interactive.push('original alias folders and retained master paths');
 }
 await L('#query').fill('Shop-Cats-v1.0.0.zip');assert.equal(await L('.past').count(),1);
 await click('.past summary');assert.equal(await L('.past ol a').count(),9);
 await L('#query').fill('');await click('[data-kind=split]');assert.equal(await L('.past').count(),10);
 await L('#query').fill('Bellwater-Grove');assert.equal(await L('.past').count(),1);
 await click('.past summary');assert.equal(await L('.past ol a').count(),4);
 for(const w of [390,320,740,1150]){
  await p.setViewportSize({width:w,height:884});await measure('split',w);
 }
 await click('.past .recheck');await put(fixture('one.zip.001',data));assert((await status('bad')).includes('4'));
 report.interactive.push('incomplete parts rejected');
 const zip=fs.readFileSync('build/temp/restore-test.zip');
 const blocks=[zip.subarray(0,58),zip.subarray(58,111),zip.subarray(111)];
 const parts=blocks.map((block,i)=>({n:'sample.zip.00'+(i+1),b:block.length,h:sha(block)}));
 await p.evaluate(x=>begin(x),{n:'sample.zip',size:zip.length,parts});
 const list=parts.map((f,i)=>fixture(f.n,blocks[i]));
 await put([list[0],list[1],fixture('bad.003',blocks[2])]);assert((await status('bad')).includes('缺少'));assert(await L('#save').isHidden());
 await put([...list].reverse());assert((await status('good')).includes('合并'));
 let [dl]=await Promise.all([p.waitForEvent('download'),click('#save')]);
 assert.equal(dl.suggestedFilename(),'sample.zip');
 assert.equal(sha(fs.readFileSync(await dl.path())),sha(zip));
 report.interactive.push('incorrect part name rejected','parts selected out of order reassembled to the exact ZIP');
 await click('#cancel');assert(await L('#save').isHidden());
 assert.deepEqual(report.errors,[]);assert.deepEqual(report.outbound,[]);
 report.verified=true;report.sha256=sha(fs.readFileSync(testPath));report.bytes=fs.statSync(testPath).size;
 }finally{await b.close();fs.writeFileSync(proof?'build/temp/index-report.json':path.join(base,'Receipts/Local-library-test.json'),JSON.stringify(report,null,2));console.log(report.verified,report.sizes.length,report.interactive,report.errors,report.outbound)}
}
main().catch(e=>{console.error(e.stack);process.exitCode=1})
