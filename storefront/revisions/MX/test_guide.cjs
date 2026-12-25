// Read a local, offline guide in a clean Chromium profile. No sites or accounts.
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),assert=require('node:assert/strict')
const {chromium}=require('playwright')
const root=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'))
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/market-1.1'))
const draft=process.argv.includes('--draft')
const guide=path.join(work,draft?'web-draft':'extracted','Market-Day','START.html')
const output=draft?path.join(work,'web-draft','Verification'):path.join(root,'Verification')
const capture=['Guide','Planner','Hands','Catalogue']
const names=['Orchard','Root cellar','Flower shop','Closing time','Kitchen garden','Citrus grove','Wild mushrooms','Preserves','Pumpkin patch','Summer berries','Spice trade','Tea merchant']
;(async()=>{
  const opts={headless:true,args:['--disable-gpu','--disable-background-networking']}
  if(process.env.MD_CHROMIUM)opts.executablePath=process.env.MD_CHROMIUM
  const browser=await chromium.launch(opts)
  const results=[]
  try{
    for(const [width,height,script] of [[1440,1000,true],[390,844,true],[768,970,true],[320,700,true],[1280,800,false]]){
      const ctx=await browser.newContext({viewport:{width,height},javaScriptEnabled:script,offline:true})
      const page=await ctx.newPage()
      const failures=[]
      page.on('pageerror',e=>failures.push(String(e)))
      page.on('request',r=>{if(!r.url().startsWith('file:'))failures.push(r.url())})
      await page.goto(url.pathToFileURL(guide).href,{waitUntil:'load',timeout:90000})
      const shot=async(i,anchor)=>{
        if(width!==1440&&width!==390)return
        if(anchor)await page.locator('#'+anchor).evaluate(el=>el.scrollIntoView({block:'start'}))
        await page.screenshot({path:path.join(output,capture[i]+(width===390?'-mobile':'-desktop')+'.jpg'),type:'jpeg',quality:92})
      }
      assert.equal(await page.locator('.asset').count(),256)
      assert.equal(await page.locator('.scene').count(),12)
      assert.equal(await page.locator('.room').count(),9)
      assert.equal(await page.locator('.family').count(),18)
      let v=await page.evaluate(async()=>{
        const imgs=[...document.images]
        imgs.forEach(i=>i.loading='eager')
        await Promise.all(imgs.map(i=>i.decode()))
        const found=Array.from(document.querySelectorAll('.asset,.scene,.room,.panel,.map-controls,.hero,.base'))
            .filter(x=>x.scrollWidth>x.clientWidth+1).map(x=>x.textContent.trim().slice(0,48))
        return {images:imgs.length,brokenImages:imgs.filter(i=>!i.naturalWidth).length,
                lang:document.documentElement.lang,bodyWidth:document.documentElement.scrollWidth,overflows:found}
      })
      assert.equal(v.lang,'en')
      assert.equal(v.brokenImages,0)
      assert.ok(v.bodyWidth<=width+1,JSON.stringify(v))
      assert.deepEqual(v.overflows,[])
      if(script){
        await shot(0)
        const code=()=>page.locator('#towncode').inputValue()
        assert.equal(await code(),'H0-C0-G0-S0')
        await page.locator('#turn-0').click()
        assert.equal(await code(),'H1-C0-G0-S0')
        await page.locator('#choose-1').selectOption('S')
        assert.equal(await code(),'H1-S0-G0-S0')
        await page.locator('#turn-1').click()
        assert.equal(await code(),'H1-S1-G0-S0')
        await page.locator('#turn-2').click()
        await page.locator('#turn-3').click()
        assert.equal(await code(),'H1-S1-G1-S1')
        for(const item of ['C0-C1-C3-C2','G3-C2-C0-S1','H0-C0-G0-S0','C1-S2-G0-H3']){
          await page.locator('[data-plan="'+item+'"]').click()
          assert.equal(await code(),item)
          assert.equal(await page.locator('.tile img').evaluateAll(async imgs=>{
            await Promise.all(imgs.map(i=>i.decode()))
            return imgs.filter(i=>i.naturalWidth).length
          }),4)
        }
        await shot(1,'planner')
        for(const [i,name] of names.entries()){
          const element=page.locator('.swatches a').nth(i)
          await element.click()
          assert.equal(await page.locator('#pname').textContent(),name)
          assert.equal(await page.locator('#view').getAttribute('src'),await element.getAttribute('href'))
        }
        await shot(2,'hands')
        const filter=page.locator('#query')
        const count=()=>page.locator('.asset:visible').count()
        await filter.fill('honey pot')
        assert.equal(await count(),1)
        assert.equal(await page.locator('.asset:visible .take').textContent(),'Honey-pot.glb')
        await filter.fill('006')
        assert.equal(await count(),1)
        await filter.fill('unmatched-test-zz')
        assert.equal(await count(),0)
        assert.equal(await page.locator('#empty').isVisible(),true)
        await page.locator('#clear').click()
        assert.equal(await count(),256)
        const family=page.locator('#family')
        const choices=await family.locator('option').allTextContents()
        for(let j=1;j<choices.length;j++){
          const n=Number(choices[j].split('(').pop().slice(0,-1))
          await family.selectOption({index:j})
          assert.equal(await count(),n,choices[j])
        }
        await family.selectOption('People')
        await filter.fill('barista')
        assert.equal(await count(),1)
        await filter.clear()
        assert.equal(await count(),8)
        await shot(3,'parts')
        await page.locator('#clear').click()
        assert.equal(await count(),256)
        await page.locator('nav a[href="#files"]').click()
        assert.ok(page.url().endsWith('#files'))
      }else{
        assert.equal(await page.locator('.asset:visible').count(),256)
        assert.equal(await page.locator('.swatches .fallback:visible').count(),12)
      }
      assert.deepEqual(failures,[])
      results.push({width,height,script,...v,externalRequests:0,errors:failures})
      console.log('Passed',width,height,script,v.images,'images')
      await ctx.close()
    }
    fs.writeFileSync(path.join(output,'Offline-guide.json'),JSON.stringify({browser:'Chromium '+browser.version(),checks:results,
      standPreviews:12,assetCards:256,families:18,recipes:4,searchTest:'passed'},null,2))
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

