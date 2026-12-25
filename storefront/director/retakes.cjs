'use strict';
// Private review only. Identical frames from the same rig before and after camera-side blocking.
const sharp=require('sharp'),fs=require('node:fs'),p=require('node:path').join;
const work=process.env.SW,qa=process.env.SQA,base=p(process.env.TW,'reel'),old=n=>p(work,'test','backup-'+n);
const items=[['37','08',1,54,'Bicycle mechanic','46°'],['13','03',2,30,'Chef','44°'],['86','18',0,64,'Weaver','16°']];
const n=process.argv[2]==='sample'?2:3;
const layout=async()=>{
  const W=888,H=168+458*n,shots=[],letters=[];
  const type=(x,y,s,t,c='#23463d',wt=600)=>letters.push('<text x="'+x+'" y="'+y+'" font-size="'+s+'" fill="'+c+'" font-weight="'+wt+'">'+t+'</text>');
  type(40,42,15,'PAJAMA MINIATURES   /   TOWN AT WORK   /   PERFORMANCE TESTS','#8c402c',700);
  type(39,91,34,'The same action, a clearer view');
  type(40,132,18,'Earlier staging');type(457,132,18,'Final staging');
  for(const [j,[role,group,col,mark,job,deg]]of items.slice(0,n).entries()){
    const top=150+j*458,offset=384*col;
    const src=[old(group),p(base,group)];
    for(const [i,folder]of src.entries()){
      const input=await sharp(p(folder,String(mark).padStart(3,'0')+'.png')).extract({left:offset,top:28,width:384,height:388}).png().toBuffer();
      shots.push({input,top,left:40+i*417});
    }
    const sources=src.map(x=>JSON.parse(fs.readFileSync(p(x,'shot.json'))));
    if(sources[0].sha256!==sources[1].sha256)throw Error('Mismatched source');
    type(40,top+420,18,'0'+role+'  ·  '+job);type(456,top+420,16,'Frame '+mark+' of 96    /    Yaw '+deg,'#934129');
  }
  const svg='<svg width="'+W+'" height="'+H+'" xmlns="http://www.w3.org/2000/svg"><rect width="100%" height="100%" fill="#faf4e8"/><g font-family="Avenir Next,Arial,sans-serif">'+letters.join('')+'</g></svg>';
  await sharp(Buffer.from(svg)).composite(shots).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(p(qa,n===2?'Mechanic-and-Chef.jpg':'Camera-retakes.jpg'));
};
layout().catch(err=>{console.error(err);process.exitCode=1});

