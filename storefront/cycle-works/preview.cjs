// Developer review of author-owned local pages in a clean headless browser.
const {chromium}=require('playwright'), {pathToFileURL}=require('url'), path=require('path');
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CW_CHROME,headless:true,args:['--enable-unsafe-swiftshader','--disable-background-networking']});
try{
 const page=await browser.newPage({viewport:{width:1320,height:906},deviceScaleFactor:1.5});
 page.on('pageerror',e=>console.error('ERROR',e.message));page.on('console',m=>{if(!m.text().includes('ReadPixels'))console.log(m.type(),m.text().slice(0,240))});
 await page.route('**/*',r=>r.request().url().startsWith('file:')?r.continue():r.abort());
 await page.goto(pathToFileURL(path.join(process.env.K,process.argv[2]||'Cycle-Studio.html')).toString());
 async function photo(key){await page.waitForTimeout(375);await page.screenshot({path:path.join(process.env.W,'checks','Window-'+key+'.png'),fullPage:true})}
 await photo('A');
 if(!process.argv[2]){
  await page.getByRole('button',{name:'Deckhand'}).click();
  await photo('B');
  await page.getByRole('button',{name:'Drive'}).click();
  await photo('C');
 }
 await page.setViewportSize({width:375,height:767});
 await photo('Phone');
 console.log(await page.locator('body').evaluate(o=>({width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight})));
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

