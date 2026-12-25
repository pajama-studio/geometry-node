// Re-render the same stage of Double take for the catalogue only. Actors stay bit-identical.
const {W,K}=process.env,p=require('path'),fs=require('fs'),sharp=require('sharp')
;(async()=>{for(let i=2;i<=100;i++){
 const k=String(i).padStart(3,'0'),raw=p.join(W,'strips',k,'0.png')
 const dest=p.join(K,'Studio/Actions',k,'0.webp')
 const b=await sharp(raw).resize(200,166).webp({quality:81,alphaQuality:90}).toBuffer()
 fs.writeFileSync(dest,b)
}console.log('Refreshed 99 on-model mug thumbnails')})().catch(e=>{console.error(e);process.exitCode=1})
