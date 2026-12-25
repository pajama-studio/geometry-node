// Exercise the extracted viewer with real local clips, controls, file pickers and downloads.
// No accounts or online services are involved. Run in a fresh offline Chromium context.
'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs');
const {join}=require('node:path'),url=require('node:url'),crypto=require('node:crypto'),sharp=require('sharp');
const disk=process.env.TEST_PAIR||process.env.PAIR,work=process.env.DW,qa=process.env.QA,kit=join(process.env.TW,'Readback/Town-at-Work');
const src=join(disk,'Duets'),cache=join(work,'Downloaded'),rolls=Number(process.env.ROLLS||20);
const role=JSON.parse(fs.readFileSync(join(kit,'Catalogue.json'))).roles;
const approved=JSON.parse(fs.readFileSync(join(qa,'Exports.json'))).cases;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const getGLB=n=>join(kit,role[n-1].model);
const active=n=>n<=rolls*5;
const scenes=approved.slice(0,16).map((x,i)=>({...x,id:i})).filter(x=>active(x.left)&&active(x.right));
const opener=join(src,'Duets.html'),base=url.pathToFileURL(opener).href;
const issues=[],warnings=[],network=[],views=[],outputs=[],examples=[],clips=new Set();
fs.mkdirSync(cache,{recursive:true});
function monitor(page){
 page.setDefaultTimeout(25000);
 page.on('pageerror',e=>{issues.push(e.message);console.error(e.message)});
 page.on('console',m=>{if(m.type()==='error')issues.push(m.text().slice(0,230));if(m.type()==='warning')warnings.push(m.text().slice(0,180))});
 page.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))network.push(r.url());if(r.url().endsWith('.mp4'))clips.add(r.url().split('/').at(-1))});
}
const stats=async bytes=>{
 const p=await sharp(bytes).resize(108,86,{fit:'fill'}).removeAlpha().raw().toBuffer();
 const brightness=Array.from(p).reduce((a,b)=>a+b,0)/p.length;
 const dark=[0,0];for(let i=0;i<p.length;i+=3)if(p[i]+p[i+1]+p[i+2]<420)dark[Number(((i/3)%108)>54)]++;
 return {sha:sha(bytes),brightness,dark};
};
async function test(){
 const chrome=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 let phase='start',p;
 const report={engine:chrome.version(),offline:true,webgl:false,clipLimit:rolls,roles:0,views,outputs,examples,issues,warnings,network};
 try{
  const ctx=await chrome.newContext({offline:true,acceptDownloads:true,reducedMotion:'reduce',viewport:{width:1420,height:1112},deviceScaleFactor:1});
  p=await ctx.newPage();monitor(p);
  const q=id=>p.locator('#'+id),click=id=>q(id).click(),txt=id=>q(id).textContent(),val=id=>q(id).inputValue();
  const choose=(id,v)=>q(id).selectOption(String(v));
  const ready=async()=>p.waitForFunction(()=>document.querySelector('#strips').getAttribute('aria-busy')==='false'&&[...document.querySelectorAll('video')].every(v=>v.readyState>=2&&!v.seeking));
  const step=async()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))));
  const done=async()=>p.waitForFunction(()=>!document.querySelector('#save').disabled);
  const snap=async name=>{await step();let file=join(work,name+'.png');await p.screenshot({path:file,fullPage:true});return file};
  const code=async s=>{await q('code').fill(s);await click('use')};
  const pick=async paths=>{await q('files').setInputFiles(paths);await p.waitForFunction(()=>!document.querySelector('#browse').disabled)};
  const rawMotion=async()=>await p.evaluate(()=>[...document.querySelectorAll('video')].map(v=>[v.duration,v.videoWidth,v.videoHeight,Math.floor(v.currentTime*24+.0001)+1,Math.round(-parseFloat(v.style.left)/100)||0,v.currentSrc.split('/').at(-1)]));
  const checkCue=async(a,b,d,f)=>{
    await ready();
    const media=await rawMotion();
    const at=[f,1+((f-1-d+96)%96)];
    for(const [side,n]of [a,b].entries()){
      const strip=String(Math.ceil(n/5)).padStart(2,'0');
      assert.deepEqual(media[side],[4,1920,632,at[side],(n-1)%5,'Shift-'+strip+'.mp4']);
    }
    assert.equal(Number(await val('scrub')),f);
  };
  const layout=async mode=>{
    for(const width of [1520,1260,1112,976,860,810,670,600,425,375,320]){
      await p.setViewportSize({width,height:width>1000?1100:875});
      await p.evaluate(()=>scrollTo(0,0));await step();
      const page=await p.evaluate(()=>{
        const canvas=document.querySelector('#screen').getBoundingClientRect();
        const cut=[...document.querySelectorAll('button,h1,h2,h3,summary,li,#status')].filter(o=>o.clientWidth&&o.scrollWidth>o.clientWidth+1).map(o=>o.id||o.textContent.slice(0,20));
        const clip=document.querySelector('#va').getBoundingClientRect(),right=document.querySelector('#vb').getBoundingClientRect();
        return {overflow:document.documentElement.scrollWidth-innerWidth,cut,aspect:canvas.width/canvas.height,clip:clip.width/canvas.width,right:right.width/canvas.width};
      });
      assert.equal(page.overflow,0,JSON.stringify({width,mode,page}));assert.equal(page.cut.length,0,JSON.stringify({width,mode,page}));
      assert(Math.abs(page.aspect-768/632)<.001,JSON.stringify({width,mode,page}));
      if(mode==='film')assert(Math.abs(page.clip-2.5)<.001&&Math.abs(page.right-2.5)<.001);
      views.push({mode,width,...page});
      if([1520,860,375].includes(width))await snap('duets-'+mode+'-'+width);
    }
    await p.setViewportSize({width:1340,height:1140});await p.evaluate(()=>scrollTo(0,0));
  };
  const save=async(expected=null)=>{
    const down=p.waitForEvent('download');await click('save');const d=await down;let name=d.suggestedFilename();
    assert.match(name,/^Duet-\d{3}-\d{3}-(early|sync|late)\d+-(0|24|48)deg-\d+mm.glb$/);
    const path=join(cache,name);await d.saveAs(path);
    const digest=sha(fs.readFileSync(path));
    if(expected){assert.equal(digest,expected.sha256);assert.equal(name,expected.name)}
    outputs.push({name,sha256:digest,bytes:fs.statSync(path).size});
  };
  phase='start and film staging';
  await p.goto(base);await ready();assert.equal(await txt('title'),'The last bar');
  for(const id of ['a','b'])assert.equal(await q(id).locator('option').count(),100);
  assert(await q('save').isDisabled());assert(await q('model').isDisabled());
  await click('cuea');await checkCue(13,45,32,56);await layout('film');
  await click('cueb');await checkCue(13,45,32,67);
  await click('forward');await checkCue(13,45,32,68);
  await click('back');await checkCue(13,45,32,67);
  await click('swap');await checkCue(45,13,-32,35);await click('swap');await checkCue(13,45,32,67);
  await click('sync');await checkCue(13,45,0,67);await click('match');await checkCue(13,45,21,67);
  await click('earlier');assert.equal(await val('delay'),'20');await click('later');assert.equal(await val('delay'),'21');
  await click('next');await checkCue(7,22,2,1);await click('prev');await checkCue(13,45,32,1);
  await click('back');await checkCue(13,45,32,96);
  await click('forward');await checkCue(13,45,32,1);
  await code('004/004/+40/20/0');assert((await txt('notice')).includes('Try'));assert.equal(await val('a'),'13');
  await code('007/022/-14/48/28');await checkCue(7,22,-14,1);
  assert.equal(await val('angle'),'48');assert.equal(await val('extra'),'28');
  await choose('speed','.5');await click('play');
  await p.waitForFunction(()=>[...document.querySelectorAll('video')].every(v=>v.playbackRate===.5&&!v.paused)&&document.querySelector('#va').currentTime>.3);
  await click('play');await ready();await checkCue(7,22,-14,Number(await val('scrub')));
  await choose('speed','1');
  await choose('scene',0);await ready();
  phase='wrong files';
  await pick([join(kit,role[0].prop)]);assert.match(await txt('status'),/skipped/);assert(await q('save').isDisabled());
  const corrupt=Buffer.from(fs.readFileSync(getGLB(45)));corrupt[corrupt.length-1]^=1;
  await pick([{name:'045-Dancer.glb',mimeType:'model/gltf-binary',buffer:corrupt}]);assert.match(await txt('status'),/skipped/);
  await pick([getGLB(13)]);assert(await q('save').isDisabled());await pick([getGLB(13)]);assert.match(await txt('status'),/already loaded/);
  await pick([getGLB(45)]);await done();await step();
  phase='interactive viewport';
  assert(await q('stage').isVisible(),await txt('status'));assert(await q('films').isEnabled());assert(await q('model').isEnabled());
  report.webgl=true;
  await click('cuea');await layout('stage');
  const frame=async tag=>{
    await step();
    const image=await q('screen').screenshot({path:join(work,'duet-'+tag+'.png')});
    const r=await stats(image);assert(r.brightness>70&&r.brightness<240&&r.dark.reduce((x,y)=>x+y)>65);
    assert.equal(await p.evaluate(()=>document.querySelector('#gl').getContext('webgl2').getError()),0);
    examples.push({tag,...r});return r;
  };
  const original=await frame('reference');assert(original.dark.every(n=>n>20));
  await save(approved[0]);
  await click('skeleton');assert.notEqual(original.sha,(await frame('rig')).sha);
  await choose('focus','1-L');await frame('fingers');await click('skeleton');
  await choose('focus','0-grip');await frame('grip');
  await choose('focus','1-knees');await frame('knees');await choose('focus','0-feet');await frame('feet');
  await choose('focus','1-face');await frame('face');await click('reset');await click('spin');
  assert.notEqual(original.sha,(await frame('back')).sha);await click('reset');
  await choose('speed','.25');await click('play');
  await p.waitForFunction(()=>Number(document.querySelector('#scrub').value)>=59);await click('play');
  assert(Number(await val('scrub'))>56);
  await click('cueb');await click('films');await checkCue(13,45,32,67);await click('model');
  await click('forget');assert(await q('stage').isHidden());assert(await q('save').isDisabled());assert.equal(await val('scrub'),'1');
  await choose('speed','1');
  phase='all 100';
  await pick(role.map(p=>join(kit,p.model)));await done();assert.match(await txt('status'),/100 of 100/);
  report.roles=100;
  await click('films');
  for(const test of scenes){
    phase='scene '+test.title;
    await choose('scene',test.id);await ready();await done();
    assert.equal(await txt('title'),test.title);
    await click('cueb');await checkCue(test.left,test.right,test.delay,((role[test.right-1].frame-1+test.delay+96)%96)+1);
    await click('model');await step();await save(test);
    const example=await frame('scene-'+String(test.id+1).padStart(2,'0'));
    assert(example.dark.every(n=>n>12),JSON.stringify(example));
    await click('films');
    console.log('CUE',test.id+1,test.title);
  }
  phase='individual cast';
  for(const n of Array.from({length:rolls*5},(_,i)=>i+1)){
    const k=n===7?22:7;
    const cue=[n,k,(n*23)%73-36,24*(n%3),n%81];
    await code(cue.join('/'));await ready();await done();
    await click('cuea');await checkCue(n,k,cue[2],role[n-1].frame);
    assert.equal(await txt('linea'),role[n-1].moment);assert.equal(await txt('lineb'),role[k-1].moment);
  }
  phase='navigation';
  await click('return');
  await p.waitForFunction(()=>document.querySelector('#screen')?.getAttribute('aria-busy')==='false');
  assert.equal(await txt('story'),role[rolls*5-1].moment);
  await click('paired');await ready();
  assert.equal(await val('a'),String(rolls*5));assert(await q('save').isDisabled());
  report.clips=[...clips].sort();
  assert.equal(report.clips.length,rolls);
  assert.equal(issues.length,0,JSON.stringify(issues));assert.equal(network.length,0);
  report.passed=true;
  console.log('PASS',views.length,outputs.length,clips.size,issues.length,network.length);
 }catch(e){console.error('FAIL',phase,issues.slice(0,2));if(p)await p.screenshot({path:join(work,'failure.png'),timeout:4000}).catch(()=>{});throw e}
 finally{
  await chrome.close();
  const id=process.env.TEST_PAIR?'Opened':'Original';
  fs.writeFileSync(join(rolls===20?qa:work,'Interface-'+id+'.json'),JSON.stringify(report,null,1));
 }
}
test().catch(e=>{console.error(e);process.exitCode=1})

