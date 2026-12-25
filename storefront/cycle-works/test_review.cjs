'use strict';
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const {chromium}=require('playwright'),assert=require('node:assert/strict');
const {CW_CHROME,W,O}=process.env;
const D=path.join(O,'Listing'),V=path.join(O,'Verification'),file=path.join(D,'Review.html');
async function main(){
  const browser=await chromium.launch({headless:true,executablePath:CW_CHROME,args:['--disable-background-networking']});
  const stats={browser:browser.version(),errors:[],external:[],sizes:[],filters:{}};
  try{
    const page=await browser.newPage({viewport:{width:1400,height:924}});
    page.setDefaultTimeout(7800);
    page.on('pageerror',e=>stats.errors.push(String(e)));
    page.on('console',e=>{if(e.type()==='error')stats.errors.push(e.text())});
    await page.route('**/*',r=>{
      const p=r.request().url();
      if(p.startsWith(pathToFileURL(D).href+'/'))return r.continue();
      stats.external.push(p.split(':')[0]);return r.abort();
    });
    await page.goto(pathToFileURL(file).href);
    assert.equal(await page.locator('html').getAttribute('lang'),'en');
    await page.evaluate(async()=>{
     const imgs=[...document.images].filter(im=>im.hasAttribute('src'));
     for(const im of imgs)im.loading='eager';
     await Promise.all(imgs.map(im=>im.decode()));
    });
    for(const w of [1510,1340,1110,963,900,775,704,625,429,390,360,320]){
      const h=w>750?958:816;
      await page.setViewportSize({width:w,height:h});
      const data=await page.evaluate(()=>({width:document.documentElement.scrollWidth,children:[...document.querySelectorAll('body *')].filter(x=>x.getBoundingClientRect().right>innerWidth+1).map(i=>i.tagName)}));
      assert(data.width<=w+1&&data.children.length===0,[w,JSON.stringify(data)].join(' '));
      stats.sizes.push(w);
      if([1340,390].includes(w)){
        await page.evaluate(()=>document.fonts.ready);
        await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done))));
        await page.waitForTimeout(180);
        await page.screenshot({path:path.join(W,'checks','Store-review-'+w+'.png')});
      }
    }
    await page.setViewportSize({width:1320,height:936});
    const tags=await page.locator('.pills button').allTextContents();
    for(let i=0;i<tags.length;i++){
      const name=tags[i];
      await page.locator('.pills button').nth(i).click();
      const items=page.locator('#gallery button:visible');
      const n=await items.count();assert.equal(n,[30,4,7,7,4,5,3][i]);stats.filters[name]=n;
      await items.first().click();
      assert(await page.locator('dialog').isVisible());
      for(let j=0;j<n;j++){
        const data=await page.locator('#display').evaluate(async im=>{await im.decode();return [im.alt,im.getAttribute('src')]});
        assert.equal(data[0],await items.nth(j).locator('img').getAttribute('alt'));
        assert.equal(await page.locator('#large').getAttribute('href'),data[1]);
        await page.keyboard.press('ArrowRight');
      }
      assert.equal(await page.locator('#position').textContent(),'1 / '+n);
      await page.keyboard.press('ArrowLeft');
      assert.equal(await page.locator('#position').textContent(),n+' / '+n);
      await page.keyboard.press('Escape');
      assert(!await page.locator('dialog').isVisible());
    }
    if(fs.existsSync(path.join(D,'Preview','Wheelhouse-20s.mp4'))){
       const vid=page.locator('video');
       assert.equal(await vid.count(),1);
       stats.playback=await vid.evaluate(async el=>{
          el.muted=true;el.currentTime=6.25;await el.play();
          await new Promise(done=>el.requestVideoFrameCallback(done));
          const first=el.currentTime;
          await new Promise(done=>setTimeout(done,280));const second=el.currentTime;
          el.pause();return [el.videoWidth,el.videoHeight,el.duration,first,second];
       });
       assert.deepEqual(stats.playback.slice(0,3),[1600,900,20]);
       assert(stats.playback[4]>stats.playback[3]);
    }
    assert.deepEqual(stats.errors,[]);assert.deepEqual(stats.external,[]);
    fs.writeFileSync(path.join(V,'Seller-preview.json'),JSON.stringify(stats,null,2)+'\n');
    console.log('Preview passed',stats.sizes.length,'breakpoints,',Object.keys(stats.filters).length,'filters, 30 pictures.',stats.playback||'Still review');
  }finally{await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});

