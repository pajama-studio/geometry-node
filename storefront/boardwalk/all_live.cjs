// Exercise real WebGL, file-cache reads, downloads and filters on every board
// from the extracted archive. Compares byte-level editor output with the independent build.
const assert=require('node:assert/strict'),p=require('path'),fs=require('fs'),url=require('url'),crypto=require('crypto');
const {W,R}=process.env,{chromium}=require('playwright');
const base=p.join(W,'verify/Boardwalk'),out=p.join(W,'live-downloads'),views=p.join(W,'webgl-frames');
for(const d of [out,views])fs.mkdirSync(d,{recursive:true});
global.window={};
const {buildGLB}=require(p.join(W,'serialize.cjs'));
const sha=f=>crypto.createHash('sha256').update(f).digest('hex');
const result={models:{},issues:[]};
let b;
async function check(){
 b=await chromium.launch({executablePath:process.env.BW_CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--enable-unsafe-swiftshader','--disable-background-networking']});
 const ctx=await b.newContext({acceptDownloads:true,viewport:{width:1220,height:810},offline:true});
 const a=await ctx.newPage();a.setDefaultTimeout(32000);
 a.on('pageerror',e=>result.issues.push(e.message.slice(0,120)));
 a.on('request',r=>{if(!/^(file|blob|data):/.test(r.url()))result.issues.push('Unexpected web request')});
 await a.goto(url.pathToFileURL(p.join(base,'START.html')).href);
 const all=await a.evaluate(()=>window.BoardwalkList);
 await a.waitForSelector('canvas');
 for(const q of all){
  if(q.n>1)await a.evaluate(id=>document.querySelector('.board[data-id="'+id+'"]').click(),q.id);
  await a.waitForFunction(id=>location.hash==='#'+id&&document.getElementById('rendering').hidden&&!document.getElementById('download').disabled,q.id);
  const ok=await a.evaluate(q=>{
   const d=document;
   if(!d.querySelector('canvas')||!d.getElementById('still').hidden||d.getElementById('title').innerText!==q.name)return false;
   if(!d.getElementById('form').textContent.startsWith(q.note))return false;
   return (d.querySelector('#scope [value=equipment]').disabled===(q.pieces.length===9))&&d.getElementById('plate').options.length===100;
  },q);
  assert(ok,q.id);
  if(q.n===1)await a.check('#travel');
  assert(await a.isChecked('#travel'));
  const [d]=await Promise.all([a.waitForEvent('download'),a.click('#download')]);
  const file=p.join(out,d.suggestedFilename());
  assert.equal(d.suggestedFilename(),q.slug+'-roll.glb');
  await d.saveAs(file);await d.delete();
  const data=fs.readFileSync(file),raw=fs.readFileSync(p.join(base,q.file));
  let expected=Buffer.from(buildGLB(new Uint8Array(raw).buffer,q,{},'all',true));
  const digest=sha(data);assert.equal(sha(expected),digest);
  result.models[q.id]={file:d.suggestedFilename(),bytes:data.length,sha256:digest};
  await a.locator('#viewport').screenshot({path:p.join(views,q.id+'.jpg'),quality:85});
  if(q.n%10===0)console.log('WebGL / saved motion through',q.id);
 }
 assert.equal(Object.keys(result.models).length,100);
 for(const needle of ['#100','090','ferry night','60mm','cherries','Lone Bear','rails','Milky Way','bindings','guards','drive housings','electric','drop-through','treaded']){
  await a.fill('#query',needle);
  const list=await a.locator('.board').all();
  assert(list.length>0,needle);
  result[needle]=list.length;
 }
 assert.equal(result['#100'],1);
 for(const [word,count] of Object.entries({bindings:1,guards:15,'drive housings':3,electric:3,'drop-through':10,treaded:3}))assert.equal(result[word],count,word);
 assert(!result.issues.length);
 result.ok=true;
 fs.writeFileSync(p.join(R,'Checks/All-exports.json'),JSON.stringify(result,null,2));
}
check().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(b)await b.close()});

