const sharp=require('sharp'),fs=require('fs'),crypto=require('crypto'),path=require('path');
const base=path.join(process.env.LAUNCH,'Quayside'), master=path.join(__dirname,'../build/experiments/iso');
const doc=f=>JSON.parse(fs.readFileSync(f,'utf8'));
async function check(root,records,expected){
  let worst=Infinity,hashes=new Set(),norms={},failures=[],per=new Map();
  for(const t of records){
    const f=path.join(root,t.filename), bytes=fs.readFileSync(f),{data,info}=await sharp(bytes).raw().toBuffer({resolveWithObject:true});
    const {width:w,height:h,channels:c}=info, {width,height,pivot:[cx,cy],piece,view}=t;
    if(w!==width||h!==height||c!==4||cx!=w/2||cy>=h||cy<=0||![cx,cy].every(Number.isInteger))throw Error('invalid size: '+f);
    let l=w,t0=h,r=-1,b=-1,transparent=0,solid=0;
    for(let i=3;i<data.length;i+=4){
      if(!data[i]){transparent++;continue}
      if(data[i]>=250)solid++;
      let x=(i>>2)%w,y=Math.floor((i>>2)/w);
      l=Math.min(l,x);r=Math.max(r,x);t0=Math.min(t0,y);b=Math.max(b,y);
    }
    const pad=Math.min(l,w-1-r,t0,h-1-b);worst=Math.min(worst,pad);
    if(!transparent||!solid||pad<2||r<=l||b<=t0)failures.push([t.filename,l,t0,w-r-1,h-b-1,solid]);
    hashes.add(crypto.createHash('sha256').update(data).digest('hex'));
    if(norms[piece]&&norms[piece].join()!=[w,h,cx,cy].join())throw Error('registration: '+piece);
    norms[piece]=[w,h,cx,cy];
    let k=[piece,t.style,t.turn,view].join(':');if(per.has(k))throw Error(k);per.set(k,true);
  }
  if(per.size!==expected)throw Error('Wrong count');
  const res={records:records.length,uniquePixels:hashes.size,models:Object.keys(norms).length,registered:true,minTransparentBorderPx:worst,failures};
  if(failures.length)process.exitCode=2;console.log(res);return res;
}
(async()=>{let demo=path.join(base,'Ferry-Stop/Sprites');
let summary={demo:await check(demo,doc(path.join(demo,'index.json')),16)};
if(summary.demo.uniquePixels!==16||summary.demo.failures.length>0)throw Error('Inspect sprites');fs.writeFileSync(path.join(base,'Studio','Sprite-check.json'),JSON.stringify(summary,null,2))})();
