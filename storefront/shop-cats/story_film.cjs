// A 24 fps cut, timed to the end of each actual performance. No interpolated frames.
const {plate,ink,paper,cream,lime,plum,dust,edit,rows,aspect,shot,join,note}=require('./story_design.cjs')
const fs=require('fs'),sharp=require('sharp'),{execFileSync:run}=require('child_process')
const {ST,SG}=process.env
const w=1280,h=720,iw=896,x=356
const titles=[['Room','service'],['Five more','minutes'],['Window','seats'],['The sniff','test'],['Rough','draft'],['Saving','your place'],['Fresh','laundry']]
const sample=[91,43,44,22,26,83,43]
function wrap(c,t,size,max){
 c.font=size+'px Body'
 c.letterSpacing='-0.28px'
 const lines=[];let rest=''
 for(let token of t.split(' ')){
   let next=rest?rest+' '+token:token
   if(c.measureText(next).width>max){lines.push(rest);rest=token}
   else rest=next
 }
 if(rest)lines.push(rest)
 return lines
}
async function layout(q,i){
 const {png,head,c,txt,box,rule,dot,mark}=plate(w,h)
 await mark(29,49,32)
 txt('SHOP CATS     /     '+q.id+' OF 07',w-28,49,16,'Mono',ink,'right',.8)
 const t=29,clock=146
 box(t,clock,136,42,8,lime,ink,2)
 txt(q.time,t+68,clock+28,21,'Mono',ink,'center',.18)
 const title=titles[i],s=title.some(t=>t.length>9)?56:58
 for(let [j,line] of title.entries()){
    let y=261+57*j
    if(j===1)head(line,t-2,y,s)
    else if(txt(line,t-2,y,s,'Fat',ink,'left',-s*.044)>300)throw Error(line)
 }
 const size=24,lines=wrap(c,q.phrase,size,289)
 if(lines.length>5)throw Error(q.phrase)
 for(let [j,line] of lines.entries())txt(line,t,374+j*32,size,'Body',ink,'left',-.28)
 txt(q.model,t,571,21,'Mono',plum)
 for(let j=0;j<7;j++)box(t+j*40,610,32,5,2,j===i?plum:'#d3cfc6')
 rule(28,670,1252,670,ink,1.5)
 txt('A day with Shop Cats',28,700,20,'Fat',ink,'left',-.55)
 txt('Extra scenery and prop motion were staged for this film.',1252,700,17,'Body',dust,'right')
 png('layout-'+q.scene)
 let src=join(ST,'reel',q.scene,String(sample[i]).padStart(4,'0')+'.png')
 if(!fs.existsSync(src))src=join(ST,'reel',q.scene,'0000.png')
 const buf=await sharp(src).resize(iw).png().toBuffer({resolveWithObject:true})
 await sharp(join(edit,'layout-'+q.scene+'.png')).composite([{input:buf.data,left:x,top:Math.round((h-buf.info.height)/2)}]).jpeg({quality:92}).toFile(join(edit,q.id+'-proof.jpg'))
}
const ff=(...a)=>run('ffmpeg',['-hide_banner','-v','error','-nostdin','-y','-threads','3',...a],{stdio:['ignore','ignore','inherit']})
async function produce(){
 const list=[]
 for(const [i,q] of rows.entries()){
   await layout(q,i)
   if(process.argv.includes('proof'))continue
   const out=q.scene+'.mp4'
   const dir=join(ST,'reel',q.scene)
   for(let j=0;j<q.frames;j++)if(!fs.existsSync(join(dir,String(j).padStart(4,'0')+'.png')))throw Error('Missing frame '+q.scene+' '+j)
   ff('-framerate','24','-i',join(dir,'%04d.png'),'-framerate','24','-loop','1','-i',join(edit,'layout-'+q.scene+'.png'),
       '-filter_complex_threads','3','-filter_complex','[0:v]scale='+iw+':-2:flags=lanczos,setsar=1,format=rgb24[fg];[1:v][fg]overlay=x='+x+':y=(H-h)/2:shortest=1:format=rgb,format=yuv420p[v]',
       '-map','[v]','-frames:v',String(q.frames),'-an','-c:v','libx264','-preset','medium','-crf','15','-threads','4','-movflags','+faststart',join(edit,out))
   list.push("file '"+out+"'")
   console.log(out,q.frames)
 }
 if(list.length){
   fs.writeFileSync(join(edit,'order.ffconcat'),list.join('\n')+'\n')
   ff('-f','concat','-safe','0','-i',join(edit,'order.ffconcat'),'-c','copy','-movflags','+faststart',join(SG,'Media','A-Day-with-Shop-Cats.mp4'))
 }
}
produce().catch(e=>{console.error(e);process.exitCode=1})

