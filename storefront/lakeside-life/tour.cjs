// A vertical, silent storefront reel of eight architectural renders, the cast
// and an actual slider recording. The stills are not moving character footage.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process');
const sharp=require('sharp'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {Board,buf,media,work,out,book,locations,labels,paper,pale,dark,pine,rust,blue,brass,sand}=require('./media.cjs');
const proof=process.argv.includes('--proof');
const pathFilm=path.join(work,'Film','capture'),stills=path.join(work,'Tour',proof?'preview':'final'),frames=path.join(work,'Tour','timeline');
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const W=1080,H=1920,fps=24;
const stories=[
 'Tickets, please.', 'A parcel for the morning post.', 'The first copy is ready.',
 'New leaves by the lily pond.', 'Fresh bread, still warm.', 'Hold that pose.',
 'Which thread matches?', 'Tea for two on the terrace.', 'Music on the green.'
];
const index=JSON.parse(fs.readFileSync(path.join(pathFilm,'index.json')));
assert.equal(index.source,sha(path.join(out,'Lakeside-Life/Library/Catalogue.glb')));
const captures=index.frames.filter(f=>f.id===1);
assert.equal(captures.length,25);
for(const p of [stills,frames,media])fs.mkdirSync(p,{recursive:true});
const timeline=[],tags=new Set();
let count=0;
async function clip(b,name,hold){
 const out=path.join(stills,name+'.jpg');
 assert(!tags.has(name));tags.add(name);
 const layers=[...b.ops,{input:buf(W,H,b.art),left:0,top:0}];
 await sharp({create:{width:W,height:H,channels:3,background:b.bg}}).composite(layers).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(out);
 timeline.push({name,hold,first:count,stills:b.frames});
 if(proof)return;
 for(let i=0;i<hold;i++){
    const target=path.join(frames,String(count++).padStart(4,'0')+'.jpg');
    if(fs.existsSync(target))fs.unlinkSync(target);
    fs.linkSync(out,target);
 }
}
function header(folio,heading,bg=blue,size=86){
 return new Board(W,H,bg).brand(64,94,89,true)
  .text(184,149,'PAJAMA MINIATURES',31,pale,650,3)
  .text(985,149,folio,32,brass,680,1,'end')
  .title(59,284,heading,size,pale);
}
function bar(b,caption,status,bg=blue){
 b.rect(0,1550,1080,370,bg).title(60,1658,caption,55,pale).text(64,1759,status,34,brass,630,.45);
}
async function stillsTour(){
 let b=header('8 SETS','Lakeside Life',blue,109);
 await b.pic('Harbour-Evening',0,343,1080,771);
 await b.pic('Harbour-Twilight',0,1122,1080,588,'cover','centre');
 bar(b,'400 miniature 3D models','BLENDER     /     GLB     /     TOWN BUILDER');
 await clip(b,'00-Lakeside-Life',54);
 for(const [i,key] of locations.concat('Common').entries()){
    let colour=i===8?blue:pine;
    let p=header(i===8?'+80 SHARED':'0'+(i+1)+'   /   08',labels[key],colour,84);
    await p.pic('Set-'+key,60,318,960,720);
    await p.pic('Story-'+key,60,1130,960,720);
    p.title(59,1101,stories[i],52,pale);
    p.rect(0,1850,1080,70,colour);
    for(let j=0;j<9;j++)p.rect(64+j*106,1876,95,8,j===i?brass:'#779489',3);
    await clip(p,'0'+(i+1)+'-'+key,48);
 }
 const scene=header('3 m GRID','Build a town');
 await scene.pic('Overview-Lakeside-Town',60,316,960,795);
 await scene.pic('Map-Weekend-by-Rail',60,1123,471,471);
 await scene.pic('Map-Lakeside-Town',549,1123,471,471);
 scene.title(59,1693,'Turn a block. Share a street.',55,pale).text(63,1779,'TWO TOWNS     /     UP TO NINE BLOCKS',34,brass,630,.45);
 await clip(scene,'10-Town',54);
 for(let j=0;j<captures.length;j++){
    if(proof&&![0,15,24].includes(j))continue;
    const frame=captures[j],ui=header('GLB','Lift the roof');
    const pane=await sharp(path.join(pathFilm,'shots',frame.key+'.png')).resize(1080,1055,{fit:'contain',background:'#f6f1e4'}).png().toBuffer();
    ui.ops.push({input:pane,left:0,top:341});ui.frames.push(frame.key);
    ui.rect(0,1396,1080,172,paper).rect(71,1469,686,10,sand,4)
      .rect(71,1469,4+682*j/24,10,pine,4).rect(58+682*j/24,1458,32,32,pine,16)
      .text(982,1495,(j/4).toFixed(2)+' m',46,pine,650,.05,'end');
    bar(ui,'Save a view as a static model.','LIVE PREVIEW     /     OFFLINE BUILDER');
    await clip(ui,'11-Inn-'+String(j).padStart(2,'0'),j===0?17:j===24?20:2);
 }
 const end=header('8 IN 1','Lakeside Life',blue,108);
 await end.pic('Harbour-Twilight',0,342,W,787);
 await end.pic('Story-Railway',0,1137,536,406);
 await end.pic('Story-Glasshouse',544,1137,536,406);
 bar(end,'One download     /     US$10','400 MODELS     /     24 STATIC CHARACTERS');
 await clip(end,'12-Complete',72);
}
function exec(args){
 let res=cp.spawnSync(process.env.MD_FFMPEG||'ffmpeg',['-nostdin','-v','error','-y',...args],{encoding:'utf-8'});
 if(res.status!==0)throw Error(res.stderr||res.error);
}
async function main(){
 await stillsTour();if(proof)return;
 const file='24-Eight-stops-1080x1920.mp4',target=path.join(media,file);
 exec(['-framerate',String(fps),'-i',path.join(frames,'%04d.jpg'),'-frames:v',String(count),'-an',
       '-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-preset','medium','-crf','16',
       '-movflags','+faststart','-map_metadata','-1',target]);
 exec(['-xerror','-i',target,'-f','null','-']);
 const stats={file,width:W,height:H,frames:count,fps,sound:false,seconds:count/fps,
              bytes:fs.statSync(target).size,catalogue:index.source,sha256:sha(target),timeline};
 fs.writeFileSync(path.join(out,'Verification/Tour.json'),JSON.stringify(stats,null,2)+'\n');
 console.log(file,stats.frames,stats.seconds,stats.bytes);
}
main().catch(e=>{console.error(e);process.exitCode=1});
