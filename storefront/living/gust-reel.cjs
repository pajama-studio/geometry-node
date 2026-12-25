/* A single gallery slot can demonstrate the four movements together. No new imagery. */
const path=require('path'),fs=require('fs'),{spawn,execFileSync}=require('child_process'),{once}=require('events');
const {board}=require('./jacket.cjs'),{product,digest}=require('./arrange.cjs');
const shots=[['Windmill','001','Mill sails'],['CarpDay','008','Carp day'],['Washday','011','Before noon'],['Fold','023','The loose map']];
async function make(){
 const {root}=product(10),file=path.join(root,'Listing/Media/31-Windward-in-motion.gif');
 const data=JSON.parse(fs.readFileSync(path.join(root,'Verification/Photography.json')));
 const side=300,gap=4,caption=36,x=side+gap,y=side+caption,w=2*x-gap,h=2*y;
 const args=['-hide_banner','-loglevel','error','-y','-threads','1','-f','rawvideo','-pix_fmt','rgba','-s',w+'x'+h,'-r','8','-i','pipe:0','-an','-filter_complex_threads','1','-filter_complex','split[a][b];[a]palettegen=max_colors=205:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle','-loop','0','-final_delay','12','-threads','1',file];
 const movie=spawn('ffmpeg',args,{stdio:['pipe','ignore','inherit']});let finished=once(movie,'close');
 const green='#113339',gold='#ffcb78',paper='#fff1d8';
 for(let j=0;j<48;j++){
  const b=board(w,h,green);
  for(const [i,[name,id,title]]of shots.entries()){
   const source=path.join('build/shots/set10',name,'frame'+String(3*j).padStart(4,'0')+'.png');
   if(data.find(z=>z.plate===name).frames[j]!==digest(fs.readFileSync(source)))throw Error('Image changed '+name);
   let dx=i%2*x,dy=i>1?y:0;
   await b.image(source,dx,dy,side,side);
   b.words(id,dx+14,dy+side+24,16,gold,'Mono');b.words(title,dx+63,dy+side+25,19,paper,'Display')
  }
  const rgba=b.ctx.getImageData(0,0,w,h).data;
  if(!movie.stdin.write(Buffer.from(rgba.buffer,rgba.byteOffset,rgba.byteLength)))await once(movie.stdin,'drain')
 }
 movie.stdin.end();const [exit]=await finished;if(exit)throw Error('ffmpeg '+exit);
 const s=JSON.parse(execFileSync('ffprobe',['-v','error','-show_entries','stream=width,height,duration,nb_frames,codec_type','-of','json',file],{encoding:'utf8'})).streams;
 if(s.length!==1||s[0].nb_frames!=='48'||+s[0].duration!==6||s[0].codec_type!=='video')throw Error('Timing mismatch');
 const meta={file:path.basename(file),shots,bytes:fs.statSync(file).size,sha256:digest(fs.readFileSync(file)),streams:s};
 console.log(meta);fs.writeFileSync(path.join(root,'Verification/Montage.json'),JSON.stringify(meta,null,2))
}
make().catch(err=>{console.error(err);process.exit(1)})

