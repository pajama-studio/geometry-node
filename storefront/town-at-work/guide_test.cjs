// Open the extracted, English-only guide with an offline browser and exercise the cast filters.
const p=require('path').join,fs=require('fs'),url=require('url'),assert=require('node:assert/strict'),crypto=require('crypto');
const {chromium}=require('playwright');
const root=process.env.MD_OUT,kit=process.env.UNPACKED||p(root,'Town-at-Work'),out=p(root,'Verification'),ui=p(process.env.MD_WORK,'UI');
fs.mkdirSync(ui,{recursive:true});
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
async function test(){
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 let failures=[],requests=[],issues=[],handOff=[],filters={},views=[];
 try{
 const c=await b.newContext({acceptDownloads:true,offline:true,viewport:{width:1510,height:973}});
 const page=await c.newPage();
 page.on('pageerror',e=>{failures.push(e.message);console.log(e.message)});
 page.on('console',line=>{if(line.type()==='error')failures.push(line.text().slice(0,190))});
 page.on('request',r=>{if(!/^(file:|data:|blob:)/.test(r.url()))requests.push(r.url())});
 page.on('requestfailed',r=>{let label=r.url().split('/').pop(),reason=r.failure()?.errorText;if(['001-Counselor.glb','Duck-Crossing.mp4'].includes(label)&&reason==='net::ERR_ABORTED')handOff.push({label,reason});else issues.push({label,reason})});
 const info=await page.goto(url.pathToFileURL(p(kit,'START.html')).href,{waitUntil:'load'});
 const screen=async name=>{await page.waitForTimeout(140);await page.screenshot({path:p(ui,'Guide-'+name+'.png'),fullPage:false})};
 const count=async n=>{assert.equal(await page.locator('.person:visible').count(),n);return n};
 const sel=s=>page.locator('#'+s);
 await count(100);await screen('Welcome');
 const pixels=await page.evaluate(async()=>{
   const images=[...document.images];
   await Promise.all(images.map(async i=>{i.loading='eager';await i.decode()}));
   return {images:images.length,missing:images.filter(i=>!i.naturalWidth).length,lang:document.documentElement.lang};
 });
 assert.equal(pixels.missing,0);assert.equal(pixels.lang,'en');
 const playback=await page.evaluate(async()=>{
   const v=document.querySelector('video');v.muted=true;await v.play();
   await new Promise(r=>setTimeout(r,480));
   v.pause();return {seconds:v.duration,played:v.currentTime,width:v.videoWidth,height:v.videoHeight};
 });
 assert(playback.played>0&&playback.width===1536&&playback.seconds===8);
 await page.locator('nav [href="#cast"]').click();await screen('Index');
 await sel('search').fill('bent stem');filters.story=await count(1);assert.equal(await page.locator('article:visible h3').innerText(),'Florist');
 await sel('clear').click();await sel('search').fill('Esme');filters.accent=await count(1);
 await sel('clear').click();
 for(let i=1;i<=10;i++){await sel('team').selectOption(String(i));filters['team'+i]=await count(10)}
 await sel('clear').click();
 for(const [k,n]of Object.entries({A:34,B:22,C:27,D:17})){await sel('grip').selectOption(k);filters[k]=await count(n)}
 await sel('team').selectOption('1');await sel('search').fill('aShA');filters.combined=await count(1);
 await sel('search').fill('no-match-expected');filters.none=await count(0);assert(await sel('empty').isVisible());
 await sel('clear').click();await count(100);
 const dl=page.waitForEvent('download');
 await page.locator('article a[download]').first().click();
 const d=await dl;assert.equal(d.suggestedFilename(),'001-Counselor.glb');
 assert.equal(sha(fs.readFileSync(await d.path())),sha(fs.readFileSync(p(kit,'Characters/001-Counselor.glb'))));
 await page.locator('details summary').first().click();
 await page.locator('details summary').nth(1).click();
 await page.locator('details summary').nth(3).click();
 for(const [w,h]of [[1510,936],[1175,805],[964,830],[855,821],[768,995],[414,896],[375,830],[320,695]]){
   await page.setViewportSize({width:w,height:h});await page.evaluate(()=>scrollTo(0,0));
   let m=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth-innerWidth,labels:[...document.querySelectorAll('button,nav a')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.innerText)}));
   views.push({w,h,...m});console.log(w,m);assert(m.overflow<=0);
   if(w===375){await screen('Phone');await page.locator('nav [href="#cast"]').click();await screen('Cards')}
 }
 await page.getByText('Mix a character').first().click();
 await page.waitForFunction(()=>document.querySelector('#count')?.textContent==='8 of 100');
 await page.locator('a[href="../START.html#builder"]').first().evaluate(x=>x.click());
 await page.waitForURL(/START.html#builder/);
 assert.equal(failures.length,0,JSON.stringify(failures));assert.equal(requests.length,0);assert.equal(issues.length,0,JSON.stringify(issues));
 const report={browser:b.version(),sha256:sha(fs.readFileSync(p(kit,'START.html'))),offline:true,download:true,builder:true,pixels,playback,filters,views,requests,failures,issues,handOff};
 fs.writeFileSync(p(out,process.env.UNPACKED?'Unpacked-guide.json':'Guide.json'),JSON.stringify(report,null,1));
 console.log('SUCCESS',pixels,playback)
 }finally{await b.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1})

