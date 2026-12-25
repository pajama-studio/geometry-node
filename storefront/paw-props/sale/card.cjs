const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
const {chromium}=require("playwright")
;(async()=>{
const b=await chromium.launch({headless:true,args:['--disable-background-networking','--disable-component-update','--disable-gpu','--disable-sync','--no-first-run']})
try{
 const page=await b.newPage({viewport:{width:1440,height:1010},deviceScaleFactor:1,offline:true,reducedMotion:"reduce"})
 await page.goto(pathToFileURL(path.join(fs.readFileSync('build/shops/unpack.txt','utf8').trim(),'START.html')).href)
 await page.locator('#p8').click()
 await page.locator('#photo').waitFor({state:'visible'})
 await page.locator('#photo').evaluate(im=>im.decode())
 if(!(await page.locator('#photo').getAttribute('src')).includes('008-FishLatch'))throw Error("wrong item")
 await page.waitForFunction(()=>document.fonts.status==='loaded')
 await page.locator('dialog[open]').screenshot({path:'build/shops/catalogue/Herring.png',timeout:3000})
}finally{await b.close()}
})()
