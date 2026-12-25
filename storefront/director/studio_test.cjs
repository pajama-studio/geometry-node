// End-to-end test of the single-folder edition. Use a temporary, offline browser profile.
'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict');
const {join,basename}=require('node:path'),url=require('node:url'),fs=require('node:fs'),crypto=require('node:crypto'),sharp=require('sharp');
const env=process.env,work=env.SW,qa=env.SQA,root=env.TRIAL||env.ARENA,kit=join(root,'Town-at-Work');
const entry=url.pathToFileURL(join(root,'START.html')).href,pilot=Number(env.ROLLOUT||20),full=pilot===20&&Number(env.SCENE_COUNT||16)===16;
const available=Number(env.SCENE_COUNT||16);
const cases=JSON.parse(fs.readFileSync(join(env.QA,'Exports.json'))).cases.slice(0,16);
const cast=JSON.parse(fs.readFileSync(join(kit,'Catalogue.json'))).roles;
const lineups=JSON.parse(fs.readFileSync(join(qa,'Stories/Exports.json'))).cases;
assert.equal(lineups.length,50);
const sha=file=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const name=full?(env.TRIAL?'Studio-extracted':'Studio'):'Studio-pilot';
const report={browser:null,entry:sha(join(root,'START.html')),offline:true,extracted:!!env.TRIAL,people:0,cues:0,episodes:0,animatedPairs:0,views:[],movies:[],opened:[],downloads:[],errors:[],warnings:[],external:[]};
const two=i=>String(i).padStart(2,'0'),three=i=>String(i).padStart(3,'0');
function monitor(p){
 p.setDefaultTimeout(18000);
 p.on('pageerror',e=>{report.errors.push(e.message);console.error(e.message)});
 p.on('console',m=>{if(m.type()==='error')report.errors.push(m.text().slice(0,160));if(m.type()==='warning')report.warnings.push(m.text().slice(0,180))});
 p.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))report.external.push(r.url())});
}
async function test(){
 const b=await chromium.launch({headless:true,executablePath:env.MD_CHROMIUM});report.browser=b.version();
 let p,phase='launch';
 try{
  const ctx=await b.newContext({offline:true,reducedMotion:'reduce',viewport:{width:1436,height:990},deviceScaleFactor:1,acceptDownloads:true});
  p=await ctx.newPage();monitor(p);
  const id=k=>p.locator('#'+k),click=k=>id(k).click(),grab=k=>id(k).textContent(),val=k=>id(k).inputValue();
  const choose=(k,v)=>id(k).selectOption(String(v));
  const link=k=>id(k).getAttribute('href');
  const settle=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))));
  const snap=async(label,part)=>{await settle();const path=join(work,'previews',name+'-'+label+'.jpg');if(part)await id(part).screenshot({type:'jpeg',quality:94,path});else await p.screenshot({path,fullPage:true,type:'jpeg',quality:93})};
  const get=async(k,path)=>{
   const event=p.waitForEvent('download');await click(k);const download=await event;
   assert.equal(download.suggestedFilename(),basename(path));
   const file=await download.path();assert.equal(sha(file),sha(path));report.downloads.push(basename(path));
  };
  const silent=async()=>assert(await p.evaluate(()=>Array.from(document.querySelectorAll('video')).every(t=>t.paused)));
  const readyTake=async()=>await p.waitForFunction(()=>{const v=document.querySelector('#take');return !v.hidden&&v.readyState>=2&&!v.seeking&&document.querySelector('#screen').getAttribute('aria-busy')==='false'});
  const studioReady=async()=>{await p.waitForFunction(()=>!document.querySelector('#save').disabled||document.querySelector('#status').classList.contains('warning'));assert(await id('save').isEnabled(),await grab('status'));assert(await id('stage').isVisible());await settle()};
  const main=async()=>{
   await p.goto(entry);await p.waitForFunction(()=>document.querySelector('#projector').readyState>=1);await silent();
   await p.evaluate(async()=>{for(const im of document.images){im.loading='eager';await im.decode()}});
   assert.equal(await id('actor').locator('option').count(),100);assert.equal(await id('actor').locator('optgroup').count(),10);
   assert.equal(await id('duet').locator('option').count(),16);
  };
  const assure=async(sel,dest)=>{
   const href=await link(sel);assert.equal(href,dest);assert(fs.existsSync(join(root,dest.split(/[?#]/)[0])),dest);
  };
  const key=async(r)=>{
   await choose('actor',r.number);const n=r.number;assert.equal(await grab('moment'),r.moment);assert.equal(await grab('story'),r.note);
   const pic=await id('face').evaluate(async im=>{await im.decode();return [im.getAttribute('src'),im.naturalWidth,im.naturalHeight]});assert.deepEqual(pic,['Town-at-Work/'+r.icon,414,657]);
   assert.equal(await grab('number'),three(n)+' · '+r.person+' / '+r.job);
   assert.equal(await grab('kit'),r.kit+' · '+r.team);
   for(const [k,path]of [['solo','In-Motion/Index.html?actor='+n],['partner','Duets/START.html?scene='+(1+lineups.findIndex(t=>t.left===n||t.right===n))],['actorFile','Town-at-Work/'+r.model],['propFile','Town-at-Work/'+r.prop],['teamFile','Town-at-Work/'+r.filename],['actionFile','Town-at-Work/'+r.motion_file]])await assure(k,path);
   assert.equal(await grab('cue'),'Cue · '+r.frame);report.people++;
   if(n>pilot*5)return;
   await click('cue');await readyTake();
   const expected=['In-Motion/Clips/Shift-'+two(1+Math.floor((n-1)/5))+'.mp4',r.frame,(n-1)%5,true,4,1920,632];
   const actual=await p.evaluate(()=>{
     const cl=document.querySelector('#take'),w=document.querySelector('#screen').getBoundingClientRect(),v=cl.getBoundingClientRect();
     return [cl.getAttribute('src'),1+Math.floor(24*cl.currentTime),Math.round((w.left-v.left)/w.width),cl.paused,cl.duration,cl.videoWidth,cl.videoHeight];
   });assert.deepEqual(actual,expected);report.cues++;
   if([1,7,13,45,59,66,79,88,100].includes(n))await snap('actor-'+n,'cast');
   if(n%5===1){
    await click('play');await p.waitForFunction(f=>{const v=document.querySelector('#take');return !v.paused&&v.currentTime>f/24+.04},r.frame);
    await click('play');await silent();
   }
  };
  await main();phase='layouts';
  for(const width of [1680,1440,1292,1111,1081,1080,963,877,866,865,768,688,666,665,640,550,428,391,374,360,320]){
   await p.setViewportSize({width,height:width>950?1000:845});
   await p.evaluate(()=>scrollTo(0,0));await settle();
   const m=await p.evaluate(()=>{
    const gaps=[...document.querySelectorAll('button,label,summary,p:not(.off),h1,h2,h3,a:not(.skip)')].filter(q=>q.clientWidth&&q.scrollWidth>q.clientWidth+1).map(q=>q.id||q.innerText.slice(0,19));
    const v=document.querySelector('#projector').getBoundingClientRect(),s=document.querySelector('#screen').getBoundingClientRect();
    const local=document.querySelector('#startMovie').getBoundingClientRect();
    const cast=document.querySelector('#shot').getBoundingClientRect(),bar=document.querySelector('#frame').getBoundingClientRect();
    return {width:innerWidth,overflow:document.documentElement.scrollWidth-innerWidth,gaps,film:v.width/v.height,portrait:s.width/s.height,diff:Math.max(0,v.bottom-local.top,cast.bottom-bar.top)};
   });
   report.views.push(m);
   assert(!m.overflow&&!m.gaps.length&&Math.abs(m.film-16/9)<.001&&Math.abs(m.portrait-384/632)<.001&&m.diff<.1,JSON.stringify(m));
   if([1440,865,391,320].includes(width))await snap('width-'+width);
  }
  await p.setViewportSize({width:1350,height:970});await p.evaluate(()=>scrollTo(0,0));
  phase='films';
  for(const [i,seconds]of [9,8,80,64].entries()){
   if((i===2&&pilot!==20)||(i===3&&available!==16))continue;
   if(i)await p.locator('[data-film="'+i+'"]').click();
   await p.waitForFunction(s=>document.querySelector('#projector').duration===s,seconds);await silent();
   assert(await id('startMovie').isVisible());assert.equal(await p.locator('.films button[aria-pressed=true]').getAttribute('data-film'),String(i));
   const src=await link('directFilm');assert.equal(await id('projector').getAttribute('src'),src);
   await id('projector').evaluate(v=>v.muted=true);await click('startMovie');
   await p.waitForFunction(()=>{const v=document.querySelector('#projector');return !v.controls&&!v.paused&&v.currentTime>.125});
   assert(await id('startMovie').isHidden());
   await click('toggleMovie');await silent();
   assert.equal(await id('muteMovie').isVisible(),i===0||i===3);
   await id('filmRange').evaluate(t=>{t.value=Number(t.max)/2;t.dispatchEvent(new Event('input',{bubbles:true}))});
   await p.waitForFunction(d=>Math.abs(document.querySelector('#projector').currentTime-d/2)<.03,seconds);
   await click('startMovie');await p.waitForFunction(()=>!document.querySelector('#projector').paused);
   await id('projector').evaluate(v=>v.currentTime=v.duration-.2);
   await p.waitForFunction(()=>document.querySelector('#startMovie').hidden===false);
   report.movies.push({src,seconds,started:true,closed:true});
  }
  await p.locator('[data-film="0"]').click();await click('startMovie');await p.waitForFunction(()=>document.querySelector('#projector').currentTime>.08);
  await click('play');await readyTake();assert(await id('projector').evaluate(v=>v.paused));await click('cue');await readyTake();
  phase='wardrobe links';
  await click('back');assert.equal(await val('actor'),'100');await click('next');assert.equal(await val('actor'),'1');
  for(const r of cast){phase='role '+r.number;await key(r)}
  await get('actorFile',join(kit,cast.at(-1).model));await get('propFile',join(kit,cast.at(-1).prop));
  for(const n of [7,48,83,100].filter(i=>i<=pilot*5)){
   await p.locator('#ideas button[value="'+n+'"]').click();await readyTake();assert.equal(await val('actor'),String(n));assert(await id('take').evaluate(v=>!v.paused));await click('cue');await readyTake();
  }
  phase='duet list';await click('before');assert.equal(await val('duet'),'16');await click('after');assert.equal(await val('duet'),'1');
  for(const [i,r]of cases.entries()){
   phase='pair '+(i+1);await choose('duet',i+1);
   const code=[three(r.left),three(r.right),(r.delay>0?'+':'')+r.delay,r.angle,r.extra].join('/');
   assert.equal(await val('code'),code);assert.equal(await grab('name'),r.title);assert.equal(await grab('dialogue'),r.story);
   const b=(cast[r.right-1].frame-1+r.delay+96)%96+1;
   assert.deepEqual((await grab('times')).match(/\d+/g).map(Number),[cast[r.left-1].frame,b]);
   const uri='Duets/START.html?scene='+(i+1);await assure('shotLink','Duets/Stills/Duet-'+two(i+1)+'.jpg');await assure('rehearse',uri);await assure('pairFile','Duets/'+r.name);
   await assure('audioFile','In-Motion/Sound/Scene-'+two(i+1)+'.wav');
   if(i<available){
    await assure('movieFile','In-Motion/Scenes/Scene-'+two(i+1)+'.mp4');
    await id('sceneFilm').evaluate(v=>v.muted=true);
    const checkMarker=async (letter,f)=>{
      await click('point'+letter);
      await p.waitForFunction(f=>{
        const v=document.querySelector('#sceneFilm');
        return !v.hidden&&!v.seeking&&v.readyState>=2&&v.paused&&Math.floor(v.currentTime*24)+1===f;
      },f);
      assert.equal(await grab('time'),two(f)+' / 96');
      const [x,y,shown]=await p.evaluate(letter=>{
        const t=k=>document.getElementById(k).getBoundingClientRect();
        return [t('tickNow').x+8,t('tick'+letter).x+1.5,t('sceneFilm').height];
      },letter);
      assert(Math.abs(x-y)<.75&&shown>90,[x,y,shown].join(' '));
    };
    assert(await id('startScene').isVisible());
    await click('startScene');
    await p.waitForFunction(()=>{const v=document.querySelector('#sceneFilm');return !v.hidden&&v.currentTime>.09&&!v.paused&&v.duration===4&&v.videoWidth===1120&&v.videoHeight===784});
    await click('sceneToggle');await silent();assert(await id('sceneFilm').evaluate(v=>!v.controls));
    await choose('tempo','.5');assert.equal(await id('sceneFilm').evaluate(v=>v.playbackRate),.5);
    await id('frame').focus();await id('frame').press('Home');await id('frame').press('ArrowRight');
    await p.waitForFunction(()=>document.querySelector('#time').textContent==='02 / 96');
    await id('frame').evaluate(v=>{for(const n of [12,2,93,10,56,1,78,17,95,2]){v.value=n;v.dispatchEvent(new Event('input',{bubbles:true}))}});
    await p.waitForFunction(()=>{const v=document.querySelector('#sceneFilm');return !v.seeking&&Math.floor(v.currentTime*24)===1&&document.querySelector('#time').textContent==='02 / 96'});
    await click('sceneToggle');await p.waitForFunction(()=>document.querySelector('#sceneFilm').currentTime>.11);
    await choose('tempo','1');
    await checkMarker('A',cast[r.left-1].frame);await checkMarker('B',b);
    if([0,2,5,12,15].includes(i))await snap('duet-'+two(i+1),'pairs');
    await click('again');await p.waitForFunction(()=>{const v=document.querySelector('#sceneFilm');return !v.paused&&v.currentTime>.08&&v.currentTime<.95});
    await id('sceneFilm').evaluate(v=>v.currentTime=v.duration-.15);
    await p.waitForFunction(()=>document.querySelector('#sceneFilm').ended&&document.querySelector('#time').textContent==='96 / 96');
    await silent();report.animatedPairs++;
   }
   const shot=await id('shot').evaluate(async img=>{await img.decode();return [img.getAttribute('src'),img.naturalWidth,img.naturalHeight]});
   assert.deepEqual(shot,['Duets/Stills/Duet-'+two(i+1)+'.jpg',1280,896]);report.episodes++;
  }
  await get('pairFile',join(root,'Duets',cases.at(-1).name));
  await p.locator('#help summary').click();await assure('viewAddon','Director/town_duets.py');assert(await id('viewAddon').isVisible());
  // Exercise both code-copy branches without touching the operating system clipboard.
  await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async value=>{globalThis.savedCode=value}}}));
  await click('copy');assert.equal(await p.evaluate(()=>globalThis.savedCode),await val('code'));assert.equal(await grab('copied'),'Timing code copied.');
  await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:null}));
  await click('copy');assert.equal(await id('code').evaluate(q=>q.value.slice(q.selectionStart,q.selectionEnd)),await val('code'));
  phase='paths';
  await click('rehearse');await studioReady();assert.equal(await val('a'),'100');assert.equal(await val('b'),'50');
  report.opened.push('paired scene 16');
  await main();await click('stage');await studioReady();assert.equal(await val('code'),'013/045/+32/24/0');
  await click('match');await click('cueb');assert.equal(await val('scrub'),'56');report.opened.push('scene 01 with aligned cues');
  const actor=full?100:13;
  await main();await choose('actor',actor);await click('solo');await p.waitForFunction(()=>document.querySelector('#film').readyState>=2);
  assert.equal(await grab('title'),cast[actor-1].job);assert.equal(await grab('story'),cast[actor-1].moment);
  await click('paired');await studioReady();assert.equal(await val('a'),String(actor));report.opened.push('solo to duet '+actor);
  await main();await choose('actor',16);await click('partner');await studioReady();assert.equal(await val('a'),'37');assert.equal(await val('b'),'16');assert.equal(await grab('title'),'A spare wheel');report.opened.push('role 16 to a new partner on the left');
  await main();await choose('actor',7);await click('partner');await studioReady();assert.equal(await val('a'),'7');report.opened.push('role 7 to duet');
  await main();await click('fit');await p.waitForFunction(()=>document.querySelector('#count').textContent.includes('100'));assert((await p.title()).includes('fitting room'));report.opened.push('fitting room');
  await main();await click('filmPage');await p.waitForFunction(()=>document.querySelector('#player').duration===9);report.opened.push('film player');
  await main();await click('search');await p.waitForFunction(()=>document.querySelectorAll('#people button').length===100);assert(p.url().endsWith('#directory'));report.opened.push('cast search');
  await p.goto(entry+'?actor=34&scene=3#pairs');assert.equal(await val('actor'),'34');assert.equal(await val('duet'),'3');
  await p.goto(entry+'?actor=0&scene=96#cast');assert.equal(await val('actor'),'1');assert.equal(await val('duet'),'1');
  assert.equal(report.people,100);assert.equal(report.cues,pilot*5);assert.equal(report.episodes,16);assert.equal(report.animatedPairs,available);
  assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);
  fs.writeFileSync(join(full?qa:work,name+'.json'),JSON.stringify(report,null,1));
  console.log('CHECKED',name,report.browser,report.views.length,report.movies.length,report.people,report.cues,report.episodes,report.downloads.length,report.opened.length,report.errors,report.warnings);
 }catch(e){
  console.error({phase,errors:report.errors,off:report.external});
  if(p){await p.screenshot({path:join(work,'previews','failure.jpg')}).catch(()=>{});console.error((await p.locator('body').innerText()).slice(0,350))}
  throw e;
 }finally{await b.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1});
