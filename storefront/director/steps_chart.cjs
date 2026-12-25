'use strict';
const fs=require('node:fs'),sharp=require('sharp'),assert=require('node:assert/strict'),p=require('node:path').join;
const qa=process.env.SQA,read=name=>JSON.parse(fs.readFileSync(p(qa,name+'.json'))),check=read('Soles');
assert(check.passed);
const mode=['before','after'],row=mode.map(x=>read('Soles/'+x+'-04').actors[1]);
assert(row.every(r=>r.n===32&&r.ground_profile_mm.length===257));
const panel=[],ink='#183e38',green='#087764',red='#ac4627',soft='#626753',rule='#dccfb8';
const text=(x,y,s,str,fill=ink,w=550,align='start')=>panel.push('<text x="'+x+'" y="'+y+'" text-anchor="'+align+'" font-size="'+s+'" font-weight="'+w+'" fill="'+fill+'">'+str+'</text>');
const line=(x1,y1,x2,y2,color,width=1,dash='')=>panel.push('<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+color+'" stroke-width="'+width+'" stroke-dasharray="'+dash+'"/>');
const dot=(x,y,r,fill)=>panel.push('<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"/>');
text(60,53,18,'TOWN AT WORK    /    BLENDER WALK CYCLES',red,700);
text(1220,53,18,'100 PEOPLE   ·   192 SAMPLES PER SECOND',soft,700,'end');
text(58,117,48,'What happens between frames?',ink,700);
text(60,157,23,'032   ·   Bricklayer     /     Lowest point of both soles during the change of support',soft);
const px=t=>140+(t-16)*210,py=v=>346-v*212;
for(const t of [16,17,18,19,20,21]){
 line(px(t),245,px(t),664,rule);text(px(t),699,19,String(t),soft,530,'middle');
}
for(const v of [.4,0,-.5,-1,-1.5]){
 line(140,py(v),1190,py(v),v===0?soft:rule,v===0?2:1.2,v===0?'':'4,8');
 text(116,py(v)+7,18,(v>0?'+':'')+v.toFixed(1),soft,550,'end');
}
text(60,224,19,'mm',soft);text(60,699,17,'Frame',soft);
for(const [i,record]of row.entries()){
 const color=[red,green][i],arr=record.ground_profile_mm;
 line(305+i*375,214,361+i*375,214,color,4);
 text(375+i*375,221,21,i?'Studio':'Original',color,680);
 const points=arr.slice(120,161).map((v,j)=>[px(16+j/8),py(v)]);
 panel.push('<polyline fill="none" stroke="'+color+'" stroke-width="4" stroke-linejoin="round" points="'+points.map(q=>q.join(',')).join(' ')+'"/>');
 points.forEach(([x,y],j)=>dot(x,y,j%8===0?5:2.6,color));
}
text(1178,325,16,'Ground',green,700,'end');
line(697,633,750,633,red,1.6);text(767,640,20,'−1.354 mm at 18.625',red,680);
dot(px(18.625),py(row[0].ground_profile_mm[141]),6,red);
line(60,742,1220,742,ink,1.4);
text(60,786,22,'Largest absolute error across 100 people',ink,700);
['Ground distance','Flat support slip'].forEach((title,i)=>{
 const key=i?'slip':'ground',x=i?673:60;
 text(x,837,20,title,soft);
 const nums=mode.map(m=>check.results[m].worst[key][0].toFixed(4));
 text(x,886,35,nums[0]+' mm',red,690);text(x+226,883,30,'→',soft);text(x+282,886,35,nums[1]+' mm',green,690);
});
text(60,951,17,'Both passes cover 25,700 samples. Slip includes the specified forward motion during flat stance. GLB interpolation can differ.',soft,500);
const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1000"><rect width="1280" height="1000" fill="#fcf8ed"/><g font-family="Avenir Next,Arial,sans-serif">'+panel.join('')+'</g></svg>';
sharp(Buffer.from(svg)).png().toFile(p(qa,'Between-frames.png')).catch(e=>{console.error(e);process.exitCode=1});

