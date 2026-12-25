// Editorial layouts for the eight locations. Every picture is a real rendered
// scene, an individual library preview or a screenshot of the offline tool.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const out=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'));
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/room-to-talk'));
const proof=process.argv.includes('--proof'),coversOnly=process.argv.includes('--covers'),trial=process.argv.includes('--variants');
const media=proof?path.join(work,'Shop-proofs'):path.join(out,'Listing/Media');
const book=JSON.parse(fs.readFileSync(path.join(out,'Verification/Build.json')));
const design=JSON.parse(fs.readFileSync(path.join(out,'Verification/Recipes.json')));
const {labels,library}=book;
const locations=book.sets.slice(1),allSets=locations.concat('Kit');
const opts=new Set(process.argv.slice(2).filter(x=>!x.startsWith('--')));
for (const f of [media])fs.mkdirSync(f,{recursive:true});
sharp.concurrency(3);
const paper='#fbf6e9',pale='#fff4d5',dark='#133d38',pine='#1e5146',sand='#c9bd9d',rust='#9e4028',blue='#182f3a',brass='#f7bf65',silk='#e4ebdf',red='#bd5034',white='#fffdf5';
const urls=[];
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const serif='Georgia,Times New Roman,serif',sans='Helvetica Neue,Arial,sans-serif';
const plain=s=>s.replaceAll('-',' ');
const pad=n=>('0'+n).slice(-2);
const icon=fs.readFileSync(path.join(__dirname,'index.html'),'utf8').match(/<svg[^>]*>(.*?)<\/svg>/)[1];
function source(key){
 const group=key.startsWith('@')?'icons':key.startsWith('$')?'UI':'shoot';
 const rel=key.replace(/^[@$]/,'')+'.png',src=path.join(work,group,rel);
 if(!fs.existsSync(src)&&proof&&group==='shoot')return path.join(work,'contact',rel);
 return src;
}
function buf(w,h,body){
 return Buffer.from('<svg width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" xmlns="http://www.w3.org/2000/svg">'+body+'</svg>');
}
class Board{
 constructor(w,h,bg=paper){this.w=w;this.h=h;this.bg=bg;this.ops=[];this.art='';this.frames=[]}
 rect(x,y,w,h,c,r=0,opacity=1){this.art+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" rx="'+r+'" opacity="'+opacity+'"/>';return this}
 text(x,y,s,size,c=dark,weight=500,spacing=0,align='start',face=sans,extra=''){
   this.art+='<text x="'+x+'" y="'+y+'" font-family="'+face+'" font-size="'+size+'" fill="'+c+'" font-weight="'+weight+'" letter-spacing="'+spacing+'" text-anchor="'+align+'" '+extra+'>'+esc(s)+'</text>';return this;
 }
 title(x,y,s,size,c=dark,align='start',bold=700){return this.text(x,y,s,size,c,bold,-size*.035,align,serif)}
 brand(x,y,size,invert=false){
   this.art+='<g transform="translate('+x+' '+y+') scale('+(size/42)+')">'+(invert?icon.replace('#236257',pale).replace('#fff8ea',pine).replace('#f3ba64',rust):icon)+'</g>';return this;
 }
 async pic(key,x,y,w,h,fit='cover',position='centre',bg=this.bg){
   const sharpSrc=sharp(source(key));
   const input=await sharpSrc.resize(w,h,{fit,position,background:bg}).flatten({background:bg}).png().toBuffer();
   this.frames.push(key);
   this.ops.push({input,left:x,top:y});return this;
 }
 async save(name,q=94){
   if(opts.size&&![...opts].some(x=>name.startsWith(x)))return;
   const file=path.join(media,name+'.jpg');
   const layers=this.ops.slice();
   if(this.art)layers.push({input:buf(this.w,this.h,this.art),left:0,top:0});
   const stat=await sharp({create:{width:this.w,height:this.h,channels:3,background:this.bg}}).composite(layers)
      .jpeg({quality:q,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(file);
   urls.push({file:name+'.jpg',width:this.w,height:this.h,bytes:stat.size,frames:this.frames});
   console.log(name,this.w,this.h,stat.size);
 }
}

async function covers(){
 const b=new Board(1260,1000,dark);
 await b.pic('Listening',0,0,1260,808);
 b.rect(0,807,1260,5,brass).brand(35,845,116,true).title(176,936,'Room to Talk',98,paper,'start',500)
  .rect(813,846,2,115,'#6f9487')
  .text(856,880,'400 MODELS',47,brass,750,1.4)
  .text(857,942,'8 ROOMS  ·  3D KIT',32,paper,650,2.4);
 await b.save('01-Itch-cover-1260x1000',95);
 const c=new Board(1920,1080,dark);
 await c.pic('Listening',0,0,1920,1080);
 c.rect(0,0,1920,204,dark).rect(0,201,1920,5,brass).brand(55,36,130,true)
   .title(218,151,'Room to Talk',141,paper,'start',500)
   .text(1848,86,'400 MODULAR 3D MODELS',50,brass,700,1.3,'end')
   .text(1848,148,'8 COUNSELING SPACES   /   BLENDER + GLB',29,paper,500,2.7,'end');
 await c.save('02-Gumroad-cover-1920x1080',94);
 const d=new Board(1200,1200,dark);
 await d.pic('Individual',0,0,1200,946);
 d.rect(0,945,1200,6,brass).title(600,1079,'Room to Talk',126,paper,'middle',500)
   .text(600,1155,'400 MODELS   /   8 ROOMS',44,brass,700,4,'middle');
 await d.save('03-Square-1200',95);
 if(trial){
  const a=new Board(1260,1000,paper);
  await a.pic('Individual',0,160,1260,840);
  a.brand(39,27,100).title(164,114,'Room to Talk',98,dark,'start',500)
   .text(1218,69,'400 MODELS',43,rust,700,1.1,'end')
   .text(1218,117,'8 ROOMS   /   3D KIT',27,dark,700,2,'end').rect(0,157,1260,5,pine);
  await a.save('var01-room');
  const e=new Board(1920,1080,paper);
  await e.pic('Individual',647,0,1273,1080);
  e.brand(61,66,100).text(187,124,'PAJAMA MINIATURES',25,pine,650,4)
    .title(63,412,'Room',167,dark,'start',500).title(55,569,'to Talk',165,dark,'start',500)
    .text(65,672,'A 3D counseling kit',47,dark,500,-.4)
    .rect(64,804,528,2,sand).text(65,907,'400 models',65,rust,650,-1)
    .text(65,979,'8 rooms   /   Blender + GLB',36,pine,500,-.35);
  await e.save('var02-room');
  const f=new Board(1200,1200,paper);
  await f.pic('Listening',0,0,1200,792);
  f.brand(41,830,98).text(166,892,'400 MODULAR 3D ASSETS',44,pine,650,3.2);
  f.title(600,1103,'Room to Talk',146,dark,'middle',500);
  await f.save('var03-chat');
 }
}

function mast(b,n,title,aside){
 const {w}=b;
 b.brand(50,39,92).text(170,63,'ROOM TO TALK     /     '+pad(n),21,rust,700,3.2)
 .title(167,132,title,65,dark,'start',500)
 .text(w-52,63,'PAJAMA MINIATURES',20,pine,720,3.7,'end')
 .text(w-52,123,aside,25,pine,500,.1,'end');
}
function rule(b,msg,aside){
 const {w,h}=b;
 b.rect(52,h-69,w-104,1,sand).text(52,h-26,msg,24,pine).text(w-52,h-26,aside,23,pine,680,.18,'end');
}
async function rooms(){
 const b=new Board(1920,1080);
 mast(b,1,'Eight furnished rooms','6 × 6 m per room     /     Shared floor height');
 for(const [j,k] of locations.entries()){
  const x=52+(j%4)*458,y=168+Math.floor(j/4)*425;
  await b.pic(k,x,y,442,350);
  b.text(x,y+392,pad(j+1),23,rust,650,1).title(x+45,y+393,labels[k],35,dark,'start',500);
 }
 rule(b,'Each room has 40 distinct models in its collection.','320 room models   +   80 shared pieces');
 await b.save('04-Eight-furnished-rooms');
}
async function plans(){
 const b=new Board(1920,1080);
 mast(b,2,'Two ways to build a practice','Open either scene and start arranging.');
 const cards=[['Willow-House@Inside','Willow House','Eight rooms face a shared indoor gallery.','36 × 21 m'],['Garden-Practice@Inside','Garden Practice','Four pairs of rooms surround a planted court.','33 × 39 m']];
 for(const [i,[key,title,sub,dim]] of cards.entries()){
   const x=52+i*916;
   await b.pic(key,x,173,896,660,'contain','centre','#bbbeb4');
   b.title(x,903,title,52,dark,'start',500).text(x+891,902,dim,29,rust,650,.4,'end').text(x,956,sub,29,pine);
 }
 rule(b,'Site dimensions include the entry ramps. Roofs are hidden here.','Editable Blender scenes   /   GLB models');
 await b.save('05-Practice-layouts');
 const a=new Board(1920,1080);
 mast(a,3,'Outside Willow House','Removable roofs and front walls');
 await a.pic('Willow-House',52,173,1192,804);
 await a.pic('Entrance',1260,173,608,394);
 await a.pic('Gallery',1260,584,608,393);
 rule(a,'Follow the covered gallery between the two end entrances.','24 × 15 m building   /   3 m passage');
 await a.save('06-Outside-and-in');
}
async function wall(){
 const b=new Board(1920,1080);
 mast(b,4,'Open up the room','One camera     /     Four enclosure settings');
 for(const [i,[m,label,copy]] of [['Cut','Cutaway','Two walls for staging'],['Open','Roof off','Four walls and open entry'],['Lift','Lift roof','Raise the panels 1.60 m'],['Front','Whole','Ready for an exterior view']].entries()){
  const x=52+458*i;await b.pic('Individual@'+m,x,182,442,431);
  b.title(x,674,label,46,dark,'start',500).text(x,719,copy,26,pine);
 }
 b.rect(52,767,1816,213,dark);
 b.text(93,832,'STUDIO',26,brass,700,3).title(92,920,'Pick a view. Export what you see.',55,paper,'start',500);
 b.text(1095,835,'Save a GLB for another 3D app.',28,paper)
  .text(1095,889,'Use the CSV in the Blender panel to rebuild',28,paper)
  .text(1095,930,'the same layout with native materials.',28,paper);
 rule(b,'The Listening Room   /   6 × 6 m','Static panels   ·   Optional door leaf');
 await b.save('07-Enclosure-settings');
}
async function cast(){
 const b=new Board(1920,1080);
 mast(b,5,'Meet the cast','24 static figures     /     48 separate hands');
 const people=locations.flatMap(k=>Object.keys(library).filter(s=>library[s].group===k&&library[s].category==='People'));
 for(const [i,k] of people.entries()){
  const x=52+228*(i%8),y=165+277*Math.floor(i/8);
  await b.pic('@'+k,x,y,218,218);
  b.text(x+109,y+251,k.split('-')[0],23,dark,620,.12,'middle');
 }
 rule(b,'Seated poses are shown without their chairs.','Figures are unrigged.');
 await b.save('08-Twenty-four-figures');
 const a=new Board(1920,1080);
 mast(a,6,'A pencil and a blank page','Alma     /     The Listening Room');
 await a.pic('Palm',52,171,1058,803);
 await a.pic('Hand',1126,171,742,510);
 a.title(1130,763,'The hands are editable',47,dark,'start',500)
  .text(1132,825,'Each hand is its own mesh, with named',28,pine)
  .text(1132,873,'groups for the five fingers, palm, forearm',28,pine)
  .text(1132,921,'and nails in the Blender files.',28,pine);
 rule(a,'The pencil and pad belong to this pose.','No rig or animation');
 await a.save('09-Hands-and-objects');
}
async function studio(){
 const b=new Board(1920,1080,dark);
 await b.pic('$Studio',579,90,1312,866);
 b.brand(55,75,99,true).text(186,132,'ROOM TO TALK',25,brass,700,3)
   .title(54,342,'Build it',105,paper,'start',500).title(54,454,'offline',105,paper,'start',500)
   .text(58,591,'Swap rooms. Lift roofs.',32,paper)
   .text(58,642,'Export a whole practice',32,paper)
   .text(58,693,'or just a few props.',32,paper)
   .rect(58,806,450,1,'#6e9987')
   .text(57,882,'GLB   +   CSV',38,brass,670,1.8)
   .text(58,944,'Local browser tool included',27,paper);
 await b.save('10-Offline-studio');
 const a=new Board(1920,1080);
 mast(a,7,'The first visit','A smaller scene for getting started');
 await a.pic('First-Visit',52,171,1190,807);
 await a.pic('Foyer',1258,171,610,396);
 await a.pic('Conversation',1258,583,610,395);
 rule(a,'Reception, a listening room and a small entry court.','93 placements   /   6 people');
 await a.save('11-First-visit');
}
async function details(){
 const cards=[['Together','Side by Side','A loveseat and a chair'],['Village','Family Table','A miniature village'],['Blocks','The Play Loft','A tent and a wooden train'],['Brush','Art Studio','Easels and clay tools'],['Speaker','The Circle','A group discussion'],['Signal','Video Office','A fictional call']];
 const b=new Board(1920,1080);
 mast(b,8,'Closer to the conversation','Six scenes from the collection');
 for(const [i,[k,caption]] of cards.entries()){
   const x=52+611*(i%3),y=165+420*Math.floor(i/3);
   await b.pic(k,x,y,594,344);b.title(x,y+388,caption,36,dark,'start',500);
 }
 rule(b,'All figures, furniture and small props shown are included.','Static scenes');
 await b.save('12-Conversations');
 const a=new Board(1920,1080);
 mast(a,9,'From room to garden','Walls, window boxes and outdoor furniture');
 for(const [i,[key,title]] of [['Individual@Parts','Separated shell'],['Individual@Case','Finished back wall'],['Kit','Open day courtyard']].entries()){
  const x=52+611*i;
  await a.pic(key,x,188,594,600,'contain','centre',key==='Kit'?'#bbc0b7':'#dbcec2');
  a.title(x,859,title,45,dark,'start',500);
 }
 a.text(52,943,'Use one shared right wall with any of the eight fronts and their matching roofs.',29,pine);
 rule(a,'Single-storey rooms use a common floor origin.','6 m rooms   /   3 m paving');
 await a.save('13-Shell-and-courtyard');
}
async function inventory(){
 const b=new Board(2820,3040,paper);
 mast(b,10,'All 400 models','One native collection and one individual GLB per model');
 const keys=allSets.flatMap(k=>Object.keys(library).filter(s=>library[s].group===k));
 for(const [i,k] of keys.entries()){
  const x=51+136*(i%20),y=185+139*Math.floor(i/20);
  await b.pic('@'+k,x,y,132,132);
 }
 rule(b,'Previews are scaled individually.','8 sets of 40   /   House kit of 80');
 await b.save('14-Complete-model-index',91);
}
async function plainShots(){
 const list=['Listening','Individual','Blocks','Village','Speaker','Together','Brush','Palette','Signal','Garden-Practice','Garden-Practice@Top','Willow-House@Top','Individual@NoPeople','GardenEntry','First-Visit','Hand','Palm','Foyer','Gallery'];
 for(const [i,k] of list.entries()){
   const filename=(15+i)+'-'+k.replace('@','-'),file=path.join(media,filename+'.jpg');
   if(opts.size&&![...opts].some(x=>filename.startsWith(x)))continue;
   const r=await sharp(source(k)).resize(2048,2000,{fit:'inside',withoutEnlargement:true}).jpeg({quality:93,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(file);
   urls.push({file:filename+'.jpg',width:r.width,height:r.height,bytes:r.size,frames:[k]});
 }
}
(async()=>{
 await covers();
 if(!coversOnly){await rooms();await plans();await wall();await cast();await studio();await details();await inventory();await plainShots()}
 if(!proof&&!opts.size&&!coversOnly)fs.writeFileSync(path.join(out,'Verification','Photography.json'),JSON.stringify(urls,null,2)+'\n');
})().catch(e=>{console.error(e);process.exitCode=1});

