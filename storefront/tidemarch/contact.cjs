const fs=require('fs'),sharp=require('sharp'),path=require('path'),p=(i)=>String(i).padStart(3,'0');
(async()=>{
 let imgs=[],w=123,n=10;
 for(let i=1;i<=100;i++){
  const q=sharp('build/portraits/'+p(i)+'.png'),m=await q.metadata();
  let {info,data}=await q.ensureAlpha().raw().toBuffer({resolveWithObject:true});
  let x0=m.width,x1=0,y0=m.height,y1=0;
  for(let j=0;j<data.length;j+=4)if(data[j+3]>75){const x=(j/4)%m.width,y=Math.floor(j/4/m.width);x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  if(Math.min(x0,y0,m.width-x1,m.height-y1)<10||Math.max(x1-x0,y1-y0)<269)throw new Error([p(i),x0,y0,x1,y1].join(' '))
  imgs.push({input:await q.resize(w,w).png().toBuffer(),left:(i-1)%n*w,top:Math.floor((i-1)/n)*w})
 }
 await sharp({create:{width:n*w,height:10*w,channels:3,background:'#f4f3ed'}}).composite(imgs).png().toFile('build/portraits.png')
})()
