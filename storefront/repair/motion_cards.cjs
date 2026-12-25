// Rendered actors occupy the entire centre of the frame without cropping.
'use strict';
const sharp=require('sharp'),fs=require('fs'),join=require('path').join;
const core=join(process.env.TW,'Readback','Town-at-Work'),dir=join(process.env.TW,'reel'),dest=join(process.env.TV,'Review','In-Motion');
const roles=JSON.parse(fs.readFileSync(join(core,'Catalogue.json'))).roles;
const num=(n,l=2)=>String(n).padStart(l,'0'),rich='#203f38',accent='#913d25',muted='#50665d',warm='#fbf5e8',fern='#356254';
const serif='Iowan Old Style,Georgia,Baskerville,serif',sans='Avenir Next,Helvetica Neue,Arial,sans-serif';
const escape=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
const type=(x,y,txt,size,color=rich,weight=600,anchor='start',font=sans,sp=.2,ex='')=>'<text x="'+x+'" y="'+y+'" font-family="'+font+'" font-weight="'+weight+'" font-size="'+size+'" text-anchor="'+anchor+'" fill="'+color+'" letter-spacing="'+sp+'" '+ex+'>'+escape(txt)+'</text>';
const line=(x,y,end,z,stroke,width=1)=>'<path d="M '+x+' '+y+' L '+end+' '+z+'" stroke="'+stroke+'" stroke-width="'+width+'"/>';
const draw=async n=>{
 const people=roles.slice((n-1)*5,n*5),sec=num(n),d=join(dir,sec);fs.mkdirSync(d,{recursive:true});
 let s='<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><rect width="1920" height="1080" fill="'+warm+'"/>';
 s+=type(56,59,'PAJAMA MINIATURES',22,accent,750,'start',sans,3);
 s+=line(382,51,426,51,'#c2ac8d',1.6);
 s+=type(454,59,'TOWN AT WORK',22,fern,700,'start',sans,2.8);
 s+=type(53,146,people[0].team,76,rich,700,'start',serif,-1.1);
 s+=type(1862,66,'CAST    '+num(5*n-4,3)+'  –  '+num(5*n,3),23,muted,700,'end',sans,2.4);
 s+=type(1862,139,sec+'  /  20',44,rich,600,'end',serif);
 const low=822;
 for(const [i,p] of people.entries()){
  let cx=384*i+192;
  if(i)s+=line(384*i,858,384*i,987,'#d8ccb4',1.3);
  s+=type(cx,882,num(p.number,3)+'   /   '+p.person.toUpperCase(),20,accent,700,'middle',sans,2.3);
  s+=type(cx,932,p.job,p.job.length>=18?31:35,rich,700,'middle',serif,-.2);
  s+=type(cx,976,p.moment,24,muted,500,'middle',sans,0,'font-style="italic"');
 }
 for(let k=0;k<20;k++){
  let x=55+k*90.9;
  s+=line(x,1034,x+82,1034,k+1===n?accent:k+1<n?fern:'#dbd4c3',k+1===n?7:4)
 }
 s+='</svg>';
 const card=join(d,'editorial.png');
 await sharp(Buffer.from(s)).png().toFile(card);
 for(const f of ['048','034','001'])if(fs.existsSync(join(d,f+'.png'))){
  await sharp(card).composite([{input:join(d,f+'.png'),left:0,top:190}]).jpeg({quality:93,mozjpeg:true}).toFile(join(d,'sample.jpg'));break;
 }
}
;(async()=>{fs.mkdirSync(join(dest,'Clips'),{recursive:true});for(let n=1;n<=20;n++)await draw(n)})().catch(e=>{console.error(e);process.exitCode=1})
