// Publishable stills from the actual Blender takes. No UI or illustration overlays.
const fs = require('node:fs'), path=require('node:path'), sharp=require('sharp')
const {ST,SG}=process.env
const join=path.join
const shots=[
['Breakfast-Breakfast','01a-Breakfast-Bell'],['Breakfast-Wake-up','01b-Anybody-Awake'],['Breakfast-Ding','01c-The-Paw'],
['Sunbeam-Sunbeam','02a-Sunbeam'],['Sunbeam-Mouse','02b-Find-the-Mouse'],['Sunbeam-Before-work','02c-Wide-Awake'],
['Window-Window','03a-Window-Seats'],['Window-Two-visitors','03b-A-Pane-Apart'],['Window-All-quiet','03c-All-Quiet'],
['Parcel-Hello','04a-The-Box-Is-Taken'],['Parcel-Noses','04b-The-Sniff-Test'],['Parcel-Box-seat','04c-Box-Seat'],
['Play-Play','05a-Rough-Draft'],['Play-Rewrite','05b-One-Good-Swipe'],['Play-Swat','05c-Return-Serve'],
['Reading-Bedtime','06a-One-More-Page'],['Reading-Bookmark','06b-Star-Cat'],['Reading-First-sentence','06c-First-Sentence'],
['Laundry-Together','07a-Fresh-Laundry'],['Laundry-One-paw','07b-Warm-Cotton'],['Laundry-Pajamas','07c-Your-Turn']
]
async function main(){
 const target=join(SG,'Media','Stills')
 fs.mkdirSync(target,{recursive:true})
 for(const [src,name] of shots){
   const file=join(ST,'posters',src+'.png')
   if(!fs.existsSync(file)){if(process.argv.includes('check'))throw Error(src);continue}
   const dst=join(target,name+'.jpg')
   if(fs.existsSync(dst) && fs.statSync(dst).mtimeMs>=fs.statSync(file).mtimeMs)continue
   const info=await sharp(file).jpeg({quality:96,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(dst)
   console.log(name,info.width,info.height,info.size)
 }
}
if(require.main===module)main().catch(e=>{console.error(e);process.exitCode=1})
module.exports={shots}
