// A fresh offline session opens the complete buyer guide and follows real links.
const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),url=require('node:url');
const {chromium}=require('playwright');
const out=process.env.MD_OUT||path.resolve(__dirname,'Output'),dir=path.join(out,'Lakeside-Life'),w=path.join(process.env.MD_WORK,'UITest');
fs.mkdirSync(w,{recursive:true});
const raw=fs.readFileSync(path.join(dir,'START.html'),'utf8'),href=url.pathToFileURL(path.join(dir,'START.html')).href;
async function run(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 try{
  const errors=[],requests=[],ctx=await browser.newContext({viewport:{width:1440,height:1020},offline:true,acceptDownloads:true});
  ctx.on('request',r=>{if(!/^(?:file:|data:|blob:)/.test(r.url()))requests.push(r.url())});
  ctx.on('requestfailed',r=>{if(!/ERR_ABORTED/.test(r.failure()?.errorText||''))errors.push(r.url()+' '+r.failure()?.errorText)});
  ctx.on('page',page=>{
   page.on('pageerror',e=>errors.push(e.message));
   page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,230))});
  });
  const p=await ctx.newPage();
  const shots=[];
  const snap=async name=>{
   await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
   await p.screenshot({path:path.join(w,name+'.png')});shots.push(name);
  };
  const width=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
  const num=async n=>assert.equal(await p.locator('.object:not([hidden])').count(),n);
  const label=id=>p.locator('#'+id).innerText(),hit=id=>p.locator('#'+id).click();
  const enter=async tag=>p.locator('#'+tag).evaluate(el=>el.scrollIntoView({block:'start'}));
  p.setDefaultTimeout(35000);
  await p.goto(href,{waitUntil:'load'});
  assert.equal(await p.title(),'Lakeside Life · Illustrated guide and model catalogue');
  assert.equal(await p.locator('.stop').count(),9);
  assert.equal(await p.locator('.room').count(),21);
  assert.equal(await p.locator('.object').count(),400);
  assert.equal(await p.locator('tbody tr').count(),13);
  await num(20);
  const img=await p.evaluate(async()=>{
    const list=Array.from(new Set([...document.querySelectorAll('img[src]')].map(i=>i.src)));
    const bad=[];let i=0;
    await Promise.all(Array.from({length:5},async()=>{
      while(i<list.length){
       const u=list[i++],a=new Image();a.src=u;
       try{await a.decode();if(!a.naturalWidth||!a.naturalHeight)bad.push(u)}catch{bad.push(u)}
      }
    }));
    return {count:list.length,missing:bad};
  });
  console.log('Images',img.count,img.missing.slice(0,3));assert.deepEqual(img.missing,[]);assert.equal(img.count,520);
  await width();await snap('Guide');
  await p.locator('.hero a.light').click();
  assert.ok(await p.locator('#zoom').isVisible());
  await p.keyboard.press('Escape');
  assert.ok(!(await p.locator('#zoom').isVisible()));
  for(const s of ['Railway','Post','Books','Glasshouse','Mill','Photo','Tailor','Inn','Common']){
    await p.locator('#stop-'+s+' summary').click();
    await p.waitForFunction(s=>document.querySelector('#stop-'+s).open,s);
    assert.equal(await p.locator('.stop[open]').count(),1);
    if(s==='Inn'){
       await enter('stop-Inn');await snap('Guide-Inn');
       await p.locator('#stop-Inn .pictures .light').first().click();
       let first=await label('caption');await p.keyboard.press('ArrowRight');assert.notEqual(first,await label('caption'));
       await p.keyboard.press('ArrowLeft');assert.equal(first,await label('caption'));await hit('close');
    }
  }
  await p.locator('[data-find="Common"]').click();await num(20);assert.equal(await p.locator('#family').inputValue(),'Common');
  assert.match(await label('result'),/^80 models/);await hit('next');assert.match(await label('result'),/21–40/);
  await hit('previous');await hit('showAll');await num(80);await hit('showAll');await num(20);
  for(const v of [320,375,390,520,640,769,880,992,1040,1240,1440]){
    await p.setViewportSize({width:v,height:v<900?850:1020});await width();
    if(v===390){await enter('top');await snap('Guide-phone');await enter('catalogue');await snap('Catalogue-phone')}
  }
  await hit('reset');await enter('catalogue');await snap('Catalogue');
  await p.selectOption('#kind','People');await num(20);assert.match(await label('result'),/^24 /);
  await p.selectOption('#family','Mill');await num(2);
  await p.fill('#q','wren baker');await num(1);
  await p.fill('#q','not-a-real-description');await num(0);
  assert.ok(await p.locator('#emptyResults').isVisible());
  await hit('reset');
  for(const phrase of ['Ada-Boarding','Postal-Van','Tag-Suitcase','Letter-Pillar','Signal-Hut','Potted-Palm']){
    await p.fill('#q',phrase);
    await p.locator('[data-name="'+phrase+'"] .pick').click();
  }
  await hit('pickedOnly');await num(6);
  assert.match(await label('openTray'),/6/);
  await enter('catalogue');await snap('Catalogue-picks');
  const go=async count=>{
    const [next]=await Promise.all([ctx.waitForEvent('page'),hit('openTray')]);
    await next.waitForLoadState('load');
    assert.equal(await next.locator('#nKinds').innerText(),String(count));
    assert.equal(await next.locator('#trayImages button').count(),count);
    return next;
  }
  const popup=await go(6);
  await popup.locator('#editTray').click();
  await popup.waitForSelector('.object.intray');
  assert.equal(await popup.locator('.object.intray').count(),6);
  assert.equal(await popup.locator('.object:not([hidden])').count(),6);
  await popup.close();
  await p.locator('[data-name="Postal-Van"] .pick').click();await num(5);
  await hit('empty');await num(20);assert.equal(await p.locator('#openTray').getAttribute('aria-disabled'),'true');
  await hit('pickAll');assert.equal(await p.locator('.object.intray').count(),400);
  const full=await go(400);await full.close();await hit('empty');
  await p.fill('#q','Wren-Baker');await num(1);
  const [grab]=await Promise.all([p.waitForEvent('download'),p.locator('.object:not([hidden]) a[download]').click()]);
  assert.equal(grab.suggestedFilename(),'Wren-Baker.glb');
  const src=path.join(dir,'Sets/05-Mill-and-Oven/Parts/Wren-Baker.glb');
  assert.ok(fs.readFileSync(src).equals(fs.readFileSync(await grab.path())));
  await p.locator('.object:not([hidden]) a[href*="Builder"]').click();
  await p.waitForSelector('#asset');assert.equal(await p.locator('#asset').inputValue(),'Wren-Baker');
  await p.locator('nav a[href*="building"]').click();
  await p.waitForSelector('#building');await width();
  await p.locator('#panel summary').click();await p.locator('#grid-notes summary').click();await p.locator('#dimensions summary').click();
  await p.setViewportSize({width:390,height:844});await width();await enter('grid-notes');await snap('Street-guide-phone');
  const plain=await browser.newContext({offline:true,javaScriptEnabled:false});
  const fallback=await plain.newPage();await fallback.goto(href);assert.equal(await fallback.locator('.object:not([hidden])').count(),400);
  await plain.close();
  console.log('Errors',errors.slice(0,6));assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
  const data={browser:browser.version(),offline:true,remoteRequests:0,errors,models:400,thumbs:400,allImages:img.count,
    stops:9,assemblies:21,tableRows:13,withoutScript:400,selectionRoundTrips:[6,400],downloadByteMatch:'Wren-Baker.glb',
    viewportWidths:[320,375,390,520,640,769,880,992,1040,1240,1440],tested:['image decode','gallery arrows','filter by family and category','search','no matches','page controls','select all','edit tray','return from builder','open guide panels'],shots};
  fs.writeFileSync(path.join(out,'Verification/Guide-test.json'),JSON.stringify(data,null,2)+'\n');
  console.log('Guide passed.');
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
