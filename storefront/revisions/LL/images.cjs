// Generate compact, colour-preserving guide images directly from our Cycles renders.
const path=require('node:path'),fs=require('node:fs'),sharp=require('sharp');
const root=process.env.MD_OUT||path.join(__dirname,'Output'),guide=path.join(root,'Lakeside-Life','Guide');
const work=process.env.MD_WORK||path.resolve(__dirname,'../build/lakeside-life');
const items=JSON.parse(fs.readFileSync(path.join(root,'Verification/Build.json'))).library;
const include=process.argv.slice(2);
const refresh=include.includes('fresh');
const full=include.includes('all');
fs.mkdirSync(path.join(guide,'Index'),{recursive:true});
sharp.concurrency(3);
async function make(input,target,w,q){
  const src=path.join(work,input+'.png'),dst=path.join(guide,target+'.jpg');
  if(!refresh&&fs.existsSync(dst)&&fs.statSync(dst).mtimeMs>=fs.statSync(src).mtimeMs)return;
  await sharp(src).resize({width:w,withoutEnlargement:true}).jpeg({quality:q,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(dst);
}
(async()=>{
 if(full||include.includes('thumbs'))for(const key of Object.keys(items))await make('icons/'+key,'Index/'+key,360,83);
 if(full||include.includes('sets'))for(const file of fs.readdirSync(path.join(work,'press'))){
    if(!file.endsWith('.png'))continue;
    const key=file.slice(0,-4);
    if(!/^(?:District-|Set-|Rear-|Inside-|Guest-rooms|Story-|Map-|Overview-|Focus-|Annex-|Hands-|Cast-|Harbour-|Levels-|Cover-|Compare-|Join-)/.test(key))continue;
    const w=key.startsWith('District')?800:key.startsWith('Overview-')||key==='Map-Lakeside-Town'||key==='Set-Harbour-Walk'||key==='Harbour-Evening'?1980:key.startsWith('Rear')?1000:1400;
    await make('press/'+key,key,w,key.startsWith('District-')?90:87);
 }
 if(full||include.includes('builder')){
    for(const label of ['Town-plan','Station-3D','Custom-3D','Inn-lobby','Inn-separated','Part-3D','Tray-3D']){
       await make('UITest/'+label,'Builder-'+label,1390,93);
    }
 }
 console.log('Guide renders',fs.readdirSync(guide).filter(k=>k.endsWith('.jpg')).length,'icons',fs.readdirSync(path.join(guide,'Index')).length);
})().catch(err=>{console.error(err);process.exitCode=1});
