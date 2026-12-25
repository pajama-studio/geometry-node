const {chromium}=require('playwright'),fs=require('fs'),join=require('path').join,url=require('url');
const dest=process.env.PAIR,work=process.env.DW,kit=join(process.env.TW,'Readback/Town-at-Work');
const roles=JSON.parse(fs.readFileSync(join(kit,'Catalogue.json'))).roles;
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
try{
 const c=await browser.newContext({offline:true,reducedMotion:'reduce',viewport:{width:1360,height:1180}});
 const p=await c.newPage();
 p.on('console',m=>console.log('console',m.type(),m.text().slice(0,170)));
 p.on('pageerror',e=>console.log(e));
 p.setDefaultTimeout(9000);
 const sel=id=>p.locator('#'+id),click=id=>sel(id).click(),t=id=>sel(id).textContent();
 const snap=async name=>{await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))));await p.screenshot({path:join(work,name+'.png'),fullPage:true})};
 await p.goto(url.pathToFileURL(join(dest,'Duets/Duets.html')).href+'?left=7');
 console.log('duet',await t('title'),await t('status'),await t('cueb'));
 await p.waitForFunction(()=>document.querySelector('#strips').getAttribute('aria-busy')==='false');
 await click('cuea');await snap('film');
 await sel('files').setInputFiles([7,22].map(n=>join(kit,roles[n-1].model)));
 await p.waitForFunction(()=>!document.querySelector('#save').disabled);
 console.log('loaded',await t('status'));
 await snap('3d');
 console.log(await p.evaluate(()=>{const g=document.querySelector('#gl');return [g.width,g.height,g.getContext('webgl2').getError()]}));
 await click('skeleton');await sel('focus').selectOption('1-L');await snap('hands');
 await click('reset');await click('skeleton');await click('forget');
 console.log('reset',await t('status'));
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

