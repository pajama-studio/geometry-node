const {chromium}=require('playwright'),{pathToFileURL}=require('url')
const {strict:assert}=require('assert'),fs=require('fs'),{join}=require('path')
const {BW,POST}=process.env,proof=process.argv[2]==='proof',root=proof?join(BW,'album'):POST
const artifact=join(BW,'proofs')
const album=pathToFileURL(join(root,'Album.html')).href
const {index}=JSON.parse(fs.readFileSync(join(BW,'catalogue.json')))
const num=k=>String(k).padStart(3,'0')
async function run(){
 const browser=await chromium.launch({headless:true,args:['--disable-background-networking','--disable-gpu','--no-first-run','--disable-extensions','--disable-sync']})
 let result={engine:'Chromium '+browser.version(),files:'file: (offline)',sizes:[],decoded:0,errors:[],externalRequests:0,seriesChecked:0}
 try{
  const ctx=await browser.newContext({offline:true,viewport:{width:1440,height:951}})
  const page=await ctx.newPage()
  page.setDefaultTimeout(5000)
  page.on('pageerror',e=>result.errors.push(e.message))
  page.on('request',r=>{if(!/^(file|data):/.test(r.url()))result.externalRequests++})
  page.on('console',m=>{if(m.type()==='error')result.errors.push(m.text())})
  await page.goto(album)
  await page.evaluate(()=>document.fonts.ready)
  async function decode(){
     const dimensions=await page.locator('#hero').evaluate(async img=>{await img.decode();return [img.naturalWidth,img.naturalHeight]})
     if(!proof)assert.deepEqual(dimensions,await page.locator('#master').getAttribute('aria-pressed')==='true'?[684,608]:[512,512])
  }
  async function shot(label){
     await decode()
     await page.screenshot({path:join(artifact,'album-'+label+'.png')})
  }
  await shot('desktop')
  if(result.errors.length)throw Error(result.errors.join(' | '))
  assert.equal(await page.locator('.tile').count(),100)
  assert.equal(await page.locator('.row').count(),10)
  await page.locator('#find').fill('睡衣面团');assert.equal(await page.locator('.tile').count(),1)
  assert.equal(await page.locator('#hero').getAttribute('src'),'060.webp')
  await page.locator('#find').fill('053')
  await page.locator('#master').click();await decode()
  assert.equal(await page.locator('#open').getAttribute('href'),'Masters/053.png')
  await page.locator('#find').fill('NO MATChES XZ')
  assert(await page.locator('#none').isVisible())
  await page.locator('#reset').click()
  await page.locator('#stamp').click()
  await page.locator('#ground').click()
  assert.equal(await page.locator('#ground').getAttribute('aria-pressed'),'true')
  await page.locator('#find').fill('A Robin Calls');await decode()
  assert.equal(await page.locator('#cn').textContent(),'窗外的客人')
  await page.locator('#find').fill('')
  for(let i=1;i<=10;i++){
    await page.locator('#filter').selectOption(String(i))
    assert.equal(await page.locator('.tile').count(),10);result.seriesChecked++
    await page.locator('.tile').first().click()
    await page.locator('#prev').click()
    assert.equal(await page.locator('#hero').getAttribute('src'),num(i*10)+'.webp')
    await page.keyboard.press('ArrowRight')
    assert.equal(await page.locator('#hero').getAttribute('src'),num(i*10-9)+'.webp')
  }
  await page.locator('#filter').selectOption('0')
  await page.locator('#ground').click()
  await page.goto(album+'#053')
  await page.reload()
  await decode()
  assert.equal(await page.locator('#hero').getAttribute('src'),'053.webp')
  await page.evaluate(()=>window.scrollTo(0,0))
  for(const [width,height] of [[1580,1024],[1090,751],[900,675],[820,984],[680,890],[390,844],[360,733],[320,653]]){
    await page.setViewportSize({width,height})
    await page.evaluate(()=>document.fonts.ready)
    const info=await page.evaluate(()=>{
      let screen=document.documentElement.clientWidth
      let outside=[...document.querySelectorAll('button,.primary,h1,.row h2,nav,.series')].filter(x=>x.getBoundingClientRect().right>screen+1||x.getBoundingClientRect().left<-1)
      return {outside:outside.length,overflow:document.documentElement.scrollWidth>screen,heroBottom:Math.round(document.querySelector('.preview').getBoundingClientRect().bottom)}
    })
    result.sizes.push({width,height,...info})
    if(width===390||width===900||width===320)await shot('width-'+width)
    assert.equal(info.outside,0);assert.equal(info.overflow,false)
  }
  await page.setViewportSize({width:390,height:844})
  await page.locator('.tile[data-id="87"]').click()
  await decode()
  assert.equal(await page.locator('#en').textContent(),index[86].titleEn)
  assert(await page.locator('#hero').evaluate(n=>n.getBoundingClientRect().top>=0 && n.getBoundingClientRect().bottom<=innerHeight))
  await page.locator('#master').click()
  await shot('mobile-scene')
  await page.locator('#stamp').click()
  if(!proof){
    const valid=await page.evaluate(async ()=>{
      const rows=JSON.parse(document.getElementById('data').textContent).index,visited=[]
      for(const entry of rows){
        const n=String(entry.id).padStart(3,'0')
        for(let clean of [false,true]){
          const asset=new Image();asset.src=clean?'Masters/'+n+'.png':n+'.webp'
          await asset.decode()
          if(asset.naturalWidth!==(clean?684:512)||asset.naturalHeight!==(clean?608:512))throw Error('Wrong decode at '+asset.src)
          visited.push(asset.src)
        }
      }
      return new Set(visited).size
    })
    assert.equal(valid,200);result.decoded=valid
  }
  assert.equal(result.externalRequests,0);assert.equal(result.errors.length,0)
  console.log(JSON.stringify(result))
  if(!proof)fs.writeFileSync(join(BW,'browser-check.json'),JSON.stringify(result,null,2)+'\n')
 }catch(e){console.error(JSON.stringify(result));throw e}
 finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
