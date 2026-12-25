const {chromium}=require('playwright'),{pathToFileURL}=require('url'),fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const W=process.env.W||'build',K=process.env.AUDIT_ROOT||path.join(process.env.H,'Tidemarch');
const target=path.join(process.env.AUDIT_OUT||W,'ui-tests');fs.mkdirSync(target,{recursive:true});
const digest=x=>crypto.createHash('sha256').update(new Uint8Array(x)).digest('hex');
const entry=pathToFileURL(path.join(K,'START.html')).href;
const expected=JSON.parse(fs.readFileSync(path.join(process.env.AUDIT_OUT||W,'permutations.json')));
const checks={models:[],exports:[],requests:[],errors:[],dimensions:[]};
(async()=>{
 const opts={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']};
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
 const browser=await chromium.launch(opts);
 const page=await browser.newPage({viewport:{width:1280,height:836},reducedMotion:'reduce',offline:true,acceptDownloads:true});
 try{
  checks.chromium=browser.version();
  page.on('pageerror',e=>checks.errors.push(e.message));
  page.on('request',r=>{if(!r.url().startsWith('file:')&&!r.url().startsWith('data:')&&!r.url().startsWith('blob:'))checks.requests.push(r.url())});
  page.on('console',m=>{if(m.type()==='error')checks.errors.push(m.text().split('file://')[0].slice(0,190))});
  page.setDefaultTimeout(42000);
  const ready=async()=>{await page.waitForFunction(()=>!document.querySelector('#export').disabled&&!document.querySelector('#worktable').hidden);
   assert(await page.locator('#fallback').isHidden());assert.equal((await page.locator('#stage canvas').count()),1)};
  const choose=async id=>{
   await page.locator('#model').selectOption(id);
   await ready();
   checks.models.push(id);
  };
  const click=async sel=>{await page.locator(sel).click();await ready()};
  const snap=async name=>{await page.evaluate(()=>document.fonts.ready);await page.waitForTimeout(180);await page.screenshot({path:path.join(target,name+'.png')})};
  const save=async(selector,hash)=>{
   const get=page.waitForEvent('download');await page.locator(selector).click();
   const item=await get;const p=path.join(target,item.suggestedFilename());await item.saveAs(p);
   const buffer=fs.readFileSync(p),sha=digest(buffer);
   assert.equal(sha,hash,'Downloaded binary '+item.suggestedFilename());
   checks.exports.push({filename:item.suggestedFilename(),sha256:sha,bytes:buffer.length});
   console.log('Saved and matched',item.suggestedFilename(),buffer.length)
  };
  const plainHash=f=>digest(fs.readFileSync(path.join(K,'GLB',f+'.glb')));
  await page.goto(entry);await ready();
  assert.equal(await page.locator('#model option').count(),108);
  await snap('worktable');
  await save('#export',plainHash('Tidemarch'));
  await page.locator('#scrub').fill('96');assert.equal(await page.locator('#timing').textContent(),'4.00 / 4 s');
  await page.locator('#scrub').fill('0');assert.equal(await page.locator('#timing').textContent(),'0.00 / 4 s');
  for(const clip of ['Watch','Tread']){
   await page.locator('#clip').selectOption(clip);
   await page.waitForFunction(()=>Number(document.querySelector('#scrub').value)>0);
   await page.locator('#play').click();assert.equal(await page.locator('#play').getAttribute('aria-label'),'Play');
   await page.locator('#scrub').fill('27');
  }
  await page.locator('#speed').selectOption('2');
  await page.locator('#clip').selectOption('Still');
  assert(await page.locator('#scrub').isDisabled());
  await click('#chips button[title="North Sea"]');await click('input[value="shops"]');await click('input[value="signal"]');
  const custom=expected.cases.find(o=>o.mask==='0101'&&o.swatch==='North Sea');
  await save('#export',custom.sha256);
  await click('#undo');await save('#export',expected.cases.find(o=>o.mask==='0111'&&o.swatch==='North Sea').sha256);
  await click('#reset');await save('#export',plainHash('Tidemarch'));
  await page.locator('[data-angle="detail"]').click();await snap('detail');await click('#frame');
  await page.locator('nav a[href="#parts"]').click();
  await page.locator('#family').selectOption('Shops');
  assert.equal(await page.locator('.tile:visible').count(),10);
  await page.locator('#search').fill('bakery');assert.equal(await page.locator('.tile:visible').count(),1);
  await page.locator('#search').fill('shaft 051');assert.equal(await page.locator('.tile:visible').count(),0);
  await page.locator('#clear').click();assert.equal(await page.locator('.tile:visible').count(),100);
  await page.locator('#search').fill('041');
  await save('.tile:visible .download',plainHash('Parts/041-Sunrise-bakery'));
  await page.locator('.tile:visible button').click();await ready();
  assert.equal(await page.locator('#model').inputValue(),'041-Sunrise-bakery');
  await snap('single');await click('#next');assert.equal(await page.locator('#model').inputValue(),'042-Clock-repair');
  await click('#prev');await save('#export',plainHash('Parts/041-Sunrise-bakery'));
  for(const key of ['Tidemarch-Travel','Tidemarch-Parked','Walker','Low-Water-Wharf']){
   await choose(key);
   if(key==='Walker')await page.locator('#scrub').fill('74');
   await snap(key);
   await save('#export',plainHash(key))
  }
  for(const name of ['Great-Light','Tide-Drive','Short-Pier']){
   await choose(name);await snap(name+'-fitted');
   await click('#apart');await snap(name+'-separated');
   await click('#chips button[title="Marigold"]');await save('#export',expected.studies.find(q=>q.name===name&&q.mode==='Separated'&&q.paint==='Marigold').sha256);
   await click('#reset');await save('#export',plainHash(name))
  }
  // Deliberately fire several edits before asynchronous parsing finishes.
  await page.evaluate(()=>{for(let n of ['Tidemarch','Low-Water-Wharf','Great-Light','Tide-Drive']){let el=document.querySelector('#model');el.value=n;el.dispatchEvent(new Event('change'))}});
  await ready();await save('#export',plainHash('Tide-Drive'));
  await page.locator('nav a[href="#guide"]').click();await snap('guide');
  if(process.argv.includes('--release')){
   assert.equal(await page.locator('#guide [data-load]').count(),3);
   await page.locator('#guide [data-load="Great-Light"]').click();await ready();assert.equal(await page.locator('#model').inputValue(),'Great-Light');
  }
  for(const [width,height] of [[320,740],[390,844],[780,1024],[1024,768],[1440,900]]){
   await page.setViewportSize({width,height});
   for(const h of ['parts','guide','worktable']){
    await page.locator('nav a[href="#'+h+'"]').click();
    await page.locator('#'+h).waitFor({state:'visible'});
    const across=await page.evaluate(()=>document.documentElement.scrollWidth);
    checks.dimensions.push({width,height,h,across});
    assert.equal(across,width,'Overflow on '+h+' at '+width+' px');
   }
  }
  const fallback=await browser.newPage({offline:true});
  await fallback.addInitScript(()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(n,...args){return n.startsWith('webgl')?null:g.call(this,n,...args)}});
  await fallback.goto(entry);assert(await fallback.locator('#fallback').isVisible());assert(await fallback.locator('#export').isEnabled());
  await fallback.locator('nav a[href="#parts"]').click();await fallback.locator('#parts').waitFor({state:'visible'});assert.equal(await fallback.locator('.tile:visible').count(),100);await fallback.close();
  checks.fallback=true;
  assert.deepEqual(checks.errors,[]);assert.deepEqual(checks.requests,[]);
  console.log('Passed',checks.models.length,checks.exports.length,checks.dimensions.length)
 } catch(e) {console.log(checks.errors);throw e}
 finally{fs.writeFileSync(path.join(target,'tests.json'),JSON.stringify(checks,null,1));await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
