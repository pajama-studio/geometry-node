// Exercise the included offline software from a second extraction in a
// directory with spaces, accented text, punctuation and URL metacharacters.
const {chromium}=require('playwright'),assert=require('node:assert/strict');
const path=require('node:path'),fs=require('node:fs'),cp=require('node:child_process');
const crypto=require('node:crypto'),url=require('node:url');
const work=process.env.MD_WORK;
const out=process.env.MD_OUT;
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
async function run(){
 const root=fs.mkdtempSync(path.join(work,'Portability-'));
 const unzip=path.join(root,"L'été #3 & 10% (finished)");
 const pack=path.join(out,'Lakeside-Life-v1.0.0.zip');
 const kit=path.join(unzip,'Lakeside-Life');
 const ref=path.join(work,'Exports/Download-Town.glb');
 const browser=await chromium.launch({args:['--disable-webgl','--disable-gpu'],headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 try{
   const native=process.platform==='darwin'&&fs.existsSync('/usr/bin/ditto');
   const app=native?'/usr/bin/ditto':'unzip';
   const result=cp.spawnSync(app,native?['-x','-k',pack,unzip]:['-q',pack,'-d',unzip],{encoding:'utf-8'});
   if(result.status!==0)throw Error(result.stderr||String(result.error));
   const checks=fs.readFileSync(path.join(kit,'SHA256SUMS.txt'),'utf8').trim().split('\n');
   assert.equal(checks.length,973);
   for(const row of checks){
     const [expected,p]=row.split('  ');assert.equal(hash(path.join(kit,p)),expected,p);
   }
   const bad=path.join(root,'Changed.glb'),good=path.join(kit,'Library/Catalogue.glb');
   const edited=fs.readFileSync(good);edited[edited.length-80]^=4;fs.writeFileSync(bad,edited);
   const ctx=await browser.newContext({acceptDownloads:true,offline:true,viewport:{width:1246,height:940}});
   const issues=[],network=[];
   ctx.on('request',r=>{if(!/^(file:|data:|blob:)/.test(r.url()))network.push(r.url())});
   ctx.on('page',page=>page.on('pageerror',e=>issues.push(e.message)));
   const start=await ctx.newPage();
   await start.goto(url.pathToFileURL(path.join(kit,'START.html')).href);
   const hero=start.locator('.hero img').first();assert(await hero.evaluate(el=>el.complete&&el.naturalWidth>0));
   const open=start.getByRole('link',{name:/^Open builder/}).first();
   let p=start;
   if(await open.getAttribute('target')==='_blank') [p]=await Promise.all([ctx.waitForEvent('page'),open.click()]);
   else await open.click();
   await p.waitForURL('**/Builder/index.html');
   await p.waitForLoadState('load');
   const noWebgl=await p.evaluate(()=>!document.createElement('canvas').getContext('webgl2'));
   assert.equal(noWebgl,true);assert.equal(await p.locator('#nParts').innerText(),'2,378');
   const catalog=p.locator('#catalog');
   await catalog.setInputFiles(bad);await p.waitForFunction(()=>document.querySelector('#message').textContent.includes('original Library'));
   await catalog.setInputFiles(good);await p.waitForFunction(()=>document.querySelector('#message').textContent.includes('WebGL 2 preview unavailable.'));
   assert(await p.locator('#sheet').isVisible());assert.equal(await p.locator('#fileLabel').innerText(),'Catalogue ready');
   const [dl]=await Promise.all([p.waitForEvent('download'),p.locator('#save').click()]);
   const file=await dl.path();
   assert.equal(hash(file),hash(ref));
   assert.deepEqual(network,[]);assert.deepEqual(issues,[]);
   const data={archive:hash(pack),extractor:path.basename(app),matches:checks.length,
     browser:browser.version(),no_gpu:true,webgl2:false,non_ascii_folder:true,
     altered_file_rejected:true,network_requests:network.length,errors:issues.length,
     export_file:dl.suggestedFilename(),export_bytes:fs.statSync(file).size,
     town_sha256:hash(file),same_as_webgl_enabled:true};
   fs.writeFileSync(path.join(out,'Verification/Portability.json'),JSON.stringify(data,null,2)+'\n');
   console.log(data);
   await ctx.close();
 }finally{
     await browser.close();
     if(path.dirname(root)===work&&path.basename(root).startsWith('Portability-'))fs.rmSync(root,{recursive:true,force:true});
 }
}
run().catch(e=>{console.error(e);process.exitCode=1});
