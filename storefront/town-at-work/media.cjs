// Reproducible store plates. Captions, type and rig diagrams over the final PNG renders.
const sharp=require('sharp'),fs=require('fs'),p=require('path').join;
const root=process.env.MD_OUT,work=process.env.MD_WORK,kit=p(root,'Town-at-Work'),photos=p(work,'photographs'),media=p(root,'Listing','Media'),check=p(root,'Verification','Visual'),guide=p(kit,'Guide');
for(const dir of [check,media,guide])fs.mkdirSync(dir,{recursive:true});
const people=JSON.parse(fs.readFileSync(p(kit,'Catalogue.json'))).roles;
const paper='#faf5e9',green='#183f37',red='#934527',gold='#c48240',fern='#49665c',milk='#fffdf5';
const serif='Iowan Old Style,Baskerville,Georgia,serif',sans='Avenir Next,Helvetica Neue,Arial,sans-serif';
const q=n=>Math.round(n),picture=s=>p(photos,s+'.png'),esc=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;');
const num=(n,k=2)=>String(n).padStart(k,'0');
function type(x,y,size,str,ink=green,weight=500,anchor='start',family=sans,tracking=0,extra=''){
 return '<text x="'+x+'" y="'+y+'" font-size="'+size+'" font-family="'+family+'" font-weight="'+weight+'" text-anchor="'+anchor+'" fill="'+ink+'" letter-spacing="'+tracking+'" '+extra+'>'+esc(str)+'</text>'
}
function line(x,y,b,c,width=1.4,paint=gold){return '<path d="M'+x+' '+y+'L'+b+' '+c+'" stroke-width="'+width+'" stroke="'+paint+'" stroke-linecap="round"/>'}
function spot(x,y,r,col){return '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+col+'"/>'}
function rect(x,y,w,h,color){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+color+'"/>'}
function label(x,y,str,size=20,ink=red,anchor='start'){return type(x,y,size,str,ink,700,anchor,sans,2.1)}
function headline(x,y,s,text,ink=green,anchor='start'){return type(x,y,s,text,ink,700,anchor,serif,-s*.034)}
function svg(w,h,data){return Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+data+'</svg>')}
function pair(width,height,source){return {input:svg(width,height,source),top:0,left:0}}
async function tile(file,width,height,left,top,fit='fill'){
 return {input:await sharp(file).resize(width,height||null,{fit,background:paper}).png().toBuffer(),left:q(left),top:q(top)}
}
async function plate(name,w,h,items,text,background=paper,dest=media,quality=94){
 if(text)items.push(pair(w,h,text));
 await sharp({create:{width:w,height:h,channels:3,background}}).composite(items).jpeg({quality,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(p(dest,name+'.jpg'));
 console.log('Image',name,w,h);
}
const same=async(name,size,file=picture(name),dest=media,quality=94)=>sharp(file).resize({width:size,withoutEnlargement:true}).jpeg({quality,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(p(dest,name+'.jpg'));
async function cover(){
 for(const [name,src,w,h,size,base,small,foot]of [
   ['01-Itch-cover','Quay-crop',1260,1000,126,150,42,227],
   ['01-Gumroad-wide','Quay-wide',1920,1080,139,154,46,224],
   ['01-Square','Quay-square',1200,1200,128,158,41,230]]){
   const mid=w/2,crop=await tile(picture(src),w,h,0,0);
   let str=headline(mid,base,size,'Town at Work',green,'middle');
   str+=type(mid,foot,small,'100 rigged characters',red,650,'middle',sans,-.56);
   for(const d of [-1,1]){
     const tick=mid+d*small*5.97;
     str+=spot(tick,foot-small*.28,3.2,gold)+line(tick+d*12,foot-small*.28,tick+d*small*1.87,foot-small*.28,2.4,gold);
   }
   await plate(name,w,h,[crop],str);
 }
}
function top(w,title,kicker,left=58){
 return label(left,53,'TOWN AT WORK     /     '+kicker,21)+headline(left,135,67,title)+label(w-left,53,'PAJAMA MINIATURES',19,fern,'end')
}
async function actors(team){
 const a=people[10*(team-1)],prefix='pose-'+num(team)+'-';
 const w=2424,h=1904,m=52,pitch=464,ty=173,sh=763;
 let data=top(w,a.team,'CAST   '+num(team)+'   /   10',m),images=[];
 for(let j=0;j<2;j++){
   const y=ty+j*(sh+94);
   images.push(await tile(picture(prefix+j+'-front'),pitch*5,sh,m,y));
   for(let k=0;k<5;k++){
     const id=10*(team-1)+5*j+k,a=people[id],x=m+pitch*(k+.5);
     data+=type(x,y+sh+39,29,pad(a)+'   '+a.job,green,650,'middle');
     data+=type(x,y+sh+74,25,a.moment,red,500,'middle',serif,0,'font-style="italic"');
   }
 }
 await plate('Team-'+num(team),w,h,images,data,paper,guide,91);
}
function pad(a){return num(a.number,3)}
async function roster(){
 let w=2380,h=3650,m=50,step=228,cols=[],str=top(w,'A hundred jobs in one little town','ALL TEN TEAMS');
 // Each area is one complete rendered row of ten characters. Preserve the photographed proportions.
 h=176+10*411+30;cols=[];
 for(let j=0;j<10;j++){
   let top=170+j*411;
   for(let k=0;k<2;k++)cols.push(await tile(picture('pose-'+num(j+1)+'-'+k+'-front'),step*5,375,m+k*step*5,top));
   for(let k=0;k<10;k++){
     const a=people[10*j+k];
     str+=type(m+(k+.5)*step,top+400,a.job.length>16?19:21,a.job,green,650,'middle',sans,-.47);
   }
 }
 await plate('02-All-100',w,h,cols,str,paper,media,94);
}
async function montage(){
 let w=2176,h=1485,m=54;
 let data=top(w,'Five little dramas before lunch','EVERYDAY MOMENTS',m);
 let list=[11,12,13,14,15],images=[await tile(picture('pose-02-0-front'),2068,680,m,177)];
 for(let i=0;i<5;i++){
   const r=people[list[i]-1],x=m+(i+.5)*2068/5;
   data+=type(x,906,32,r.job,green,700,'middle')+type(x,946,29,r.moment,red,500,'middle',serif,0,'font-style="italic"');
 }
 const pics=['Two-hands','Stems','On-air'];
 for(let i=0;i<3;i++)images.push(await tile(picture(pics[i]),678,432,m+i*695,996,'cover'));
 await plate('03-Hands-at-work',w,h,images,data);
}
async function study(){
 const w=2184,h=1664,m=53,images=[];
 let txt=top(w,'Two clips for every character','PIA    /    BAKER',m);
 txt+=label(m,206,'01    SAVE THE CRUST',23)+type(w-m,206,26,'4 seconds   /   96 frames at 24 fps',fern,550,'end');
 images.push(await tile(picture('Save-the-crust'),2078,850,m,225));
 txt+=label(m,1135,'02    WALK IN PLACE',23)+type(w-m,1135,26,'32 frames at 24 fps    /    '+people[10].stride_m.toFixed(3)+' m per cycle',fern,550,'end');
 // Reserve enough height for the full strip.
 images.push(await tile(picture('Baker-steps'),2078,673,m,1159));
 await plate('04-Play-both-clips',w,1885,images,txt);
}
async function wardrobe(){
 const w=2120,h=2326,m=54;
 let s=top(w,'Same rig, different day','MIX & MATCH',m),images=[];
 for(const [i,name]of ['Base','Custom'].entries()){
   let y=209+i*1097;
   s+=label(m,y-17,i?'CHANGED   /   FACE, HAIR, COAT, COLOURS & EQUIPMENT':'ORIGINAL CAST',22);
   images.push(await tile(picture(name),2012,1006,m,y));
 }
 await plate('05-Mix-and-match',w,h,images,s);
}

async function anatomy(name,kind){
 const raw=JSON.parse(fs.readFileSync(p(photos,name+'.json')));
 const {joints,controls,width,height}=raw;
 let draw='',hand=kind==='hand',foot=kind==='feet',thickness=hand?6.7:foot?5.8:5.3;
 const muted='#173936',left='#9af3cc',right='#ffcc6c';
 for(const [k,pair]of Object.entries(joints)){
   const finger=/\.0[123]\./.test(k);
   if(k.startsWith('Twist')||['Equipment','Root','Head'].includes(k))continue;
   if(hand&&!(finger&&k.endsWith('.L')||k==='Hand.L'))continue;
   if(foot&&!/^(Thigh|Shin|Foot|Toe)\./.test(k))continue;
   const [[x,y],[xx,yy]]=pair;
   let color=k.endsWith('.L')?left:k.endsWith('.R')?right:'#fffbdf',d=finger&&!hand?2.7:thickness;
   draw+=line(x,y,xx,yy,d+2.7,muted)+line(x,y,xx,yy,d,color);
   draw+=spot(x,y,d*1.46,muted)+spot(x,y,d*1.07,color)+spot(xx,yy,d*1.11,muted)+spot(xx,yy,d*.77,color);
 }
 if(!hand){
   let show=foot?['Foot.IK.L','Foot.IK.R']:['Hand.IK.R','Elbow.pole.R','Foot.IK.L','Foot.IK.R','Knee.pole.L','Knee.pole.R'];
   for(const k of show)for(const [a,b]of controls[k])draw+=line(...a,...b,2.56,'#a34829')+line(...a,...b,1.24,'#fff0c8');
 }
 return sharp(picture(name)).composite([pair(width,height,draw)]).png().toBuffer()
}
async function rig(){
 const w=2088,h=1646,m=48;
 const text=top(w,'A pose you can take apart','THE NATIVE RIG',m)+label(m,203,'57 DEFORM JOINTS    /    11 ADDITIONAL BLENDER CONTROLS',19,fern)+
   label(1088,203,'15 FINGER JOINTS PER HAND',19,fern)+label(1088,912,'FOOT TARGETS    /    TOE ROLL',19,fern);
 const first=await anatomy('Anatomy','body'),hand=await anatomy('Free-hand','hand'),foot=await anatomy('Stride','feet');
 const layers=[await tile(first,1002,1308,m,226),await tile(hand,952,632,1088,226),await tile(foot,952,640,1088,934)];
 await plate('06-Rig-and-fingers',w,h,layers,text+type(m,1593,22,'Projected joint paths and selected controls in the supplied poses.',fern,550));
}
async function extras(){
 await same('07-Fitting-room',1496,p(work,'UI/All.png'));
 await same('08-Duck-crossing',2192,picture('Towpath'));
 await same('09-Mind-the-ducklings',1664,picture('Quick-step'));
 await same('10-A-bent-stem',1430,picture('The-flower'));
 await same('11-On-the-way',1910,picture('At-theatre'));
 await same('12-Morning-shift',1904,picture('On-foot'));
 await same('13-Before-the-show',1980,picture('The-puppet'));
 await same('14-The-last-duckling',1840,picture('Junior'));
 for(const [name,key,width]of [['Cover','Quay-crop',1280],['Baker','Baker-steps',1400],['Vignette','Towpath',1600],['Stems','The-flower',780],['Lineup','At-theatre',1350],['Fingers','Free-hand',900],['Grip','Two-hands',970]]){
   await same(name,width,picture(key),guide,89);
 }
 for(const [name,key,width]of [['Rig','06-Rig-and-fingers',1600],['Clips','04-Play-both-clips',1400],['Recast','05-Mix-and-match',1350]])await same(name,width,p(media,key+'.jpg'),guide,89);
 for(const [name,key]of [['Studio','All'],['Knees','Knee']])await same(name,1330,p(work,'UI',key+'.png'),guide,92);
 fs.copyFileSync(p(media,'Duck-Crossing.mp4'),p(guide,'Duck-Crossing.mp4'));
}
async function main(){
 const todo=process.argv.slice(2),jobs={cover,montage,study,wardrobe,rig,roster,actors:async()=>{for(let i=1;i<=10;i++)await actors(i)},extras};
 for(const k of todo.length?todo:Object.keys(jobs))await jobs[k]();
}
main().catch(e=>{console.error(e);process.exitCode=1});

