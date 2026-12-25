const {product,examples,digest}=require('./arrange.cjs'),{pathToFileURL}=require('url'),fs=require('fs'),path=require('path'),PW=require('playwright'),{validateBytes}=require('gltf-validator'),{decode}=require('./merge.cjs'),assert=require('node:assert/strict');
const sharp=require('sharp');
async function main(n,step='smoke'){
 let {root,job,manifest:m}=product(n);if(process.env.READER)job=process.env.READER;
 let qa=path.join(root,'Verification'),out=path.resolve('build/shots/UI'+n),tmp=path.resolve('build/temp/tool'+n);for(let q of [out,tmp])fs.mkdirSync(q,{recursive:true});
 const browser=await PW.chromium.launch({headless:true,args:['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--disable-background-timer-throttling']});
 let report={browser:browser.version(),product:m.name,layouts:[],snapshots:[],problems:[],outbound:[]};
 try{
 const context=await browser.newContext({viewport:{width:1400,height:926},acceptDownloads:true,offline:true});
 const page=await context.newPage();page.setDefaultTimeout(90000);
 page.on('pageerror',e=>{report.problems.push(e.message);console.log('Page error',e.message)});
 page.on('console',e=>{if(e.type()==='error'){report.problems.push(e.text().slice(0,300));console.log('Renderer error',e.text().slice(0,180))}});
 page.on('request',r=>{if(/^https?:/.test(r.url()))report.outbound.push(new URL(r.url()).host)});
 let L=q=>page.locator(q),click=id=>L('#'+id).click(),select=(id,v)=>L('#'+id).selectOption(String(v));
 let ready=async()=>{
  await page.waitForFunction(()=>!document.getElementById('error').hidden||!document.getElementById('download').disabled);
  if(await L('#error').isVisible())throw Error(await L('#error').innerText());
  await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))))
 };
 let set=async(id,value)=>{await L('#'+id).evaluate((el,v)=>{el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}))},value);await ready()};
 let shot=async(name,w=1400,h=926)=>{
  await page.setViewportSize({width:w,height:h});await page.waitForTimeout(225);await page.evaluate(()=>document.fonts.ready);await ready();
  let sizes=await page.evaluate(()=>({page:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,canvas:[document.querySelector('canvas').width,document.querySelector('canvas').height]}));
  report.snapshots.push({name,...sizes,viewport:[w,h]});assert(sizes.page<=w+1,JSON.stringify(sizes));
  await page.screenshot({path:path.join(out,name+'.png'),animations:'disabled',fullPage:true});
  console.log('SHOT',name,sizes.page,sizes.height,sizes.canvas);
 };
 let save=async(btn,target)=>{
  let [file]=await Promise.all([page.waitForEvent('download'),click(btn)]);let p=path.join(tmp,target);
  await file.saveAs(p);return fs.readFileSync(p)
 };
 let exportGLB=async(label,count,active=true)=>{
  await ready();
  let data=await save('download',label+'.glb'),D=decode(data).doc,r=(await validateBytes(data,{maxIssues:120})).issues;
  if(n===6)assert.equal(D.skins.length,count>1?count-1:1);
  let idList=D.nodes.filter(o=>o.extras?.slot&&o.skin==null).map(o=>o.extras.id);
  if(n===1)assert.equal(idList.length,count);
  assert.equal(Boolean(D.animations?.length),active);
  let rec={label,ids:idList,nodes:D.nodes.length,animations:D.animations?.length||0,lights:D.extensions?.KHR_lights_punctual?.lights?.length||0,bytes:data.length,sha256:digest(data),errors:r.numErrors,warnings:r.numWarnings,info:r.numInfos};
  report.layouts.push(rec);console.log('GLB',label,count,rec.bytes,r.numErrors,r.numWarnings,r.numInfos);
  assert(!r.numWarnings&&!r.numErrors,JSON.stringify(r.messages.slice(0,3)));return rec
 };
 await page.goto(pathToFileURL(path.join(job,'START.html')).href);await ready();
 if(await L('#play').innerText()==='Pause')await click('play');
 await set('time',2.5);await shot('01-Editor');
 if(n===1){
  await click('wall');await ready();await shot('02-Wall');
 }
 if(n===6){
   const fb=m.items[0].files[0];
   await click('rig');await set('time',1.671);
   assert((await L('#spot').textContent()).startsWith(fb.joints.length+' joints'));
   await shot('08-Joints');await set('time',2.5);
   let shown=await exportGLB('rig-display',1);assert.equal(shown.sha256,fb.sha256);
   await L('.tile[data-id="81"]').click();await ready();await set('time',2.77);await shot('09-Grasp');
   await click('reset');await ready();assert(await L('#spot').isHidden());await click('play')
 }
 if(step==='smoke')return;
 if(n===10){
  const exercise=async(id)=>{
   await L('.tile[data-id="'+id+'"]').click();await ready();
   assert.equal(await L('#headline').textContent(),m.items[id-1].title)
  };
  assert.equal(m.first,6);await click('rig');await ready();
  assert((await L('#spot').textContent()).startsWith(m.items[5].files[0].joints.length+' joints'));
  await shot('08-Seams',1512,970);await click('rig');
  await exercise(1);assert(await L('#gain').isDisabled());assert(await L('#rig').isHidden());
  await exercise(8);await L('#air button').first().click();await ready();
  assert.equal(await L('#cycle').inputValue(),'12');assert.equal(await L('#gain').inputValue(),'30');
  await set('time',3.32);await shot('09-Sway');await set('gain',10);await set('turn',-180);await set('phase',28);
  const low=await exportGLB('low',1);assert.notEqual(low.sha256,m.items[7].files[0].sha256);
  await click('wall');await ready();
  await set('time',1.775);await shot('10-Row',1520,1060);
  const row=await exportGLB('harbour',3);
  assert.deepEqual(row.ids,[6,8,7]);
  await select('starting',4);await ready();
  assert(await L('#more').isDisabled());
  await L('#places button').nth(2).click();await exercise(9);
  await set('turn',43);await set('delay',-12);await set('gap',10);await set('gain',70);
  await L('[data-level="1"]').click();await ready();
  await click('reverse');await ready();
  let line=await exportGLB('signals',6);assert.deepEqual(line.ids,[6,6,9,6,6,6]);
  await save('save','row.json');
  for(let j=0;j<4;j++){await click('less');await ready()}
  assert(await L('#less').isDisabled());
  await click('more');await ready();await set('gap',140);
  assert.equal((await exportGLB('dupe',3)).ids.length,3);
  await L('#loadfile').setInputFiles(path.join(tmp,'row.json'));await page.waitForTimeout(360);await ready();
  assert.equal((await exportGLB('restored-row',6)).sha256,line.sha256);
  await click('scenes');await ready();
  for(const [i,e] of examples(n).entries()){
   if(i){await select('starting',i);await ready()}
   assert.equal(await L('#headline').textContent(),e.title);
   const original=await exportGLB(e.name,e.ids.length);
   assert.equal(original.sha256,digest(fs.readFileSync(path.join(job,'Examples',e.name+'.glb'))));
   if(i===1){await set('time',1.135);await shot('11-Pier',1500,1020)}
  }
  await set('phase',12);await set('gain',30);await set('cycle',11.5);
  const day=await exportGLB('news-stand',5);
  await exercise(23);assert(await L('#starting').isHidden());
  await click('scenes');await ready();assert.equal((await exportGLB('news-resumed',5)).sha256,day.sha256);
  await click('wall');await ready();await select('starting',1);await ready();await shot('12-Narrow',390,844);
  await page.setViewportSize({width:1400,height:926});await click('reset');await ready();await set('time',2.5)
 }

 if(n===1){
  let ex=examples(1)[1];await select('example',1);await ready();await shot('03-Night-shift',1500,1050);
  let r=await exportGLB('night',12);assert.deepEqual(r.ids,ex.ids);assert.equal(r.sha256,digest(fs.readFileSync(path.join(job,'Examples/'+ex.name+'.glb'))));
  await set('lights',0);await set('active',0);await set('hour',0);
  let dark=await exportGLB('still',12,false);assert.equal(dark.lights,2);assert(await L('#play').isDisabled());
  await select('columns','1');await ready();await select('rows','1');await ready();
  await set('lights',100);await set('active',100);await set('hour',23);
  assert(!(await L('#play').isDisabled()));
  await L('[data-level="2"]').click();let minimal=await exportGLB('one',1);
  await select('columns','2');await ready();await select('rows','2');await ready();await click('shuffle');await ready();
  await L('#slotgrid button').first().click();await L('#search').fill('moon');assert((await L('.tile').count())>0);
  await L('.tile').first().click();await ready();await set('hour',3);
  let one=await exportGLB('custom',4);
  await save('save','custom.json');await click('reset');await ready();
  await L('#loadfile').setInputFiles(path.join(tmp,'custom.json'));await ready();
  let two=await exportGLB('restored',4);assert.equal(one.sha256,two.sha256);
  await L('#loadfile').setInputFiles({name:'invalid.json',mimeType:'application/json',buffer:Buffer.from('{"pack":"other"}')});await page.waitForTimeout(125);
  assert((await L('#status').textContent()).includes('unchanged'));
  await click('single');await ready();await L('.tile[data-id="1"]').click();await ready();await L('[data-level="0"]').click();await ready();
  await set('hour',19);await click('cutaway');await set('time',2.5);await shot('04-Cutaway');
  await click('reset');await ready();await set('time',2.5);
 }
 if(n===9){
  const {pose,labels}=require('./pose9.cjs'),{extract}=require('./fitting9.cjs');
  const tests=report.repair=[];
  const jump=['broken','apart','fixed'];
  const check=async(id,name,expected,animated=false)=>{
   const data=await save(id,name+'.glb'),d=decode(data).doc;
   const r=(await validateBytes(data,{maxIssues:60})).issues;
   assert.equal(r.numErrors+r.numWarnings,0,JSON.stringify(r.messages.slice(0,2)));
   assert.equal(Boolean(d.animations),animated);
   assert.equal(digest(data),digest(expected));
   tests.push({label:name,sha256:digest(data),errors:r.numErrors,warnings:r.numWarnings,animated});
   return d;
  }
  let input=fs.readFileSync(path.join(job,m.items[0].files[0].path));
  assert(await L('#partFile').isDisabled());
  for(let [i,p]of labels.entries()){
   await click(jump[i]);await ready();
   assert.equal(await L('#'+jump[i]).getAttribute('aria-pressed'),'true');
   let copy=fs.readFileSync(path.join(job,'Poses/'+p,m.items[0].files[0].file));
   await check('poseFile','Clock-'+p,copy)
  }
  await click('detailFit');await shot('08-Face',1456,969);
  await click('apart');await ready();await shot('09-Exploded',1456,969);
  const d=await check('oneWay','Clock-repair',pose(input,0,false,3),true);
  assert.equal(d.accessors[d.animations[0].samplers[0].input].max[0],3);
  await select('partSelect','Dial');await ready();await click('detailFit');
  await check('partFile','Clock-dial',extract(pose(input,.5),'Dial'));
  await shot('10-Single',1456,972);await click('clearPart');assert(await L('#partFile').isDisabled());
  await L('.tile[data-id="67"]').click();await ready();
  assert.equal(await L('#partSelect').inputValue(),'');
  await set('cycle',13.5);await set('phase',47);await click('reverse');await ready();
  await L('[data-level="1"]').click();await ready();let mid=fs.readFileSync(path.join(job,m.items[66].files[1].path));
  for(let [i,p]of labels.entries()){
   await click(jump[i]);await ready();
   await check('poseFile','Diver-'+p,pose(mid,i*.25))
  }
  await set('time',1.125);
  await check('poseFile','Diver-custom',pose(mid,.10416667));
  const od=await check('oneWay','Diver-forward',pose(mid,0,false,6.75),true);
  assert.equal(od.accessors[od.animations[0].samplers[0].input].max[0],6.75);
  await select('partSelect','Port');await check('partFile','Diver-port',extract(pose(mid,.5),'Port'));
  await click('reset');await ready();await set('time',2.5);
  await page.setViewportSize({width:1400,height:926})
 }
 if(n===8){
  const line=require('./conveyor.cjs'),cell=i=>L('#beds button[data-slot="'+i+'"]'),pick=i=>L('.tile[data-id="'+i+'"]').click();
  await click('wall');await ready();await set('time',3.24);await shot('03-Pool',1510,1058);
  for(let k=0;k<4;k++){
   await select('pattern',k);await ready();
   const s=line.initial(k),r=await exportGLB('line'+k,s.ids.length+1);
   assert.deepEqual(r.ids,[...s.ids,s.beds.tin]);assert.equal(Number(await L('#time').getAttribute('max')),s.cycle);
  }
  assert(await L('#add').isDisabled());
  await select('pattern',1);await ready();
  assert(await L('#take').isDisabled());await set('time',2.53);await click('follow');await shot('08-Red',1472,1061);
  await click('blue');await ready();await set('time',2.53);await shot('09-Blue',1472,1061);
  let blue=await exportGLB('blue',3);assert.equal(blue.ids.at(-1),'BlueTin');
  await click('fit');await click('add');await ready();await pick(9);await ready();
  await click('move');await ready();assert(await L('#move').isDisabled());
  await set('cycle',4);await click('reverse');await ready();
  const quick=await exportGLB('shuttle',4);assert.deepEqual(quick.ids,[9,8,16,'BlueTin']);
  await click('take');await ready();await cell(1).click();
  for(let id of [18,11,6,25]){await click('add');await ready();await pick(id);await ready()}
  await set('cycle',60);const slow=await exportGLB('long',7);
  assert.deepEqual(slow.ids,[8,16,18,11,6,25,'BlueTin']);
  await save('save','line.json');await click('reset');await ready();
  await L('#loadfile').setInputFiles(path.join(tmp,'line.json'));await page.waitForTimeout(180);await ready();
  let same=await exportGLB('restore-line',7);assert.equal(slow.sha256,same.sha256);
  let bad=JSON.parse(fs.readFileSync(path.join(tmp,'line.json')));bad.beds.tin='Hidden';
  await L('#loadfile').setInputFiles({name:'bad.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(bad))});await page.waitForTimeout(255);
  assert((await L('#status').textContent()).includes('two tins'));
  await L('#loadfile').setInputFiles(path.join(job,'Examples','Bluebird.json'));await page.waitForTimeout(300);await ready();await set('time',3.24);
  assert.equal((await exportGLB('recipe-line',4)).sha256,report.layouts.find(r=>r.label==='line0').sha256);
  await shot('04-My-pool',390,844);await click('single');await ready();await click('wall');await ready();
  await click('reset');await ready();await page.setViewportSize({width:1400,height:926});await set('time',2.5)
 }
 if(n===7){
  let cell=i=>L('#beds button[data-slot="'+i+'"]'),pick=i=>L('.tile[data-id="'+i+'"]').click();
  const table=require('./channel.cjs');
  await click('wall');await ready();await set('time',2.5);await shot('03-Pool',1560,1106);
  for(let k=0;k<4;k++){
   await select('pattern',k);await ready();
   const rec=await exportGLB('canal'+k,table.presets[k].cells.length);
   assert.deepEqual(rec.ids,table.prepare({...table.initial(k),level:0}).map(x=>x.id));
  }
  assert(await L('#add').isDisabled());
  await select('pattern',0);await ready();
  await cell(3).click();await click('turn');await ready();
  assert((await L('#height').innerText()).includes('1.14 → 0.72'));
  assert(await cell(4).isDisabled());
  await pick(16);await page.waitForTimeout(100);assert((await L('#status').innerText()).includes('both banks'));
  await click('add');await ready();await pick(2);await ready();
  await click('take');await ready();await click('take');await ready();await click('take');await ready();
  assert(await L('#take').isDisabled());
  await L('[data-level="1"]').click();await ready();
  for(let t=1;t<6;t++){await click('add');await ready();await pick(1);await ready();if(t===2){await click('turn');await ready()}}
  await set('phase',32);await set('cycle',13.5);await click('reverse');await ready();
  const locks=await exportGLB('staircase',6);
  assert.equal(locks.ids.filter(i=>i===1).length,5);
  await select('pattern',1);await ready();
  await cell(6).click();await pick(13);await ready();await cell(7).click();await pick(18);await ready();
  await cell(11).click();await click('hideBed');await ready();await set('time',1.82);await shot('08-Lock',1550,1092);
  let changed=await exportGLB('altered',4);
  await save('save','canal.json');await click('reset');await ready();
  await L('#loadfile').setInputFiles(path.join(tmp,'canal.json'));await page.waitForTimeout(375);await ready();
  let reopen=await exportGLB('restored',4);assert.equal(changed.sha256,reopen.sha256);
  let bad=JSON.parse(fs.readFileSync(path.join(tmp,'canal.json')));bad.ids[6]=18;
  await L('#loadfile').setInputFiles({name:'bad.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(bad))});await page.waitForTimeout(325);
  assert((await L('#status').textContent()).includes('Check the water'));
  await shot('04-My-pool',390,844);
  await click('single');await ready();await click('wall');await ready();await click('reset');await ready();
  await page.setViewportSize({width:1400,height:926});await set('time',2.5);
 }
 if(n===3||m.levels>0&&fs.existsSync('./station'+n+'.cjs')){
  const table=n===3?require('./tray.cjs'):require('./station'+n+'.cjs');
  const [a,b,c,d,e,f]=table.presets[0].ids;
  await click('wall');await ready();await set('time',2.5);await shot('03-Pool',1560,1106);
  let pool=await exportGLB('pool',7);assert.deepEqual(pool.ids,[a,b,c,d,e,f,'Base']);
  for(let k of [1,2,3]){
   await select('pattern',k);await ready();const m=await exportGLB('preset'+k,7);
   assert.deepEqual(m.ids,table.presets[k].ids.concat('Base'))
  }
  await select('pattern',0);await ready();
  await L('#beds button').nth(1).click();await L('.tile[data-id="3"]').click();await ready();
  if(table.repeat){await select('laps',3);await ready()}
  await set('turn',-178);await set('percent',49);await set('cycle',11.5);await set('phase',46);await click('reverse');await ready();
  await L('#beds button').nth(3).click();await click('hideBed');await ready();
  await L('[data-level="1"]').click();await ready();
  const custom=await exportGLB('pool-altered',6);assert.deepEqual(custom.ids,[a,3,c,e,f,'Base']);
  if(table.repeat){
   const {doc,bin}=decode(fs.readFileSync(path.join(tmp,'pool-altered.glb')));
   let counts=[];
   for(const sm of doc.animations[0].samplers){
    const a=doc.accessors[sm.input],v=doc.bufferViews[a.bufferView],t=new Float32Array(bin.buffer,bin.byteOffset+(v.byteOffset||0),a.count);
    assert(t[0]===0&&t[t.length-1]===11.5);
    assert(t.every((val,j)=>j===0||val>t[j-1]));counts.push(t.length)
   }
   assert(counts.includes(145)&&counts.includes(97)&&counts.includes(49));report.repeats=[...new Set(counts)].sort((a,b)=>a-b)
  }
  await save('save','six.json');await click('reset');await ready();
  await L('#loadfile').setInputFiles(path.join(tmp,'six.json'));await page.waitForTimeout(325);await ready();
  const restored=await exportGLB('six-restored',6);assert.equal(restored.sha256,custom.sha256);
  await shot('04-My-pool',390,844);
  let bad=JSON.parse(fs.readFileSync(path.join(tmp,'six.json')));bad.beds[3].percent=109;
  await L('#loadfile').setInputFiles({name:'unsafe.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(bad))});await page.waitForTimeout(375);
  assert((await L('#status').textContent()).includes('unchanged'));
  if(table.repeat){
   let wrong=JSON.parse(fs.readFileSync(path.join(tmp,'six.json')));wrong.beds[0].repeat=4;
   await L('#loadfile').setInputFiles({name:'out-of-bounds.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(wrong))});await page.waitForTimeout(317);
   assert((await L('#status').textContent()).includes('unchanged'));
  }
  await click('single');await ready();await click('wall');await ready();await click('reset');await ready();
  await page.setViewportSize({width:1400,height:926});await set('time',2.5);
  if(step==='pool')return;
 }
 if(n!==1){
  let original=await exportGLB('original',1);
  assert.equal(original.sha256,m.items[(m.first||1)-1].files[0].sha256);
  await set('cycle',2);await set('phase',47);await click('reverse');await ready();
  let rapid=await exportGLB('reverse',1);
  assert.notEqual(rapid.sha256,original.sha256);
  const checkTiming=(name,duration)=>{
    let {doc,bin}=decode(fs.readFileSync(path.join(tmp,name+'.glb')));
    for(let ch of doc.animations[0].channels){
     let s=doc.animations[0].samplers[ch.sampler],a=doc.accessors[s.output],b=doc.accessors[s.input],v=doc.bufferViews[a.bufferView];
     assert.equal(b.max[0],duration);let pose=doc.nodes[ch.target.node][ch.target.path];
     let values=new Float32Array(bin.buffer,bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),a.count*pose.length);
     for(let j=0;j<pose.length;j++){
       assert(Math.abs(values[j]-pose[j])<1e-6);
       assert(Math.abs(Math.abs(values[j])-Math.abs(values[values.length-pose.length+j]))<1e-6)
     }
    }
  };
  checkTiming('reverse',2);
  await L('.tile[data-id="'+m.items.at(-1).id+'"]').click();await ready();
  if(m.levels>1){await L('[data-level="'+(m.levels-1)+'"]').click();await ready()}
  await set('cycle',18);await set('phase',17);await set('time',.1);await shot('02-Timing');
  let demo=await exportGLB('slow',1);checkTiming('slow',18);
  await save('save','recipe.json');await click('reset');await ready();
  await L('#loadfile').setInputFiles(path.join(tmp,'recipe.json'));await page.waitForTimeout(220);await ready();
  let restored=await exportGLB('restored',1);assert.equal(demo.sha256,restored.sha256);
  let bad=JSON.parse(fs.readFileSync(path.join(tmp,'recipe.json')));bad.phase=992;
  await L('#loadfile').setInputFiles({name:'invalid.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(bad))});await page.waitForTimeout(240);
  assert((await L('#status').textContent()).includes('unchanged'));
  await click('reset');await ready();await set('time',2.5);
 }
 await select('group','0');await L('#search').fill('zzzzzzzz');assert.equal(await L('.tile').count(),0);
 await L('#search').fill('001');assert.equal(await L('.tile').count(),1);
 await L('#search').fill('');await select('group','-1');assert.equal(await L('.tile').count(),m.items.length);
 await select('speed','.5');assert.equal(await L('#play').innerText(),'Play');await click('play');await page.waitForFunction(()=>Number(document.getElementById('time').value)>2.561);const v=Number(await L('#time').inputValue());assert(v>2.561);await click('play');
 await set('time',0);await set('time',2.5);
 let png=await save('saveImage','screen.png');assert.equal((await sharp(png).metadata()).format,'png');
 await shot('05-Phone',390,844);await shot('06-Tablet',840,915);
 await shot('07-Laptop',1280,775);await page.setViewportSize({width:1400,height:926});
 if(step==='full'){
  await page.setViewportSize({width:390,height:844});
  await L('#search').fill('');
  let count=0;
  for(let lv=0;lv<m.levels;lv++){
   if(m.levels>1){await L('[data-level="'+lv+'"]').click();await ready()}
   for(let info of m.items){
    await L('[data-id="'+info.id+'"]').evaluate(x=>x.click());
    await ready();assert.equal(await L('#headline').textContent(),info.title);count++;
    if(count%25===0)console.log('Opened',count)
   }
  }
  report.liveOpened=count
 }
 assert.equal(report.outbound.length,0);assert.equal(report.problems.length,0);
 report.checked=true;
 }finally{
  await browser.close();fs.writeFileSync(path.join(qa,'UI-'+step+'.json'),JSON.stringify(report,null,2))
 }
}
main(+process.argv[2],process.argv[3]).catch(e=>{console.error(e.stack?.slice(0,2200));process.exitCode=1})
