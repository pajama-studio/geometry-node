const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert/strict')
const {QA,W}=process.env,{chromium}=require('playwright')
const opts={headless:true,args:['--no-first-run','--disable-background-networking']}
if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
async function test(){
 const b=await chromium.launch(opts),r={chromium:b.version(),network:[],fail:[],views:[],charts:[],controls:{}}
 const root=QA+'/Evidence/Review'
 fs.mkdirSync(root,{recursive:true})
 try{
  const page=await b.newPage({offline:true,acceptDownloads:true,reducedMotion:'reduce'})
  page.setDefaultTimeout(18000)
  page.on('request',q=>{if(/^https?:/.test(q.url()))r.network.push(q.url().split('?')[0])})
  page.on('pageerror',e=>r.fail.push(e.message.slice(0,98)))
  await page.goto(pathToFileURL(QA+'/START.html').href)
  await page.evaluate(()=>document.fonts.ready)
  const deviceSizes=[[1560,920],[1232,880],[1020,850],[825,1010],[640,880],[430,875],[390,842],[320,658]]
  for(let [w,h]of deviceSizes){
   await page.setViewportSize({width:w,height:h})
   await page.evaluate(()=>Promise.all([...document.images].map(im=>im.decode())))
   let state=await page.evaluate(()=>({width:innerWidth,doc:document.documentElement.scrollWidth,images:document.images.length,broken:[...document.images].filter(v=>!v.naturalWidth).length,summary:document.querySelectorAll('#summary tbody tr').length,rows:document.querySelectorAll('#results tbody tr').length}))
   r.views.push(state)
   console.log(w,state.doc,state.broken,state.summary,state.rows)
   if(w===1232||w===390)await page.screenshot({path:root+'/View-'+w+'.png'})
  }
  await page.setViewportSize({width:1360,height:820})
  const values=async()=>await page.locator('#count').innerText()
  const number=async()=>{const text=await values();return text.match(/[\d,]+/) ? Number(text.match(/[\d,]+/)[0].replace(/,/g,'')) : 0}
  const quick=async v=>page.locator('#quick [data-set="'+v+'"]').click()
  const pick=async (id,v)=>page.locator('#'+id).selectOption(v)
  const query=async v=>page.locator('#query').fill(v)
  let nums={}
  assert.equal(nums.game=await number(),479)
  await page.locator('#next').click();assert.match(await page.locator('#position').innerText(),/^2 /);await page.locator('#previous').click()
  await pick('flag','same');assert.equal(nums.fullSame=await number(),46)
  await quick('candidate');assert.equal(nums.candidate=await number(),479)
  await pick('flag','exact');assert.equal(nums.remainingExact=await number(),0)
  await page.locator('#reset').click();await query('Stand-Tea');assert.equal(nums.tea=await number(),2)
  await pick('lod','Near');assert.equal(await number(),1)
  await page.locator('#paired').check()
  assert.equal(await page.locator('#results tbody tr').count(),2)
  const dl=page.waitForEvent('download')
  await page.locator('#export').click()
  let f=await dl;await f.saveAs(W+'/tea-proof.csv')
  let v=fs.readFileSync(W+'/tea-proof.csv','utf8').split(/\r?\n/);assert.equal(v.length,3)
  assert(v[1].includes('"game"')&&v[2].includes('"candidate"'))
  nums.exportPairs=v.length-1
  await quick('field-motion');assert.equal(nums.windStates=await number(),1800)
  await pick('lod','Mid');assert.equal(nums.windMid=await number(),600)
  await pick('flag','parallel');assert.equal(nums.close=await number(),0)
  await quick('grove');await query('013.glb');assert.equal(nums.profiles=await number(),3)
  await quick('assets');assert.equal(nums.assets=await number(),2072)
  await pick('flag','zero');assert.equal(nums.assetsZero=await number(),3)
  await quick('inland');assert.equal(nums.inland=await number(),253)
  await pick('lod','Motion');assert.equal(nums.motionInland=await number(),8)
  await pick('dataset','');await pick('lod','');assert.equal(nums.all=await number(),9143)
  await page.locator('#reset').click()
  r.controls=nums
  for(let btn of await page.locator('#photos button').all()){
   await btn.click();await page.evaluate(()=>document.querySelector('#chosen').decode())
   let p=await page.evaluate(()=>({name:document.querySelector('#caption').innerText,link:document.querySelector('#large').getAttribute('href'),width:document.querySelector('#chosen').naturalWidth}))
   assert(p.width>=1000&&p.name&&fs.existsSync(QA+'/'+p.link));r.charts.push(p)
  }
  assert.equal(r.charts.length,10)
  console.log(nums,r.charts.length)
  assert(r.views.every(v=>v.width===v.doc&&v.broken===0&&v.summary===17&&v.rows===14))
  assert(!r.fail.length&&!r.network.length)
 }finally{
  fs.writeFileSync(root+'/Page-test.json',JSON.stringify(r,null,1)+'\n')
  await b.close()
 }
}
test().catch(e=>{console.error(e);process.exitCode=1})
