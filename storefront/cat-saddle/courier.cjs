// Coverage probes at the native authored rate. Game runtime, simulation and network stay out of this check.
const {LIFT,W,CATGLB}=process.env,fs=require('fs'),path=require('path')
const {scene,gauge}=require(path.join(LIFT,'measure.cjs'))
async function sweep(){
 const {T,game,scale}=await scene(0,CATGLB)
 const get=gauge(T,game,scale)
 const output=[]
 for(let name of ['Take a seat','Sitting','Window watch']){
  const clip=game.animations.find(a=>a.name===name),count=Math.round(clip.duration*24)+1
  const samples=[]
  for(let f=0;f<count;f++){
   const mesh=get(name,f/24,true)
   const h=mesh.lo[1],p=mesh.parts.Torso[0]
   let minX=99,maxX=-99,minZ=99,maxZ=-99,near=0
   let fitX=0,fitZ=-99,fitA=99
   for(let i=0;i<p.length;i+=3){
    if(p[i+1]-h<.046){
     fitX=Math.max(fitX,Math.abs(p[i]))
     fitZ=Math.max(fitZ,p[i+2]);fitA=Math.min(fitA,p[i+2])
    }
    if(p[i+1]-h>.005)continue
    near++
    minX=Math.min(minX,p[i]);maxX=Math.max(maxX,p[i])
    minZ=Math.min(minZ,p[i+2]);maxZ=Math.max(maxZ,p[i+2])
   }
   let tailLow=99,tailAft=99,tailForward=-99,tailX=0
   const t=mesh.parts.Tail[0]
   for(let i=0;i<t.length;i+=3){
    tailLow=Math.min(tailLow,t[i+1]-h);tailX=Math.max(tailX,Math.abs(t[i]))
    tailAft=Math.min(tailAft,t[i+2]);tailForward=Math.max(tailForward,t[i+2])
   }
   samples.push({frame:f,h,near,minX,maxX,minZ,maxZ,fitX,fitA,fitZ,tailLow,tailAft,tailForward,tailX})
  }
  const keys=Object.keys(samples[0]).slice(1)
  let limits={}
  for(const k of keys){
   const v=samples.map(c=>c[k])
   limits[k]=[Math.min(...v),Math.max(...v)]
  }
  output.push({name,count,limits})
 }
 fs.writeFileSync(path.join(W,'courier-check.json'),JSON.stringify({scale,output},null,2))
 for(const q of output)console.log(q.name,q.count,Object.fromEntries(Object.entries(q.limits).filter(([k])=>['h','minX','minZ','maxZ','tailLow','tailX','tailAft'].includes(k)).map(([k,v])=>[k,v.map(x=>+x.toFixed(4))])))
}
sweep().catch(e=>{console.error(e);process.exitCode=1})
