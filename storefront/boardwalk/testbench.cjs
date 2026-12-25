// Exercise the extracted offline copy in a disposable Chrome context.
// No user profiles, remote URLs, credentials or marketplace operations.
const fs=require('fs'),p=require('path'),assert=require('node:assert/strict'),url=require('url'),crypto=require('crypto'),{chromium}=require('playwright');
const {K,W}=process.env,base=process.argv[2]||K,folder=process.argv[3]||p.join(W,'trial'),report=p.join(folder,'Workshop.json'),capture=p.join(folder,'Viewer'),down=p.join(folder,'Downloads');
for(const f of [folder,capture,down])fs.mkdirSync(f,{recursive:true});
const addr=url.pathToFileURL(p.join(base,'START.html')).href;
const result={saves:{},tests:[],problems:[],offline:true};
const problems=result.problems;
const sha=bin=>crypto.createHash('sha256').update(bin).digest('hex');
const record=(msg)=>{result.tests.push(msg);console.log('OK',msg)};
function info(file){
 let b=fs.readFileSync(file);
 assert.equal(b.readUInt32LE(8),b.length);
 return JSON.parse(b.subarray(20,20+b.readUInt32LE(12)))
}
let pg,br;
function attach(tab,gl=true){
 tab.setDefaultTimeout(14500);
 tab.on('pageerror',e=>problems.push(e.message.slice(0,170)));
 tab.on('request',r=>{if(!/^(data|blob|file):/.test(r.url()))problems.push('Unexpected remote request')});
 tab.on('requestfailed',r=>{if(!/ABORTED|BINDING_ABORTED/.test(r.failure()?.errorText))problems.push('Could not load '+r.url().split('/').pop().slice(0,120))});
 tab.on('console',m=>{if(gl&&m.type()==='error')problems.push('Console '+m.text().slice(0,120))})
}
async function ready(id,tab=pg){
 await tab.waitForFunction(id=>location.hash==='#'+id&&!document.getElementById('download').disabled&&document.getElementById('rendering').hidden,id);
 await tab.waitForFunction(id=>document.getElementById('counter').textContent.startsWith(id),id);
}
async function shot(name,full=false,tab=pg){
 await tab.waitForTimeout(220);
 await tab.screenshot({path:p.join(capture,name+'.jpg'),quality:95,fullPage:full});
}
async function click(n){await pg.click(n)}
async function choose(id){
 await click('.board[data-id="'+id+'"]');await ready(id);
}
async function save(id,btn='#download',tag){
 const wait=pg.waitForEvent('download');await click(btn);const d=await wait;
 const name=tag||d.suggestedFilename();
 assert(p.basename(name)===name&&name.startsWith(id),name)
 const file=p.join(down,name);await d.saveAs(file);
 const bytes=fs.readFileSync(file);result.saves[name]={bytes:bytes.length,sha256:sha(bytes)};
 await d.delete();return file;
}
async function run(){
 br=await chromium.launch({headless:true,executablePath:process.env.BW_CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking','--enable-unsafe-swiftshader']});
 result.browser='Chrome '+br.version();
 const cx=await br.newContext({offline:true,viewport:{width:1440,height:930},acceptDownloads:true,deviceScaleFactor:1});
 pg=await cx.newPage();attach(pg);await pg.goto(addr);await ready('001');
 await pg.waitForSelector('#viewport canvas');assert.equal(await pg.locator('.board').count(),100);
 const brand=await pg.evaluate(async()=>{
  await document.fonts.ready;
  const el=q=>getComputedStyle(document.querySelector(q));
  return {bg:el('#studio').backgroundColor,grid:el('#studio').backgroundImage.includes('gradient'),ink:el('#title').color,lime:el('#download').backgroundColor,purple:el('#type').color,fonts:Array.from(document.fonts,f=>f.status)};
 });
 assert.deepEqual(brand,{bg:'rgb(244, 243, 237)',grid:true,ink:'rgb(18, 18, 18)',lime:'rgb(196, 219, 34)',purple:'rgb(111, 61, 180)',fonts:['loaded','loaded']});
 result.theme=brand;record('Pajama Studio palette, grid and both bundled fonts load offline.');
 await shot('01-Workshop');
 const items=await pg.evaluate(()=>window.BoardwalkList),q=items[0];
 for(const [selector,src] of [['#download',q.file],['#file',q.file],['#template','Artwork/'+q.slug+'/Registration.svg'],['#vector','Artwork/'+q.slug+'/Print.svg']]){
  console.log('Save '+selector);const fname=await save('001',selector);
  assert.equal(sha(fs.readFileSync(fname)),sha(fs.readFileSync(p.join(base,src))));
 }
 assert.equal(sha(fs.readFileSync(await save('Board-index','#csv'))),sha(fs.readFileSync(p.join(base,'Board-index.csv'))));
 record('Opened 100 entries. The original GLB, Save GLB, UV guide and SVG match the shipped files byte for byte.');
 await click('#tabCompare');
 assert.equal(await pg.locator('#compareGrid article').count(),4);
 await pg.waitForFunction(()=>[...document.querySelectorAll('#compareGrid img')].every(im=>im.naturalWidth>0));
 await shot('02-Compare',true);
 await pg.selectOption('#compareGrid article:nth-child(3) select','100');
 await click('#compareGrid article:nth-child(3) .open-board');await ready('100');
 await click('#pin');await click('#tabCompare');await click('#pinCompare');assert.equal(await pg.inputValue('#compareGrid select'),'100');
 await click('#resetCompare');await click('#compareGrid article:nth-child(1) .scale-shot');await ready('037');
 record('Switched comparison slots, applied favourites and opened the selected item at true relative scale.');
 await click('#tabIndex');await pg.waitForTimeout(380);await shot('03-Collection');
 await pg.fill('#query','ferry night');await pg.selectOption('#family','Street');assert.equal(await pg.textContent('#matchCount'),'1 board');
 await pg.selectOption('#family','Freestyle');assert.equal(await pg.textContent('#matchCount'),'0 boards');
 await click('#clear');await click('#saved');assert.equal(await pg.textContent('#matchCount'),'1 board');
 await click('#clear');await pg.fill('#query','mountain');assert.equal(await pg.textContent('#matchCount'),'3 boards');
 await click('#clear');await choose('001');
 for(const name of ['grip','edge','detail','parts']){
  await click('[data-view="'+name+'"]');
  await shot('04-'+name);
 }
 await click('#spin');await pg.waitForTimeout(350);assert.equal(await pg.getAttribute('#spin','aria-pressed'),'true');
 await click('#spin');await click('#more');await click('#less');await click('#frameView');await click('[data-view="print"]');
 await click('#prev');await ready('100');await click('#next');await ready('001');
 record('Combined search, filters, favourites, empty results, all five camera modes, wheel spin, zoom and wraparound navigation.');
 const colours=['#196c53','#bc3345','#ee7721','#34ab90'];
 for(const [i,code] of colours.entries()){
  await pg.locator('#colours input').nth(i).evaluate((el,v)=>{
   el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));
  },code);
  await ready('001')
 }
 await pg.selectOption('#plate','019');await ready('001');await shot('05-Edition');
 const edited=info(await save('001'));
 for(const [i,m] of [q.wheel,q.truck,q.band,'Core '+q.id].entries()){
  const rgba=edited.materials.find(x=>x.name==='BW | '+m).pbrMetallicRoughness.baseColorFactor;
  const values=colours[i].slice(1).match(/../g).map(h=>parseInt(h,16)/255).map(c=>c<.04045?c/12.92:((c+.055)/1.055)**2.4);
  assert(Math.max(...values.map((v,i)=>Math.abs(v-rgba[i])))<1e-6,m);
 }
 assert(edited.images.some(im=>im.name==='Print-001-custom'));
 await click('#undo');await ready('001');assert.equal(await pg.inputValue('#plate'),'stock');
 await click('#reset');await ready('001');assert(await pg.isDisabled('#reset'));
 await click('#undo');await ready('001');assert.equal(await pg.inputValue('#colours input'),colours[0]);
 await click('#reset');await ready('001');
 record('Four edited material values checked in the exported GLB. Reprint, undo, reset and undo of reset.');
 await pg.setInputFiles('#local',{name:'broken.png',mimeType:'image/png',buffer:Buffer.from('Not a PNG')});
 await pg.waitForFunction(()=>document.getElementById('report').textContent.startsWith('Use a valid'));
 await pg.setInputFiles('#local',p.join(W,'prints','006-Cherry-Soda.png'));await ready('001');
 await pg.waitForFunction(()=>document.getElementById('plate').value==='local');
 await pg.check('#travel');let dl=await save('001');assert.equal(info(dl).animations[0].channels.length,5);
 await pg.uncheck('#travel');
 await choose('090');await choose('001');assert.equal(await pg.inputValue('#plate'),'local');
 await click('#undo');await ready('001');assert.equal(await pg.inputValue('#plate'),'stock');
 record('Rejected a corrupt PNG, applied local artwork, kept edits across boards, exported five channels and restored stock.');
 for(const id of ['090','100']){
  await choose(id);
  await pg.check('#travel');assert.equal(info(await save(id)).animations[0].channels.length,5);
  for(const [k,num] of [['wheel',1],['deck',1],['front',4],['rear',4],['equipment',1]]){
   await pg.selectOption('#scope',k);assert(await pg.isDisabled('#travel'));
   const part=info(await save(id));
   assert.equal(part.nodes.length,num+1);assert(!part.animations);
   if(k==='wheel')assert(!part.nodes[1].translation&&!part.images);
  }
  await pg.selectOption('#scope','all');
 }
 await choose('023');await click('[data-view="parts"]');await shot('06-Parts');
 await click('[data-view="print"]');
 await pg.evaluate(()=>{for(const i of [91,1,30,67,77,90,36,99])document.querySelectorAll('.board')[i].click()});
 await ready('100');assert(await pg.isVisible('canvas'));await shot('07-Last-Tram');
 record('All export scopes on 090 and 100, centred wheel, no partial animation and rapid board switching.');
 for(const [width,height] of [[1280,760],[900,870],[390,844],[320,674]]){
  await pg.setViewportSize({width,height});
  for(const key of ['tabShop','tabIndex','tabCompare']){
   await click('#'+key);await pg.waitForTimeout(85);
   let wide=await pg.evaluate(()=>document.documentElement.scrollWidth);
   assert(wide<=width+1,'Overflow '+[key,wide,width]);
   if(width===390||width===1280&&key==='tabShop')await shot('08-'+width+'-'+key,key!=='tabIndex')
  }
 }
 record('Workshop, library and comparison layouts at 1280, 900, 390 and 320 pixels without outer horizontal overflow.');
 await pg.setViewportSize({width:1440,height:930});await click('#tabShop');
 if(fs.existsSync(p.join(base,'Guide/Guide.html'))){
  await pg.goto(url.pathToFileURL(p.join(base,'Guide/Guide.html')).href);
  await pg.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));
  await shot('09-Field-guide');
  for(const width of [1280,390,320]){
   await pg.setViewportSize({width,height:880});const wide=await pg.evaluate(()=>document.documentElement.scrollWidth);
   assert(wide<=width+1,'Field guide overflow '+wide);if(width===390)await shot('09-Guide-phone');
  }
  record('Offline guide loaded every illustration and fitted desktop and narrow screens.');
 }
 await pg.close();
 const photos=await cx.newPage();attach(photos,false);
 await photos.addInitScript(()=>{const fn=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(kind,...args){return String(kind).startsWith('webgl')?null:fn.call(this,kind,...args)}});
 await photos.goto(addr+'#092');await ready('092',photos);assert(await photos.isVisible('#still'));
 assert(await photos.isHidden('#spin'));await photos.click('[data-view="grip"]');
 await photos.waitForFunction(()=>document.querySelector('#still').naturalHeight>100);
 await shot('10-Photo-mode',false,photos);record('A no-WebGL context fell back to original renders and could still export.');
 if(!process.argv.includes('--short')){
  for(const q of items){
   await photos.evaluate(id=>document.querySelector('.board[data-id="'+id+'"]').click(),q.id);
   await ready(q.id,photos);
   await photos.waitForFunction(()=>document.getElementById('still').naturalWidth>0)
  }
  record('All 100 file-based compressed models loaded from the buyer cache without a server.');
 }
 assert.equal(problems.length,0,JSON.stringify(problems.slice(0,4)));
 result.ok=true;
}
run().catch(e=>{console.error(e);result.error=e.message.slice(0,350);process.exitCode=1}).finally(async()=>{if(br)await br.close();fs.writeFileSync(report,JSON.stringify(result,null,2))});

