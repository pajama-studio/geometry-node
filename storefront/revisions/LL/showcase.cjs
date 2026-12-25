// Record the released offline builder in a clean local browser, without remote resources.
// The view changes are real camera orbits, plan switches and level controls.
const fs=require('node:fs'),path=require('node:path'),url=require('node:url'),crypto=require('node:crypto');
const assert=require('node:assert/strict'),cp=require('node:child_process');
const {chromium}=require('playwright'),sharp=require('sharp');
const out=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output')),work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/lakeside-life'));
const guide=path.join(out,'Lakeside-Life'),record=path.join(work,'Film'),media=path.join(out,'Listing/Media');
const test=process.argv.includes('--proof'),encodeOnly=process.argv.includes('--encode');
const dest=test?path.join(work,'Film-proof'):media;
const store=path.join(record,test?'trial':'capture');
const controls=JSON.parse(fs.readFileSync(path.join(out,'Verification/Recipes.json')));
const shots=path.join(store,'shots');
for(const d of [record,store,dest,shots])fs.mkdirSync(d,{recursive:true});
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const brand=fs.readFileSync(path.join(guide,'Builder/index.html'),'utf8').match(/<svg[^>]*>(.*?)<\/svg>/)[1].replace('#194d45','#fff2d8').replace('#ffedc9','#17463e').replace('#f2b36a','#bc5c32');
const fps=24;
const list=[
 ['Waterfront','Lakeside','Life','Eight themed sets','400 distinct models','Harbour Walk'],
 ['Inn','Separate','the levels','Lift the roof and','the furnished floor.','Lakeside Inn'],
 ['Lobby','Look','inside','Hide the upper floor','to see the lobby.','Lakeside Inn'],
 ['Traveller','Meet the','neighbours','24 static characters','with individual props','Ada at the station'],
 ['Tray','Pick a','selection','Combine models from','different themes.','Custom tray'],
 ['Town','Build a','town','Join up to 9 districts','and export a GLB.','Lakeside Town'],
];
const file=k=>path.join(shots,k+'.png');
async function shoot(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM||undefined});
 try{
   const ctx=await browser.newContext({offline:true,viewport:{width:1288,height:1100},deviceScaleFactor:test?1:1.5});
   const page=await ctx.newPage(),errors=[],requests=[];
   page.on('pageerror',e=>errors.push(e.message));
   page.on('request',r=>{if(!/^(file:|blob:|data:)/.test(r.url()))requests.push(r.url())});
   page.setDefaultTimeout(65000);
   const hit=id=>page.locator('#'+id).click(),pick=(id,key)=>page.selectOption('#'+id,key);
   const load=name=>page.locator('[data-mode="'+name+'"]').click();
   const settle=async()=>await page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done))));
   const frames=[],web=url.pathToFileURL(path.join(guide,'Builder/index.html')).href;
   await page.goto(web+'#sets/H',{waitUntil:'load'});
   await page.locator('#catalog').setInputFiles(path.join(guide,'Library/Catalogue.glb'));
   await page.waitForFunction(()=>document.querySelector('#busy').hidden&&document.querySelector('#model').getAttribute('aria-pressed')==='true');
   const watch=async n=>{
    assert.equal(await page.locator('#nParts').innerText(),n);
    await hit('fitView');await settle();
   };
   async function grab(id,num,step=0){
     const target=list[id][0]+'-'+String(num).padStart(3,'0');
     await settle();
     const bounds=await page.locator('#board').boundingBox();
     const clip={x:Math.ceil(bounds.x)+1,y:Math.ceil(bounds.y)+2,width:Math.floor(bounds.width)-2,height:Math.floor(bounds.height)-3};
     await page.screenshot({path:file(target),clip,animations:'disabled'});
     assert.equal(await page.locator('#model').getAttribute('aria-pressed'),'true');
     assert.equal(await page.evaluate(()=>document.querySelector('#canvas').getContext('webgl2').getError()),0);
     frames.push({id,num,step,key:target});
   }
   async function orbit(id,n,deltaX,deltaY){
    let m=test?3:n;
    const box=await page.locator('#canvas').boundingBox();
    let x=box.x+box.width*.55,y=box.y+box.height*.57;
    await page.mouse.move(x,y);await page.mouse.down();
    for(let i=0;i<m;i++){
      const t=(1-Math.cos(Math.PI*i/(m-1)))/2;
      await page.mouse.move(x+deltaX*t,y+deltaY*t);
      // Let the final full-detail pass replace the low-cost interaction draw.
      if(id===0||id===5)await page.waitForTimeout(158);
      await grab(id,i,t);
    }
    await page.mouse.up();
    console.log(list[id][0],m,'frames');
   }
   await watch('619');await orbit(0,46,81,32);
   await load('rooms');await pick('asset','Lakeside-Inn');await watch('42');
   const slider=page.locator('#lift');
   await slider.focus();await slider.press('Home');
   for(let j=0;j<=24;j++){
     if(j)await slider.press('ArrowRight');
     assert.equal(Number(await slider.inputValue()),j/4);
     if(!test||j%6===0)await grab(1,j,j/24);
   }
   console.log('Lifted through 6 m');
   await hit('restore');await pick('cut','ground');await watch('19');await orbit(2,44,41,124);
   await load('part');await pick('asset','Ada-Boarding');await watch('1');await orbit(3,49,158,-31);
   const sample=['Ada-Boarding','Postal-Van','Tag-Suitcase','Letter-Pillar','Signal-Hut','Potted-Palm'];
   const keys=Object.keys(controls.parts);
   const tray=sample.map(x=>keys.indexOf(x).toString(36).padStart(2,'0')).join('');
   await page.goto(web+'#tray/'+tray);
   await page.waitForFunction(()=>document.querySelector('#previewTitle').textContent==='Selection of 6');
   await watch('6');await hit('out');await orbit(4,42,79,23);
   await load('town');await page.locator('[data-preset="3"]').click();
   await watch('2,378');await orbit(5,49,78,45);
   assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
   const report={browser:browser.version(),remote:requests.length,frames,webglErrors:errors.length,source:sha(path.join(guide,'Library/Catalogue.glb'))};
   fs.writeFileSync(path.join(store,'index.json'),JSON.stringify(report));return report;
 }finally{await browser.close()}
}
function frameText(i,v){
 const [name,line,next,note,finish,model]=list[i];
 const text=(x,y,s,size,colour,weight=500,space=0,font='Helvetica Neue,Arial,sans-serif')=>'<text x="'+x+'" y="'+y+'" font-family="'+font+'" font-size="'+size+'" fill="'+colour+'" font-weight="'+weight+'" letter-spacing="'+space+'">'+s+'</text>';
 const label=i===1?'SPACING   '+(v*6).toFixed(2)+' m':'0'+(i+1)+'   /   06';
 const serif='Georgia,Times New Roman,serif';
 return Buffer.from('<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">'+
 '<rect x="600" y="0" width="1320" height="1080" fill="#f6f1e4"/><g transform="translate(46 61) scale(1.8)">'+brand+'</g>'+
 text(45,233,'PAJAMA MINIATURES',24,'#ecb86f',650,2.5)+
 text(42,425,line,91,'#fff3d3',700,-3.6,serif)+text(42,522,next,91,'#fff3d3',700,-3.6,serif)+
 text(46,655,note,39,'#f8f4e9')+text(46,712,finish,39,'#f8f4e9')+
 '<rect x="45" y="871" width="491" height="3" fill="#6c8f80"/>'+
 '<rect x="45" y="871" width="'+(491*(i===1?v:(i+v)/6))+'" height="5" fill="#f4b661"/>'+
 text(46,943,label,27,'#f6bd6c',650,2.3)+text(46,1003,model,32,'#fff3d3',600)+
 text(633,66,'LAKESIDE LIFE     /     OFFLINE BUILDER',28,'#17463e',700,2.1)+
 text(633,1042,'Live 3D preview     ·     Static assets     ·     Blender and GLB',28,'#17463e',550,.22)+'</svg>');
}
function encode(opts){
 const res=cp.spawnSync(process.env.MD_FFMPEG||'ffmpeg',['-nostdin','-v','error','-y',...opts],{encoding:'utf-8',maxBuffer:2048000});
 if(res.status!==0)throw Error(res.stderr||res.error||'Encoding error');
}
async function writeMovie(data){
 const destMovie=path.join(dest,'22-Builder-walkthrough-1920x1080.mp4');
 const gif=path.join(dest,'23-Separate-levels.gif');
 const scratch=path.join(store,'output');
 fs.mkdirSync(scratch,{recursive:true});
 let count=0;const timeline=[],lifts=[];
 assert.equal(data.source,sha(path.join(guide,'Library/Catalogue.glb')));
 for(const [j,f] of data.frames.entries()){
    const {id,key,step}=f;
    const raw=await sharp(file(key)).resize(1254,913,{fit:'contain',background:'#f6f1e4'}).png().toBuffer();
    const jpeg=await sharp({create:{width:1920,height:1080,channels:3,background:'#173f39'}})
    .composite([{input:frameText(id,step),left:0,top:0},{input:raw,left:633,top:90}]).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toBuffer();
    let countHere=(data.frames[j-1]?.id!==f.id?10:0)+(data.frames[j+1]?.id!==f.id?13:0)+(f.id===1?2:1);
    if(test)countHere=5;
    const relative='frame-'+String(count).padStart(4,'0')+'.jpg',master=path.join(scratch,relative);
    fs.writeFileSync(master,jpeg);
    if(f.id===1)lifts.push(master);
    timeline.push({start:count,key,hold:countHere});count++;
    for(let i=1;i<countHere;i++){
       fs.copyFileSync(master,path.join(scratch,'frame-'+String(count++).padStart(4,'0')+'.jpg'));
    }
 }
 encode(['-framerate',String(fps),'-i',path.join(scratch,'frame-%04d.jpg'),'-frames:v',String(count),'-an','-c:v','libx264','-pix_fmt','yuv420p','-preset','medium','-crf','17','-movflags','+faststart','-map_metadata','-1',destMovie]);
 const loop=[...Array(8).fill(lifts[0]),...lifts,...Array(10).fill(lifts.at(-1)),...lifts.slice(1,-1).reverse()];
 for(const [n,v] of loop.entries())fs.copyFileSync(v,path.join(scratch,'loop-'+String(n).padStart(3,'0')+'.jpg'));
 encode(['-framerate','12','-i',path.join(scratch,'loop-%03d.jpg'),'-frames:v',String(loop.length),'-filter_complex','[0:v]scale=800:450:flags=lanczos,split[a][b];[a]palettegen=max_colors=248:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle','-an','-loop','0',gif]);
 for(const name of [destMovie,gif])encode(['-xerror','-i',name,'-f','null','-']);
 const result={browser:data.browser,remoteRequests:data.remote,webglErrors:data.webglErrors,source:data.source,
   movie:{file:path.basename(destMovie),bytes:fs.statSync(destMovie).size,width:1920,height:1080,fps,frames:count,seconds:count/fps,unique_captures:data.frames.length,sound:false,sha256:sha(destMovie)},
   loop:{file:path.basename(gif),bytes:fs.statSync(gif).size,width:800,height:450,fps:12,frames:loop.length,captures:lifts.length,sha256:sha(gif)}};
 console.log(JSON.stringify(result));
 if(!test)fs.writeFileSync(path.join(out,'Verification/Walkthrough.json'),JSON.stringify(result,null,2)+'\n');
}
(async()=>{const data=encodeOnly?JSON.parse(fs.readFileSync(path.join(store,'index.json'))):await shoot();await writeMovie(data)})()
.catch(e=>{console.error(e);process.exitCode=1});
