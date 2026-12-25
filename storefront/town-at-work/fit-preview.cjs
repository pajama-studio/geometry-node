const fs=require('fs'),path=require('path'),url=require('url'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const kit=path.join(process.env.MD_OUT,'Town-at-Work'),dst=path.join(process.env.MD_WORK,'UI');
fs.mkdirSync(dst,{recursive:true});
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 try{
 const context=await browser.newContext({acceptDownloads:true,viewport:{width:1440,height:938},deviceScaleFactor:1,offline:true});
 const p=await context.newPage();p.setDefaultTimeout(12000);
 p.on('console',line=>console.log(line.type(),line.text().slice(0,198)));
 p.on('pageerror',e=>console.log('error',e.message));
 await p.goto(url.pathToFileURL(path.join(kit,'Builder/index.html')).href);
 const step=async name=>{await p.waitForTimeout(530);console.log(await p.locator('#count').textContent(),await p.locator('#warning').textContent(),await p.locator('#loadnote').textContent());await p.screenshot({path:path.join(dst,name+'.png'),fullPage:true})};
 await step('default');
 if(await p.locator('#export').isDisabled())return;
 await p.click('#rig');await p.selectOption('#subject','hands');await step('hands');
 await p.selectOption('#subject','knees');await p.selectOption('#angle','1.5708');await step('knees');
 await p.click('#home');await p.click('#rig');await p.click('.actor[data-number="21"]');await step('florist');
 await p.setViewportSize({width:390,height:854});await step('mobile')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

