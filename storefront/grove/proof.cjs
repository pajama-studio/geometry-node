const fs=require("fs"),sharp=require('sharp')
let path=process.argv[2],out=process.argv[3],cols=+process.argv[4],span=+process.argv[5],arr=process.argv.slice(6)
let list=arr.length>0?arr:fs.readdirSync(path).filter(p=>/\.png$/i.test(p)).sort()
async function run(){
let q=[]
for(let i=0;i<list.length;i++)q.push({left:i%cols*span,top:Math.floor(i/cols)*span,input:await sharp(path+'/'+list[i]).resize(span,span,{fit:'contain'}).png().toBuffer()})
await sharp({create:{width:cols*span,height:Math.ceil(list.length/cols)*span,channels:3,background:'#f4f3ed'}}).composite(q).jpeg({quality:93}).toFile(out)
}
run()
