// Exercise the complete extracted interactive album in a new offline browser via file URLs.
'use strict';
const {chromium}=require('playwright'),url=require('url'),fs=require('node:fs'),join=require('node:path').join;
const assert=require('node:assert/strict'),sharp=require('sharp'),crypto=require('node:crypto');
const qa=process.env.QA,work=process.env.DW,out=join(work,'Album-downloads');
const kit=join(work,'Unpacked/Town-at-Work-Duets'),urlPath=url.pathToFileURL(join(kit,'START.html')).href;
const info=JSON.parse(fs.readFileSync(join(qa,'Pack.json'))),examples=JSON.parse(fs.readFileSync(join(qa,'Exports.json'))).cases;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const visible=new Set(),errors=[],network=[],consoleNotes=[],layouts=[],models=[],pics=[],review={archive:info.sha256,offline:true,errors,network,consoleNotes,layouts,models,pics};
fs.mkdirSync(out,{recursive:true});
function observe(p){
 p.setDefaultTimeout(15000);
 p.on('pageerror',e=>{errors.push(e.message.slice(0,200));console.log('ERROR',e.message)});
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,170));if(m.type()==='warning')consoleNotes.push(m.text().slice(0,155))});
 p.on('request',r=>{const u=r.url();if(!/^(file:|blob:|data:)/.test(u))network.push(u);let m=u.match(/People\/(\d+).js$/);if(m)visible.add(Number(m[1]))});
}
async function run(){
 const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM});
 let page,phase='loading';
 try{
  const ctx=await b.newContext({offline:true,acceptDownloads:true,viewport:{width:1450,height:1070},deviceScaleFactor:1,reducedMotion:'reduce'});
  const p=page=await ctx.newPage();observe(p);
  const sel=id=>p.locator('#'+id),click=id=>sel(id).click(),txt=id=>sel(id).textContent(),val=id=>sel(id).inputValue(),select=(id,v)=>sel(id).selectOption(String(v));
  const settle=()=>p.evaluate(()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok())))));
  const ready=async()=>{
   await p.waitForFunction(()=>!document.querySelector('#save').disabled||document.querySelector('#status').classList.contains('warning'));
   assert(await sel('stage').isVisible(),await txt('status'));assert(await sel('save').isEnabled());await settle();
  };
  const snap=async(name,fullPage=false)=>{await settle();return await p.screenshot({path:join(work,'album-'+name+'.png'),fullPage})};
  const frame=async name=>{
    await settle();
    const file=join(work,'album-frame-'+name+'.png'),bytes=await sel('screen').screenshot({path:file});
    let {data,info}=await sharp(bytes).resize(100,85,{fit:'fill'}).removeAlpha().raw().toBuffer({resolveWithObject:true});
    let rows=[0,0],total=0;
    for(let j=0;j<data.length;j+=3){if(data[j]+data[j+1]+data[j+2]<490)rows[Number((j/3)%100>=50)]++;total+=data[j]+data[j+1]+data[j+2]}
    const lum=total/data.length;assert(lum>45&&lum<241&&Math.max(...rows)>60,JSON.stringify({name,rows,lum,info}));
    assert.equal(await p.evaluate(()=>document.querySelector('#gl').getContext('webgl2').getError()),0);
    const id=sha(bytes);pics.push({name,sha256:id,dark:rows,mean:lum});return id;
  };
  const change=async row=>{
   const {left,right,delay,angle,extra}=row;
   await sel('code').fill([left,right,delay,angle,extra].join('/'));await click('use');await ready();
   assert.equal(Number(await val('a')),left);assert.equal(Number(await val('b')),right);
   assert.equal(Number(await val('angle')),angle);assert.equal(Number(await val('delay')),delay);assert.equal(Number(await val('extra')),extra);
  };
  const download=async(selector,expected,hash)=>{
   const result=p.waitForEvent('download');await selector.click();
   const d=await result;const filename=d.suggestedFilename();assert.equal(filename,expected);
   let file=join(out,expected);await d.saveAs(file);assert.equal(sha(fs.readFileSync(file)),hash);
   return {filename,sha256:hash,bytes:fs.statSync(file).size};
  };
  review.browser=b.version();
  await p.goto(urlPath,{waitUntil:'load'});await ready();
  assert.deepEqual([...visible].sort((a,b)=>a-b),[13,45]);
  assert.equal(await txt('title'),examples[0].title);
  assert.equal(await sel('a').locator('option').count(),100);assert.equal(await sel('b').locator('option').count(),100);
  assert.equal(await p.locator('button[data-pair]').count(),16);
  assert.equal(await p.evaluate(()=>[...document.querySelectorAll('#scene-grid img')].filter(i=>i.complete&&i.naturalWidth===1280&&i.naturalHeight===896).length),16);
  await click('cuea');assert.equal(await val('scrub'),'56');let initial=await frame('opening');
  console.log('OPEN',initial,await txt('status'));
  phase='sizes';
  for(const width of [1500,1300,1130,977,875,805,742,660,560,440,391,375,320]){
   await p.setViewportSize({width,height:width>1000?1150:860});await p.evaluate(()=>scrollTo(0,0));await settle();
   const m=await p.evaluate(()=>{
     let err=[...document.querySelectorAll('button,p,summary,h2,h3,#status')].filter(s=>s.clientWidth&&s.scrollWidth>s.clientWidth+1).map(s=>s.id||s.innerText.slice(0,30));
     const c=document.querySelector('#gl').getBoundingClientRect();
     return {cut:err,overflow:document.documentElement.scrollWidth-innerWidth,width:innerWidth,aspect:c.width/c.height};
   });
   assert(!m.cut.length&&m.overflow===0&&Math.abs(m.aspect-768/632)<.001,JSON.stringify(m));
   layouts.push(m);if([1500,875,391,320].includes(width))await snap('width-'+width,true);
  }
  await p.setViewportSize({width:1355,height:1130});await p.evaluate(()=>scrollTo(0,0));
  phase='actions';
  await click('cueb');assert.equal(await val('scrub'),'67');
  await click('swap');await ready();assert.equal(await val('scrub'),'35');assert.equal(await val('delay'),'-32');
  await click('swap');await ready();assert.equal(await val('scrub'),'67');await click('sync');await ready();assert.equal(await val('delay'),'0');
  await click('match');await ready();assert.equal(await val('delay'),'21');await click('cuea');assert.equal(await val('scrub'),'56');
  await click('back');assert.equal(await val('scrub'),'55');await click('forward');assert.equal(await val('scrub'),'56');
  await select('speed','.5');await click('play');await p.waitForFunction(()=>Number(document.querySelector('#scrub').value)>60);await click('play');
  await click('spin');await frame('rear');await click('reset');
  await click('skeleton');await frame('rig');
  for(let side=0;side<2;side++)for(const tag of ['grip','L','R','feet','knees','face']){
   await select('focus',side+'-'+tag);await frame('close-'+side+'-'+tag);
  }
  await click('skeleton');await click('reset');
  await select('a',23);await select('b',88);await ready();assert.equal(Number(await val('a')),23);
  assert(await sel('paper').isHidden());await select('angle',48);await select('extra',54);await ready();
  await select('speed','1');await sel('code').fill('9/9/+1/0/0');await click('use');
  assert.match(await txt('notice'),/Try/);
  await click('next');await ready();assert.equal(await val('scene'),'0');await click('prev');await ready();assert.equal(await val('scene'),'15');
  phase='gallery downloads';
  review.blend=await download(p.locator('#direct a'),"Duets.blend",sha(fs.readFileSync(join(kit,'Duets.blend'))));
  review.supplied=await download(p.locator('#scene-grid article').nth(5).locator('a').first(),examples[5].name,examples[5].sha256);
  for(const [i,row] of examples.entries()){
    phase='pair '+i;
    if(i<16){
     await p.locator('button[data-pair="'+i+'"]').click();await ready();
     assert.equal(await txt('title'),row.title);assert.equal(await val('scene'),String(i));
     assert(await sel('paper').isVisible());await click('cueb');
     await frame('duet-'+String(i+1).padStart(2,'0'));
    }else await change(row);
    const item=await download(sel('save'),row.name,row.sha256);models.push(item);
    if((i+1)%10===0)console.log('DOWNLOADED',i+1,visible.size);
  }
  assert.equal(visible.size,100);assert.equal(models.length,66);
  phase='stress';
  await p.evaluate(()=>{
    const s=document.querySelector('#scene');
    for(let k of [1,13,0,15,9,6,4,11,2,7,9,15,12,0]){s.value=k;s.dispatchEvent(new Event('change'))}
  });
  await ready();await download(sel('save'),examples[0].name,examples[0].sha256);assert.equal(await val('scene'),'0');
  assert.deepEqual(errors,[]);assert.deepEqual(network,[]);
  review.checkedPeople=[...visible].sort((a,b)=>a-b);
  review.passed=true;console.log('PASSED',models.length,layouts.length,visible.size,pics.length,errors.length,network.length);
 }catch(e){console.log('FAILED',phase,errors.slice(-3));if(page){console.log('STATE',await page.locator('#status').textContent().catch(()=>'?'));await page.screenshot({path:join(work,'album-failure.png')}).catch(()=>{})}throw e}
 finally{await b.close();fs.writeFileSync(join(qa,'Album-interface.json'),JSON.stringify(review,null,1))}
}
run().catch(e=>{console.error(e);process.exitCode=1})
