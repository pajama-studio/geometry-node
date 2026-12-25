/* Compare decoded video to the source and inspect each mechanical movement in its own area. */
const fs=require('node:fs'),{join}=require('node:path'),assert=require('node:assert/strict')
const {spawn}=require('node:child_process'),{once}=require('node:events'),crypto=require('node:crypto'),sharp=require('sharp')
const {H,W}=process.env
const summary=JSON.parse(fs.readFileSync(join(W,'reel-verify.json')))
const path=join(H,summary.path)
const panes={A:[16,96],B:[752,96],C:[16,620],D:[752,620]}
const zones=[
 ['A','Windpump fan',255,25,270,252],
 ['B','Waterwheel',84,73,414,374],
 ['C','Mill sails',407,88,230,209],
 ['C','Gate',196,297,132,123],
 ['D','Signal arm',564,44,78,101],
 ['D','Trolley lever',306,198,116,85],
 ['D','Barrier',476,172,205,120],
 ['A','Still area',42,310,120,96],
 ['B','Still area',554,33,135,84],
 ['C','Still area',43,104,114,119],
 ['D','Still area',23,118,118,110]
].map(([pane,part,x,y,width,height])=>({pane,part,x,y,width,height,pixelDeltasOver32:[]}))
const {width,height}=summary.stream
const frameBytes=width*height*3
const step=6
const hash=data=>crypto.createHash('sha256').update(data).digest('hex')
const fidelity=[]
async function inspect(buf,first,k){
 for(const zone of zones){
  const [a,b]=panes[zone.pane]
  let active=0
  for(let y=b+zone.y;y<b+zone.y+zone.height;y++){
   let left=(y*width+a+zone.x)*3
   for(let x=0;x<zone.width;x++,left+=3){
    if(Math.max(Math.abs(first[left]-buf[left]),Math.abs(first[left+1]-buf[left+1]),Math.abs(first[left+2]-buf[left+2]))>32)active++
   }
  }
  zone.pixelDeltasOver32.push(active)
 }
 if(k%48===0||k===186){
  for(const [name,[a,b]]of Object.entries(panes)){
   const png=join(W,'motion-panes',name,String(k+1).padStart(3,'0')+'.png')
   const rgb=await sharp(png).removeAlpha().raw().toBuffer()
   assert.equal(rgb.length,720*454*3)
   let ss=0,abs=0
   for(let y=0;y<454;y++){
    let pos=((y+b)*width+a)*3,src=y*720*3
    for(let x=0;x<720*3;x++){
     const d=buf[pos+x]-rgb[src+x]
     ss+=d*d; abs+=Math.abs(d)
    }
   }
   fidelity.push({frame:k+1,pane:name,decodedReference:hash(rgb),rmse:+Math.sqrt(ss/rgb.length).toFixed(4),mae:+(abs/rgb.length).toFixed(4)})
  }
 }
}
async function main(){
 assert.equal(hash(fs.readFileSync(path)),summary.sha256)
 assert.equal(summary.unique,192)
 const proc=spawn('ffmpeg',['-v','error','-nostdin','-threads','1','-filter_threads','1','-i',path,'-map','0:v:0','-vf','select=not(mod(n\\,'+step+'))','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','pipe:1'],{stdio:['ignore','pipe','inherit']})
 const ended=once(proc,'close')
 let buf=Buffer.alloc(frameBytes),first,off=0,n=0
 for await(const chunk of proc.stdout){
  let begin=0
  while(begin<chunk.length){
   let count=Math.min(chunk.length-begin,frameBytes-off)
   chunk.copy(buf,off,begin,begin+count)
   off+=count;begin+=count
   if(off===frameBytes){
    if(!first)first=Buffer.from(buf)
    await inspect(buf,first,n*step)
    off=0;n++
   }
  }
 }
 assert.equal((await ended)[0],0)
 assert.equal(off,0);assert.equal(n,32);assert.equal(fidelity.length,20)
 for(const z of zones)z.peak=Math.max(...z.pixelDeltasOver32)
 const result={clipSha256:summary.sha256,frames:n,step,panes,zones,fidelity,description:'Offset in pixels from each pane. Count pixels differing from decoded frame one by over 32 of 255 in any RGB channel. Compare five directly decoded frames of each pane against the corresponding source images.'}
 fs.writeFileSync(join(W,'reel-review.json'),JSON.stringify(result,null,1)+'\n')
 const peak=Math.max(...fidelity.map(r=>r.mae))
 console.log('RGB MAE up to',peak,'of 255. Active pixels per area:',zones.map(r=>r.peak))
 assert.ok(peak<6)
 for(const z of zones.slice(0,7)){
  const floor=zones.find(r=>r.pane===z.pane&&r.part==='Still area')
  assert.ok(z.peak>200&&z.peak/(z.width*z.height)>10*floor.peak/(floor.width*floor.height),z.part)
 }
}
main().catch(e=>{console.error(e);process.exitCode=1})
