// Each secondary camera photographs its own actual pose at each integer frame.
const fs=require('fs'),p=require('path'),{execFileSync:run}=require('child_process')
const {SG,ST}=process.env
const {join}=p
const targets={
 Breakfast:{name:'01-Pip-and-the-Bell',frames:40,who:'Pip',alt:'Pip lowers a white paw onto the brass button. It sinks, then springs back.'},
 Play:{name:'05-Ink-and-the-Draft',frames:70,who:'Ink',alt:'Ink sends a paper ball one way with a front paw, then back with the other.'},
 Laundry:{name:'07-Sprout-and-the-Pajamas',frames:66,who:'Sprout',alt:'Sprout presses soft cotton with one paw while lifting the other.'}
}
const ff=(...a)=>run('ffmpeg',['-nostdin','-hide_banner','-v','error','-y','-threads','3',...a],{stdio:['ignore','ignore','inherit']})
if(require.main===module){
 const out=join(SG,'Media','Close-ups')
 fs.mkdirSync(out,{recursive:true})
 for(let [subject,o]of Object.entries(targets)){
   if(process.argv.length>2&&!process.argv.slice(2).includes(subject))continue
   let dir=join(ST,'macro',subject),src=join(dir,'%04d.png')
   for(let i=0;i<o.frames;i++)if(!fs.existsSync(join(dir,String(i).padStart(4,'0')+'.png')))throw Error(subject+' '+i)
   let mp=join(out,o.name+'.mp4'),gif=join(out,o.name+'.gif')
   ff('-framerate','24','-i',src,'-frames:v',String(o.frames),'-an','-vf','setsar=1,format=yuv420p','-c:v','libx264','-threads','4','-crf','14','-preset','medium','-movflags','+faststart',mp)
   for(let width of [680,608,560,520,468,420,376,340]){
      ff('-framerate','12','-i',src,'-filter_threads','3','-vf','scale='+width+':-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=216:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
         '-frames:v',String(o.frames),'-final_delay','33','-loop','0',gif)
      if(fs.statSync(gif).size<2870000){console.log(subject,'GIF',width,fs.statSync(gif).size,'MP4',fs.statSync(mp).size);break}
   }
 }
}
module.exports={targets}

