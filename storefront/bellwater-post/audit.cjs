// Reopen the client archive with a second decoder, cross-check every scene and the cut.
const fs=require('fs'),p=require('path'),sharp=require('sharp')
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const assert=require('node:assert/strict')
const {createHash}=require('node:crypto')
const {colors}=require('./engraving.cjs')
const {BW,POST}=process.env
const {join}=p
const code=i=>String(i).padStart(3,'0'),sha=b=>createHash('sha256').update(b).digest('hex')
const name=i=>code(i)+'.webp'
const distance=(a,b)=>{let u=0;for(let i=0;i<a.length;i++)u+=Math.abs(a[i]-b[i]);return u/a.length}
function verifyCut(data){
 assert.equal(data.length,512*512)
 let zeros=0,edges=0,solid=0
 for(let y=0;y<512;y++)for(let x=0;x<512;x++){
   let q=data[y*512+x]
   if(q===0)zeros++;else if(q===255)solid++;else edges++
   if(x<6||x>=506||y<6||y>=506)assert.equal(q,0,'Stray opacity')
   else if(x>=14&&x<498&&y>=14&&y<498)assert.equal(q,255,'Interior hole')
   assert.equal(q,data[x*512+511-y],'Nonsymmetric cut')
 }
 assert.equal(zeros,18228)
 assert.equal(edges,2028)
 const segments=[]
 for(const [x0,y0,dx,dy] of [[0,9,1,0],[0,502,1,0],[9,0,0,1],[502,0,0,1]]){
   let last=false,count=0
   for(let i=0;i<512;i++){
      const alpha=data[(y0+dy*i)*512+x0+dx*i],cur=alpha>=128
      if(cur&&!last)count++
      if(i>=18&&i<=493&&(i-18)%25===0)assert.equal(alpha,255)
      if(i>=6&&i<=506&&(i-6)%25===0)assert.equal(alpha,0)
      last=cur
   }
   segments.push(count);assert.equal(count,20)
 }
 return {transparentPixels:zeros,edgePixels:edges,opaquePixels:solid,teethPerSide:segments}
}
async function magnify(plate,master){
 const a=await sharp(plate).extract({left:33,top:33,width:446,height:396}).removeAlpha().resize(36,32,{fit:'fill'}).raw().toBuffer()
 const m=await sharp(master).resize(450,400,{fit:'fill'}).raw().toBuffer()
 const b=await sharp(m,{raw:{width:450,height:400,channels:3}}).extract({left:2,top:2,width:446,height:396}).resize(36,32,{fit:'fill'}).raw().toBuffer()
 return [a,b]
}
function checkPicture(a,b){
 const mae=distance(a,b)
 assert.ok(mae<5.2,'Incorrect picture or aperture '+mae.toFixed(3))
 let sum=0,sq=0,n=0
 for(let j=0;j<a.length;j+=3){let x=.2126*a[j]+.7152*a[j+1]+.0722*a[j+2];sum+=x;sq+=x*x;n++}
 let contrast=Math.sqrt(sq/n-(sum/n)**2)
 assert(contrast>14,'Low-contrast or empty picture')
 return {mae:+mae.toFixed(4),contrast:+contrast.toFixed(3)}
}
function verifyInking(data,s){
 const rgb=colors[s-1][0].slice(1).match(/../g).map(h=>parseInt(h,16))
 let avg=[0,0,0],count=0
 for(let y=438;y<441;y++)for(let x=112;x<375;x++){
   let offset=4*(512*y+x)
   for(let t=0;t<3;t++)avg[t]+=data[offset+t]
   count++
 }
 const err=Math.max(...avg.map((v,k)=>Math.abs(v/count-rgb[k])))
 assert.ok(err<12,'Incorrect series ink '+err)
 return +err.toFixed(3)
}
async function verify(){
 const trial=process.argv[2]==='trial'
 const src=trial?POST:join(BW,'game-test')
 const cfg=JSON.parse(fs.readFileSync(join(BW,'catalogue.json')))
 const index=trial?cfg.index:JSON.parse(fs.readFileSync(join(src,'index.json')))
 if(!trial){
    const names=index.map(r=>name(r.id))
    assert.deepEqual(index,cfg.index)
    assert.deepEqual(fs.readdirSync(src).sort(),[...names,'index.json'].sort())
    assert.equal(names.length,new Set(names).size)
    assert.equal(names.length,100)
 }
 const result={decoded:0,images:[],checks:{},series:[],pairs:0}
 const thumbs=[],hash=new Set(),pixHash=new Set(),panels=[],digits=[new Map(),new Map(),new Map()]
 let lastMask,refA,refB
 for(let i=1;i<=100;i++){
   const plate=join(src,name(i)),master=join(POST,'Masters',code(i)+'.png')
   if(trial&&(!fs.existsSync(plate)||!fs.existsSync(master)))continue
   let img=sharp(plate)
   const meta=await img.metadata()
   assert.equal(meta.format,'webp')
   assert.deepEqual([meta.width,meta.height,meta.hasAlpha,meta.channels],[512,512,true,4])
   const file=fs.readFileSync(plate),digest=sha(file)
   assert(!hash.has(digest));hash.add(digest)
   const data=await img.raw().toBuffer(),alpha=Buffer.alloc(512*512)
   for(let t=0;t<alpha.length;t++)alpha[t]=data[4*t+3]
   const h=sha(alpha)
   result.cut=verifyCut(alpha)
   if(lastMask)assert.equal(lastMask,h)
   lastMask=h
   const [a,b]=await magnify(plate,master)
   const match=checkPicture(a,b)
   const inkError=verifyInking(data,index[i-1].series)
   // Test the serial independently of the picture and of the footer color.
   // Compare equal digits per column across series. Each glyph belongs to the
   // same 3-digit typographic grid, regardless of its source scene.
   const paper=colors[index[i-1].series-1][2],ink=colors[index[i-1].series-1][0]
   const lum=h=>h.slice(1).match(/../g).map(x=>parseInt(x,16)).reduce((a,b)=>a+b,0)/3
   const mid=(lum(paper)+lum(ink))/2
   for(let col=0;col<3;col++){
     let field=[],start=[401,424,446][col],end=[424,446,470][col]
     for(let y=441;y<477;y++)for(let x=start;x<end;x++){
        let off=4*(512*y+x)
        field.push(+(data[off]+data[off+1]+data[off+2]>3*mid))
     }
     assert(field.reduce((a,b)=>a+b,0)>65,'Missing serial at '+i)
     const expected=code(i)[col]
     if(!digits[col].has(expected))digits[col].set(expected,[])
     digits[col].get(expected).push(field)
   }
   const px=sha(a);assert(!pixHash.has(px));pixHash.add(px)
   if(!refA)refA=a;else if(!refB)refB=b
   result.images.push({id:i,sha256:digest,bytes:file.length,...match,inkError})
   thumbs.push({i,a})
   result.decoded++
 }
 result.cut.sha256=lastMask
 result.serials=digits.map((group,col)=>{
    let maxWithin=0,minBetween=1
    for(let [a,bits] of group.entries())for(let field of bits){
       for(let [b,others] of group.entries()){
         let diff=distance(field,others[0])
         if(a===b)maxWithin=Math.max(maxWithin,diff)
         else minBetween=Math.min(minBetween,diff)
       }
    }
    if(!trial)assert.ok(maxWithin<minBetween,'Serial glyphs could not be separated in column '+col)
    return {column:col+1,glyphs:group.size,maxWithin:+maxWithin.toFixed(5),minBetween:+minBetween.toFixed(5)}
 })
 assert.throws(()=>verifyCut(Buffer.alloc(512*512,255)))
 assert.throws(()=>checkPicture(refA,refB))
 assert.throws(()=>checkPicture(Buffer.alloc(refA.length,128),Buffer.alloc(refA.length,128)))
 result.checks={flatAlphaRejected:true,wrongMasterRejected:true,blankFrameRejected:true}
 let nearest=[]
 for(let j=1;j<thumbs.length;j++)for(let k=0;k<j;k++){
   let err=distance(thumbs[j].a,thumbs[k].a)
   result.pairs++
   assert(err>6.4,'Near duplicate at '+thumbs[k].i+' '+thumbs[j].i)
   nearest.push({ids:[thumbs[k].i,thumbs[j].i],mae:+err.toFixed(3)})
 }
 result.similar=nearest.sort((x,y)=>x.mae-y.mae).slice(0,10)
 result.meanError=+(result.images.reduce((a,b)=>a+b.mae,0)/result.images.length).toFixed(4)
 result.maxError=Math.max(...result.images.map(i=>i.mae))
 result.minContrast=Math.min(...result.images.map(i=>i.contrast))
 result.minBytes=Math.min(...result.images.map(i=>i.bytes))
 result.maxBytes=Math.max(...result.images.map(i=>i.bytes))
 result.byteSum=result.images.reduce((a,b)=>a+b.bytes,0)
 result.series=Array.from({length:10},(_,j)=>result.images.filter(e=>Math.ceil(e.id/10)===j+1).length)
 if(!trial){
   assert.equal(result.decoded,100)
   assert.equal(result.pairs,4950)
   assert(result.series.every(q=>q===10))
   const dest=join(POST,'Verification')
   fs.mkdirSync(dest,{recursive:true})
   fs.writeFileSync(join(dest,'Art-check.json'),JSON.stringify(result,null,2)+'\n')
   const canvas=createCanvas(1448,736),g=canvas.getContext('2d')
   for(let u of [0,1]){
     g.fillStyle=u?'#121212':'#fffef8';g.fillRect(724*u,0,724,736)
   }
   for(let i=1;i<=100;i++){
      const x=15+(i-1)%10*70,y=21+Math.floor((i-1)/10)*70
      const pixels=await sharp(join(src,name(i))).resize(64).png().toBuffer()
      const image=await loadImage(pixels)
      for(let u of [0,1])g.drawImage(image,x+724*u,y,64,64)
   }
   fs.writeFileSync(join(dest,'64px.png'),canvas.toBuffer('image/png'))
 }
 const {images,similar,...main}=result
 console.log(JSON.stringify({...main,similar:similar.slice(0,4)}))
}
verify().catch(e=>{console.error(e);process.exitCode=1})
