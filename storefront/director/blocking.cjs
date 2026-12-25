'use strict';
// Record four poses from the actual visible, local 3D player. Preserve the full frame.
const {chromium}=require('playwright'),fs=require('node:fs'),url=require('node:url'),p=require('node:path').join,assert=require('node:assert/strict'),crypto=require('node:crypto'),sharp=require('sharp');
const env=process.env,root=env.TRIAL||env.ARENA,qa=env.SQA,kit=p(root,'Duets'),dir=p(env.SW,'blocking');
const entry=url.pathToFileURL(p(kit,'START.html')).href;
const rows=JSON.parse(fs.readFileSync(p(qa,'Stories/Exports.json'))).cases;
const roles=JSON.parse(fs.readFileSync(p(root,'Town-at-Work/Catalogue.json'))).roles;
const hash=f=>crypto.createHash('sha256').update(f).digest('hex'),sha=f=>hash(fs.readFileSync(f));
const report={entry:sha(p(kit,'START.html')),width:640,offline:true,errors:[],requests:[],scenes:[],assets:{}};
for(const file of ['START.html','Cast.js','Duets.js','Assemble.js','Stage.js','Library.js','Duets.css','Supplement.css'])report.assets[file]=sha(p(kit,file));
const two=i=>String(i).padStart(2,'0'),seen=new Set();
fs.mkdirSync(dir,{recursive:true});
async function run(){
 const b=await chromium.launch({executablePath:env.MD_CHROMIUM,headless:true});
 const ctx=await b.newContext({offline:true,viewport:{width:1300,height:1030},deviceScaleFactor:1,reducedMotion:'reduce'}),page=await ctx.newPage();
 page.on('pageerror',e=>report.errors.push(e.message));
 page.on('request',r=>{const u=r.url();if(!/^(file|blob|data):/.test(u))report.requests.push(u);const item=u.match(/People\/(\d{3}).js$/);if(item){seen.add(+item[1]);report.assets['People/'+item[1]+'.js']=sha(p(kit,'People',item[1]+'.js'))}});
 page.on('requestfailed',r=>{if(!String(r.failure()?.errorText).includes('ERR_ABORTED'))report.errors.push([r.url().split('/').at(-1),r.failure()])});
 page.setDefaultTimeout(20000);
 try{
  const by=id=>page.locator('#'+id),wait=()=>page.waitForFunction(()=>!document.getElementById('save').disabled),val=id=>by(id).inputValue();
  const ready=()=>page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
  await page.goto(entry+'?scene=1');await wait();
  for(const [i,r]of rows.entries()){
   if(i)await by('scene').selectOption(String(i));
   await wait();await ready();
   assert(await by('stage').isVisible());assert.equal(await val('scene'),String(i));
   assert.equal(await val('a'),String(r.left));assert.equal(await val('b'),String(r.right));
   assert.equal(await by('title').textContent(),r.title);
   const a=roles[r.left-1].frame,b=roles[r.right-1].frame+r.delay;
   const order=[a,b].sort((x,y)=>x-y);
   const result={scene:i+1,reference:r.sha256,frames:[]};
   for(const t of [order[0]-18,...order,order[1]+18]){
    assert(t>=1&&t<=96);
    if(t===a||t===b)await by(t===a?'cuea':'cueb').click();
    else await by('scrub').evaluate((range,n)=>{range.value=n;range.dispatchEvent(new Event('input',{bubbles:true}))},t);
    await ready();assert.equal(Number(await val('scrub')),t);
    const raw=await by('stage').screenshot({type:'png'});
    const name='D'+two(i+1)+'-'+two(t)+'.jpg';
    const pic=await sharp(raw).resize({width:640}).jpeg({quality:91,chromaSubsampling:'4:4:4'}).toBuffer();
    const stats=await sharp(pic).stats();
    assert(stats.channels[0].stdev>19);
    fs.writeFileSync(p(dir,name),pic);
    result.frames.push({t,name,sha256:hash(pic),mark:t===a?'A':t===b?'B':''});
   }
   assert.equal(new Set(result.frames.map(i=>i.sha256)).size,4);
   report.scenes.push(result);
   if(i%5===0)console.log('STORY',i+1,r.title,seen.size);
  }
  assert.equal(seen.size,100);assert.equal(report.scenes.length,50);
  assert.deepEqual(report.errors,[]);assert.deepEqual(report.requests,[]);
  report.browser=b.version();report.actors=seen.size;report.passed=true;
  fs.writeFileSync(p(qa,'Blocking.json'),JSON.stringify(report,null,1));console.log('CHECKED',report.scenes.length*4,'frames',seen.size,'actors');
 }finally{await ctx.close();await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});

