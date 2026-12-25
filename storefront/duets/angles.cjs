const {chromium}=require('playwright'),url=require('url'),fs=require('fs'),join=require('path').join,sharp=require('sharp');
const w=process.env.DW,qa=process.env.QA;
const cases=JSON.parse(fs.readFileSync(join(qa,'Sightlines.json'))).filter(x=>x.choice.yaw);
(async()=>{
const b=await chromium.launch({headless:true,executablePath:process.env.MD_CHROMIUM});
try{
 const ctx=await b.newContext({offline:true,reducedMotion:'reduce',viewport:{width:977,height:1100}});
 const p=await ctx.newPage(),images=[];
 await p.goto(url.pathToFileURL(join(w,'Unpacked/Town-at-Work-Duets/START.html')).href);
 const q=id=>p.locator('#'+id),wait=async()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
 let h=0;
 for(const data of cases){
   const id=data.n,rotation=data.choice.yaw;
   await q('scene').selectOption(String(id-1));await p.waitForFunction(()=>!document.querySelector('#save').disabled);
   await q('cuea').click();
   const a=Number(await q('scrub').inputValue());await q('cueb').click();
   const g=Number(await q('scrub').inputValue());
   const c=Math.round(a*.37+g*.63);
   await p.evaluate(f=>{const x=document.querySelector('#scrub');x.value=f;x.dispatchEvent(new Event('input'))},c);
   for(const [j,angle]of [0,Math.round(rotation*.67),rotation].entries()){
     await q('reset').click();await wait();
     if(angle!==0){
       const box=await q('gl').boundingBox(),x=box.x+box.width*.5,y=box.y+box.height*.5;
       await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x-angle*Math.PI/180/.008,y+(Math.PI/20-.095)/.007);await p.mouse.up();await wait();
     }
     const image=await q('gl').screenshot();
     images.push({input:await sharp(image).resize(330,272).png().toBuffer(),top:h,left:j*330});
   }
   h+=272;console.log('ANGLE',id,c,rotation)
 }
 await sharp({create:{width:990,height:h,channels:3,background:'#fff'}}).composite(images).jpeg({quality:94}).toFile(join(w,'Alternates.jpg'));
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

