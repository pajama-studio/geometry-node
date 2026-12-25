// Compare the nearest pair from the work-action audit in the delivered, offline web player.
const sharp=require('sharp'),fs=require('fs'),url=require('url'),p=require('path').join,assert=require('node:assert/strict'),{chromium}=require('playwright');
const root=p(process.env.TW,'Readback','Town-at-Work'),work=p(process.env.TW,'closest'),dest=p(process.env.TV,'Review'),entries=JSON.parse(fs.readFileSync(p(root,'Catalogue.json'))).roles;
const study=JSON.parse(fs.readFileSync(p(dest,'Gesture-check.json'))),models=study.summary.closest.map(v=>entries[Number(v.substring(0,3))-1]);
fs.mkdirSync(work,{recursive:true});
const times=[1,21,39,54,72,87];
async function run(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 const shots=[],labels=[],errs=[];
 try{
  const page=await(await browser.newContext({offline:true,viewport:{width:1380,height:968},deviceScaleFactor:1})).newPage();
  page.on('request',r=>{if(!/^(file:|data:|blob:)/.test(r.url()))errs.push(r.url())});
  page.on('pageerror',e=>errs.push(e.message));
  const rest=()=>page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve())))));
  await page.goto(url.pathToFileURL(p(root,'Builder/index.html')).href,{waitUntil:'load'});
  await page.waitForFunction(()=>!document.querySelector('#pick').disabled&&document.querySelector('#count').textContent);
  await page.locator('#load').setInputFiles(models.map(q=>p(root,q.model)));
  for(const [row,q] of models.entries()){
    await page.locator('.actor[data-number="'+q.number+'"]').click();
    await rest();await page.locator('#home').click();await page.locator('#moment').click();await rest();
    if(await page.locator('#play').getAttribute('aria-label')==='Pause')await page.locator('#play').click();
    assert.equal(await page.locator('#name').textContent(),q.person);
    await page.locator('#stage > :not(#canvas)').evaluateAll(elements=>elements.forEach(q=>q.style.visibility='hidden'));
    await rest();
    for(const [column,t] of times.entries()){
       await page.locator('#time').fill(String(t));await rest();
       assert.equal(await page.locator('#counter').textContent(),t+' / 96');
       const src=p(work,q.number+'-'+t+'.png');
       await page.locator('#canvas').screenshot({path:src,timeout:40000});
       let img=sharp(src),meta=await img.metadata();
       const w=Math.floor(Math.min(meta.width,meta.height*.889));
       const left=Math.round((meta.width-w)/2);
       const input=await img.extract({left,top:0,width:w,height:meta.height}).resize(296,352,{fit:'contain',background:'#f7f4eb'}).png().toBuffer();
       shots.push({input,left:30+column*308,top:194+row*473});
       console.log('Frame',q.number,t,meta.width,meta.height)
    }
    await page.locator('#stage > :not(#canvas)').evaluateAll(elements=>elements.forEach(q=>q.style.removeProperty('visibility')));
    labels.push('<text x="30" y="'+(165+row*473)+'" font-size="29" font-weight="700">'+q.person+' · '+q.job+'</text><text x="529" y="'+(165+row*473)+'" font-size="24">'+q.note+'</text>');
  }
  assert.deepEqual(errs,[]);
 }finally{await browser.close()}
 const bars='<svg width="1896" height="1102" xmlns="http://www.w3.org/2000/svg"><rect width="1896" height="1102" fill="#f7f4eb"/><g fill="#193d36" font-family="Avenir Next,Helvetica Neue,Arial,sans-serif"><text x="30" y="54" font-size="24" font-weight="700" fill="#903b24" letter-spacing="1.4">TOWN AT WORK    /    TWO WAYS TO CARRY</text><text x="1865" y="54" text-anchor="end" font-size="22" font-weight="600">FITTING ROOM   ·   24 FPS   /   PAJAMA MINIATURES</text><path d="M30 90H1865 M30 574H1865" stroke="#9e9a8e"/>'+labels.join('')+times.map((t,i)=>'<text text-anchor="middle" x="'+(178+308*i)+'" y="1061" font-size="24">Frame '+t+'</text>').join('')+'</g></svg>';
 await sharp(Buffer.from(bars)).composite(shots).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(p(dest,'Two-Ways-to-Carry.jpg'));
}
run().catch(e=>{console.error(e);process.exitCode=1})
