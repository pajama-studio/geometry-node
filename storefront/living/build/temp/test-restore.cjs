const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('url'),crypto=require('crypto');
const sha=async filename=>{let h=crypto.createHash('sha256');for await(const b of fs.createReadStream(filename))h.update(b);return h.digest('hex')};
async function run(){
 const browser=await chromium.launch({headless:true});const root=path.join(process.env.BELL,'Receipts');
 let checks={browser:browser.version(),outbound:[],errors:[],zip:[]};
 try{
 const ctx=await browser.newContext({acceptDownloads:true,offline:true});const p=await ctx.newPage();
 p.on('pageerror',er=>checks.errors.push(er.message));p.on('request',req=>{if(/^https?:/.test(req.url()))checks.outbound.push(new URL(req.url()).host)});
 p.setDefaultTimeout(120000);
 await p.goto(pathToFileURL(path.resolve('build/temp/Library-proof.html')).href);
 let plan=JSON.parse(fs.readFileSync(path.join(root,'QB-200-local.json')));
 for(const entry of plan.archives){
  const original=path.join(process.env.PRE,entry.path);
  assert.equal(await sha(original),entry.sha256);
  await p.locator('[data-kind="split"]').click();await p.locator('#query').fill(entry.cloudArchive);await p.locator('.past summary').click();
  await p.locator('button.recheck').click();
  await p.evaluate(()=>{const input=document.createElement('input');input.id='test-source';input.type='file';input.hidden=true;document.body.appendChild(input)});
  await p.locator('#test-source').setInputFiles(original);
  const partSizes=await p.evaluate(()=>{
   const local=document.getElementById('test-source'),orig=local.files[0],stack=new DataTransfer();let offset=0;
   const pieces=job.parts.map(part=>{const start=offset;offset+=part.b;return new File([orig.slice(start,offset)],part.n)});
   for(const f of pieces.reverse())stack.items.add(f);local.remove();
   const input=document.getElementById('input');input.files=stack.files;input.dispatchEvent(new Event('change',{bubbles:true}));return pieces.map(f=>f.size).reverse()
  });
  await p.waitForFunction(()=>['bad','good'].includes(document.getElementById('verification').dataset.status));
  assert.equal(await p.locator('#verification').getAttribute('data-status'),'good',await p.locator('#verification').innerText());
  const [dl]=await Promise.all([p.waitForEvent('download'),p.locator('#save').click()]);
  assert.equal(dl.suggestedFilename(),entry.cloudArchive);
  const h=await sha(await dl.path());assert.equal(h,entry.sha256);
  console.log(dl.suggestedFilename(),partSizes,h);
  checks.zip.push({target:entry.cloudArchive,partSizes,bytes:entry.bytes,sha256:h});
  await dl.delete();await p.locator('#cancel').click();
 }
 assert.equal(checks.outbound.length+checks.errors.length,0);
 checks.method='Offline Chromium. Split the exact local copies using the private readback offsets, selected slices in reverse order, checked the per-part digests, assembled and compared the complete download to each recorded original.';
 fs.writeFileSync(path.join(root,'QB-200-restore-test.json'),JSON.stringify(checks,null,2))
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e.stack);process.exitCode=1})
