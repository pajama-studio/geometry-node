/* Local-only quality check. Never opens an online page. */
const path=require('path'),fs=require('fs'),assert=require('node:assert/strict'),crypto=require('crypto')
const {chromium}=require('playwright'),{pathToFileURL}=require('url')
const {W,K,UNPACK}=process.env
const options={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']}
if(!fs.existsSync(chromium.executablePath()))options.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const root=UNPACK||K,url=pathToFileURL(root+'/START.html').href,S=W+'/screen',errors=[],external=[]
const sum=q=>crypto.createHash('sha256').update(q).digest('hex')
fs.mkdirSync(S,{recursive:true})
const delay=ms=>new Promise(r=>setTimeout(r,ms))
async function open(b,w=1440,h=946,id='D5',ratio=1,fallback=false){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:ratio,reducedMotion:'reduce',offline:true,acceptDownloads:true})
 p.setDefaultTimeout(35000)
 p.on('pageerror',e=>errors.push(e.message.slice(0,196)))
 p.on('console',e=>{if(e.text().includes('GPU stall due to ReadPixels'))return;if(e.type()==='error'||e.type()==='warning')errors.push(e.text().slice(0,216))})
 p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))external.push(r.url().slice(0,90))})
 if(fallback)await p.addInitScript(()=>window.DecompressionStream=undefined)
 await p.goto(id==='notes'?pathToFileURL(root+'/Guide/Guide.html').href:url+'#'+id)
 return p
}
async function ready(p,k,ok=true){
 await p.waitForFunction(({k,ok})=>{const n=document.querySelector('.stage');return n.dataset.model===k&&n.dataset.state!=='opening'}, {k,ok})
 const status=await p.locator('.stage').getAttribute('data-state')
 if(status!==(ok?'ready':'still'))throw Error('Renderer '+k+' '+status+' / '+await p.locator('#notice').textContent())
}
async function snap(p,name,full=false){
 await p.evaluate(async()=>{await document.fonts.ready;await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))})
 await delay(380)
 await p.screenshot({path:S+'/'+name+'.png',fullPage:full})
}
async function sizes(p){
 return p.evaluate(()=>({size:[innerWidth,innerHeight],overflow:document.documentElement.scrollWidth-innerWidth,measures:[...document.querySelectorAll('#canvaspane,.stage,#grid,.drawer')].map(e=>[e.clientWidth,e.clientHeight,e.scrollHeight,e.scrollWidth]),missing:[...document.querySelectorAll('img')].filter(x=>x.complete&&!x.naturalWidth).length}))
}
async function quick(b){
 for(let [w,h,n,k] of [[1440,949,'Home','D5'],[1320,900,'Relay','041'],[390,844,'Phone','D4'],[320,815,'Small','085'],[960,780,'Nine','001']]){
  const p=await open(b,w,h,k)
  await ready(p,k+'-0')
  if(k==='041')await p.click('#roof')
  console.log(w,JSON.stringify(await sizes(p)))
  await snap(p,n,w<700)
  await p.close()
 }
}
async function main(){
 const b=await chromium.launch(options)
 try{
  const action=process.argv[2]||'quick'
  if(action==='quick')await quick(b)
  if(action==='verify')await verify(b)
  if(action==='all')await all(b)
  if(action==='pictures')await pictures(b)
 }finally{
  await b.close()
  console.log('errors',errors.length,errors.slice(0,3),'external',external)
 }
}
main().catch(e=>{console.error(e);process.exitCode=1})
async function download(p,selector,file){
 const pending=p.waitForEvent('download')
 await p.locator(selector).evaluate(e=>e.click())
 const d=await pending
 assert.equal(d.suggestedFilename(),path.basename(file))
 const got=fs.readFileSync(await d.path())
 assert.equal(sum(got),sum(fs.readFileSync(path.join(root,file))))
 await d.delete()
 return {file,bytes:got.length,sha256:sum(got)}
}
async function all(b){
 const page=await open(b,1011,794,'001')
 page.setDefaultTimeout(120000)
 await ready(page,'001-0')
 const tabs=await page.evaluate(()=>[...window.Longwind.parts,...window.Longwind.displays])
 const chosen=process.env.FEW?tabs.filter(p=>['001','021','041','085','086','098','D4','D5'].includes(p.id)):tabs
 const ui=[],downloads=[]
 for(const r of chosen){
  for(let i=0;i<3;i++){
   const f=r.levels[i],code=r.id+'-'+i
   const go='#'+r.id+(i?'-'+i:'')
   await page.evaluate(hash=>{if(location.hash!==hash)location.hash=hash},go)
   await ready(page,code)
   const current=await page.evaluate(()=>{
    const q=id=>document.getElementById(id)
    return {name:q('name').textContent,path:q('save').getAttribute('href'),level:q('levels').querySelector('[aria-pressed=true]').textContent,roof:!q('roof').hidden,motion:!q('motion').hidden,tris:q('spec').textContent,canvas:!q('webgl').hidden&&q('webgl').width>0}
   })
   assert.equal(current.name,r.name)
   assert.equal(current.path,f.url)
   assert.equal(current.level,f.detail)
   assert.equal(current.roof,r.roofs>0)
   assert.equal(current.motion,r.actions.length>0)
   assert(current.canvas&&current.tris.endsWith(f.triangles.toLocaleString('en-US')+' tris'))
   if(current.roof)await page.evaluate(()=>document.getElementById('roof').click())
   if(current.motion)await page.evaluate(()=>{const e=document.getElementById('time');e.value=81;e.dispatchEvent(new Event('input'))})
   const down=await download(page,'#save',f.url)
   assert.equal(f.bytes,down.bytes)
   assert.equal(f.sha256,down.sha256)
   downloads.push(down)
   if(!i&&['001','D1','D2','D3','D4','D5'].includes(r.id)){
    const native=r.base==='display'?r.file:'Longwind-Library'
    downloads.push(await download(page,'#blend','Blender/'+native+'.blend'))
   }
   ui.push({code,...current})
  }
  if(ui.length%15===0||process.env.FEW)console.log('Viewed',ui.length,'downloads',downloads.length,'errors',errors.length,r.name)
 }
 const out={browser:b.version(),entries:ui.length,downloads,ui,viewerErrors:errors,external}
 fs.writeFileSync(W+(process.env.FEW?'/screen-trial':'/browser-all')+'.json',JSON.stringify(out,null,1))
 await page.close()
 assert.equal(errors.length,0);assert.equal(external.length,0)
}
async function pictures(b){
 for(const [id,name,w,h] of [['D5','Desk',1512,1010],['041','Cutaway',1380,960],['D4','DeskFarm',1480,1022],['D3','RoofScene',1520,1000],['062','Sails',1218,886],['D2','Sheet',1500,1120]]){
  if(process.env.ONE&&name!==process.env.ONE)continue
  const p=await open(b,w,h,id)
  await ready(p,id+'-0')
  if(name==='Cutaway'||name==='RoofScene')await p.click('#roof')
  if(name==='DeskFarm'||name==='Sails')await p.evaluate(()=>{const e=document.getElementById('time');e.value=94;e.dispatchEvent(new Event('input'))})
  if(name==='Sheet')await p.click('#scene')
  await p.mouse.move(1,1)
  await p.evaluate(()=>window.scrollTo(0,0))
  await snap(p,name)
  console.log(name,JSON.stringify(await sizes(p)))
  await p.close()
 }
 assert.equal(errors.length,0);assert.equal(external.length,0)
}
async function verify(b){
 const report={browser:b.version(),viewports:[],notes:[],tests:[],external,errors}
 const check=(name,ok)=>{assert(ok,name);report.tests.push(name)}
 const p=await open(b,1400,960)
 await ready(p,'D5-0')
 for(const [w,h] of [[320,705],[375,807],[390,844],[620,887],[736,870],[815,918],[992,749],[1200,963],[1440,960],[1920,1080]]){
  await p.setViewportSize({width:w,height:h})
  await p.evaluate(()=>document.fonts.ready)
  await delay(130)
  const stat=await sizes(p)
  assert(!stat.overflow&&!stat.missing)
  const cards=await p.evaluate(()=>[...document.querySelectorAll('.part')].every(e=>e.clientHeight+1>=e.scrollHeight&&e.clientWidth+1>=e.scrollWidth)&&document.getElementById('grid').scrollHeight>document.getElementById('grid').clientHeight)
  assert(cards,'part cards '+w)
  report.viewports.push(stat)
 }
 await p.setViewportSize({width:1440,height:960})
 await p.click('#scene')
 check('20 real part cards in the scene sheet',await p.locator('#sheetGrid .part').count()===20)
 await p.click('#sheetGrid [data-id="085"]')
 await ready(p,'085-0')
 check('Roster selection closes the sheet',!(await p.isVisible('#sheet')))
 await p.fill('#search','resin')
 check('Search across stops',await p.locator('#grid .part').count()>=2)
 await p.fill('#search','#041')
 check('Exact ID search',await p.locator('#grid .part').count()===1)
 await p.click('#grid [data-id="041"]')
 await ready(p,'041-0')
 check('Selected stop follows part',await p.locator('#route [aria-current=true]').getAttribute('data-id')==='D3')
 const before=sum(await p.locator('#webgl').screenshot())
 await p.click('#roof')
 await delay(260)
 const after=sum(await p.locator('#webgl').screenshot())
 check('Roof actually changes the picture',before!==after)
 await p.click('#motion')
 await p.waitForFunction(()=>+document.getElementById('time').value>=2)
 await p.click('#motion')
 check('Play and pause',await p.getAttribute('#motion','aria-pressed')==='false')
 await p.evaluate(()=>{const e=document.getElementById('time');e.value=77;e.dispatchEvent(new Event('input'))})
 await p.click('[data-lod="1"]');await ready(p,'041-1')
 check('Roof and time survive a level swap',await p.inputValue('#time')==='77'&&await p.getAttribute('#roof','aria-pressed')==='true')
 await p.click('[data-lod="2"]');await ready(p,'041-2')
 await p.focus('#webgl');const c=sum(await p.locator('#webgl').screenshot())
 await p.keyboard.press('ArrowRight');await delay(210);const e=sum(await p.locator('#webgl').screenshot())
 await p.keyboard.press('Home');await delay(180)
 check('Keyboard orbit and reset',c!==e&&sum(await p.locator('#webgl').screenshot())!==e)
 await p.click('#moving')
 check('Seven animated models',await p.locator('#grid .part').count()===7)
 await p.click('#cut')
 check('Eight lift-off roofs',await p.locator('#grid .part').count()===8)
 await p.click('#all');check('Full list',await p.locator('#grid .part').count()===100)
 await p.fill('#search','zzzzz');await p.click('#grid .empty button')
 check('No-match recovery',await p.locator('#grid .part').count()===100)
 await p.click('#local');check('Local list',await p.locator('#grid .part').count()===20)
 await p.click('#scene');await ready(p,'D3-2')
 check('Return to the correct scene',await p.textContent('#name')==='The Glen')
 await p.evaluate(()=>{for(const id of ['D2','D1','D5','D3','D4'])document.querySelector('#route [data-id="'+id+'"]').click()})
 await ready(p,'D4-2')
 await delay(810)
 check('Last choice wins during a load burst',await p.textContent('#name')==='Barley Farm'&&await p.getAttribute('.stage','data-model')==='D4-2')
 await p.close()
 const m=await open(b,365,815,'001',1,true)
 await ready(m,'001-0',false);await m.click('[data-lod="1"]');await ready(m,'001-1',false)
 check('Still fallback without browser gzip',await m.isVisible('#still')&&!(await m.isVisible('#webgl'))&&(await m.getAttribute('#save','href')).includes('Mid'))
 await m.close()
 const guide=await open(b,1280,960,'notes')
 await guide.evaluate(async()=>{for(const i of document.images)i.loading='eager';await Promise.all([...document.images].map(v=>v.decode()));await document.fonts.ready})
 for(const [w,h] of [[320,700],[390,833],[600,777],[755,997],[835,927],[1024,911],[1280,906],[1830,1024]]){
  await guide.setViewportSize({width:w,height:h})
  const st=await sizes(guide)
  assert(!st.overflow&&!st.missing,'field guide '+w)
  report.notes.push(st)
  if(w===390||w===1280)await snap(guide,'Guide'+w)
 }
 await guide.click('a[href="#track"]')
 await snap(guide,'RailJoints')
 await guide.close()
 check('No external requests',external.length===0)
 check('No viewer console errors',errors.length===0)
 fs.writeFileSync(W+'/browser-verify.json',JSON.stringify(report,null,1))
 console.log(report.tests.length+' checks, '+report.viewports.length+' desk sizes, '+report.notes.length+' guide sizes')
}
