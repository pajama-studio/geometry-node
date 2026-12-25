/* A small winter harbour. All shapes, lights and motion are drawn locally. */
const PI=Math.PI,TAU=PI*2,W=1000;
const skies=[
 ['#172c4b','#595776','#ed9470','#ffce82','#336478','#1f4260','#0e263d','#785367','#373f58'],
 ['#111b39','#304664','#987080','#f2a57d','#28556b','#183759','#091c34','#394969','#213252'],
 ['#0d2130','#20526a','#52838a','#f5b57a','#215164','#153448','#071927','#275063','#183446']
];
let g,H=670,pal=skies[0],shore=0,sea=0;
function rng(n){return ()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296}}
const sin=Math.sin, cos=Math.cos,rad=(v)=>v/180*PI, lerp=(a,b,k)=>a+(b-a)*k,clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
function lin(x,y,X,Y,...cols){let l=g.createLinearGradient(x,y,X,Y);cols.forEach((c,i)=>l.addColorStop(i/(cols.length-1),c));return l}
function env(c,fn){g.save();g.globalAlpha*=c;fn();g.restore()}
function loc(x,y,r,s,fn){g.save();g.translate(x,y);if(r)g.rotate(r);g.scale(s,s);fn();g.restore()}
function rect(x,y,w,h,c,r=0){g.fillStyle=c;if(r){g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}else g.fillRect(x,y,w,h)}
function poly(p,c,out,w=1){g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.closePath();if(c){g.fillStyle=c;g.fill()}if(out){g.lineWidth=w;g.strokeStyle=out;g.stroke()}}
function line(x,y,X,Y,c,w=1){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
function ell(x,y,w,h,c){if(w<=0||h<=0)return;g.beginPath();g.ellipse(x,y,w,h,0,0,TAU);g.fillStyle=c;g.fill()}
function disk(x,y,r,c){ell(x,y,r,r,c)}
function ring(x,y,r,c,w=1.8){g.beginPath();g.arc(x,y,r,0,TAU);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
function halo(x,y,r,c,a=1){env(a,()=>{let l=g.createRadialGradient(x,y,0,x,y,r);l.addColorStop(0,c);l.addColorStop(.5,c+'55');l.addColorStop(1,c+'00');disk(x,y,r,l)})}
function star(x,y,r,c){poly([x,y-r,x+r*.18,y-r*.22,x+r*.7,y,x+r*.18,y+r*.17,x,y+r,x-r*.18,y+r*.17,x-r*.7,y,x-r*.18,y-r*.22],c)}
function pine(x,y,h,c,snow){
  loc(x,y,0,h/80,()=>{rect(-2,-20,4,20,c);
    for(let i=0;i<4;i++){let t=-34-i*15,b=23-i*4;
      poly([1,t,-b,t+29,-b*.55,t+26,-b*.85,t+33,0,t+29,b*.89,t+33,b*.76,t+29,b,t+27],c);
      if(snow)poly([1,t,-b*.71,t+19,-b*.41,t+18,-b*.46,t+22,1,t+15,b*.57,t+21],snow)
    }})
}
function village(x,y,w,h,roof,wall,win,trim,side,armed=true){
  const slope=w*.36,d=w*.45;
  loc(x,y,0,1,()=>{
    rect(-w/2,-h,w,h,wall);rect(w/2,-h,d,h,side);
    poly([-w/2,-h,0,-h-slope,w/2,-h],wall);
    rect(w*.43,-h-slope*.88,w*.13,slope*.9,side);
    rect(w*.397,-h-slope*.92,w*.186,w*.039,trim);
    poly([-w*.58,-h,0,-h-slope-1,w/2+d+2,-h,w/2+d,-h+3,-w*.58,-h+3],roof);
    poly([0,-h-slope,d,-h-slope,w/2+d+3,-h,w/2,-h],roof);
    poly([-w/2,-h+2,0,-h-slope+2,w/2,-h+2],wall);
    line(-w*.57,-h+2,0,-h-slope-1,trim,2.6);
    line(0,-h-slope-1,d,-h-slope-1,trim,2.6);
    line(0,-h-slope-1,w*.54,-h+2,trim,2.4);
    for(let i=0;i<2;i++){
      let u=-w*.39+i*w*.47;
      rect(u-1,-h*.76-1,w*.24,h*.32,side);
      rect(u,-h*.76,w*.2,h*.28,armed?win:roof);
      line(u+w*.1,-h*.76,u+w*.1,-h*.48,wall,1.6);
    }
    rect(-w*.1,-h*.34,w*.2,h*.34,side);rect(w*.66,-h*.72,w*.10,h*.27,armed?'#ce8450':roof)
  })
}
function paintStatic(ctx,h,stage){
  g=ctx;H=h;pal=skies[stage];shore=H*.321;sea=H*.341;const r=rng(1308+stage*90),S=shore;
  g.lineJoin='round';g.lineCap='round';
  rect(0,0,W,sea+2,lin(0,0,0,sea,pal[0],pal[1],pal[2],pal[3]));
  let mx=stage===2?625:stage===1?(H>1120?702:558):(H>1050?826:730),my=S*(H>1060?.497:.406);
  halo(mx,my,119,'#ffda88',.31);disk(mx,my,30,'#ffedb5');
  for(let i=0;i<12;i++)disk(mx+4+(r()-.5)*34,my-1+(r()-.5)*31,r()*5,'#f3d79673');
  for(let i=0;i<90;i++){let x=r()*W,y=r()*S*.63;if(Math.hypot(x-mx,y-my)<34)continue;disk(x,y,.44+r()*.95,'#ffecc5ac');if(i%10===0)star(x,y,r()*4+2,'#fff2cb')}
  for(let i=0;i<11;i++){
    let z=r()*1000,t=r()*S*.62+S*.24,j=50+r()*171;
    poly([z-j,t+3,z-j*.39,t-2,z-j*.18,t-5,z+j*.2,t-4,z+j*.36,t-1,z+j,t+3,z+j*.19,t+6,z-j*.31,t+7],'#ecd0bc30')
  }
  for(let layer=0;layer<3;layer++){
    const c=[pal[7],pal[8],pal[5]][layer],mount=[];let coarse=layer===0?36:19;
    for(let x=-coarse;x<W+coarse*2;x+=coarse){
      let y=S-(.37-.101*layer)*S*(.6+.26*sin(.015*x+layer)+.22*cos(.023*x+5*layer)+.18*r());
      mount.push(x,y)
    }
    poly([...mount,W+70,sea+1,-80,sea+2],c);
    if(!layer)for(let j=2;j<mount.length-2;j+=2){
      let x=mount[j],y=mount[j+1];
      if(y<mount[j+3]&&y<mount[j-1])poly([x-coarse,mount[j-1],x,y,x+coarse,mount[j+3],x+7,y+8,x+5,y+4,x-12,y+13,x-9,y+7],'#e6d8c860')
    }
    if(layer===1)for(let j=0;j<95;j++){let i=(r()*(mount.length/2-1)|0)*2;pine(mount[i]+r()*19,mount[i+1]+6,9+r()*13,c)}
  }
  for(let i=0;i<45;i++){
    let x=i*24+r()*14,y=S+4+r()*9,t=9+r()*29;
    if(i===20){rect(x-5,y-57,14,56,'#1d3043');poly([x-9,y-57,x+2,y-87,x+13,y-57],'#15283d');disk(x+2,y-50,4.3,'#ffe49f');continue}
    if(i%5===2){pine(x,y,t+15,'#163545');continue}
    village(x,y,14+r()*13,t,'#213b52',i%5===1?'#76505a':'#374659','#ffbf6f','#99a4a1','#203949',r()<.72);
  }
  rect(0,sea-4,W,H-sea+4,lin(0,sea,0,H,pal[4],pal[5],pal[6]));
  rect(0,sea-4,W,7,'#a2bdaf50');
  for(let i=0;i<650;i++){
    let y=sea+r()*(H-sea),k=(y-sea)/H,x=r()*W,w=(9+r()*72)*(.51+k*.9);
    let tint=i%7===1?'#a4d8d530':i%5?'#609caa22':'#101f352e';
    poly([x-w*.33,y,x+w*.25,y-1.25,x+w*.68,y,x,y+.9+3*k],tint)
  }
  for(let i=0;i<30;i++){
    const x=r()*W;for(let j=0;j<8;j++){let y=sea+j*3+r()*6;
      ell(x+r()*7,y,1+(r()*(j+1)),.5+r(),'#ffb76e40')}
  }
  for(let i=0;i<56;i++){let z=i/56,w=(10+59*z)*(.3+.7*r()),x=mx+(r()-.5)*(19+160*z);
    env(.44*(1-z)**1.4,()=>ell(x,sea+z*(H-sea)*.69,w,1.4,'#ffe5ac'))}
  const cliff=H*.406;
  for(let j=0;j<2;j++){
    const y=cliff+j*1;
    let left=j===0;
    if(!left)break;
    poly([0,sea-46,32,sea-36,67,sea-24,115,sea,170,sea+13,157,sea+27,130,sea+25,96,sea+36,44,sea+37,0,sea+42],'#163341');
    for(let i=0;i<7;i++)pine(i*13,sea+8-i*2,55+r()*67,'#142f3c','#90afb5');
    village(99,sea+16,48,38,'#2c4850','#995647','#ffd27b','#d5d9c8','#4b4542');
    line(0,sea+41,140,sea+25,'#679199',3)
  }
  poly([794,cliff+4,840,cliff-19,947,cliff-51,1000,cliff-74,1000,cliff+53,938,cliff+36,884,cliff+29,837,cliff+15,810,cliff+14],'#183140');
  poly([794,cliff+4,888,cliff-59,999,cliff-67,1000,cliff-28,909,cliff-15,854,cliff+5],'#b5c7c6');
  for(let i=0;i<5;i++)pine(940+i*17,cliff-21-r()*10,78+r()*67,'#132c3b','#aec9ce');
  village(927,cliff-9,51,44,'#783f3d','#ce7754','#ffd991','#ecdfc3','#874f46');
  loc(865,cliff-3,0,1,()=>{
    poly([-26,0,-13,-107,13,-107,29,0],lin(-22,0,27,0,'#fff0cd','#e1d5ba','#76969b'));
    for(let i=0;i<2;i++){
      let y=-87+i*44,w=13+(107+y)*.126;
      poly([-w,y,w+1,y-6,w+3,y+12,-w-2,y+17],lin(-20,0,20,0,'#d95638','#bc4434','#7b4442'))}
    rect(-6,-21,12,22,'#184054',4);rect(-3,-57,6,11,'#253e4f',2);
    rect(-22,-111,44,7,'#192f41',1.8);rect(-13,-136,26,25,'#1a2d3b');
    rect(-10,-131,20,18,'#ffce75',2);
    for(let x of [-6,5])line(x,-132,x,-111,'#925635',2);
    line(-19,-120,-19,-110,'#18313c',1.8);line(19,-120,19,-110,'#18313c',1.8);line(-19,-120,19,-120,'#18313c',1.5);
    poly([-21,-134,0,-151,20,-134],'#8a3d37');line(0,-151,0,-165,'#263841',2);disk(0,-166,3.2,'#cf9461')
  });
  for(let i=0;i<13;i++){let x=825+r()*170,y=cliff+4+(x-820)*.22+r()*12;ell(x,y,8+r()*20,5+r()*8,i%2?'#2b4247':'#183443');ell(x-3,y-4,5+r()*12,3,'#73959c')}
  const start=H*.745,end=H*.435;
  wharf(0,start,102,1);wharf(922,end,78,-1);
}
function wharf(x,y,w,d){
  loc(x,y,0,1,()=>{for(let i=0;i<3;i++){
      let a=8+(w-15)*i/2;
      rect(a-4,-16,9,46,'#1a2630',2);rect(a-4,-16,9,4,'#a88b6e',2);rect(a-3,-17,8,2.5,'#dfddc6')
    }
    rect(0,0,w,9,'#322f32');poly([0,0,7,-9,w-2,-9,w,0],'#b47850');for(let i=9;i<w;i+=12)line(i,0,i+1,-9,'#513834',1.2);
    rect(0,4,w,2,'#76503e');line(4,-5,w-3,-5,'#e1c4a998',2);
    if(d>0){rect(12,-70,5,70,'#1b2834');line(13,-66,37,-66,'#1b2834',4);rect(28,-63,13,20,'#242e31',3);rect(31,-60,7,12,'#ffda8a');halo(34,-55,34,'#ffad50',.6)}
    else {rect(39,-42,5,42,'#142c34');rect(34,-56,15,18,'#17333a',2);rect(37,-53,9,11,'#ffd66b');halo(40,-49,34,'#ffad50',.6)}
  })
}
