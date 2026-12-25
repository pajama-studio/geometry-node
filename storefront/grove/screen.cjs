const path=require('path'),fs=require('fs'),{chromium}=require('playwright'),{pathToFileURL}=require('url')
const {W,H,EXTRACT}=process.env
const options={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']}
if(!fs.existsSync(chromium.executablePath()))options.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const root=EXTRACT||H+'/Grove',url=pathToFileURL(root+'/START.html').href
async function page(b,w=1440,h=900,id='013',ratio=1){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:ratio,reducedMotion:'reduce',offline:true,acceptDownloads:true})
 p.setDefaultTimeout(120000)
 p.on('pageerror',e=>console.log('ERROR',e.message.slice(0,191)))
 p.on('console',e=>{if(e.type()==='error')console.log('ERR',e.text().slice(0,226))})
 await p.goto(url+'#'+id)
 return p
}
const sleep=ms=>new Promise(r=>setTimeout(r,ms))
async function snap(p,file,full=false){
 await sleep(530)
 await p.screenshot({path:W+'/screen/'+file+'.png',fullPage:full})
}
async function ready(p){
 await p.waitForFunction(()=>document.querySelector('#load').hidden&&!document.querySelector('#save').disabled)
 await p.evaluate(()=>document.fonts.ready)
}
async function run(){
 fs.mkdirSync(W+'/screen',{recursive:true})
 const b=await chromium.launch(options)
 try{
  const p=await page(b)
  await snap(p,'main')
  console.log((await p.locator('#load').textContent()).slice(0,160),await p.locator('#load').isHidden())
  await ready(p)
  await snap(p,'main')
  await p.click('#compare')
  await snap(p,'trio')
  const t=await page(b,390,844,'098')
  await ready(t);await snap(t,'mobile',true)
  await t.click('#browse');await snap(t,'mobile-list')
 }finally{await b.close()}
}
module.exports={page,snap,ready,options,url,sleep,chromium}
if(require.main===module)run().catch(e=>{console.error(e);process.exitCode=1})
