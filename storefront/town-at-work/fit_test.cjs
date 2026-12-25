// Launch only a local, offline temporary browser. Use real file selection and download paths.
const path=require('path'),fs=require('fs'),url=require('url'),crypto=require('crypto'),assert=require('node:assert/strict');
const {chromium}=require('playwright'),p=path.join;
const root=process.env.MD_OUT,work=process.env.MD_WORK,kit=process.env.UNPACKED||p(root,'Town-at-Work'),dir=p(kit,'Builder');
let profiles=[],files={},requests=[],failures=[],warnings=[],photo=p(work,'UI'),dst=p(work,'clicks');
for(const folder of [photo,dst])fs.mkdirSync(folder,{recursive:true});
const index=JSON.parse(fs.readFileSync(p(kit,'Catalogue.json'))),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
async function test(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 try{
   const context=await browser.newContext({acceptDownloads:true,viewport:{width:1496,height:970},deviceScaleFactor:1,offline:true});
   const page=await context.newPage();
   page.setDefaultTimeout(30000);
   page.on('console',l=>{if(l.type()==='error')failures.push(l.text().slice(0,180));if(l.type()==='warning')warnings.push(l.text().slice(0,170))});
   page.on('pageerror',e=>{failures.push(e.message);console.log('PAGE',e.message)});
   page.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))requests.push(r.url())});
   page.on('requestfailed',r=>{if(!r.url().includes('.jpg'))failures.push(r.url().slice(-70))});
   const sel=id=>page.locator('#'+id),val=id=>sel(id).textContent(),click=id=>sel(id).click(),set=(id,v)=>sel(id).selectOption(String(v));
   const ready=()=>page.waitForFunction(()=>!document.querySelector('#pick').disabled&&document.querySelector('#count').textContent.length>0);
   const rest=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))));
   async function image(name){
     await rest();await page.screenshot({path:p(photo,name+'.png'),fullPage:true,timeout:40000});
     assert.equal(await val('warning'),'');console.log('View',name);
   }
   async function choose(n){await page.locator('.actor[data-number="'+n+'"]').click();await rest()}
   async function seek(n){await sel('time').fill(String(n));await rest()}
   async function download(name,recipe){
     const done=page.waitForEvent('download');await click('export');const item=await done;
     const file=p(dst,name+'.glb');await item.saveAs(file);
     const blob=fs.readFileSync(file),j=JSON.parse(blob.subarray(20,20+blob.readUInt32LE(12)).toString('utf8'));
     const extra=j.nodes[j.scenes[0].nodes[0]].extras;
     assert.equal(j.animations.length,2);assert.equal(j.skins[0].joints.length,57);
     const triangles=j.meshes.reduce((total,m)=>total+m.primitives.reduce((v,g)=>v+j.accessors[g.indices].count/3,0),0);
     if(recipe.length===1){assert.equal(sha(blob),index.roles[recipe[0]-1].sha256);return}
     assert.deepEqual(extra.tw_recipe.split('/').map(Number),recipe.map(n=>Math.max(0,n)));
     assert.equal(extra.tw_person,index.roles[recipe[1]-1].person);
     assert.equal(item.suggestedFilename(),'Town-'+recipe.map(i=>('00'+Math.max(0,i)).slice(-3)).join('-')+'.glb');
     files[name]={recipe,sha256:sha(blob),triangles};
   }
   async function mix(name,recipe){
     await choose(recipe[0]);const names=['face','hair','coat','lower','tool'];
     for(const [j,f]of names.entries())await set(f,recipe[j+1]===recipe[0]?0:recipe[j+1]);
     await rest();await download(name,recipe)
   }
   await page.goto(url.pathToFileURL(p(dir,'index.html')).href,{waitUntil:'load'});await ready();
   assert.equal(await val('count'),'8 of 100');assert.equal(await val('name'),'Pia');
   assert(await sel('export').isEnabled());assert(await sel('warning').isHidden());
   await image('Eight');await download('Unchanged',[11]);
   await mix('Starter',[11,6,73,1,21,28]);await image('Starter');
   await click('restore');assert.equal(await sel('tool').inputValue(),'0');
   await click('mix');assert((await sel('coat').inputValue())!=='0');
   await click('reset');assert.equal(await sel('coat').inputValue(),'0');
   await sel('load').setInputFiles([p(kit,index.roles[29].prop)]);await ready();assert.match(await val('loadnote'),/skipped/);assert.equal(await val('count'),'8 of 100');
   await sel('load').setInputFiles(index.roles.map(o=>p(kit,o.model)));
   await page.waitForFunction(()=>document.querySelector('#count').textContent==='100 of 100');await ready();
   assert.equal(await page.locator('.actor').count(),100);
   await image('All');await sel('search').fill('bent stem');assert.equal(await page.locator('.actor').count(),1);await choose(21);
   await sel('search').clear();await set('group','Growing & gardens');assert.equal(await page.locator('.actor').count(),10);
   await image('Poppy');await set('group','');
   await set('subject','hands');await click('rig');await image('Grip');
   await click('rig');await click('home');await choose(11);
   await click('walk');await page.waitForFunction(()=>document.querySelector('#time').valueAsNumber>=4);
   await click('play');await seek(7);assert.equal(await val('counter'),'7 / 32');
   await set('speed','.25');await set('angle','1.5708');await set('subject','knees');await click('rig');await image('Knee');
   await click('home');await click('rig');await click('still');assert(await sel('time').isDisabled());
   await click('moment');await seek(36);await click('plus');await click('minus');
   await sel('canvas').press('ArrowLeft');await sel('canvas').press('Shift+ArrowUp');await sel('canvas').dblclick();await rest();
   assert.equal(await val('counter'),'36 / 96');
   for(const [name,recipe]of Object.entries({Loaves:[11,3,13,2,4,28],Journal:[1,54,29,17,92,73],Tulips:[21,18,38,19,15,100],Medic:[6,66,74,68,44,96],Banner:[21,2,4,7,14,54],Other:[38,22,16,36,28,72],Free:[6,3,10,4,1,-1]})){
     await mix(name,recipe);
     if(name==='Medic')await image('Medic');
   }
   await choose(48);
   for(const [w,h]of [[1600,925],[1280,800],[1040,760],[934,900],[768,1024],[430,932],[375,810],[320,667]]){
     await page.setViewportSize({width:w,height:h});await rest();
     const m=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth-innerWidth,canvas:document.querySelector('canvas').clientWidth,button:document.querySelector('#export').clientWidth}));
     profiles.push({width:w,height:h,...m});console.log('Size',w,h,m);
     assert(m.overflow<=0&&m.canvas>270&&m.button>60);
     if(w===375||w===1280)await image('Display-'+w);
   }
   assert.equal(failures.length,0,JSON.stringify(failures));assert.equal(requests.length,0);
   fs.writeFileSync(p(dst,'cases.json'),JSON.stringify(files,null,1));
   const checksum=Object.fromEntries(fs.readdirSync(dir).filter(f=>!f.startsWith('.')).map(f=>[f,sha(fs.readFileSync(p(dir,f)))]));
   const report={browser:await browser.version(),offline:true,profiles,warnings,requests,failures,hashes:checksum,samples:8,cast:100,unchanged:true,rejected_wrong_file:true,files};
   fs.writeFileSync(p(root,'Verification',process.env.UNPACKED?'Unpacked-builder.json':'Fitting-room.json'),JSON.stringify(report,null,1));
   console.log('SUCCESS',Object.keys(files).length,profiles.length,failures.length,requests.length)
 }finally{await browser.close()}
}
test().catch(e=>{console.log(failures);console.error(e);process.exitCode=1});

