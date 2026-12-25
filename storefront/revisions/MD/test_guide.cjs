// This test opens only the local, unpacked buyer guide in an isolated browser context.
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),assert=require('node:assert/strict')
const {chromium}=require('playwright')
const root=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'))
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/market'))
const guide=path.join(work,'extracted','Market-Day','START.html')
const output=path.join(root,'Verification')
;(async()=>{
  const opts={headless:true,args:['--disable-gpu','--disable-background-networking']}
  if(process.env.MD_CHROMIUM)opts.executablePath=process.env.MD_CHROMIUM
  const browser=await chromium.launch(opts)
  const results=[]
  try{
    for(const [width,height,script] of [[1440,1000,true],[390,844,true],[1280,800,false]]){
      const ctx=await browser.newContext({viewport:{width,height},javaScriptEnabled:script,offline:true})
      const page=await ctx.newPage()
      const failures=[]
      page.on('pageerror',e=>failures.push(String(e)))
      page.on('request',r=>{if(!r.url().startsWith('file:'))failures.push(r.url())})
      await page.goto(url.pathToFileURL(guide).href,{waitUntil:'load',timeout:90000})
      assert.equal(await page.locator('.asset').count(),47)
      let v=await page.evaluate(async()=>{
        const imgs=[...document.images]
        imgs.forEach(i=>i.loading='eager')
        await Promise.all(imgs.map(i=>i.decode()))
        return {images:imgs.length,brokenImages:imgs.filter(i=>!i.naturalWidth).length,
                lang:document.documentElement.lang,bodyWidth:document.documentElement.scrollWidth}
      })
      assert.equal(v.lang,'en')
      assert.equal(v.brokenImages,0)
      assert.ok(v.bodyWidth<=width+1,JSON.stringify(v))
      if(script){
        const name=width===390?'Guide-mobile':'Guide-desktop'
        await page.screenshot({path:path.join(output,name+'.jpg'),type:'jpeg',quality:91})
        for(const [i,text] of ['Closing time','Flower shop','Root cellar','Orchard'].entries()){
          const element=page.locator('.swatches a').nth(3-i)
          await element.click()
          assert.equal(await page.locator('#pname').textContent(),text)
          assert.equal(await page.locator('#view').getAttribute('src'),await element.getAttribute('href'))
        }
        const filter=page.locator('#query')
        await filter.fill('cart')
        assert.equal(await page.locator('.asset:visible').count(),2)
        await filter.fill('x-empty-xxxx')
        assert.equal(await page.locator('.asset:visible').count(),0)
        await filter.clear()
        assert.equal(await page.locator('.asset:visible').count(),47)
        const hand=page.locator('#hands')
        await hand.scrollIntoViewIfNeeded()
        assert.equal(await page.locator('img[src="Guide/hands.jpg"]').count(),1)
        assert.equal(await page.locator('img[src="Guide/grip-map.jpg"]').count(),1)
        await hand.evaluate(el=>el.scrollIntoView({block:"start"}))
        await page.screenshot({path:path.join(output,width===390?'Hands-mobile.jpg':'Hands-desktop.jpg'),type:'jpeg',quality:92})
        await page.locator('a[href="#join"]').click()
        assert.ok(page.url().endsWith('#join'))
      }
      assert.deepEqual(failures,[])
      results.push({width,height,script,...v,externalRequests:0,errors:failures})
      await ctx.close()
    }
    fs.writeFileSync(path.join(output,'Offline-guide.json'),JSON.stringify({browser:'Chromium '+browser.version(),checks:results,standPreviews:4,assetCards:47,searchTest:'pass'},null,2))
    console.log('Offline guide verified',results)
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
