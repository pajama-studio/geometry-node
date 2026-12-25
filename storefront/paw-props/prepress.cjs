'use strict'
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict")
const {pathToFileURL}=require('node:url')
const {chromium}=require('playwright')
const base=path.resolve(process.argv[2]||"build/press/Paw-Island"),dir=path.resolve(process.argv[3]||"build/paper")
const quick=process.argv.includes('--quick')
fs.mkdirSync(dir,{recursive:true})
const items=JSON.parse(fs.readFileSync(path.join(base,"index.json"),"utf8")).map(r=>({...r,title:r.titleEn}))
const entry=f=>pathToFileURL(path.join(base,f)).href
const problems=[],online=[]
async function audit(p,f){
 await p.goto(entry(f))
 await p.evaluate(async()=>{
  const photos=[...document.querySelectorAll('img')]
  photos.forEach(o=>o.loading='eager')
  await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
  const unready=[]
  for(let k=0;k<photos.length;k+=6)await Promise.all(photos.slice(k,k+6).map(async f=>{try{await f.decode()}catch(e){unready.push([f.getAttribute('src'),f.complete,f.naturalWidth])}}))
  if(unready.length)throw Error('Failed to decode '+unready.length+' images '+JSON.stringify(unready.slice(0,3)))
  await document.fonts.ready
 })
 const res=await p.evaluate(()=>({
  count:document.images.length,width:innerWidth,paper:document.documentElement.scrollWidth,
  fonts:[...document.fonts].map(f=>f.status),
  paths:[...document.querySelectorAll("a[href],img[src]")].map(x=>x.getAttribute("href")||x.getAttribute("src"))
 }))
 assert(res.paper<=res.width+1,[f,'horizontal overflow',res.paper,res.width].join(" "))
 for(const href of res.paths){
  const u=href.split('#')[0]
  if(!u)continue
  const p=path.resolve(base,decodeURIComponent(u))
  assert(p.startsWith(base+path.sep),p)
  assert(fs.statSync(p).isFile(),u)
 }
 return {page:f,images:res.count,linkAndImageCount:res.paths.length,cssWidth:res.width,docWidth:res.paper,fonts:res.fonts}
}
async function proof(){
 const chromiumApp=await chromium.launch({headless:true,args:['--disable-background-networking','--disable-component-update','--disable-gpu','--disable-sync','--no-first-run']})
 try{
 const run={browser:chromiumApp.version(),checked:[],inspect:0,filters:[],date:new Date().toISOString()}
 const c=await chromiumApp.newContext({viewport:{width:1440,height:1010},deviceScaleFactor:1,offline:true,reducedMotion:"reduce"})
 const p=await c.newPage()
 p.setDefaultTimeout(60000)
 p.on("pageerror",e=>problems.push(e.message))
 p.on("request",r=>{if(/^https?:/i.test(r.url()))online.push(r.url().split('?')[0])})
 p.on("console",m=>{if(m.type()==="error")problems.push(m.text())})
 run.checked.push(await audit(p,"START.html"))
 console.log('Loaded offline index')
 await p.screenshot({path:path.join(dir,"Catalogue.png")})
 assert.equal(await p.locator('#models .card').count(),100)
 await p.locator('#rope').click()
 assert.equal(await p.locator('#models .card').count(),11)
 await p.locator('#query').fill("kite")
 assert.equal(await p.locator('#models .card').count(),1)
 await p.locator('#p99').click()
 await p.locator('#photo').waitFor({state:'visible'})
 await p.locator("#photo").evaluate(im=>im.decode())
 await p.screenshot({path:path.join(dir,"Card.png")})
 await p.locator("#backView").click()
 await p.locator("#photo").evaluate(im=>im.decode())
 assert.equal(await p.locator('#photo').getAttribute('src'),items[98].reverse)
 await p.keyboard.press('Escape')
 await p.locator('#reset').click()
 await p.selectOption('#group','8')
 assert.equal(await p.locator('#models .card').count(),10)
 await p.locator('#p80').click()
 await p.locator('#next').click()
 assert.equal(await p.locator('#title').textContent(),items[70].title)
 await p.keyboard.press('ArrowLeft')
 assert.equal(await p.locator('#title').textContent(),items[79].title)
 await p.locator('#close').click()
 await p.locator('#reset').click()
 run.filters=['ID','title','theme','line sockets','reverse view','wrap within filtered list','keyboard','clear']
 if(!quick){
  const inspected=await p.evaluate(async()=>{
   const data=JSON.parse(document.querySelector("#data").textContent),cases=[]
   for(const row of data){
    openCard(row.id)
    if(document.getElementById("title").textContent!==row.title)throw Error(row.key)
    const links=[...document.querySelectorAll('#detail .files a')].map(a=>a.getAttribute('href'))
    if(links.join()!==[row.file,row.lite,row.source,row.interface].join())throw Error('Links '+row.key)
    for(const v of [false,true]){
     cardBack=v;updatePhoto()
     await document.getElementById("photo").decode()
     if(!document.getElementById("photo").naturalWidth)throw Error('Photo '+row.key)
    }
    cases.push(links)
   }
   hide()
   return cases
  })
  for(const links of inspected)for(const href of links)assert(fs.statSync(path.join(base,href)).size>0)
  run.inspect=inspected.length
 }
 for(const sz of [{width:390,height:844},{width:320,height:710},{width:768,height:940}]){
  await p.mouse.move(1,1)
  await p.setViewportSize(sz)
  run.checked.push(await audit(p,"START.html"))
  if(sz.width===390)await p.screenshot({path:path.join(dir,"Phone.png")})
  await p.locator('#query').fill('100')
  await p.locator('#p100').click()
  await p.locator('#photo').evaluate(im=>im.decode())
  const widths=await p.locator('dialog').evaluate(el=>[el.clientWidth,el.scrollWidth])
  assert(widths[0]>=widths[1]-1,"Dialog width "+widths)
  if(sz.width===390)await p.screenshot({path:path.join(dir,"Phone-detail.png")})
  await p.keyboard.press('Escape')
  run.checked.push(await audit(p,"GUIDE.html"))
  run.checked.push(await audit(p,"CONTACT.html"))
 }
 await p.mouse.move(1,1)
 await p.setViewportSize({width:1480,height:982})
 run.checked.push(await audit(p,"GUIDE.html"))
 await p.screenshot({path:path.join(dir,"Guide.png")})
 run.checked.push(await audit(p,"CONTACT.html"))
 await p.screenshot({path:path.join(dir,"Print.png")})
 if(!quick){
  await p.setViewportSize({width:1740,height:1190})
  await p.evaluate(()=>document.fonts.ready)
  for(let k=1;k<=10;k++){
   await p.locator('#sheet'+String(k).padStart(2,'0')).screenshot({path:path.join(dir,'Sheet-'+String(k).padStart(2,'0')+'.jpg'),type:'jpeg',quality:95})
  }
 }
 await p.goto(entry('START.html')+'#065')
 assert.equal(await p.locator("#title").textContent(),items[64].title)
 await p.locator("#close").click()
 await p.click("#p1")
 await p.locator("#detail .files a").first().waitFor()
 const download=p.waitForEvent('download',{timeout:7000})
 await p.locator("#detail .files a").first().click()
 const file=await download
 assert.equal(file.suggestedFilename(),path.basename(items[0].file))
 const decoded=fs.readFileSync(await file.path())
 assert(fs.readFileSync(path.join(base,items[0].file)).equals(decoded))
 await file.delete()
 run.download="001 original bytes match"
 assert.equal(online.length,0)
 assert.equal(problems.length,0,problems.join('\n'))
 run.errors=problems;run.onlineRequests=online
 fs.writeFileSync(path.join(dir,"checks.json"),JSON.stringify(run,null,2))
 console.log("Verified",run.checked.length,"local page views",run.inspect,'model cards',problems.length,"errors",online.length,"external requests")
 }catch(e){console.error(problems.slice(0,4),e);process.exitCode=1}
 finally{await chromiumApp.close()}
}
proof().catch(e=>{console.error(e);process.exitCode=1})
