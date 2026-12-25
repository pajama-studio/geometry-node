const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{product}=require('./arrange.cjs'),{chromium}=require('playwright'),assert=require('node:assert/strict');
async function run(n){
 let {root,job,manifest:m}=product(n);job=process.env.READER||job;
 const browser=await chromium.launch({headless:true});
 let result=[];
 try{
 let tab=await browser.newPage({offline:true});
 let errors=[];tab.on('pageerror',e=>errors.push(e.message));tab.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('External call')});
 await tab.goto(pathToFileURL(path.resolve(job,'Guide.html')).href);
 await tab.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode()}))});
 for(let w of [320,390,768,1366]){
  await tab.setViewportSize({width:w,height:852});
  let r=await tab.evaluate(()=>({w:window.innerWidth,actual:document.documentElement.scrollWidth,bad:[...document.querySelectorAll('td,li,a,img,div.card,p')].filter(x=>x.getBoundingClientRect().right>window.innerWidth+.6).map(e=>e.tagName+e.textContent.slice(0,25)).slice(0,8),empty:[...document.images].filter(x=>!x.naturalWidth).length,pictures:document.images.length,cards:document.querySelectorAll('.card').length}));
  console.log(r.w,r.actual,r.cards,r.pictures,r.empty,r.bad);result.push(r);
  await tab.screenshot({path:'build/shots/UI'+n+'/Guide'+w+'.png'});
  assert(r.w===r.actual&&!r.empty&&!r.bad.length&&m.items.length===r.cards);
 }
 assert.deepEqual(errors,[]);
 fs.writeFileSync(path.join(root,'Verification/Guide.json'),JSON.stringify({widths:result,errors},null,2))
 }finally{await browser.close()}
}
run(+process.argv[2]).catch(e=>{console.error(e);process.exitCode=1})

