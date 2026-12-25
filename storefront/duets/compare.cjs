// Take matched screenshots using the visible controls of our offline model viewer.
const {chromium}=require('playwright'),fs=require('fs'),join=require('path').join,sharp=require('sharp'),url=require('url'),assert=require('assert');
const work=process.env.DW,root=process.env.TEST_ALBUM||join(process.env.QA,'../Duet-Examples'),qa=process.env.QA;
const native=JSON.parse(fs.readFileSync(join(qa,'Native.json')));
const cut=process.env.FIRST==='1';
(async()=>{
const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM});
const studio=join(work,'camera');fs.mkdirSync(studio,{recursive:true});
try{
 const c=await b.newContext({offline:true,reducedMotion:'reduce',viewport:{width:1210,height:1070}});
 const p=await c.newPage();p.setDefaultTimeout(30000);
 const q=id=>p.locator('#'+id),click=id=>q(id).click();
 const settle=async()=>p.evaluate(()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(ok)))));
 await p.goto(url.pathToFileURL(join(root,'START.html')).href);
 const angles=[];
 const rows=cut?[1]:[1,5,7,9,14,16];
 let images=[];
 for(const i of rows){
  const r=native.scenes[i-1];
  const index=String(i).padStart(2,'0');
  await q('scene').selectOption(String(i-1));
  await p.waitForFunction(()=>!document.querySelector('#save').disabled);
  assert(await q('stage').isVisible());
  await click(i===7?'cueb':'cuea');
  const f=Number(await q('scrub').inputValue());
  let w=0;
  for(const [label,id]of [['Front','front'],['Saved','reset']]){
    await click(id);await settle();
    const shot=await q('screen').screenshot({path:join(studio,index+'-'+label+'.png')});
    const img=await sharp(shot).resize(510).jpeg({quality:93}).toBuffer();
    const h=(await sharp(img).metadata()).height;
    images.push({input:img,top:Math.floor(images.length/2)*(h+48)+48,left:w});
    const text=i+'   /   '+r.scene.split(' | ')[1]+'   ·   Frame '+f;
    const svg='<svg width="510" height="48" xmlns="http://www.w3.org/2000/svg"><rect width="510" height="48" fill="#fbf6ec"/><text x="22" y="30" font-family="Georgia" font-size="18" fill="#183f39">'+(label==='Front'?'Front view':'Saved camera')+'</text><text x="490" y="30" text-anchor="end" font-family="Arial" font-size="14" fill="#844230">'+text+'</text></svg>';
    angles.push({input:Buffer.from(svg),top:Math.floor((images.length-1)/2)*(h+48),left:w});w+=510;
  }
  if(i===1){await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:join(qa,'../Duets-stage.jpg'),quality:94})}
  console.log('PAIR',i,r.yaw,f);
 }
 const h=(await sharp(images[0].input).metadata()).height;
 await sharp({create:{width:1020,height:rows.length*(h+48),channels:3,background:'#faf6ed'}})
   .composite([...images,...angles]).jpeg({quality:95}).toFile(join(qa,cut?'Spoon.jpg':'Selected-views.jpg'));
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

