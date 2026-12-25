// Exercise file type and size limits and read the embedded print back from real editor downloads.
const p=require('path'),fs=require('fs'),url=require('url'),crypto=require('crypto'),assert=require('node:assert/strict');
const {W,R}=process.env,sharp=require('sharp'),{chromium}=require('playwright');
const validator=require(p.join(W,'validate/node_modules/gltf-validator'));
const evidence={inputs:[],rejected:[],requests:[],errors:[]};
const base=p.join(W,'verify/Boardwalk'),scratch=p.join(W,'arttest');
fs.mkdirSync(scratch,{recursive:true});
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
async function main(){
 const br=await chromium.launch({executablePath:process.env.BW_CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--disable-background-networking','--enable-unsafe-swiftshader']});
 try{
  const ctx=await br.newContext({offline:true,acceptDownloads:true,viewport:{width:1300,height:880}});
  const t=await ctx.newPage();
  t.on('request',r=>{if(!/^(file|blob|data):/.test(r.url()))evidence.requests.push('Nonlocal request')});
  t.on('pageerror',e=>evidence.errors.push(e.name));
  await t.goto(url.pathToFileURL(p.join(base,'START.html')).href+'#090');
  await t.waitForSelector('#viewport canvas');
  const ready=async name=>t.waitForFunction(n=>!document.querySelector('#download').disabled&&document.querySelector('#rendering').hidden&&document.querySelector('#plate').value===n&&location.hash==='#090',name);
  await ready('stock');
  const q=await t.evaluate(()=>window.BoardwalkList[89]);
  // An asymmetric, wide test raster with distinct red top / blue bottom.
  const data=Buffer.alloc(320*160*3);
  for(let i=0;i<320*160;i++)data[i*3+(i<320*80?0:2)]=255;
  const test=sharp(data,{raw:{width:320,height:160,channels:3}});
  await t.selectOption('#scope','deck');
  for(const kind of ['png','jpeg','webp']){
   const input=await test.clone().toFormat(kind).toBuffer();
   await t.setInputFiles('#local',{name:'colour-check.'+kind,mimeType:'image/'+kind,buffer:input});
   await ready('local');
   const [d]=await Promise.all([t.waitForEvent('download'),t.click('#download')]);
   const file=p.join(scratch,kind+'.glb');await d.saveAs(file);await d.delete();
   const glb=fs.readFileSync(file),json=JSON.parse(glb.subarray(20,20+glb.readUInt32LE(12)));
   assert.equal(glb.readUInt32LE(8),glb.length);
   const verify=await validator.validateBytes(new Uint8Array(glb),{maxIssues:100});
   assert.equal(verify.issues.numErrors+verify.issues.numWarnings,0);
   const im=json.images.find(f=>f.name==='Print-090-custom');
   assert.equal(im.mimeType,'image/png');
   const vw=json.bufferViews[im.bufferView],off=28+glb.readUInt32LE(12)+(vw.byteOffset||0);
   const texture=glb.subarray(off,off+vw.byteLength);
   const {data:rgb,info}=await sharp(texture).removeAlpha().raw().toBuffer({resolveWithObject:true});
   const {width:w,height:h}=info;
   assert.equal(w,Math.round(2048*q.W/q.L));assert.equal(h,2048);
   const px=y=>{const pos=3*(Math.floor(y)*w+Math.floor(w/2));return Array.from(rgb.subarray(pos,pos+3))};
   assert.deepEqual(px(2),q.palette[1].match(/../g).map(c=>parseInt(c,16)));
   assert(px(h*.5-w*.125)[0]>=248&&px(h*.5+w*.125)[2]>=248);
   evidence.inputs.push({kind,embedded:'image/png',width:w,height:h,orientation:true,background:true,glb_sha256:sha(glb),errors:0,warnings:0});
   await t.click('#undo');await ready('stock');
  }
  async function reject(name,mimeType,buffer){
   await t.reload();await ready('stock');
   await t.setInputFiles('#local',{name,mimeType,buffer});
   await t.waitForFunction(()=>document.querySelector('#report').textContent.startsWith('Use a valid'));
   await ready('stock');assert(await t.isDisabled('#reset'));evidence.rejected.push(name);
  }
  await reject('empty.webp','image/webp',Buffer.alloc(1));
  await reject('unsupported.gif','image/gif',await test.clone().gif().toBuffer());
  const huge=Buffer.alloc(24*1024*1024+1);(await test.clone().png().toBuffer()).copy(huge);
  await reject('large-file.png','image/png',huge);
  await reject('large-area.png','image/png',await sharp({create:{width:8001,height:5000,channels:3,background:'white'}}).png().toBuffer());
  assert.equal(evidence.errors.length+evidence.requests.length,0);
  fs.writeFileSync(p.join(R,'Checks/Artwork.json'),JSON.stringify(evidence,null,2));
  console.log('Read back embedded artwork on #090',evidence.inputs.map(x=>x.kind),'Rejected',evidence.rejected);
 }finally{await br.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});
