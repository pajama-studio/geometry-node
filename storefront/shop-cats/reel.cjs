// Display every frame of each actual Blender scene at its authored 24 fps.
const {plate,ink,paper,cream,lime,plum,dust}=require('./plates.cjs')
const fs=require('fs'),p=require('path'),sharp=require('sharp')
const join=p.join,{W,OUT}=process.env,sub=require('child_process')
const list=[
 ['Double-Take',133,'Pip','001','BAKEHOUSE',['One push.','A quick look.','One more push.'],'Double take'],
 ['Side-A',73,'Domino','012','RECORD SHOP',['Wait.','Play that','part again.'],'Side A'],
 ['Special-Delivery',89,'Smoke','024','BOOKBINDER',['Something in','that parcel','smells familiar.'],'Special delivery'],
 ['Make-Biscuits',69,'Latte','043','TEA ROOM',['A little more','kneading on','this side.'],'Make biscuits'],
 ['If-It-Fits',127,'Biscuit','007','BAKEHOUSE',['Lovely bed.','I’ll take','the box.'],'If it fits']]
const dir=join(W,'plates')
async function side(row,i){
 const [id,n,name,tag,shop,lines,scene]=row
 const {box,head,txt,png,mark,dot,rule}=plate(1600,900,paper,51)
 await mark(43,80,35)
 head('Shop Cats',38,172,70)
 txt(tag+'  /  '+shop,43,304,21,'Mono',plum)
 head(name,37,392,name.length<6?85:75)
 lines.forEach((s,j)=>txt(s,43,482+j*47,38,'Body',ink,'left',-.77))
 box(41,741,328,54,12,ink)
 txt(scene,205,777,26,'Body',cream,'center')
 for(let j=0;j<5;j++)box(42+67*j,832,59,9,4,j===i?plum:'#d6d1c2')
 png(id+'-art')
 const input=join(W,'high',id,fs.readdirSync(join(W,'high',id)).sort().at(1))
 const img=await sharp(input).resize(1184,900).png().toBuffer()
 await sharp(join(dir,id+'-art.png')).composite([{input:img,top:0,left:416}]).jpeg({quality:90}).toFile(join(dir,id+'-test.jpg'))
}
function run(cmd,args){
 const result=sub.spawnSync(cmd,args,{stdio:'inherit'})
 if(result.status!==0)throw Error('Command failed on '+cmd+' '+args.slice(-1))
}
function video(){
 let inputs=[],filters=[],i=0
 for(const [id,n]of list){
   const folder=join(W,'frames',id)
   const images=fs.readdirSync(folder).filter(x=>x.endsWith('.png'))
   if(images.length!==n)throw Error('Missing frames for '+id)
   inputs.push('-threads','2','-framerate','24','-i',join(folder,'%03d.png'),'-loop','1','-framerate','24','-i',join(dir,id+'-art.png'))
   filters.push('['+(2*i)+':v]scale=1184:900:flags=lanczos,setsar=1[frame'+i+']')
   filters.push('['+(2*i+1)+':v]setsar=1[base'+i+']')
   filters.push('[base'+i+'][frame'+i+']overlay=x=416:y=0:shortest=1,format=yuv420p[cut'+i+']')
   i++
 }
 inputs.push('-loop','1','-framerate','24','-t','2.5','-i',join(dir,'end.png'))
 filters.push('[10:v]scale=1600:900:flags=lanczos,setsar=1,format=yuv420p[outro]')
 filters.push('[cut0][cut1][cut2][cut3][cut4][outro]concat=n=6:v=1:a=0[final]')
 const out=join(OUT,'Listing/Preview/Shop-Cats-5-stories.mp4')
 run('ffmpeg',['-loglevel','error','-nostdin','-y',...inputs,'-filter_complex_threads','3','-filter_complex',filters.join(';'),'-map','[final]','-an','-c:v','libx264','-threads','4','-crf','16','-preset','medium','-r','24','-pix_fmt','yuv420p','-movflags','+faststart',out])
 run('ffprobe',['-v','error','-select_streams','v:0','-show_entries','stream=width,height,nb_frames,duration,avg_frame_rate','-of','default=nw=1',out])
 const info=JSON.parse(sub.execFileSync('ffprobe',['-v','error','-show_streams','-of','json',out]))
 if(+info.streams[0].nb_frames!==551)throw Error('Frame count discrepancy')
 run('ffmpeg',['-v','error','-i',out,'-f','null','-'])
}
;(async()=>{for(let i=0;i<list.length;i++)await side(list[i],i);if(process.argv.includes('video'))video()})().catch(e=>{console.error(e);process.exitCode=1})
