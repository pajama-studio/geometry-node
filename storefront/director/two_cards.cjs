// Frame-locked film chapter artwork. The picture region is filled by the Blender render without scaling it.
'use strict';
const sharp=require('sharp'),fs=require('fs'),join=require('path').join,assert=require('assert/strict');
const work=join(process.env.SW,'two'),co=process.env.ARENA,qa=process.env.SQA;
const input=(file)=>JSON.parse(fs.readFileSync(file));
const people=input(join(co,'Town-at-Work/Catalogue.json')).roles,rows=input(join(process.env.QA,'Exports.json')).cases.slice(0,16);
const scenes=input(join(qa,'Score-points.json')).scenes;
const little=[
 ['The last bar','Luc conducts with a spoon.|Ana still has both slippers|in her hands.'],
 ['Slow lane','A hopscotch square.|A snail on the same path.'],
 ['The smallest|crossing','Even a pocket train gets|the right of way.'],
 ['Mind the duck','A flash of yellow feet.|Nobody drops a thing.'],
 ['Lost and found','One jingle brings Gus|back to the door.'],
 ['A beat of|silence','Tao lets the joke land.|Iona leaves room for it.'],
 ['After you','Two full sets of hands.|One narrow corner.'],
 ['The last leaf','Hana feels a breeze.|Clem loses a leaf.'],
 ['Across the|water','One hat on the shore.|One wave from the ferry.'],
 ['Listen closely','A cricket under the step.|A bird in the reeds.'],
 ['One more bow','The violin is packed.|The audience has plans.'],
 ['Last stop','A small passenger tries|to pay in buttons.'],
 ['A better light','Milo steps out of the sun.|Leon finds his sitter.'],
 ['When the|wind drops','The vane comes to rest.|A bee keeps moving.'],
 ['A useful wave','Reed tests a tiny hull.|Jo shows him the pause.'],
 ['On the air','Leo counts the room in.|Bess waits for an answer.']
];
const ink='#163e36',muted='#52695f',accent='#91412a',gold='#cd854c',paper='#faf5e9',line='#cfc5af';
const serif='Iowan Old Style,Georgia,Baskerville,serif',sans='Avenir Next,Helvetica Neue,Arial,sans-serif';
const pad=(n,l=2)=>String(n).padStart(l,'0'),esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
function type(x,y,text,size=23,color=ink,weight=550,font=sans,space=0,align='start'){
 return '<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+color+'" font-family="'+font+'" font-weight="'+weight+'" text-anchor="'+align+'" letter-spacing="'+space+'">'+esc(text)+'</text>';
}
function rule(x,y,w,color=line,weight=1){return '<path d="M'+x+' '+y+' h'+w+'" fill="none" stroke="'+color+'" stroke-width="'+weight+'"/>'}
function block(label,y,scale,color,weight,font,lh,space=0){
 return label.split('|').map((t,i)=>type(1212,y+i*lh,t,scale,color,weight,font,space)).join('');
}
async function draw(i){
 const k=pad(i),folder=join(work,k);
 fs.mkdirSync(folder,{recursive:true});
 const row=rows[i-1],scene=scenes[i-1],a=people[row.left-1],b=people[row.right-1];
 const [title,story]=little[i-1];
 assert.equal(title.replaceAll('|',' '),row.title);
 const ca=a.frame,cb=(b.frame+row.delay-1+96)%96+1;
 assert.deepEqual(scene.actors.map(s=>s.cue),[ca,cb]);
 const start='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900">';
 let x=start+'<rect x="0" y="0" width="1600" height="900" fill="'+paper+'"/>';
 x+=type(1212,87,'PAJAMA MINIATURES',17.8,accent,780,sans,2.5);
 x+=type(1212,125,'TOWN AT WORK',17.5,ink,680,sans,2.3);
 x+=rule(1212,159,337,ink,1.65);
 x+=type(1212,198,'DUETS',19,accent,720,sans,2.4)+type(1549,198,k+' / 16',20.7,muted,610,sans,.75,'end');
 const size=title.split('|').reduce((n,x)=>Math.max(n,x.length),0)>13?45:49;
 x+=block(title,281,size,ink,650,serif,54,-1.18);
 x+=block(story,title.includes('|')?397:350,24,muted,480,sans,34,-.28);
 const rowsHere=[[a,ca,'A',ink],[b,cb,'B',accent]];
 for(const [j,[p,mark,letter,color]]of rowsHere.entries()){
  const top=526+j*107;
  x+=rule(1212,top-27,337);
  x+='<circle cx="1227" cy="'+(top+8)+'" r="15" fill="'+color+'"/>';
  x+=type(1227,top+14,letter,17,paper,680,sans,.1,'middle');
  x+=type(1256,top+18,p.person,34,ink,640,serif,-.45);
  x+=type(1549,top+16,'f '+pad(mark),21,color,680,sans,1.,'end');
  x+=type(1256,top+51,p.job,21.5,muted,510);
 }
 x+=rule(1212,720,337,ink,1.65);
 x+=type(1212,762,'01',17,muted,650,sans,.35);
 x+=type(1549,762,'96',17,muted,650,sans,.35,'end');
 x+=rule(1219,804,324,'#d6c9b2',3);
 for(const [j,[p,mark,letter,color]]of rowsHere.entries()){
   const px=1219+324*(mark-1)/95,py=804;
   x+='<path d="M'+px+' 784 v40" stroke="'+color+'" stroke-width="3"/>';
   const pos=j===0?778:848;x+=type(px,pos,letter,17.6,color,720,sans,0,'middle');
 }
 x+='<rect x="44" y="58" width="1120" height="784" fill="#dbd5c9"/>';
 for(let j=0;j<16;j++)x+=rule(44+70.36*j,865,62.8,j+1<i?ink:j+1===i?accent:'#e1d6bf',j+1===i?5:3);
 x+=type(44,38,'TOWN AT WORK',16.5,muted,660,sans,2.2);
 x+=type(1164,38,'CAST   '+pad(a.number,3)+'   +   '+pad(b.number,3),16.5,muted,660,sans,1.6,'end');
 const svg=x+'</svg>';
 const scale=join(folder,'frame.png');
 await sharp(Buffer.from(svg)).png({compressionLevel:8}).toFile(scale);
 const native=join(co,'Duets','Stills','Duet-'+k+'.jpg');
 const crop=await sharp(native).resize(1120,784,{fit:'fill'}).png().toBuffer();
 await sharp(scale).composite([{input:crop,left:44,top:58}]).jpeg({quality:95,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(join(folder,'poster.jpg'));
 const info={i,title:row.title,caption:story.replaceAll('|',' '),actors:[row.left,row.right],frame_a:ca,frame_b:cb};
 fs.writeFileSync(join(folder,'title.json'),JSON.stringify(info,null,1));
 return info;
}
(async()=>{
 const marker='<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22"><circle cx="11" cy="11" r="9.8" fill="#fff8eb" stroke="#173e36" stroke-width="1.6"/><circle cx="11" cy="11" r="6.1" fill="'+gold+'"/></svg>';
 await sharp(Buffer.from(marker)).png().toFile(join(work,'marker.png'));
 const results=[];
 for(let i=1;i<=16;i++)results.push(await draw(i));
 fs.writeFileSync(join(qa,'Duet-cards.json'),JSON.stringify(results,null,1));
 const pages=[];
 for(const first of [1,5,9,13]){
  const blocks=[];
  for(let n=0;n<4;n++)blocks.push({input:await sharp(join(work,pad(n+first),'poster.jpg')).resize(768,432).png().toBuffer(),left:n%2*768,top:Math.floor(n/2)*432});
  await sharp({create:{width:1536,height:864,channels:3,background:paper}}).composite(blocks).jpeg({quality:93}).toFile(join(work,'titles-'+first+'.jpg'));
 }
 console.log('CARDS',results.length);
})().catch(e=>{console.error(e);process.exitCode=1});
