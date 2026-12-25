const fs=require('fs'),path=require('path'),sharp=require('sharp'),{W}=process.env
const tight=process.env.DEPTH_CASE==='tight',source=path.join(W,tight?'narrow':'order')
async function main(){
 let checks=0,arr=[]
 for(const f of fs.readdirSync(source).filter(k=>k.endsWith('_1.png'))){
  const a=fs.readFileSync(path.join(source,f.replace('_1.png','_0.png'))),b=fs.readFileSync(path.join(source,f));checks++
  if(a.equals(b))continue
  const {data:A,info:{width:w,height:h}}=await sharp(a).removeAlpha().raw().toBuffer({resolveWithObject:true})
  const B=await sharp(b).removeAlpha().raw().toBuffer()
  const hit=new Uint8Array(w*h)
  let peak=0,pixels=0,bright=0,seed=0,worstAt=[]
  for(let i=0;i<h*w;i++){
   const t=i*3,v=Math.max(Math.abs(A[t]-B[t]),Math.abs(A[t+1]-B[t+1]),Math.abs(A[t+2]-B[t+2]))
   if(v>2){hit[i]=1;pixels++}
   if(v>16)bright++
   if(v>peak){peak=v;seed=i;worstAt=[i%w,Math.floor(i/w)]}
  }
  let max=0
  for(let k=0;k<h*w;k++){
   if(!hit[k])continue
   const st=[k];hit[k]=0;let size=0
   while(st.length){
    const i=st.pop();size++
    for(let j of [i-1,i+1,i-w,i+w,i-w-1,i-w+1,i+w+1,i+w-1]){
     if(hit[j]&&Math.abs((j%w)-(i%w))<=1){st.push(j);hit[j]=0}
    }
   }
   if(max<size)max=size
  }
  if(pixels)arr.push({view:f.split('_1.png')[0],pixels,max,bright,peak,worstAt})
 }
 const report={checks,definition:'8-connected components with max RGB delta above 2 on an 8-bit scale. Transparent draw order fixed.',rows:arr.sort((a,b)=>b.max-a.max)}
 if(process.argv[2]==='final')fs.writeFileSync(path.join(W,tight?'narrow-regions.json':'regions.json'),JSON.stringify(report,null,1))
 console.log('checked',checks,'affected',arr.length,'largest',JSON.stringify(arr.slice(0,6)))
}
main().catch(e=>{console.error(e);process.exitCode=1})
