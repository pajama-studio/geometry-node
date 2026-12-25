// Test the actual archive in a different local folder. No external traffic, checkout or account access.
'use strict';
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{execFileSync}=require('node:child_process');
const {W,O,CW_CHROME}=process.env,join=path.join,V=join(O,'Verification'),file=join(O,'Bellwater-v1.0.0.zip');
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const record={sha256:sha(file),special_characters:['space','hash','ampersand','non-ASCII'],external:[],errors:[],downloads:[],part_routes:[],page_route:[]};
const scratch=fs.mkdtempSync(join(W,'test','On shore #7 & Café '));
const check=async()=>{
  const unzip=process.platform==='darwin'?'ditto':'unzip';
  execFileSync('unzip',['-tq',file],{stdio:'pipe'});
  record.zip_test='unzip -tq';
  execFileSync(unzip,unzip==='ditto'?['-x','-k',file,scratch]:['-q',file,'-d',scratch],{stdio:'pipe'});
  const kit=join(scratch,'Bellwater');
  record.extractor=unzip;
  const names=fs.readdirSync(kit,{recursive:true}).filter(f=>fs.statSync(join(kit,f)).isFile());
  const report=JSON.parse(fs.readFileSync(join(V,'Archive.json'),'utf8'));
  assert.equal(names.length,report.entries);
  assert.equal(record.sha256,report.sha256);
  for(const p of names)assert.equal(sha(join(kit,p)),sha(join(O,'Bellwater',p)),p);
  record.independent_matches=names.length;
  const browser=await chromium.launch({executablePath:CW_CHROME,headless:true,args:['--disable-background-networking','--disable-webgl']});
  try{
    record.chromium=browser.version();
    const page=await browser.newPage({viewport:{width:1280,height:820},acceptDownloads:true});
    page.setDefaultTimeout(20000);
    await page.route('**/*',r=>{
      const proto=new URL(r.request().url()).protocol;
      if(['file:','data:','blob:'].includes(proto))return r.continue();
      record.external.push(proto);return r.abort();
    });
    page.on('pageerror',e=>record.errors.push(e.message.slice(0,160)));
    const download=async(sel,source)=>{
      const [entry]=await Promise.all([page.waitForEvent('download'),page.locator(sel).first().click()]);
      assert(!await entry.failure());
      const f=join(scratch,entry.suggestedFilename());
      assert.equal(path.dirname(f),scratch);
      await entry.saveAs(f);
      if(source)assert.equal(sha(f),sha(join(kit,source)));
      record.downloads.push({name:path.basename(f),sha256:sha(f),bytes:fs.statSync(f).size});
      return f;
    };
    const visit=async (selector,target)=>{
      await Promise.all([page.waitForURL(u=>u.href.endsWith(target)),page.locator(selector).first().click()]);
      record.page_route.push(target);
    };
    await page.goto(pathToFileURL(join(kit,'START.html')).href);
    record.page_route.push('START.html');
    await download('a.outline[download]','Scenes/First-Out.blend');
    await visit('nav a[href="Library.html"]','Library.html');
    await download('#Inez a[download]','GLB/Parts/Crew/Inez.glb');
    const links=await page.locator('article a[href^="Plans.html#"]').evaluateAll(items=>items.map(el=>({id:el.closest('article').id,ref:el.getAttribute('href')})));
    assert(links.length>40);
    await visit('article a[href^="Plans.html#"]',links[0].ref);
    for (const t of links){
      const hash=t.ref.split('#')[1], [scene,index]=hash.split('/');
      await page.evaluate(dst=>location.hash=dst,hash);
      await page.waitForFunction(([scene,index,id])=>document.querySelector('#pick').value===index &&
        document.querySelector('[data-layout="'+scene+'"]').getAttribute('aria-pressed')==='true' &&
        document.querySelector('#entry').getAttribute('href')==='Library.html#'+id,[scene,index,t.id]);
      record.part_routes.push(t);
    }
    await visit('#entry','Library.html#'+links.at(-1).id);
    await visit('nav a[href="Fleet-Studio.html"]','Fleet-Studio.html');
    await page.locator('#models [data-key="SOUND"]').click();
    await page.locator('#park').check();
    assert(await page.locator('#fallback').isVisible());
    const custom=await download('#save');
    const buf=fs.readFileSync(custom);
    const obj=JSON.parse(buf.subarray(20,20+buf.readUInt32LE(12)).toString('utf8'));
    assert.equal(obj.scenes[0].nodes.length,2);
    record.generated_roots=obj.scenes[0].nodes.length;
    await page.locator('#reset').click();
    await page.locator('#file').setInputFiles(custom);
    await page.waitForFunction(()=>document.querySelector('#status').textContent.startsWith('Restored'));
    assert(await page.locator('#park').isChecked());
    await visit('a[href="START.html#studio"]','START.html#studio');
    await page.waitForSelector('#studio');
    assert.deepEqual(record.errors,[]);assert.deepEqual(record.external,[]);
    fs.writeFileSync(join(V,'Portable.json'),JSON.stringify(record,null,1));
    console.log('Independent extraction',record.extractor,record.independent_matches,'payloads,',links.length,'library deep links,',record.downloads.length,'real downloads. Round trip OK.');
  }finally{await browser.close()}
};
check().catch(err=>{console.error(err);process.exitCode=1}).finally(()=>fs.rmSync(scratch,{recursive:true,force:true}));
