// Capture the installed, unmodified offline page and a real browser download.
const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),{pathToFileURL}=require('node:url');
const {chromium}=require('playwright'),crypto=require('node:crypto');
const {W,WH_TEST_KIT,K,CW_CHROME}=process.env,src=path.join(WH_TEST_KIT||K,'Cycle-Studio.html'),D=path.join(W,'screen-tour');
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
async function story(){
 fs.mkdirSync(D,{recursive:true});
 const browser=await chromium.launch({executablePath:CW_CHROME,headless:true,args:['--enable-unsafe-swiftshader','--disable-background-networking']});
 const capture={source:path.basename(src),sha256:hash(src),browser:browser.version(),errors:[],external:[],scenes:[]};
 try{
  const page=await browser.newPage({viewport:{width:1120,height:900},deviceScaleFactor:1.5,acceptDownloads:true});
  page.setDefaultTimeout(7500);
  await page.route('**/*',r=>{
    let url=r.request().url();
    if(url.startsWith('file:')||url.startsWith('blob:'))return r.continue();
    capture.external.push(url.split(':')[0]);return r.abort();
  });
  page.on('pageerror',e=>capture.errors.push(String(e)));
  await page.goto(pathToFileURL(src).href);
  await page.waitForFunction(()=>document.getElementById('layers').textContent!=='—');
  assert(await page.locator('#fallback').isHidden());
  const stage=[null,'#models [data-key="DECK"]','#carrier','#swatches [data-key="PEA"]','#save'];
  let exported;
  for(let i=0;i<stage.length;i++){
    const ctl=stage[i]?page.locator(stage[i]):null;
    let pos=null;
    if(ctl){
     const bb=await ctl.boundingBox();
     pos=[bb.x+bb.width*(i===2?.93:.51),bb.y+bb.height/2];
     await page.mouse.move(...pos);
     if(i===2)await ctl.selectOption('LIDS');
     else if(i===4){
       const [d]=await Promise.all([page.waitForEvent('download'),ctl.click()]);
       exported=path.join(D,'Covered-Deckhand.glb');await d.saveAs(exported);
       capture.download={name:d.suggestedFilename(),sha256:hash(exported),bytes:fs.statSync(exported).size};
     }else await ctl.click();
    }
    await page.waitForTimeout(380);
    const source=path.join(D,'Choice-'+i+'.png');
    await page.screenshot({path:source,animations:'disabled'});
    const details=await page.evaluate(()=>({
      config:JSON.parse(current.doc.nodes[0].extras.wh_spec),layers:current.doc.meshes.length,
      triangles:current.triangles,scroll:scrollY,status:document.getElementById('status').textContent
    }));
    assert.equal(details.scroll,0);
    capture.scenes.push({id:i,pos,sha256:hash(source),...details});
  }
  assert(capture.scenes[4].status.startsWith('Download requested'));
  const b=fs.readFileSync(exported),obj=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)).toString('utf-8'));
  assert.deepEqual(JSON.parse(obj.nodes[0].extras.wh_spec),capture.scenes[3].config);
  assert.equal(capture.scenes[3].config.model,'DECK');
  assert.equal(capture.scenes[3].config.load,'LIDS');
  assert.equal(capture.scenes[3].config.paint,'PEA');
  assert.equal(capture.errors.length+capture.external.length,0);
  fs.writeFileSync(path.join(D,'Record.json'),JSON.stringify(capture,null,2));
  console.log('Captured',capture.scenes.length,'states and downloaded',capture.download.name,capture.download.bytes);
 }finally{await browser.close()}
}
story().catch(e=>{console.error(e);process.exitCode=1});

