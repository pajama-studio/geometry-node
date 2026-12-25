/* Four native Cycles views in lockstep, with the first and closing pose measured. */
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const path=require('path'),fs=require('fs'),{execFileSync}=require('child_process'),assert=require('node:assert/strict')
const sharp=require('sharp'),crypto=require('crypto'),{W,H}=process.env,{join}=path
const src=join(W,'motion-panes'),mask=join(W,'reel-paper.png'),dest=join(H,'Listing/Preview')
const fonts=process.env.COVERFONTS||'../shop-cats/build/temp'
for(const [font,family] of [['nunito-950','Heavy'],['nunito-820','Round'],['jetbrains-mono-750','Mono']]){
 if(!GlobalFonts.registerFromPath(join(fonts,font+'.ttf'),family))throw Error(font)
}
const B='#f4f3ed',P='#fffef8',I='#121212',V='#6f3db4',L='#c4db22',G='#4e4b55'
const slots=[['A','02','Salt Lake','Windpump fan'],['B','03','The Glen','Waterwheel'],['C','04','Barley Farm','Sails and gate'],['D','05','Old Railway','Signal, lever and barrier']]
const cn=createCanvas(1488,1144),g=cn.getContext('2d')
function box(x,y,w,h,c){g.fillStyle=c;g.fillRect(x,y,w,h)}
function text(s,x,y,size,font='Round',colour=I,align='left',limit=2000){
 g.fillStyle=colour;g.textAlign=align;g.textBaseline='alphabetic';g.font=size+'px '+font
 const a=g.measureText(s).width
 if(a>limit)g.font=(size*limit/a)+'px '+font
 g.fillText(s,x,y);return g.measureText(s).width
}
function at(i){return [16+i%2*736,96+Math.floor(i/2)*524]}
const sha=p=>crypto.createHash('sha256').update(p).digest('hex')
const frame=(key,n)=>join(src,key,String(n).padStart(3,'0')+'.png')
async function draw(){
 box(0,0,1488,1144,B)
 const w=text('Longwind',20,67,71,'Heavy')
 text('.',20+w,67,71,'Heavy',V)
 box(412,22,2,46,I)
 text('The Fourth Harbour Post Road',447,56,32,'Round')
 box(1138,20,334,54,L)
 text('7 MOVING PARTS',1305,57,26,'Mono',I,'center')
 for(const [i,[key,n,title,sub]]of slots.entries()){
  const [x,y]=at(i)
  box(x-1,y-1,722,512,I);box(x,y,720,510,P)
  box(x,y+454,720,2,I)
  text(n,x+19,y+492,24,'Mono',V)
  text(title,x+72,y+494,32,'Heavy')
  text(sub,x+700,y+491,25,'Round',G,'right',353)
 }
 fs.writeFileSync(mask,await cn.encode('png'))
 for(const [i,[key]]of slots.entries()){
  const [x,y]=at(i)
  const p=await loadImage(process.argv[2]==='proof'?join(W,'preview/Pane'+key+'001.png'):frame(key,1))
  assert.equal(p.width,720);assert.equal(p.height,454)
  g.drawImage(p,x,y)
 }
 return cn.encode('jpeg',94)
}
async function close(key){
 const load=n=>sharp(frame(key,n)).removeAlpha().raw().toBuffer()
 const [a,b,m]=await Promise.all([load(1),load(193),load(77)])
 let max=0,rmse=0,above2=0,different=0
 for(let i=0;i<a.length;i++){
  const t=Math.abs(a[i]-b[i])
  if(t>max)max=t
  if(t>2)above2++
  rmse+=t*t
  if(Math.abs(a[i]-m[i])>8)different++
 }
 rmse=Math.sqrt(rmse/a.length)
 return {first:sha(a),closing:sha(b),max,rmse,above2,signalOver8At77:different}
}
async function run(){
 const jpg=await draw()
 if(process.argv[2]==='proof'){fs.writeFileSync(join(W,'preview/reel-layout.jpg'),jpg);return}
 fs.mkdirSync(dest,{recursive:true})
 const bench=[]
 for(const [key,id,name,parts]of slots){
  for(let i=1;i<=193;i++)assert(fs.statSync(frame(key,i)).size>1000)
  bench.push({id,name,parts,...await close(key)})
 }
 for(const item of bench){
  assert(item.signalOver8At77>750)
  assert(item.rmse<3,'Inspect loop boundary for '+item.name)
 }
 const destName='Longwind-in-motion.mp4',out=join(dest,destName)
 fs.writeFileSync(join(dest,'Longwind-in-motion.jpg'),jpg)
 const args=['-v','error','-nostdin','-y','-filter_complex_threads','1']
 for(const [key]of slots)args.push('-threads','1','-framerate','24','-start_number','1','-i',join(src,key,'%03d.png'))
 args.push('-threads','1','-framerate','24','-loop','1','-i',mask)
 const complex=slots.map(([k],i)=>{
  const [x,y]=at(i)
  return (i?'[s'+i+']':'[4:v]')+'['+i+':v]overlay=x='+x+':y='+y+':format=rgb:shortest=1[s'+(i+1)+']'
 }).join(';')+';[s4]scale=out_color_matrix=bt709,format=yuv420p[final]'
 args.push('-filter_complex',complex,'-map','[final]','-an','-vcodec','libx264','-threads','2','-preset','medium','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','24','-frames:v','192','-movflags','+faststart',out)
 execFileSync('ffmpeg',args)
 const audit=JSON.parse(execFileSync('ffprobe',['-v','error','-count_frames','-show_entries','stream=codec_name,width,height,codec_type,avg_frame_rate,nb_read_frames,duration,pix_fmt','-of','json',out],{encoding:'utf8'}))
 const [st]=audit.streams
 assert.equal(audit.streams.length,1);assert.equal(st.width,1488);assert.equal(st.height,1144);assert.equal(st.codec_name,'h264')
 assert.equal(+st.nb_read_frames,192);assert.equal(+st.duration,8);assert.equal(st.avg_frame_rate,'24/1')
 const encoded=execFileSync('ffmpeg',['-v','error','-threads','1','-i',out,'-map','0:v:0','-f','framehash','-hash','sha256','pipe:1'],{encoding:'utf8'})
 const frames=encoded.split('\n').filter(l=>/^0,/.test(l)).map(s=>s.split(',').at(-1).trim())
 const unique=new Set(frames).size
 assert.equal(frames.length,192)
 const data=fs.readFileSync(out),result={path:'Listing/Preview/'+destName,sha256:sha(data),bytes:data.length,stream:st,unique,measurements:bench,frames}
 fs.writeFileSync(join(W,'reel-verify.json'),JSON.stringify(result,null,1))
 console.log(destName,data.length,'bytes,',unique,'unique decoded frames',bench.map(q=>q.rmse.toFixed(4)))
}
run().catch(e=>{console.error(e);process.exitCode=1})
