'use strict';
// Layout only. The picture apertures are filled by native Blender frame sequences.
const fs=require('node:fs'),sharp=require('sharp'),p=require('path').join;
const work=p(process.env.SW,'conduct');
const rows=JSON.parse(fs.readFileSync(p(work,'Export.json')));
const ink='#183e36',green='#29564b',tan='#8e412b',paper='#fcf6e9',soft='#52655d',edge='#c8bda8';
const serif='Iowan Old Style,Georgia,Baskerville,serif',sans='Avenir Next,Helvetica Neue,Arial,sans-serif';
const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900"><rect width="1600" height="900" fill="'+paper+'"/>';
const line=(x,y,w,c=edge,n=1.5)=>'<path fill="none" stroke="'+c+'" stroke-width="'+n+'" d="M'+x+' '+y+'h'+w+'"/>';
function txt(x,y,s,size=24,c=ink,weight=575,font=sans,spacing=0,align='start'){
 return '<text x="'+x+'" y="'+y+'" fill="'+c+'" text-anchor="'+align+'" font-family="'+font+'" font-size="'+size+'" font-weight="'+weight+'" letter-spacing="'+spacing+'">'+s+'</text>';
}
const cap=(x,y,label,c=tan,a='start')=>txt(x,y,label,18,c,735,sans,2.5,a);
const right=(x,y,label,c=ink,size=22)=>txt(x,y,label,size,c,610,sans,0,'end');
async function write(i,s){await sharp(Buffer.from(s+'</svg>')).png().toFile(p(work,'Board-'+i+'.png'))}
(async()=>{
 for(const [i,r] of rows.entries()){
  const main=i?'Ana leads':'Luc leads';
  let s=svg+cap(43,40,'PAJAMA MINIATURES',green)+cap(1163,40,'TOWN AT WORK',green,'end');
  s+=cap(1205,103,'WHO LEADS?')+right(1556,104,'0'+(i+1)+' / 03',soft,19)+line(1205,133,351,ink);
  s+=txt(1202,226,main,56,ink,665,serif,-1.5);
  const story=i?['Her heel comes up.','He borrows the beat.']:['His spoon keeps time.','She tries it with one foot.'];
  for(const [j,t]of story.entries())s+=txt(1205,291+j*37,t,25,soft,500);
  const labels=i?['Ana’s heel','Luc’s spoon']:['Luc’s spoon','Ana’s heel'];
  for(const [j,f] of r.marks.slice().sort((a,b)=>a-b).entries()){
   const color=f===56?ink:tan;
   const y=458+j*86;
   s+=line(1205,y-51,351)+txt(1205,y,labels[j],27,color,725)+right(1556,y,'f '+f,color,23);
  }
  s+=line(1205,583,351)+txt(1205,629,i?'21 frames apart':'11 frames apart',23,soft,515);
  s+=cap(1205,753,'DUET DIRECTOR',tan)+txt(1205,801,r.code,28,ink,620,sans,1.5);
  s+=line(44,871,1120,edge,3);
  for(const n of r.marks){const x=44+1120*(n-1)/95;s+='<path stroke="'+(n===56?ink:tan)+'" stroke-width="4" d="M'+x+' 856v30"/>'}
  await write(i,s);
 }
 let s=svg+cap(46,57,'PAJAMA MINIATURES',green)+cap(1554,57,'03 / 03',tan,'end');
 s+=txt(44,137,'Watch Ana’s heel',63,ink,655,serif,-1.9)+right(1554,129,'Same spoon. Same steps. A different lead.',soft,25);
 s+=line(46,162,1508,ink,1.5);
 for(const [i,r]of rows.entries()){
  const x=i?814:46;
  s+=txt(x,216,i?'Ana leads':'Luc leads',35,i?tan:ink,650,serif,-.3);
  s+=right(x+740,214,r.code,soft,23)+line(x,795,740,edge,3);
  for(const n of r.marks){const a=x+740*(n-1)/95;s+='<path stroke="'+(n===56?ink:tan)+'" stroke-width="4" d="M'+a+' 780v30"/>'}
  s+=txt(x,856,i?'Heel 35    ·    Spoon 56':'Spoon 56    ·    Heel 67',23,i?tan:green,650);
  s+=right(x+740,856,i?'21 frames apart':'11 frames apart',soft,22);
 }
 await write(2,s);
})().catch(e=>{console.error(e);process.exitCode=1});

