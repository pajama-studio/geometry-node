'use strict';
// Use the same entry point a buyer sees in the extracted Studio folder.
const {chromium}=require('playwright'),fs=require('fs'),p=require('path').join,url=require('url'),assert=require('node:assert/strict'),crypto=require('crypto');
const w=p(process.env.SW,'conduct'),root=p(process.env.SW,'extracted/Town-at-Work-Studio'),kit=p(root,'Duets');
fs.mkdirSync(w,{recursive:true});
const sha=file=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM});
 try{
  const ctx=await b.newContext({offline:true,acceptDownloads:true,viewport:{width:1330,height:1035},reducedMotion:'reduce'});
  const page=await ctx.newPage(),q=id=>page.locator('#'+id),errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))errors.push(r.url())});
  await page.goto(url.pathToFileURL(p(kit,'START.html')).href+'?scene=1');
  const wait=()=>page.waitForFunction(()=>!document.querySelector('#save').disabled);
  const rows=[];
  for(const d of [32,0]){
   const code='013/045/'+(d?'+32':'0')+'/24/0';
   await wait();await q('code').fill(code);await q('use').click();await wait();
   assert.equal(await q('code').inputValue(),code);assert.equal(await q('delay').inputValue(),String(d));
   const marks=[];
   for(const cue of ['cuea','cueb']){
    await q(cue).click();
    const t=Number(await q('scrub').inputValue());marks.push(t);
   }
   assert.deepEqual(marks,[56,35+d]);
   const save=page.waitForEvent('download');await q('save').click();
   const raw=await save,name=raw.suggestedFilename();assert.match(name,/^Duet-013-045-(sync0|late32)-24deg-980mm\.glb$/);
   const f=p(w,name);await raw.saveAs(f);
   if(d)assert.equal(sha(f),sha(p(kit,name)));
   else assert(name.includes('sync0'));
   rows.push({left:13,right:45,angle:24,delay:d,extra:0,name,sha256:sha(f),code,marks,stage:{mm:980}});
   await page.screenshot({path:p(w,'Timing-'+d+'.jpg'),type:'jpeg',quality:93});
  }
  assert.deepEqual(errors,[]);fs.writeFileSync(p(w,'Export.json'),JSON.stringify(rows,null,1));console.log('CUES',rows.map(r=>[r.code,r.marks]));
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

