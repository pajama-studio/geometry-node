/* All promotional stills use the actual game renderer, including turn states. */
const fs=require("node:fs"),path=require("node:path"),{createCanvas}=require('../build/art-deps/node_modules/@napi-rs/canvas');
const out=process.env.LAUNCH+'/Gift/Media/';fs.mkdirSync(out,{recursive:true});
const src=['logic','scenery','water','board'].map(n=>fs.readFileSync(__dirname+'/'+n+'.js','utf8')).join('\n');
const render=Function('gCtx','h','i','cover','t','zoom','icon',src+`
let q=gCtx;q.scale(zoom,zoom);paintStatic(q,h,i);vignette(t,h,i,q);let r=routes[i];
if(icon){
  rect(0,0,1000,1000,lin(0,0,0,1000,"#1b3446","#20647a","#091f33"));
  disk(736,225,128,"#fff1bd");star(222,211,42,"#ffeeb8");star(342,116,17,"#fff5bd");star(107,365,19,"#ffc84f");
  for(let v=0;v<30;v++){let n=v*1.33;line(500+440*sin(n),755+v*9,650+440*sin(n),755+v*9,"#ffffff38",5)}
  boat(491,756,.02,t,0,8.22/1.13);
}else if(cover){
  drawTitleArt(t,i);dynamicFinish(t,i);
  rect(0,0,W,.21*h,lin(0,0,0,.21*h,"#09182860","#08162300"));
  g.save();g.fillStyle='#ffeec2';g.shadowColor='#14263290';g.shadowBlur=9;g.shadowOffsetY=4;
  g.font='84px Georgia';g.fillText('A Light',54,113);
  g.font='italic 84px Georgia';g.fillText('Left On',351,113);
  g.restore();
  g.font='italic 34px Georgia';g.textAlign='center';g.fillStyle='#ffeec2';g.fillText('For anyone who’s ever waited up.',500,h-62);
  line(98,h-73,192,h-73,'#f9bc6e',1.6);line(808,h-73,902,h-73,'#f9bc6e',1.6);
  star(81,h-73,9,'#ffd87e');star(919,h-73,9,'#ffd87e');
}else{
  drawBoard(t,r,r.state,trace(r.state),{held:-1,hover:-1,hint:-1});dynamicFinish(t,i)
}
`);
for(let [name,w,h,i,flag,t,ic] of [['Cover-1260x1000',1260,1000,0,true,4.355],['Bash-landscape',1600,960,0,true,4.3],['Icon',512,512,0,true,10,true],['The-outer-pier',1600,1056,0,false,2.4],['Blueglass-Bay',1600,1056,1,false,5.55],['First-snow',1600,1056,2,false,10.21]]){
  const c=createCanvas(w,h);render(c.getContext('2d'),h*1000/w,i,flag,t,w/1000,ic);fs.writeFileSync(out+name+'.png',c.toBuffer('image/png'));
}
