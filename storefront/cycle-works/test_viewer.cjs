// Test only the authored, offline product in a disposable browser profile.
'use strict';
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {K,W,O,CW_CHROME,WH_TEST_KIT}=process.env,root=WH_TEST_KIT||K,file=path.join(root,'Cycle-Studio.html');
const out=path.join(W,'downloads'),C=path.join(W,'checks'),V=path.join(O,'Verification');
const digest=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
async function test(){
 const report={studio_sha256:digest(file),mode:'file',errors:[],external:[],save:[],viewports:[]};
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({executablePath:CW_CHROME,headless:true,args:['--enable-unsafe-swiftshader','--disable-background-networking']});
 try{
  report.chromium=browser.version();
  const page=await browser.newPage({acceptDownloads:true,viewport:{width:1340,height:918},deviceScaleFactor:1.5});
  page.setDefaultTimeout(7000);
  page.on('pageerror',err=>report.errors.push(err.message));
  page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text().slice(0,220))});
  await page.route('**/*',r=>{
    if(r.request().url().startsWith('file:')||r.request().url().startsWith('blob:'))return r.continue();
    report.external.push(r.request().url().split(':')[0]);return r.abort();
  });
  await page.goto(pathToFileURL(file).toString());
  await page.waitForFunction(()=>document.querySelector('#layers').textContent!=='—'&&document.querySelector('[data-view="angle"]').getAttribute('aria-pressed')==='true');
  assert(await page.locator('#fallback').isHidden());
  const stateOf=()=>page.evaluate(()=>({...state}));
  const save=async name=>{
    const [download]=await Promise.all([page.waitForEvent('download'),page.locator('#save').click()]);
    assert(!await download.failure());
    const dest=path.join(out,name+'.glb');
    await download.saveAs(dest);
    const b=fs.readFileSync(dest);
    assert.equal(b.readUInt32LE(8),b.length);
    const doc=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)).toString());
    const spec=JSON.parse(doc.nodes[0].extras.wh_spec);
    assert.deepEqual(spec,await stateOf());
    const row={id:name,config:spec,name:download.suggestedFilename(),bytes:b.length,layers:doc.meshes.length,sha256:digest(dest)};
    report.save.push(row);return dest;
  };
  const snap=async name=>{
    await page.waitForTimeout(260);
    await page.screenshot({path:path.join(C,'Studio-'+name+'.png'),fullPage:true});
  };
  const first=await stateOf();await snap('Default');
  await page.locator('#models [data-key="DECK"]').click();
  await page.locator('#carrier').selectOption('LIDS');
  await page.locator('#swatches [data-key="TIDE"]').click();
  await page.locator('#stand').uncheck();
  const chosen=await stateOf();
  const path1=await save('Trial');
  await page.locator('#undo').click();assert.equal((await stateOf()).stand,true);
  await page.locator('#redo').click();assert.deepEqual(await stateOf(),chosen);
  await page.locator('#reset').click();
  assert.equal((await stateOf()).load,'BOX');
  await snap('Deck');
  await page.locator('#file').setInputFiles(path1);
  await page.waitForFunction(()=>document.querySelector('#status').textContent.startsWith('Restored'));
  assert.deepEqual(await stateOf(),chosen);
  await page.locator('#file').setInputFiles({name:'invalid.glb',mimeType:'model/gltf-binary',buffer:Buffer.from('glTF')});
  await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('unchanged'));
  assert.deepEqual(await stateOf(),chosen);
  await page.locator('#file').setInputFiles(path.join(root,'GLB','Parts','Cycles','Day-Bell.glb'));
  await page.waitForTimeout(160);
  assert.deepEqual(await stateOf(),chosen);
  await page.locator('#file').setInputFiles({name:'too-big.glb',mimeType:'model/gltf-binary',buffer:Buffer.alloc(2000001)});
  await page.waitForTimeout(160);assert.deepEqual(await stateOf(),chosen);
  await page.keyboard.press('Meta+z');await page.waitForTimeout(100);assert.notDeepEqual(await stateOf(),chosen);
  await page.keyboard.press('Meta+Shift+z');assert.deepEqual(await stateOf(),chosen);
  report.undo=true;report.redo=true;report.reset=true;report.reopen=true;report.rejected=['short GLB','non-studio model','oversized file'];
  for(const view of ['brake','drive','top','angle']){
    await page.locator('[data-view="'+view+'"]').click();
    await page.waitForFunction(key=>document.querySelector('[data-view="'+key+'"]').getAttribute('aria-pressed')==='true',view);
  }
  await page.locator('#viewport').press('ArrowDown');await page.locator('#viewport').press('+');
  await page.waitForFunction(()=>document.querySelector('[data-view="angle"]').getAttribute('aria-pressed')==='false');
  await page.locator('#viewport').press('Home');
  await page.waitForFunction(()=>document.querySelector('[data-view="angle"]').getAttribute('aria-pressed')==='true');
  const zone=await page.locator('#viewport').boundingBox();
  await page.mouse.move(zone.x+120,zone.y+115);await page.mouse.down();await page.mouse.move(zone.x+205,zone.y+149,{steps:4});await page.mouse.up();
  await page.waitForFunction(()=>document.querySelector('[data-view="angle"]').getAttribute('aria-pressed')==='false');
  await page.locator('#home').click();
  report.camera='studio, drive, reverse, top, keyboard, drag and reset';
  const opts=await page.evaluate(()=>({keys,colours:Object.keys(data.colours),models:data.models}));
  let step=0;
  for(const frame of opts.keys){
   await page.locator('#models [data-key="'+frame+'"]').click();
   if(frame==='DECK'&&step===0)await page.locator('#reset').click();
   assert.deepEqual(await stateOf(),opts.models[frame].preset);
   assert.deepEqual(await page.locator('#carrier option').allTextContents(),Object.values(opts.models[frame].loads));
   for(const load of Object.keys(opts.models[frame].loads)){
     await page.locator('#carrier').selectOption(load);
     const paint=opts.colours[(step+3)%opts.colours.length];
     await page.locator('#swatches [data-key="'+paint+'"]').click();
     for(const [index,k] of ['stand','fenders','bell'].entries())await page.locator('#'+k).setChecked(Boolean(step&(1<<index)));
     await save(frame+'-'+load);step++;
   }
  }
  assert.equal(step,19);
  for(const [w,h] of [[1440,900],[1024,760],[810,877],[757,1000],[390,844],[320,628]]){
    await page.setViewportSize({width:w,height:h});
    const size=await page.evaluate(()=>({width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,canvas:el('viewport').clientWidth}));
    assert(size.width<=w+1&&size.canvas>230);report.viewports.push({w,h,...size});
    if(w===390)await snap('Phone');
  }
  // All saved combinations use the same generator as the interactive download button.
  report.combinations=await page.evaluate(()=>{
    let count=0,min=1e8,max=0;
    for(const key of keys)for(const load of Object.keys(data.models[key].loads))for(const paint of Object.keys(data.colours))for(let b=0;b<8;b++){
     const spec={...data.models[key].preset,load,paint,stand:!!(b&1),fenders:!!(b&2),bell:!!(b&4)};
     const {doc,binary,raw,triangles}=make(spec);
     function req(cond){if(!cond)throw Error('Invalid '+key+' / '+load+' / '+b)}
     req(JSON.stringify(restore(raw.buffer))===JSON.stringify(spec));
     req(doc.nodes[0].children.length===doc.meshes.length);
     const features=doc.nodes.slice(1).map(n=>n.extras.wh_layer);
     for(const [name,field] of Object.entries(disabled))req(features.includes(name)===spec[field]);
     const choice=data.colours[paint];
     req(doc.materials.some(m=>m.name==='WH | Enamel '+choice.name&&m.extras.wh_pigment===choice.rgb));
     for(const m of doc.materials)if(m.name.startsWith('WH | Stripe '))req(m.extras.wh_pigment===choice.trim);
     req(triangles>5000);
     for(const v of doc.bufferViews)req(v.byteOffset%4===0&&v.byteOffset+v.byteLength<=binary.byteLength);
     for(const a of doc.accessors)req(doc.bufferViews[a.bufferView].byteLength>=a.count*(a.type==='VEC3'?12:2));
     for(const m of doc.meshes)for(const p of m.primitives)req(doc.materials[p.material]&&doc.accessors[p.indices]&&doc.accessors[p.attributes.POSITION]&&doc.accessors[p.attributes.NORMAL]);
     min=Math.min(min,raw.byteLength);max=Math.max(max,raw.byteLength);count++;
    }
    return {count,min,max};
  });
  assert.equal(report.combinations.count,1216);assert.equal(report.errors.length,0);assert.equal(report.external.length,0);
  const fallback=await browser.newPage();
  await fallback.addInitScript(()=>{HTMLCanvasElement.prototype.getContext=()=>null});
  await fallback.goto(pathToFileURL(file).toString());
  assert(await fallback.locator('#fallback').isVisible());assert(await fallback.locator('#save').isEnabled());
  await fallback.locator('#models [data-key="PORTER"]').click();
  assert.equal(await fallback.locator('#name').textContent(),'Porter');
  const [d]=await Promise.all([fallback.waitForEvent('download'),fallback.locator('#save').click()]);
  await d.saveAs(path.join(out,'Fallback.glb'));
  report.no_webgl_export=fs.statSync(path.join(out,'Fallback.glb')).size;
  fs.writeFileSync(path.join(V,'Cycle-Studio.json'),JSON.stringify(report,null,2));
  console.log('Offline studio',report.chromium,report.combinations.count,'variants',report.save.length,'downloads plus fallback');
 }finally{await browser.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1});

