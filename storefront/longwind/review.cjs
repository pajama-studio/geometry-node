const {pathToFileURL,fileURLToPath}=require('node:url'),fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright'),assert=require('node:assert/strict'),sharp=require('sharp'),hash=require('node:crypto')
const {W,K,R}=process.env,{join}=path,url=join(R,'Review.html')
const read=f=>JSON.parse(fs.readFileSync(f,'utf8')),sha=b=>hash.createHash('sha256').update(b).digest('hex')
const data=read(join(R,'Engineering/catalogue.json')),all=[read(join(W,'depth.json')),read(join(W,'narrow.json'))]
const fileKeys=['order','narrow'],set=[]
sharp.concurrency(2)
sharp.cache(false)
async function generate(){
 const parts=data.library.filter(q=>q.pivots.Roof).map(q=>({id:q.id,name:q.name,kind:q.id==='085'?'POSTAL CAR':'BUILDING',levels:q.levels}))
 const displays=Array.from({length:5},(_,i)=>({id:'D'+(i+1),name:data.library[i*20].region,kind:'DISPLAY',levels:data.displayFiles.slice(3*i,3*i+3)}))
 for(const q of [...displays,...parts]){
  const lods=[]
  for(const [l,v]of q.levels.entries()){
   const versions=all.map(d=>d.results.find(a=>a.item===q.id&&a.detail===v.detail))
   const frames=[]
   for(let a=0;a<6;a++){
    const outputs=[]
    for(let k=0;k<2;k++){
     const r=versions[k],b=r.tests[a],marks=[]
     const base=join(W,fileKeys[k],q.id+'-'+l+'_'+b.direction+'_')
     assert.equal(r.sha256,v.sha256)
     if(b.above2){
      const [f,g]=await Promise.all([0,1].map(n=>sharp(base+n+'.png').removeAlpha().raw().toBuffer()))
      for(let i=0;i<f.length;i+=3){
       const delta=Math.max(Math.abs(f[i]-g[i]),Math.abs(f[i+1]-g[i+1]),Math.abs(f[i+2]-g[i+2]))
       if(delta>2)marks.push([(i/3)%b.width,Math.floor(i/(3*b.width))])
      }
     }
     assert.equal(marks.length,b.above2)
     outputs.push({marks,size:b.width,peak:b.max,strong:b.above16})
    }
    frames.push(outputs)
   }
   const file=v.url||v.file
   assert.match(file,/^GLB\/[\w./-]+\.glb$/)
   assert.equal(sha(fs.readFileSync(join(K,file))),v.sha256)
   lods.push({triangles:v.triangles,file,frames})
  }
  set.push({id:q.id,name:q.name,kind:q.kind,lods})
 }
 assert.equal(set.length,13)
 const template=fs.readFileSync('materials/Review.html','utf8')
 fs.writeFileSync(url,template.replace('__REVIEW_DATA__',JSON.stringify(set).replaceAll('<','\\u003c')))
}
async function check(){
 const opts={headless:true,args:['--disable-background-networking','--no-first-run']}
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
 const browser=await chromium.launch(opts)
 const problems=[],sizes=[320,360,412,640,676,770,820,1024,1370,1600]
 let angles=0
 try{
  const page=await browser.newPage({offline:true,viewport:{width:1370,height:960}})
  page.on('pageerror',e=>problems.push(e.message))
  page.on('request',r=>{if(!/^(file|data):/.test(r.url()))problems.push(r.url())})
  page.on('requestfailed',r=>problems.push(r.url()))
  page.setDefaultTimeout(6000)
  await page.goto(pathToFileURL(url).href)
  await page.evaluate(()=>document.fonts.ready)
  await page.click('#dots')
  for(const width of sizes){
   await page.setViewportSize({width,height:950})
   const get=await page.evaluate(async ()=>{
    await Promise.all([...document.images].map(e=>e.decode()))
    return {w:document.documentElement.scrollWidth,dots:document.querySelectorAll('circle').length/2,bad:[...document.querySelectorAll('a')].map(t=>t.href)}
   })
   assert.equal(get.w,width,'overflow at '+width)
   assert.equal(get.dots,67)
   for(const link of get.bad)assert.ok(fs.existsSync(fileURLToPath(link)),link)
   if([320,770,1370].includes(width))await page.screenshot({path:join(W,'preview/review-'+width+'.jpg'),type:'jpeg',quality:94,fullPage:true})
  }
  for(const q of set){
   await page.selectOption('#pick',q.id)
   for(let j=0;j<6;j++){
    for(let k=0;k<2;k++){
     const view=await page.evaluate(async ([j,k])=>{
      document.querySelectorAll('#views button')[j].click()
      const toggle=document.getElementById('tight')
      if((toggle.getAttribute('aria-pressed')==='true')!==!!k)toggle.click()
      await new Promise(r=>requestAnimationFrame(r))
      await Promise.all([...document.images].map(im=>im.decode()))
      return {id:document.getElementById('pick').value,info:[...document.querySelectorAll('article')].map(a=>{const image=a.querySelector('img');return [image.style.left,image.style.top,a.querySelectorAll('circle').length/2,a.querySelector('a').href,image.naturalWidth,image.naturalHeight]})}
     },[j,k])
     assert.equal(view.id,q.id)
     for(const [i,row]of view.info.entries()){
      const [x,y,n,link,w,h]=row
      assert.equal(Math.abs(parseFloat(x)),j*100);assert.equal(Math.abs(parseFloat(y)),i*100)
      assert.equal(n,q.lods[i].frames[j][k].marks.length)
      assert.equal(fileURLToPath(link),join(K,q.lods[i].file))
      assert.equal(w,2*h)
      angles++
     }
    }
   }
  }
  assert.deepEqual(problems,[])
  const note={sha256:sha(fs.readFileSync(url)),angles,sheets:set.length,sizes,browser:browser.version(),problems}
  assert.equal(angles,468)
  fs.writeFileSync(join(W,'review-check.json'),JSON.stringify(note,null,1)+'\n')
  console.log(note)
 }finally{await browser.close()}
}
generate().then(check).catch(e=>{console.error(e);process.exitCode=1})
