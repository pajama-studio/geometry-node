/* Verify actual mixed levels through the railway joint at the inspection car. */
const path=require('path'),fs=require('fs'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const {chromium}=require('playwright'),esbuild=require('esbuild'),sharp=require('sharp')
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const {W,K,R,UNPACK,NODE_PATH,COVERFONTS}=process.env,root=UNPACK||K
const read=p=>JSON.parse(fs.readFileSync(p,'utf8')),sha=bytes=>crypto.createHash('sha256').update(bytes).digest('hex')
const stage=read(path.join(root,'Route-layouts.json'))[4]
const catalogue=read(path.join(R,'Engineering/catalogue.json')).library
const levels=['Near','Mid','Far']
const files=[],rows=[]
const ink='#121212',purple='#6f3db4',lime='#c4db22',bg='#f4f3ed'
for(const [file,fam] of [['nunito-950','Heavy'],['nunito-820','Round'],['jetbrains-mono-750','Mono']]){
 assert.ok(GlobalFonts.registerFromPath(path.join(COVERFONTS||'../shop-cats/build/temp',file+'.ttf'),fam))
}
const sheet=createCanvas(1952,1382),g=sheet.getContext('2d')
function box(x,y,w,h,col){g.fillStyle=col;g.fillRect(x,y,w,h)}
function label(s,x,y,size,f='Round',col=ink,align='left'){
 g.fillStyle=col;g.font=size+'px '+f;g.textBaseline='alphabetic';g.textAlign=align
 g.fillText(s,x,y)
 const w=g.measureText(s).width
 assert.ok(x+(align==='left'?w:align==='center'?w/2:0)<sheet.width-6,s)
}
async function main(){
 box(0,0,1952,1382,bg);box(30,31,14,74,lime)
 label('At the rail joint',63,88,65,'Heavy')
 label('Longwind   /   Old Railway   /   Forward axle',1916,79,29,'Mono',purple,'right')
 label('Rows change the postal car. Columns change the straight track and bridge together.',31,151,31)
 label('CAR  ↓',27,224,28,'Mono',ink)
 for(const [i,detail] of levels.entries()){
  label('Track   /   '+detail,452+594*i,222,32,'Heavy',ink,'center')
  label(detail,30,412+i*346,38,'Heavy',purple)
 }
 const js=esbuild.buildSync({entryPoints:['rail-photo.mjs'],bundle:true,write:false,nodePaths:NODE_PATH.split(path.delimiter),minify:true}).outputFiles[0].text
 const opts={headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking','--no-first-run']}
 if(!fs.existsSync(chromium.executablePath()))opts.executablePath='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
 const browser=await chromium.launch(opts)
 try{
  const page=await browser.newPage({offline:true})
  const errors=[];page.on('pageerror',e=>errors.push(e.message))
  await page.addScriptTag({content:js})
  for(const [i,detail]of levels.entries())for(const id of [82,83,85]){
   const pos=stage.placements.find(q=>q.id===id)
   const layer=catalogue[id-1].levels[i]
   const bytes=fs.readFileSync(path.join(root,layer.url))
   assert.equal(layer.sha256,sha(bytes))
   files.push({detail,path:layer.url,sha256:layer.sha256,tag:pos.tag,triangles:layer.triangles,xyz:pos.xyz})
   await page.evaluate(async a=>window.part(...a),[bytes.toString('base64'),pos])
  }
  for(const [r,car]of levels.entries())for(const [c,track]of levels.entries()){
   const pair=[]
   const faces=files[3*r+2].triangles+files[3*c].triangles+files[3*c+1].triangles
   for(const flip of [false,true]){
    const a=await page.evaluate(opts=>window.photo(...opts),[r,c,flip])
    assert.equal(a.faces,faces)
    assert.equal(a.drawn,a.faces+a.additional)
    const pic=Buffer.from(a.image,'base64')
    pair.push({pic,buffer:await sharp(pic).removeAlpha().raw().toBuffer()})
   }
   const [a,b]=pair.map(v=>v.buffer)
   let above2=0,above16=0,peak=0
   for(let k=0;k<a.length;k+=3){
    let d=0
    for(let ch=0;ch<3;ch++)d=Math.max(d,Math.abs(a[k+ch]-b[k+ch]))
    peak=Math.max(peak,d)
    above2+=d>2;above16+=d>16
   }
   const x=164+c*594,y=244+r*346
   box(x-1,y-1,578,329,ink)
   g.drawImage(await loadImage(pair[0].pic),x,y,576,327)
   rows.push({car,track,faces,above2,above16,peak,sha256:[sha(a),sha(b)]})
  }
  assert.deepEqual(errors,[])
 }finally{await browser.close()}
 const changed=rows.reduce((n,q)=>n+q.above2,0)
 const pixels=720*408*9
 box(0,1295,1952,87,ink)
 label('082 + 083 + 085',30,1352,31,'Mono',lime)
 label('Same camera across all nine combinations. Original GLBs at their supplied positions.',372,1352,31,'Round',bg)
 const result=await sheet.encode('jpeg',95)
 const filename='Mixed-rail.jpg'
 fs.writeFileSync(path.join(R,'Visual-review',filename),result)
 fs.writeFileSync(path.join(W,'mixed-rail.json'),JSON.stringify({filename,sha256:sha(result),method:'WebGL 2 opaque primitive and triangle order reversal. Isolated ID 085 over ID 082 at the ID 083 joint. Original placement data. Images show the forward order.',width:720,height:408,pixels,changed,files,rows},null,1)+'\n')
 console.log('Rail detail:',changed,'of',pixels,'pixels above 2/255',rows.map(q=>q.above2))
}
main().catch(e=>{console.error(e);process.exitCode=1})
