// Private 4 s courier pose loop. Leave animations and geometry in this working directory only.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict')
const {scene,gauge}=require('./measure.cjs')
const {W}=process.env
async function record(){
 const {T,game,scale}=await scene()
 const compare=JSON.parse(fs.readFileSync(path.join(W,'Pip.json')))
 const pose=gauge(T,game,scale)
 const n=Math.round(game.animations.find(a=>a.name===compare.clip).duration*24)
 const names=Object.keys(compare.parts)
 const chunks=[]
 for(let i=0;i<n;i++){
  const f=pose(compare.clip,i/24,true)
  for(const k of names){
   const [v,ix]=f.parts[k]
   assert.deepEqual(ix,compare.parts[k].ix)
   const data=new Float32Array(v.length)
   for(let j=0;j<v.length;j+=3){
    data[j]=v[j];data[j+1]=-v[j+2];data[j+2]=v[j+1]-f.lo[1]
   }
   chunks.push(Buffer.from(data.buffer))
  }
 }
 fs.writeFileSync(path.join(W,'pip-motion.bin'),Buffer.concat(chunks))
 fs.writeFileSync(path.join(W,'pip-motion.json'),JSON.stringify({names,n,clip:compare.clip}))
 console.log(n,names.length)
}
record().catch(e=>{console.error(e);process.exitCode=1})
