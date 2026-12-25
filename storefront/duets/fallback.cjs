// A deliberate software-only failure. Use the real browser with its WebGL service disabled.
const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),crypto=require('node:crypto'),assert=require('assert/strict'),join=require('path').join;
const review=process.env.QA,w=process.env.DW,base=join(w,'Unpacked/Town-at-Work-Duets'),kit=join(process.env.TW,'Readback/Town-at-Work');
const cast=JSON.parse(fs.readFileSync(join(kit,'Catalogue.json'))).roles;
const example=JSON.parse(fs.readFileSync(join(review,'Exports.json'))).cases[0];
const both=[join(base,'START.html'),join(process.env.TEST_PAIR||process.env.PAIR,'Duets/Duets.html')];
const problems=[],remote=[],checked=[];
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM,args:['--disable-webgl']});
 try{
  const ctx=await b.newContext({offline:true,reducedMotion:'reduce',acceptDownloads:true,viewport:{width:1170,height:1090}});
  for(const [i,file]of both.entries()){
   const p=await ctx.newPage();
   p.on('pageerror',e=>problems.push(e.message));p.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))remote.push(r.url())});
   const q=id=>p.locator('#'+id);
   await p.goto(url.pathToFileURL(file).href);
   if(i===1)await q('files').setInputFiles([13,45].map(n=>join(kit,cast[n-1].model)));
   await p.waitForFunction(()=>!document.querySelector('#save').disabled);
   assert(await q('model').isDisabled());assert(await q('stage').isHidden());
   assert.match(await q('status').textContent(),/3D preview is unavailable/);
   if(i===0){
     assert(await q('play').isDisabled());assert(await q('fallback').isVisible());assert.equal(await p.locator('#scene-grid img').count(),16);
   }else{
     assert(await q('play').isEnabled());await q('play').click();await p.waitForFunction(()=>document.querySelector('#va').currentTime>.18);await q('play').click();
   }
   const download=p.waitForEvent('download');await q('save').click();const d=await download;
   const local=join(w,'no-webgl-'+i+'.glb');await d.saveAs(local);
   assert.equal(d.suggestedFilename(),example.name);assert.equal(crypto.createHash('sha256').update(fs.readFileSync(local)).digest('hex'),example.sha256);
   checked.push({page:i?'Film strips':'Standalone',webgl:false,fallback:i?'Original film strips':'Studio stills',download:example.sha256});
   await p.close();
  }
  assert(!remote.length&&!problems.length);
  fs.writeFileSync(join(review,'WebGL-fallback.json'),JSON.stringify({version:b.version(),remote,problems,checked},null,1));
  console.log('PASS',checked.length,problems.length,remote.length)
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

