'use strict';
// Drive only our local viewer. An independently rendered scene and an exported file must identify the same actors.
const {chromium}=require('playwright'),fs=require('node:fs'),url=require('node:url'),p=require('node:path').join,assert=require('node:assert/strict'),crypto=require('node:crypto');
const env=process.env,root=env.TRIAL||env.ARENA,qa=env.SQA,kit=p(root,'Duets');
const desk=p(kit,'START.html'),entry=url.pathToFileURL(desk).href;
const file=p(qa,env.TRIAL?'Story-viewer-extracted.json':'Story-viewer.json');
const rows=JSON.parse(fs.readFileSync(p(qa,'Stories/Exports.json'))).cases;
const movements=JSON.parse(fs.readFileSync(p(qa,'Inputs.json'))).presets;
const roles=JSON.parse(fs.readFileSync(p(root,'Town-at-Work/Catalogue.json'))).roles;
const directory=p(env.SW,'previews'),hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const report={entry:hash(desk),extracted:!!env.TRIAL,offline:true,errors:[],requests:[],widths:[],examples:[],castSearches:0,downloads:0,actors:0};
const q3=i=>String(i).padStart(3,'0'),seen=new Set();
const listen=page=>{
 page.on('pageerror',e=>report.errors.push(e.message));
 page.on('request',r=>{const path=r.url();if(!/^(file|blob|data):/.test(path))report.requests.push(path);const item=path.match(/People\/(\d{3}).js$/);if(item)seen.add(Number(item[1]))});
 page.on('requestfailed',r=>{if(!String(r.failure()?.errorText).includes('ERR_ABORTED'))report.errors.push([r.url().split('/').at(-1),r.failure()])});
};
async function save(page,selector,item){
 const d=page.waitForEvent('download');await selector.click();
 const downloaded=await d;
 assert.equal(downloaded.suggestedFilename(),item.name);
 const file=await downloaded.path();assert.equal(hash(file),item.sha256);
 assert.equal(hash(p(kit,item.name)),item.sha256);await downloaded.delete();
}
async function run(no3d){
 const b=await chromium.launch({executablePath:env.MD_CHROMIUM,headless:true,args:no3d?['--disable-webgl']:[]});
 const opts={offline:true,viewport:{width:1330,height:980},deviceScaleFactor:1,reducedMotion:'reduce',acceptDownloads:true};
 const ctx=await b.newContext(opts),page=await ctx.newPage();listen(page);page.setDefaultTimeout(27000);
 let phase='load';
 try{
  const by=id=>page.locator('#'+id),wait=()=>page.waitForFunction(()=>!document.getElementById('save').disabled),val=id=>by(id).inputValue();
  const ready=()=>page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
  const capture=async label=>{
    if(!label.startsWith('width'))await page.evaluate(()=>window.scrollTo(0,0));
    await ready();
    return page.screenshot({path:p(directory,'Story-'+label+'.jpg'),type:'jpeg',quality:92});
  };
  await page.goto(entry+'?scene=28');await wait();await ready();
  assert.equal(await val('scene'),'27');assert.equal(await by('title').textContent(),'A spare wheel');
  assert.equal(await by('a').locator('option').count(),100);assert.equal(await by('b').locator('option').count(),100);
  assert.equal(await by('scene').locator('option').count(),51);
  const images=await page.evaluate(()=>[...document.querySelectorAll('#scene-grid img')].filter(i=>i.complete&&i.naturalWidth===1280&&i.naturalHeight===896).length);
  assert.equal(images,50);
  if(no3d){
   assert(await by('stage').isHidden());assert(await by('fallback').isVisible());
   assert(await by('play').isDisabled());await save(page,by('save'),rows[27]);
   await by('scene').selectOption('49');await wait();
   assert((await by('fallback').getAttribute('src')).endsWith('Duet-50.jpg'));await save(page,by('save'),rows[49]);
   report.noWebGL='Two stills and both exports';return;
  }
  report.chromium=b.version();
  assert(await by('stage').isVisible());await by('cuea').click();await ready();await capture('stage-28');
  phase='filter';
  const search=by('pairSearch'),shown=page.locator('#scene-grid article:visible');
  for(const [i,role]of roles.entries()){
   const number=i+1,index=rows.findIndex(r=>r.left===number||r.right===number);
   await search.fill(q3(number));
   assert.equal(await shown.count(),1,role.job);
   assert.equal(Number(await shown.locator('button').getAttribute('data-pair')),index);
   await search.fill(role.person);
   assert(await page.locator('button[data-pair="'+index+'"]').isVisible(),role.person);
   await search.fill(role.job);
   assert(await page.locator('button[data-pair="'+index+'"]').isVisible(),role.job);
   report.castSearches+=3;
  }
  for(const [query,index]of [['030',34],['pharmacist',23],['Pip lamp',41],['Esme',32],['bandage',21],['spoke wheel',27],['pocket comet',16],['last bar',0]]){
    await search.fill(query);assert.equal(await shown.count(),1,query);
    assert.equal(Number(await shown.locator('button').getAttribute('data-pair')),index,query);
  }
  await search.fill('qqqxyz');assert.equal(await shown.count(),0);
  await by('clearSearch').click();assert.equal(await shown.count(),50);
  await search.fill('Bricklayer');await search.press('Enter');await wait();
  assert.equal(await val('scene'),'21');assert.equal(await by('title').textContent(),'Step number three');
  await by('clearSearch').click();
  for(const w of [1540,1366,1200,1098,964,901,860,786,720,660,584,580,540,420,390,360,320]){
   phase='width '+w;
   await page.setViewportSize({width:w,height:w>1150?1030:870});
   await page.evaluate(()=>document.querySelector('#scenes').scrollIntoView());await ready();
   const info=await page.evaluate(()=>{
     const all=[...document.querySelectorAll('.gallery-filter, #scene-grid button, #scene-grid article a, #scene-grid article strong, #direct, .gallery-filter label')];
     const overflow=document.documentElement.scrollWidth-innerWidth;
     const cut=all.filter(i=>i.clientWidth&&i.scrollWidth>i.clientWidth+1).map(i=>[i.innerText.slice(0,41),i.clientWidth,i.scrollWidth]);
     return {width:innerWidth,overflow,cut};
   });
   assert(info.overflow<=0&&info.cut.length===0,JSON.stringify(info));report.widths.push(w);
   if([1366,860,390,320].includes(w))await capture('width-'+w);
  }
  await page.setViewportSize(opts.viewport);
  for(const [i,r] of rows.entries()){
   phase='pair '+(i+1);
   const card=page.locator('#scene-grid article').nth(i);
   await card.locator('button').click();await wait();await ready();
   assert(await by('stage').isVisible());assert.equal(await val('scene'),String(i));
   assert.equal(await val('a'),String(r.left));assert.equal(await val('b'),String(r.right));
   assert.equal(await val('code'),movements[i][1]);
   assert.equal(await by('title').textContent(),r.title);assert.equal(await by('story').textContent(),r.story);
   const href=await card.locator('a').evaluateAll(items=>items.map(a=>a.getAttribute('href')));
   assert.deepEqual(href,[r.name,'Stills/Duet-'+String(i+1).padStart(2,'0')+'.jpg',i<16?'Duets.blend':'Rehearsals.blend']);
   for(const [button,t]of [['cuea',roles[r.left-1].frame],['cueb',roles[r.right-1].frame+r.delay]]){
    await by(button).click();assert.equal(await val('scrub'),String(t));
   }
   if([16,17,27,35,43,49].includes(i)){await ready();await capture('scene-'+(i+1))}
   await save(page,by('save'),r);report.downloads++;
   report.examples.push({title:r.title,code:movements[i][1],sha256:r.sha256});
   if((i+1)%10===0)console.log('EXPORTED',i+1,'actors loaded',seen.size);
  }
  assert.equal(seen.size,100);report.actors=seen.size;
  await by('next').click();await wait();assert.equal(await val('scene'),'0');
  await by('prev').click();await wait();assert.equal(await val('scene'),'49');
  assert.equal(await by('title').textContent(),rows[49].title);
  await by('play').click();await page.waitForFunction(()=>Number(document.getElementById('scrub').value)>2);
  await by('play').click();report.transport=true;
 }catch(e){
  console.error('AT',phase,report.errors);await page.screenshot({path:p(directory,'Story-issue.jpg')}).catch(()=>{});throw e
 }finally{await ctx.close();await b.close()}
}
(async()=>{
 await run(false);await run(true);assert.deepEqual(report.errors,[]);assert.deepEqual(report.requests,[]);
 report.passed=true;fs.writeFileSync(file,JSON.stringify(report,null,1));console.log('PASSED',report.actors,report.downloads,report.widths.length,report.castSearches,report.noWebGL);
})().catch(e=>{console.error(e);process.exitCode=1});

