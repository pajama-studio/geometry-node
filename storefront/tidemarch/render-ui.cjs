const {chromium}=require('playwright'),{pathToFileURL}=require('url'),fs=require('fs'),path=require('path');
const W=process.env.W||'build',K=process.env.AUDIT_ROOT||path.join(process.env.H,'Tidemarch');
const target=path.join(W,'screens');fs.mkdirSync(target,{recursive:true});
const entry=pathToFileURL(path.join(K,'START.html')).href;
(async()=>{
 const opts={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']};
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
 const browser=await chromium.launch(opts);
 try {
  const page=await browser.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce',offline:true});
  page.on('pageerror',e=>console.error('ERROR',e));page.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,250))});
  await page.goto(entry);await page.waitForFunction(()=>!document.querySelector('#export').disabled,null,{timeout:12000});
  for(const [name,width,height,hash] of [['desk',1440,900,'worktable'],['narrow',1050,735,'worktable'],['phone',390,844,'worktable'],['small',320,740,'worktable'],['shelf',1440,900,'parts'],['shelf-phone',390,844,'parts']]){
   await page.setViewportSize({width,height});if(!page.url().endsWith('#'+hash))await page.goto(entry+'#'+hash);
   await page.waitForTimeout(320);
   console.log(name,await page.evaluate(()=>({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight,fallback:!document.querySelector('#fallback').hidden,exportHeight:document.querySelector('#export').getBoundingClientRect().bottom})));
   await page.screenshot({path:path.join(target,name+'.png'),fullPage:hash==='worktable'&&width<500});
  }
  console.log('Chromium',browser.version())
 } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
