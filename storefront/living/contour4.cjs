// Before and after comparison of the same master camera. Keep in the private build.
const {board,batch,paper,purple,lime,ink}=require('./jacket.cjs');
const path=require('path'),sharp=require('sharp');
async function proof(){
 const p=batch(4),b=board(1632,836);
 b.words('Midnight Diner',46,78,64,ink);
 b.words('RAMEN  /  RIM PROFILE',1584,69,27,purple,'Mono','right');
 for(let [i,k]of ['First-bowl','Noodles'].entries()){
  const x=44+i*780;
  let image=await sharp(p.file(k)).extract({left:312,top:716,width:365,height:310}).resize(736,620,{kernel:'lanczos3'}).png().toBuffer();
  await b.image(image,x,107,736,620);
  b.fill(x,727,736,66,i===0?ink:lime);
  b.words(i===0?'First pass    /    34 sides':'Final rim    /    64 sides',x+28,770,28,i===0?paper:ink,'Mono');
 }
 await p.jpeg(b.data(),path.join(p.root,'Verification','Profiles.jpg'),1632,97)
}
proof().catch(err=>{console.error(err);process.exitCode=1})

