// Test only the local, offline handoff file. Never touch the user's browser profile.
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const {W,H}=process.env
async function test(){
 const target=process.env.CHECK_ROOT||H,draft=process.argv.includes('--draft')
 const browser=await chromium.launch({headless:true,args:['--disable-background-networking','--disable-sync','--no-first-run']})
 try{
 const page=await browser.newPage({offline:true})
 const errs=[],network=[],samples=[]
 page.on('request',r=>{if(r.url().startsWith('http'))network.push(r.url())})
 page.on('pageerror',e=>errs.push(String(e)))
 await page.goto(pathToFileURL(path.join(target,'START.html')).href)
 if(!draft)await page.waitForFunction(()=>document.querySelector('video').readyState>0,null,{timeout:7000})
 for(let width of [1440,1024,810,768,390,320]){
  await page.setViewportSize({width,height:width<800?850:925})
  await page.evaluate(async()=>{
   for (const o of document.images){o.loading='eager';await o.decode()}
   for(const tag of document.querySelectorAll('details'))tag.open=true
  })
  const result=await page.evaluate(()=>({
   overflow:document.documentElement.scrollWidth-innerWidth,
   clipped:[...document.querySelectorAll('article,p,a,summary,pre,dd')].filter(e=>e.offsetWidth&&e.scrollWidth>e.offsetWidth+2).map(e=>e.tagName+' '+e.textContent.slice(0,17)),
   images:[...document.images].map(e=>e.naturalWidth),
   links:[...document.querySelectorAll('a')].map(e=>e.getAttribute('href')),
   duration:document.querySelector('video').duration
  }))
  if(width===1440||width===390)await page.screenshot({path:path.join(W,'page-'+width+'.png')})
  assert.ok(result.overflow===0,JSON.stringify(result))
  assert.deepEqual(result.clipped,[])
  assert.deepEqual(result.images,[1740,1680])
  if(!draft){
   for(const link of result.links)assert.ok(fs.statSync(path.join(target,link)).size>0)
   assert.ok(Math.abs(result.duration-133/24)<.005)
  }
  samples.push({width,overflow:result.overflow,links:result.links.length,loaded:result.images.length})
 }
 if(!draft){
  const ok=await page.evaluate(async()=>{
   const v=document.querySelector('video')
   v.muted=true
   await v.play()
   await new Promise(r=>v.requestVideoFrameCallback(r))
   v.pause()
   return v.videoWidth===864&&v.videoHeight===992
  })
  assert.ok(ok)
 }
 assert.deepEqual(errs,[]);assert.deepEqual(network,[])
 const report={offline:true,browser:'Chromium '+browser.version(),movieDecoded:!draft,requestCount:network.length,viewports:samples}
 console.log(JSON.stringify(report))
 if(!draft)fs.writeFileSync(path.join(W,'guide-test.json'),JSON.stringify(report,null,2)+'\n')
 }finally{await browser.close()}
}
test().catch(e=>{console.error(e);process.exit(1)})
