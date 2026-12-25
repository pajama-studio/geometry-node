// Test only the authored, offline product in a disposable browser profile.
'use strict';
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {K,W,O,CW_CHROME,BW_TEST_KIT}=process.env,root=BW_TEST_KIT||K,file=path.join(root,'Fleet-Studio.html');
const out=path.join(W,'downloads'),C=path.join(W,'checks'),V=path.join(O,'Verification');
const digest=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
async function test(){
 const report={studio_sha256:digest(file),mode:'file',errors:[],external:[],save:[],viewports:[]};
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({executablePath:CW_CHROME,headless:true,args:['--enable-unsafe-swiftshader','--disable-background-networking']});
 try{
  report.chromium=browser.version();
  const page=await browser.newPage({acceptDownloads:true,viewport:{width:1340,height:918},deviceScaleFactor:1.5});
  page.setDefaultTimeout(18000);
  page.on('pageerror',err=>console.error(err.message)||report.errors.push(err.message));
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
    const spec=JSON.parse(doc.nodes[0].extras.bw_spec);
    const ui=await stateOf();assert.deepEqual({...spec,park:doc.nodes[0].extras.bw_park,depth:doc.nodes[0].extras.bw_depth},ui);
    assert.equal(doc.scenes[0].nodes.length,ui.park?2:1);
    const row={id:name,config:ui,name:download.suggestedFilename(),bytes:b.length,layers:doc.meshes.length,sha256:digest(dest)};
    report.save.push(row);return dest;
  };
  const snap=async name=>{
    await page.waitForTimeout(260);
    await page.screenshot({path:path.join(C,'Studio-'+name+'.png'),fullPage:true});
  };
  const first=await stateOf();await snap('Default');
  await page.locator('#models [data-key="SOUND"]').click();
  await page.locator('#base').selectOption('MID');
  await page.locator('#swatches [data-key="TEAL"]').click();
  await page.locator('#bullbar').check();
  await page.locator('#beacon').uncheck();
  await page.locator('#park').check();
  await page.locator('#depth').press('End');
  await snap('Parking');
  const chosen=await stateOf();
  assert.equal(chosen.depth,390);assert(chosen.park);
  const original=await save('Bay-return');
  await page.locator('#roof').check();
  await snap('Closed');
  const closed=await save('Bay-closed');
  assert.equal(digest(original),digest(closed));
  await page.locator('#roof').uncheck();
  await page.locator('#reset').click();await page.locator('#park').uncheck();
  assert(!(await stateOf()).park);
  await page.locator('#file').setInputFiles(original);
  await page.waitForFunction(()=>el('status').textContent.startsWith('Restored'));
  assert.deepEqual(await stateOf(),chosen);
  const altered=fs.readFileSync(original);altered[altered.length-8]^=1;
  for(const [name,buffer] of [['bad',Buffer.alloc(40)],['foreign',fs.readFileSync(path.join(root,'GLB','Parts','Fleet','Day-Watch.glb'))],['oversize',Buffer.alloc(6000001)],['modified',altered]]){
    await page.locator('#file').setInputFiles({name:name+'.glb',mimeType:'model/gltf-binary',buffer});
    await page.waitForTimeout(250);assert.deepEqual(await stateOf(),chosen);
    assert((await page.locator('#status').textContent()).includes('unchanged'));
  }
  await page.keyboard.press('Meta+z');await page.waitForTimeout(100);assert.notDeepEqual(await stateOf(),chosen);
  await page.keyboard.press('Meta+Shift+z');assert.deepEqual(await stateOf(),chosen);
  report.undo=true;report.redo=true;report.reset=true;report.reopen=true;report.rejected=['short GLB','non-studio model','oversized file','changed buffer'];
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
  report.camera='studio, side, rear, top, keyboard, drag and reset';
  await page.locator('#park').uncheck();await page.locator('#reset').click();
  const opts=await page.evaluate(()=>({keys,colours:Object.keys(data.colours),models:data.models}));
  let step=0;
  for(const frame of opts.keys){
   await page.locator('#models [data-key="'+frame+'"]').click();
   assert.deepEqual(await stateOf(),{...opts.models[frame].preset,park:false,depth:300});
   for(const base of ['SHORT','MID','LONG']){
     await page.locator('#base').selectOption(base);
     const paint=opts.colours[(step+3)%opts.colours.length];
     await page.locator('#swatches [data-key="'+paint+'"]').click();
     for(const [index,k] of ['bullbar','beacon'].entries())await page.locator('#'+k).setChecked(Boolean(step&(1<<index)));
     await save(frame+'-'+base);step++;
   }
   await page.locator('#park').check();
   await page.locator('#depth').press(step%2?'Home':'End');
   await save(frame+'-Bay');
   await page.locator('#park').uncheck();await page.locator('#reset').click();
  }
  assert.equal(step,18);
  for(const [w,h] of [[1440,900],[1024,760],[810,877],[757,1000],[390,844],[320,628]]){
    await page.setViewportSize({width:w,height:h});
    const size=await page.evaluate(()=>({width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,canvas:el('viewport').clientWidth}));
    assert(size.width<=w+1&&size.canvas>230);report.viewports.push({w,h,...size});
    if(w===390)await snap('Phone');
  }
  // All saved combinations use the same generator as the interactive download button.
  report.combinations=await page.evaluate(()=>{
    let count=0,min=1e8,max=0;
    for(const key of keys)for(const base of Object.keys(data.spacings))for(const paint of Object.keys(data.colours))for(let b=0;b<4;b++){
     const spec={...data.models[key].preset,base,paint,bullbar:!!(b&1),beacon:!!(b&2),park:false,depth:300};
     const {doc,binary,raw,triangles}=make(spec);
     function req(cond){if(!cond)throw Error('Invalid '+key+' / '+base+' / '+b)}
     req(JSON.stringify(restore(raw.buffer))===JSON.stringify(spec));
     req(doc.nodes[0].children.length===doc.meshes.length);
     const features=doc.nodes.slice(1).map(n=>n.extras.bw_layer);
     for(const [name,field] of Object.entries(disabled))req(features.includes(name)===spec[field]);
     const choice=data.colours[paint];
     req(doc.materials.some(m=>m.name==='BW | Enamel '+choice.name&&m.extras.bw_pigment===choice.rgb));
     for(const m of doc.materials)if(m.name.startsWith('BW | Stripe '))req(m.extras.bw_pigment===choice.trim);
     req(triangles>5000);
     for(const v of doc.bufferViews)req(v.byteOffset%4===0&&v.byteOffset+v.byteLength<=binary.byteLength);
     for(const a of doc.accessors)req(doc.bufferViews[a.bufferView].byteLength>=a.count*(a.type==='VEC3'?12:2));
     for(const m of doc.meshes)for(const p of m.primitives)req(doc.materials[p.material]&&doc.accessors[p.indices]&&doc.accessors[p.attributes.POSITION]&&doc.accessors[p.attributes.NORMAL]);
     min=Math.min(min,raw.byteLength);max=Math.max(max,raw.byteLength);count++;
    }
    let garage=0;
    for(const key of keys)for(const base of Object.keys(data.spacings))for(const depth of [170,300,390]){
       const v={...data.models[key].preset,base,depth,park:true};
       const {doc,raw}=make(v),restored=restore(raw.buffer);
       if(!restored.park||restored.depth!==depth||doc.scenes[0].nodes.length!==2||doc.nodes[0].translation[2]!==-depth/100)throw Error('Garage');
       garage++;
    }
    return {count,min,max,garage};
  });
  assert.equal(report.combinations.count,576);assert.equal(report.errors.length,0);assert.equal(report.external.length,0);
  const fallback=await browser.newPage();
  await fallback.addInitScript(()=>{HTMLCanvasElement.prototype.getContext=()=>null});
  await fallback.goto(pathToFileURL(file).toString());
  assert(await fallback.locator('#fallback').isVisible());assert(await fallback.locator('#save').isEnabled());
  await fallback.locator('#models [data-key="PATH"]').click();
  assert.equal(await fallback.locator('#name').textContent(),'Footpath');
  const [d]=await Promise.all([fallback.waitForEvent('download'),fallback.locator('#save').click()]);
  await d.saveAs(path.join(out,'Fallback.glb'));
  report.no_webgl_export=fs.statSync(path.join(out,'Fallback.glb')).size;
  fs.writeFileSync(path.join(V,'Fleet-Studio.json'),JSON.stringify(report,null,2));
  console.log('Offline studio',report.chromium,report.combinations.count,'variants',report.save.length,'downloads plus fallback');
 }finally{await browser.close()}
}
test().catch(e=>{console.error(e);process.exitCode=1});

