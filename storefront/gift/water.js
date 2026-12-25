/* Foreground artwork and harbour motion */
function spray(t,stage,front){
  const r=rng(1842+Number(front)),n=(stage+1)*(front?16:58);
  for(let i=0;i<n;i++){
    let z=.21+r()*.6,x=(r()*1320+t*z*31+sin(t*z*1.7+i)*11)%1110-70,y=(r()*1500+t*(28+z*33))%(H+46)-21;
    let s=(.5+r()*.96)*(front?1.73:.92);
    if(y>H*.852)continue;
    if(i%23===8)star(x,y,s*2.5,'#f8f0d895');
    else disk(x,y,s,'#ecf6fd80')
  }
}
function breeze(t,stage){
  let r=rng(685);
  for(let i=0;i<82;i++){
    let x=r()*W+sin(t*.94+i*41)*5,y=sea+r()*(H-sea),k=(y-sea)/H;
    env(.16*(.51+.49*sin(t*1.7+i*32)),()=>ell(x,y,5+(r()*28+75*k),1+k,'#a3e5de'))
  }
  for(let i=0;i<19;i++){
    let y=H*.444+i*3.7;
    line(865-r()*14-i*.35+5*sin(t+i),y,867+r()*13+i*.42+3*sin(.73*t+i),y,'#f5b8745b',1.35)
  }
  for(let i=0;i<8;i++){let x=100+r()*682,y=r()*H*.21;
    env(.54+.4*sin(i*10+t*1.5),()=>star(x,y,4.3,i%2?'#ffeead':'#ffffff'))}
  let y=H*.406-126;
  loc(865,y,Math.sin(t*.41)*.21,1,()=>{
    poly([-1,-4,-530,-49,-520,41,-4,3],lin(0,0,-500,0,'#ffeda38a','#f4d5773b','#ffe79800'))
  });
  halo(865,y,54,'#ffc45f',.49+.1*sin(t*1.6));halo(865,y,15,'#fffca4',.49);
  for(let i=0;i<10;i++){let k=(i/10+t*.054)%1;
    env(.4*(1-k),()=>ell(949+40*k+sin(t*1.22+5*k)*5, H*.406-69-k*55,5+k*8,4+k*9,'#d6dada'))}
  spray(t,stage,false)
}
function boat(x,y,ang,t,motion=0,large=1){
  let scale=large*(H>920?1.13:1);
  let v=1.44*sin(1.83*t)+.49*sin(2.2*t+.9);
  let face=cos(ang)>.0?1:-1;
  loc(x,y+v,0,scale,()=>{
    if(motion>0)for(let i=1;i<12;i++){
      let a=12*i,b=sin(t*3.6+i*4.3);
      env((1-i/12)*motion*.6,()=>{
        ell(-cos(ang)*a+sin(ang)*b*8,-sin(ang)*a+cos(ang)*b*4,10+i,1+i*.04,'#e5eded');
        ell(-cos(ang)*a-sin(ang)*b*4,-sin(ang)*a-cos(ang)*b*5+4,7+i*.8,.9,'#a1d5e0')})
    }
    ell(0,3,53,7,'#0d253d99');
    for(let i=0;i<8;i++)ell(sin(t*1.4+i*3)*6,8+3*i,35-i*3,1.1,i%2?'#eb895578':'#ffcb6c50')
    g.scale(face,1);g.rotate(.016*sin(t*1.9)-motion*.025);
    for(let i=0;i<6;i++){
      let k=(i/6+t*.29)%1;
      env((1-k)*.62,()=>disk(-23-27*k-sin(6*k+t)*3,-52-29*k,3.2+k*6,'#e4dac7'))
    }
    rect(-29,-51,12,22,'#ae472f',1.5);rect(-30,-53,14,7,'#132f3f',1.4);
    rect(-34,-30,62,18,'#fff2cc',2.5);
    rect(-11,-46,31,19,'#f1c279',1.6);rect(-14,-47,37,4,'#112e3b',1.5);
    rect(0,-70,2.7,24,'#1b3036');poly([1,-69,-18,-67,-14,-62,-21,-56,1,-59],'#e75534');
    line(0,-66,-34,-31,'#efe5c990',1.1);line(2,-65,39,-17,'#efdfc9ac',1.1);
    for(let i=0;i<3;i++){rect(-8+9*i,-41,7,10,'#462e2b',1);rect(-6.5+9*i,-39.5,4.1,7.5,'#fff690',.5)}
    rect(-37,-31,69,4,'#203f42',1.6);
    for(let i=0;i<6;i++){rect(-30+9.5*i,-25,6.8,8.5,'#24414b',1);rect(-28+9.5*i,-24,4.3,6.5,i===1||i===4?'#f79548':'#ffd76d')}
    halo(8,-32,33,'#fea64d',.29);
    poly([-46,-20,0,-15,53,-24,40,-3,27,3,-29,4,-41,-3],'#263d46','#142b33',2);
    poly([-43,-14,0,-11,49,-19,38,-4,-36,-3],'#c95334');
    line(-46,-20,0,-16,'#f8d59a',2.7);line(0,-16,53,-24,'#f8d59a',2.7);
    ring(-24,-14,6.5,'#f3e5bc',3.3);line(-24,-21,-24,-18,'#c34a35',3);line(-24,-10,-24,-6,'#c34a35',3);
    line(37,-21,37,-32,'#15333c',2.7);halo(37,-32,18,'#ffb643',.8);disk(37,-32,3.5,'#fff593');
    line(-50,3,15,3,'#f8f3d1',2.2);line(20,2,49,1,'#add5d4',1.8)
  })
}
function caretaker(t,happy){
  loc(956,H*.433-6,0,H>905?1.17:1,()=>{
    line(-4,-2,-4,-14,'#172c39',5);line(4,-2,4,-14,'#172c39',5);
    poly([-11,-11,-6,-33,6,-33,10,-10],'#eea344');
    rect(-6,-42,13,13,'#ffcc92',6);rect(-6.5,-44,14,9,'#86352f',5);rect(-8,-39,17,3,'#e36645',1);
    disk(-5,-33,1.12,'#263038');rect(-9,-30,17,5,'#d3412e',2);
    poly([6,-29,21,-24+sin(t*2)*1.6,25,-21,14,-21,4,-26],'#d84635');
    let x=happy?-14+3*sin(t*7):-12,y=happy?-37:-15;
    line(-6,-24,x,y,'#e19339',5);disk(x,y,3.6,'#a8392d')
  })
}
function vignette(t,h,stage,ctx){g=ctx;H=h;pal=skies[stage];sea=h*.341;g.lineCap='round';g.lineJoin='round';breeze(t,stage)}
function dynamicFinish(t,s){
  spray(t,s,true);rect(0,H*.78,W,H*.22,lin(0,.78*H,0,H,'#06203200','#061b2ac9','#051622f9'))
}
