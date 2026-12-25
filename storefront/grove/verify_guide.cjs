const {ready,options,chromium}=require('./screen.cjs')
const fs=require('fs'),assert=require('assert/strict'),{pathToFileURL}=require('url')
const {H,W,EXTRACT}=process.env,root=EXTRACT||H+'/Grove',out=W+'/guide-'+(EXTRACT?'archive':'draft')
const data=JSON.parse(fs.readFileSync(W+'/web.json')),url=pathToFileURL(root+'/Guide/Guide.html').href
fs.mkdirSync(out,{recursive:true})
async function main(){
 const b=await chromium.launch(options),record={browser:b.version(),network:[],fail:[],views:[],destinations:[]}
 try{
  const p=await b.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce',offline:true,acceptDownloads:true})
  p.setDefaultTimeout(150000)
  p.on('request',r=>{if(!/^(file|blob|data):/.test(r.url()))record.network.push(r.url().split('/')[0])})
  p.on('requestfailed',r=>record.fail.push(r.url().split('/').pop()))
  p.on('pageerror',e=>record.fail.push(e.message.slice(0,120)))
  await p.goto(url)
  await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(n=>{n.loading='eager';return n.decode()}))})
  assert.equal(await p.locator('.families a').count(),10)
  for(let [width,height] of [[1440,900],[1176,840],[1001,790],[820,1000],[640,920],[390,844],[320,650]]){
   await p.setViewportSize({width,height})
   const state=await p.evaluate(()=>{
    const sel=s=>document.querySelector(s),rect=q=>q.getBoundingClientRect()
    const media=[...document.images].map(i=>[i.alt,i.naturalWidth,i.naturalHeight,i.width])
    const beyond=[...document.querySelectorAll('main a,main p,main h2,td,li,header a')].filter(t=>rect(t).width&&(rect(t).left< -1||rect(t).right>innerWidth+1)).map(q=>q.textContent.slice(0,22))
    const vis=[...document.querySelectorAll('header a')].filter(t=>rect(t).width)
    return {width:innerWidth,height:innerHeight,overflow:document.documentElement.scrollWidth-innerWidth,body:document.documentElement.scrollHeight,images:media,offScreen:beyond,headerGap:rect(vis[1]).left-rect(vis[0]).right}
   })
   record.views.push(state)
   if([1440,390].includes(width)){
    await p.screenshot({path:out+'/top-'+width+'.png'})
    if(process.env.ENTIRE)await p.screenshot({path:out+'/guide-'+width+'.jpg',quality:72,fullPage:true,timeout:210000})
   }
   assert(state.overflow<=1&&!state.offScreen.length&&state.headerGap>=1,JSON.stringify({...state,images:state.images.length}))
   for(const [,w,h,a]of state.images)assert(w>0&&h>0&&a>0)
  }
  await p.setViewportSize({width:1440,height:900})
  await p.locator('a[href="#native"]').click()
  await p.locator('summary').click()
  assert(await p.locator('details p').first().isVisible())
  await p.locator('a[href="#trees"]').first().click()
  await p.locator('.families a').last().click()
  await ready(p)
  assert((await p.locator('#ref').textContent()).startsWith('091'))
  record.destinations.push('091')
  await p.locator('.mast nav a').first().click()
  await p.locator('.hero .action').click()
  await ready(p)
  assert((await p.locator('#ref').textContent()).startsWith('013'))
  record.destinations.push('013')
  assert(!record.fail.length&&!record.network.length,JSON.stringify([record.fail,record.network]))
  console.log('Guide checks',record.views.length,record.destinations.join('/'),record.views[0].images.length)
 } finally {fs.writeFileSync(out+'/checks.json',JSON.stringify(record,null,2));await b.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1})
