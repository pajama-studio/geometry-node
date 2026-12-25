const {page,snap,ready,options,url,sleep,chromium}=require('./screen.cjs')
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto')
const {H,W,EXTRACT}=process.env
const root=EXTRACT||H+'/Grove',id=EXTRACT?'extracted':'pilot',dest=W+'/editor-'+id
fs.mkdirSync(dest,{recursive:true})
const records=JSON.parse(fs.readFileSync(W+'/web.json')),full=process.argv.includes('full')
const record={trees:[],sizes:[],files:[],offline:[],issues:[],other:[]}
function title(p){return p.locator('#ref').textContent()}
const controls=['#height','#spread']
async function save(p,label){
 const [download]=await Promise.all([p.waitForEvent('download',{timeout:120000}),p.locator(label).click()])
 const name=download.suggestedFilename()
 assert(/^[a-zA-Z0-9-. ]+$/.test(name))
 await download.saveAs(dest+'/'+name)
 await download.delete()
 record.files.push(name)
}
async function dimension(p,w,h){
 const measure=await p.evaluate(()=>{
  const $=t=>document.querySelector(t),b=el=>el.getBoundingClientRect()
  const overflow=document.documentElement.scrollWidth-innerWidth
  const tiles=[...document.querySelectorAll('.tile:not([hidden])')]
  const canvas=b($('#viewer'))
  return {overflow,visibleTiles:tiles.length,treeHeight:b(tiles[0]).height,titleRight:b($('h1')).right,arrowsLeft:b($('.turn')).left,view:[canvas.width,canvas.height],saveWidth:b($('#save')).width}
 })
 assert(measure.overflow<=1 && measure.treeHeight>=118 && measure.titleRight<=measure.arrowsLeft+1 && measure.view[0]>235 && measure.view[1]>175,JSON.stringify({w,h,measure}))
 record.sizes.push({w,h,...measure})
}
async function slider(p,key,x){
 await p.locator(key).focus()
 if(x===50||x===150)await p.keyboard.press(x===50?'Home':'End')
 else await p.locator(key).evaluate((node,v)=>{node.value=v;node.dispatchEvent(new Event('input',{bubbles:true}))},x)
 assert.equal(+(await p.inputValue(key)),x)
}
async function choose(p,code){
 await p.fill('#search',code)
 await p.waitForFunction(t=>document.querySelector('#ref').textContent.startsWith(t),code)
 await ready(p)
 assert.equal(await p.locator('.tile[aria-pressed=true]').getAttribute('data-id'),code)
}
async function score(p){
 await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))))
 return p.evaluate(()=>{
  const canvas=document.querySelector('#viewer'),g=canvas.getContext('webgl2')
  const pixels=new Uint8Array(g.drawingBufferWidth*g.drawingBufferHeight*4)
  g.readPixels(0,0,g.drawingBufferWidth,g.drawingBufferHeight,g.RGBA,g.UNSIGNED_BYTE,pixels)
  let count=0,w=0,h=0,x0=1e5,y0=1e5,sig=0,columns=[0,0,0]
  for(let i=0;i<pixels.length;i+=4){
   if(pixels[i+3]<225)continue
   const x=i/4%g.drawingBufferWidth,y=(i/4/g.drawingBufferWidth)|0
   sig=(Math.imul((sig^pixels[i]),16777619)+x+y)>>>0
   columns[(3*x/g.drawingBufferWidth)|0]++
   count++;x0=Math.min(x0,x);y0=Math.min(y0,y)
   w=Math.max(x,w);h=Math.max(y,h)
  }
  return {count,sig,columns,left:x0,top:g.drawingBufferHeight-h-1,bottom:y0,right:g.drawingBufferWidth-w-1}
 })
}
const common=p=>{p.on('request',r=>{if(!/^(file|blob|data):/.test(r.url()))record.offline.push(r.url().split('/')[0])});p.on('pageerror',e=>record.issues.push(e.message.slice(0,190)))}
async function run(){
 const b=await chromium.launch(options)
 try{
  const p=await page(b,1440,900,'013');common(p)
  await ready(p);await snap(p,'editor')
  await dimension(p,1440,900)
  assert.equal(await p.getAttribute('#gust','aria-checked'),'false')
  const base=await score(p)
  assert(base.count>18000)
  await p.click('#gust');await sleep(465)
  const moving=await score(p)
  assert(moving.sig!==base.sig)
  await p.click('#gust');await sleep(196)
  assert.equal((await score(p)).sig,base.sig)
  await p.focus('#viewer');await p.keyboard.press('ArrowRight');await sleep(184)
  assert.notEqual((await score(p)).sig,base.sig)
  await p.click('#fit');await sleep(166)
  const recentred=await score(p);assert(Math.abs(base.count-recentred.count)<55)
  await p.click('#compare');await snap(p,'comparison')
  const triple=await score(p);assert(triple.columns.every(n=>n>470))
  record.other.push({base,moving,triple})
  await p.click('#compare')
  await save(p,'#set')
  for(let i of [0,1,2]){
   await p.click('#level [data-v="'+i+'"]')
   assert.equal((await p.textContent('#triangles')).replaceAll(',',''),String(records[12].counts[i]))
   await save(p,'#save')
  }
  await p.selectOption('#family','Autumn')
  assert.equal(await p.textContent('#total'),'10')
  await p.fill('#search','maple')
  assert.equal(await p.textContent('#total'),'2')
  await p.click('#next');assert((await title(p)).startsWith('033'))
  await p.click('#prev');assert((await title(p)).startsWith('032'))
  await p.fill('#search','no tree');assert(await p.isVisible('#empty'))
  await p.click('#clear');assert.equal(await p.textContent('#total'),'100')
  await choose(p,'033');await slider(p,'#height',150);await slider(p,'#spread',50)
  await p.click('#palette [data-v="1"]')
  await save(p,'#set')
  await p.click('#reset');assert.equal(await p.inputValue('#height'),'100')
  await p.fill('#search','')
  await choose(p,'097')
  for(const [w,h]of [[1064,760],[1024,695],[900,696],[896,698],[700,880],[605,932],[390,844],[375,812],[320,670]]){
   await p.setViewportSize({width:w,height:h})
   await sleep(135)
   await dimension(p,w,h)
   if(w===390)await snap(p,'phone',true)
  }
  await p.click('#browse');await p.fill('#search','');await p.selectOption('#family','Palms')
  assert(await p.isVisible('.tile[data-id="086"]'))
  await p.click('.tile[data-id="086"]')
  await ready(p)
  assert(await p.locator('#library').isHidden())
  await p.click('#browse');await p.keyboard.press('Escape')
  assert(await p.locator('#library').isHidden())
  await p.setViewportSize({width:1070,height:744})
  await p.selectOption('#family','')
  await p.fill('#search','')
  let rows=full?records:[records[0],records[13],records[25],records[32],records[45],records[50],records[62],records[70],records[81],records[99]]
  for(let rec of rows){
   await choose(p,rec.id)
   await p.click('#reset')
   await sleep(87)
   const m=await score(p)
   assert(m.count>985&&Math.min(m.left,m.top,m.bottom,m.right)>=1,rec.id+' '+JSON.stringify(m))
   const k=Number(rec.id)
   await slider(p,'#height',k%2===0?150:50)
   await slider(p,'#spread',k%2===0?50:150)
   await p.click('#palette [data-v="'+(1+k%3)+'"]')
   await save(p,'#set')
   record.trees.push({id:rec.id,pixels:m,last:record.files.at(-1)})
   if(k%10===0)console.log('Saved',k)
  }
  await p.close()
  assert(!record.offline.length&&!record.issues.length)
  console.log('Editor OK',record.trees.length,record.files.length)
 }finally{
  fs.writeFileSync(dest+'/results.json',JSON.stringify(record,null,2))
  await b.close()
 }
}
run().catch(e=>{console.error(e);process.exitCode=1})
