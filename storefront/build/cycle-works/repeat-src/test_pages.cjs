// Test the archived reference and local links using a disposable, offline browser.
const path=require('node:path'),fs=require('node:fs'),{chromium}=require('playwright'),{pathToFileURL}=require('node:url');
const assert=require('node:assert/strict'),hash=f=>require('node:crypto').createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const {W,K,O,WH_TEST_KIT,CW_CHROME}=process.env,root=WH_TEST_KIT||K,V=path.join(O,'Verification'),D=path.join(W,'checks');
const run=async()=>{
 const browser=await chromium.launch({executablePath:CW_CHROME,headless:true,args:['--disable-background-networking','--enable-unsafe-swiftshader']});
 const evidence={browser:browser.version(),errors:[],outside:[],screens:{},maps:{}};
 try{
  const page=await browser.newPage({viewport:{width:1360,height:930},deviceScaleFactor:1.25,acceptDownloads:true});
  page.setDefaultTimeout(6000);
  await page.route('**/*',async r=>{
    if(r.request().url().startsWith(pathToFileURL(root).href+'/'))await r.continue();
    else{evidence.outside.push(r.request().url().split(':')[0]);await r.abort()}
  });
  page.on('pageerror',e=>evidence.errors.push(String(e).slice(0,200)));
  page.on('console',m=>{if(m.type()==='error')evidence.errors.push(m.text().slice(0,140))});
  const goto=async n=>page.goto(pathToFileURL(path.join(root,n+'.html')).href);
  const snap=async n=>{await page.waitForTimeout(100);await page.screenshot({path:path.join(D,'Page-'+n+'.png')})};
  for(const file of ['START','Library','Plans']){
   const table=evidence.screens[file]={};
   await goto(file);
   table.sha256=hash(path.join(root,file+'.html'));
   assert.equal(await page.locator('html').getAttribute('lang'),'en');
   table.images=await page.evaluate(async()=>{
     const imgs=[...document.images];for(const i of imgs)i.loading='eager';
     await Promise.all(imgs.map(i=>i.decode()));return imgs.length;
   });
   await snap(file);
   table.viewports=[];
   for(const width of [1472,1050,904,812,735,535,390,375,320]){
    await page.setViewportSize({width,height:width>740?930:792});
    const values=await page.evaluate(()=>({height:document.documentElement.scrollHeight,width:document.documentElement.scrollWidth,
     overflow:[...document.querySelectorAll('body *')].filter(el=>el.getBoundingClientRect().right>innerWidth+1&&!el.closest('.table-scroll')).map(o=>o.id||o.className||o.tagName)}));
    assert(values.width<=width+1&&values.overflow.length===0,[file,width,JSON.stringify(values)].join(' '));
    table.viewports.push({width,height:values.height});
    if(width===390)await snap(file+'-Phone');
   }
   await page.setViewportSize({width:1360,height:930});
  }
  await goto('Library');
  const visible=()=>page.locator('#items article:visible').count();
  assert.equal(await visible(),80);
  for(const [q,group,want] of [['bicycle','Cycles',6],['cargo','Cycles',2],['otIS','People',1],['','Workshop',21],
        ['carriage xyz','',0],['delivery','Accessories',2],['#47','People',1],['','Buildings',5]]){
   await page.fill('#query',q);await page.selectOption('#family',group);
   assert.equal(await visible(),want,[q,group].join(' '));
  }
  await page.click('#clear');assert.equal(await visible(),80);
  evidence.filters=8;
  const [download]=await Promise.all([page.waitForEvent('download'),page.locator('#Cycle-Works .links a[download]').click()]);
  const final=path.join(D,'Reference-download.glb');await download.saveAs(final);
  assert.equal(hash(final),hash(path.join(root,'GLB','Parts','Buildings','Cycle-Works.glb')));evidence.direct_download=hash(final);
  await page.locator('#Cycle-Works .links a:not([download])').click();await page.waitForSelector('#pick');
  assert.equal(await page.locator('#where').textContent(),'Cycle Works');
  await page.locator('#map').scrollIntoViewIfNeeded();
  await snap('Pick');
  for(const [name,n,probes] of [['Test-Loop',294,[[13.44,23.91,'Cycle Works'],[3,12,'Ferry Hire'],[12,3,'Colour Lab'],[24,15,'Route Club']]],
    ['Hire-Row',322,[[4.52,3.12,'Cycle Works'],[24,6.1,'Ferry Hire'],[24,21,'Colour Lab'],[3.04,24,'Route Club']]]]){
    await page.click('[data-layout="'+name+'"]');
    await page.locator('#image').evaluate(i=>i.decode());
    assert.equal(await page.locator('#pick option').count(),n);
    const log=evidence.maps[name]={rows:n,probes:[]};
    for(const [x,y,label] of probes){
       const clip=await page.locator('#map').boundingBox();
       await page.locator('#map').click({position:{x:(.5+(x-13.5)/47.392)*clip.width,y:(.5-(y-13.5)/47.392)*clip.height}});
       const code=await page.locator('#where').textContent();assert.equal(code,label);
       log.probes.push({x,y,label});
    }
    await page.fill('#search','Otis');assert.equal(await page.locator('#pick option').count(),1);
    await page.fill('#search','zz_non_existing');assert(await page.locator('#selected').isHidden());
    await page.fill('#search','');await page.selectOption('#pick',name==='Test-Loop'?'203':'211');
    assert((await page.locator('#reason').textContent()).includes('covers'));
    log.occluded=true;
    await page.selectOption('#pick','1');assert(await page.locator('#back').isDisabled());
    await page.click('#next');assert.equal(await page.locator('#pick').inputValue(),'2');
    await page.click('#back');assert.equal(await page.locator('#pick').inputValue(),'1');
    await page.selectOption('#pick',String(n));assert(await page.locator('#next').isDisabled());
    await page.fill('#search','Service Bell');assert.equal(await page.locator('#pick option').count(),1);
    assert.equal(await page.locator('#part').getAttribute('href'),'GLB/First-Ring.glb');
    await page.fill('#search','Otis');await page.click('#entry');await page.waitForSelector('#Otis');
    assert(page.url().endsWith('Library.html#Otis'));await page.goBack();await page.waitForSelector('#map');
  }
  assert.deepEqual(evidence.outside,[]);assert.deepEqual(evidence.errors,[]);
  fs.writeFileSync(path.join(V,'Offline-pages.json'),JSON.stringify(evidence,null,2));
  console.log('Pages OK. Three guides, 27 page sizes, 8 filters, 8 plan clicks, local download, zero external requests.');
 }finally{await browser.close()}
};
run().catch(e=>{console.error(e);process.exitCode=1});

