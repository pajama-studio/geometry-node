const {chromium}=require('playwright'),assert=require('assert'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),sharp=require('sharp');
const H=process.env.H,output=path.join(H,'Verification','Listing-review');fs.mkdirSync(output,{recursive:true});
(async()=>{
 const cfg={headless:true};
 if(!fs.existsSync(chromium.executablePath()))cfg.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
 const b=await chromium.launch(cfg);
 try{
 const p=await b.newPage({offline:true,viewport:{width:1412,height:950}});
 const report={widths:[],media:[],errors:[]};
 p.on('pageerror',e=>report.errors.push(String(e)));
 p.on('requestfailed',r=>{if(!r.url().includes('.mp4'))report.errors.push(path.basename(r.url()))});
 await p.goto(pathToFileURL(path.join(H,'Listing/Shop-preview.html')).href);
 for(let i=0;i<2;i++){
  const name=['itch','gumroad'][i];
  await p.locator('nav button').nth(i).click();
  await p.waitForFunction(()=>document.querySelector('article:not([hidden]) .lead img')?.naturalWidth>0);
  for(const width of [1412,390,320]){
   await p.setViewportSize({width,height:930});
   const s=await p.evaluate(()=>document.documentElement.scrollWidth);
   report.widths.push([name,width,s]);assert.equal(s,width);await p.screenshot({path:path.join(output,name+'-'+width+'.png')})
  }
  await p.setViewportSize({width:1412,height:930});
  const files=await p.locator('article:visible .gallery-nav button').count();
  for(let j=0;j<files;j++){
   const q=p.locator('article:visible .gallery-nav button').nth(j);
   await q.click();
   const item=await q.getAttribute('data-file');
   if(item.endsWith('mp4')){
    const d=await p.locator('article:visible video').getAttribute('src');assert(d.endsWith('19-Tread.mp4'))
   }else await p.waitForFunction(()=>document.querySelector('article:not([hidden]) .lead img').naturalWidth>0);
   report.media.push(item)
  }
 }
 assert(!report.errors.length);
 fs.writeFileSync(path.join(output,'checks.json'),JSON.stringify(report,null,2));
 console.log('Seller preview',report.widths.length,report.media.length);
 for(let n of ['itch','gumroad'])await sharp(path.join(output,n+'-1412.png')).resize({width:690}).png().toFile(path.join(process.env.W,'seller-'+n+'.png'));
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
