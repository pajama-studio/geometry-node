// Editorial GIFs and individual unbranded film clips. Use the unmodified rendered frames.
const fs=require('node:fs'),p=require('node:path'),{execFileSync:run}=require('node:child_process')
const {ST,SG}=process.env, shots=require('./stories.json')
const frames=p.join(ST,'reel'),target=p.join(SG,'Media')
const cfg=['-hide_banner','-v','error','-y','-threads','3','-nostdin']
const ff=(args)=>run('ffmpeg',[...cfg,...args],{stdio:['ignore','ignore','inherit']})
const motion=p.join(target,'Clips'),gif=p.join(target,'GIF')
for(const folder of [motion,gif])fs.mkdirSync(folder,{recursive:true})
for(const shot of shots){
 const key=shot.scene,dir=p.join(frames,key),name=shot.id+'-'+key
 if(process.argv.length>3&&!process.argv.slice(3).includes(key))continue
 const file=i=>p.join(dir,('000'+i).slice(-4)+'.png')
 const folder=p.join(ST,'sampled',key)
 if(process.argv[2]!=='video'){
    fs.mkdirSync(folder,{recursive:true})
    for(let i=0;i<shot.frames;i+=2){
        const f=file(i),alias=p.join(folder,('000'+(i/2)).slice(-4)+'.png')
        if(!fs.existsSync(f))throw Error(f)
        if(!fs.existsSync(alias))fs.symlinkSync(f,alias)
    }
    const loc=p.join(gif,name+'.gif')
    for(const [w,n,scale]of [[688,232,3],[640,216,3],[592,207,3],[560,195,3],[516,196,4],[480,176,4],[444,160,4],[398,140,4]]){
        ff(['-framerate','12','-i',p.join(folder,'%04d.png'),'-filter_threads','3','-vf',
        'scale='+w+':-2:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors='+n+':stats_mode=full[p];[s1][p]paletteuse=dither=bayer:bayer_scale='+scale+':diff_mode=rectangle',
        '-final_delay',key==='Breakfast'?'59':'34','-loop','0',loc])
        if(fs.statSync(loc).size<2870000)break
    }
    console.log(name,'GIF',fs.statSync(loc).size)
 }
 if(process.argv[2]==='video'||process.argv[2]==='all'){
    for(let i=0;i<shot.frames;i++)if(!fs.existsSync(file(i)))throw Error(file(i))
    const loc=p.join(motion,name+'.mp4')
    ff(['-framerate','24','-i',p.join(dir,'%04d.png'),'-filter_threads','3','-vf','scale=iw:-2:flags=lanczos,setsar=1','-pix_fmt','yuv420p','-c:v','libx264','-threads','4','-crf','15','-preset','medium','-movflags','+faststart','-an',loc])
    console.log(name,'MP4',fs.statSync(loc).size)
 }
}

