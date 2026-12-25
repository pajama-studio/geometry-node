// Test an extracted offline player in a fresh browser. No external requests allowed.
const fs=require('fs'),p=require('path'),url=require('url'),crypto=require('crypto'),assert=require('node:assert/strict'),{chromium}=require('playwright');
const d=process.env.EDIR,w=process.env.EWORK,preview=process.argv.includes('layout');
const root=preview?p.join(d,'One-More-Turn'):p.join(w,'unpacked','One-More-Turn');
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
async function run(){
 const file=p.join(root,'START.html');
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 const external=[],errors=[],layouts=[],shots=[];
 try{
   const ctx=await b.newContext({offline:true,viewport:{width:1440,height:1010},deviceScaleFactor:1}),page=await ctx.newPage();
   page.on('pageerror',e=>errors.push(e.message));
   page.on('request',r=>{if(!r.url().startsWith('file:'))external.push(r.url())});
   page.on('requestfailed',r=>{if(!/\.mp4$/.test(r.url()))errors.push([r.url(),r.failure()?.errorText])});
   await page.goto(url.pathToFileURL(file).href,{waitUntil:'load'});
   const pics=await page.evaluate(async()=>{await Promise.all(Array.from(document.images,q=>q.decode()));return Array.from(document.images,q=>[q.alt,q.naturalWidth,q.naturalHeight])});
   assert.equal(pics.length,4);assert(pics.every(row=>row[0]&&row[1]===1440&&row[2]===810));
   const urls=await page.locator('a').evaluateAll(aa=>aa.map(q=>q.getAttribute('href')).filter(x=>!x.startsWith('#')));
   if(!preview)for(const a of urls)assert(fs.statSync(p.join(root,a)).size>0);
   const m=page.locator('video');
   const frame=async n=>{
     await page.waitForFunction(n=>{
         const v=document.querySelector('video');
         return !v.seeking&&v.readyState>=2&&Math.abs(v.currentTime*24-(n-1+.16))<.03&&document.querySelector('#frame').textContent.startsWith(String(n).padStart(3,'0'))
     },n,{timeout:18000});
     await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
     const state=await m.evaluate(v=>({time:v.currentTime,paused:v.paused,width:v.videoWidth,height:v.videoHeight,seconds:v.duration,speed:v.playbackRate,name:v.currentSrc.split('/').pop()}));
     assert(state.paused&&state.width===1920&&state.height===1080&&Math.abs(state.seconds-9)<.01,JSON.stringify(state));
     shots.push({frame:n,...state});
   }
   if(!preview){
     await page.waitForFunction(()=>document.querySelector('video').readyState>=2);
     await page.locator('#rate').selectOption('0.5');
     for(const angle of ['edit','wide']){
       if(angle==='wide'){await page.locator('[data-angle=wide]').click();await frame(191)}
       for(const n of [19,43,57,85,106,122,145,159,178,191]){
          await page.locator('[data-frame="'+n+'"]').click();await frame(n);
          const now=shots[shots.length-1];assert.equal(now.speed,.5);
          assert.equal(now.name,angle==='wide'?'The-Landing.mp4':'One-More-Turn.mp4');
       }
     }
     await page.locator('#back').click();await frame(190);
     await page.locator('#forward').click();await frame(191);
     await page.locator('[data-angle=edit]').click();await frame(191);
     await page.locator('#rate').selectOption('1');
     await page.locator('#again').click();
     await page.waitForFunction(()=>document.querySelector('#player').currentTime>.257&&!document.querySelector('#player').paused);
     await page.locator('[data-angle=wide]').click();
     await page.waitForFunction(()=>{const v=document.querySelector('video');return v.currentSrc.endsWith('The-Landing.mp4')&&v.currentTime>.50&&!v.paused});
     await m.evaluate(v=>v.pause());await page.locator('[data-frame="145"]').click();await frame(145);
     await page.locator('[data-angle=edit]').click();await frame(145);
     await page.locator('#rate').selectOption('0.25');
     assert.equal(await m.evaluate(v=>v.playbackRate),.25);
     assert.equal(await page.locator('#fallback').isVisible(),false);
   }
   for(const width of [1512,1440,1280,1161,1160,1024,800,768,580,414,360,320]){
     await page.setViewportSize({width,height:width<900?880:992});
     await page.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';window.scrollTo(0,0);return document.fonts.ready});
     const stats=await page.evaluate(()=>{
       const q=document.documentElement;const bad=[];
       for (const el of document.querySelectorAll('a,button,select,h1,h2,h3,p,video,img,td,figcaption,footer,span')){
         const r=el.getBoundingClientRect();
         if(!r.width)continue;
         if(r.width>window.innerWidth||r.left< -1||r.right>window.innerWidth+1||(el.clientWidth>0&&el.scrollWidth>el.clientWidth+2))bad.push([el.tagName,(el.innerText||el.alt||el.id).slice(0,60),Math.round(r.left),Math.round(r.right),el.clientWidth,el.scrollWidth]);
       }
       const rect=document.querySelector('video').getBoundingClientRect();
       return {client:q.clientWidth,width:q.scrollWidth,height:q.scrollHeight,movie_ratio:rect.width/rect.height,bad}
     });
     layouts.push(stats);console.log(width,stats.width,stats.bad.slice(0,4));
     if([1440,414].includes(width))await page.screenshot({path:p.join(w,'proof','Page-'+width+'.png')});
   }
   assert(layouts.every(q=>q.width<=q.client+1&&Math.abs(q.movie_ratio-16/9)<.001&&!q.bad.length));
   assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
   if(!preview){
      const summary={offline:true,engine:b.version(),sha256:hash(file),player_sha256:hash(p.join(root,'Player.js')),local_links:urls.length,external,errors,layouts,shots};
      fs.writeFileSync(p.join(d,'Verification/Offline-player.json'),JSON.stringify(summary,null,2)+'\n');
   }
   console.log('PASS',layouts.length,shots.length);
 }finally{await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
