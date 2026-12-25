function anchors(level,h){
  return level.pts.map(p=>[p[0],p[1]*h]).concat([[904,.435*h]]);
}
function drawBeam(a,b,t,live,dashed,r=29){
  let angle=Math.atan2(b[1]-a[1],b[0]-a[0]),len=Math.hypot(b[0]-a[0],b[1]-a[1])-r;
  let col=live?'#ffe589':'#9acccd';
  loc(a[0],a[1],angle,1,()=>{
    let x=0;
    if(live){line(0,0,len,0,'#ffc64f25',16);line(0,0,len,0,'#ffce5c59',8)}
    if(dashed){g.setLineDash([3,8]);g.lineDashOffset=-12*t}
    line(x,0,len,0,live?'#fff4ab':col,live?3.3:2.2);
    g.setLineDash([]);
    if(live&&len>16){
      let u=(t*59)%len;
      halo(u,0,14,'#ffcc57',.91);disk(u,0,2.7,'#fffddd')
    }
  })
}
function buoy(point,id,aim,time,live,focus,choice,help,lift=0){
  let tilt=Math.atan2(aim[1]-point[1],aim[0]-point[0]);
  let s=clamp(H/839,.94,1.36);
  let x=point[0],y=point[1]+1.5*sin(time*1.74+id)-lift;
  loc(x,y,0,s,()=>{
    for(let i=0;i<5;i++){let yy=40+4.5*i;
      ell(4*sin(i*4+time*3),yy,17-i*1.9+.7*sin(i*5+time),1.2,live?'#f5a04286':'#8ecccd6e')}
    ell(0,14,40,23,'#11253db0');ell(0,7,33,33,'#0b2332');
    ell(0,5,31,31,live?'#ad4d2f':'#39737a');
    ring(0,6,28,live?'#773c2b':'#174556',3);
    disk(0,0,31,live?'#b3733c':'#416875');
    disk(0,0,28,live?'#f6a33f':'#215165');
    ring(0,0,30,live?'#ffe9a5':'#a0d6d4',2.2);
    if(live)halo(0,0,63,'#ffb339',.24);
    disk(0,0,24,live?'#ffe5a1':'#193646');
    if(help){let pulse=49+3*sin(time*4);ring(0,0,pulse,'#ffefa4',2.5);star(0,-pulse,7,'#fff6ce')}
    if(choice||focus)ring(0,0,39+1.2*sin(time*5),choice?'#ffe69b':'#fcfffc',2.4);
    loc(0,0,tilt,1,()=>{
      poly([29,-10,45,0,29,10,26,0],live?'#ffcf57':'#bce5e6','#153440',1.7);
      poly([-12,-10,2,-10,2,-16,18,0,2,16,2,10,-12,10,-6,0],live?'#993822':'#dfede1');
      line(-8,-8,2,-8,live?'#b44b2e':'#fff8dc',2.2)
    })
  })
}
function drawBoard(t,level,dirs,route,controls={}){
  const p=anchors(level,H),s=[80,.745*H],tr=route.order,live=new Set(tr),start=controls.running;
  let scale=clamp(H/839,.94,1.36),n=dirs.length;
  if(!start){
    for(let i=0;i<n;i++)if(!live.has(i))drawBeam(p[i],p[dirs[i]],t,false,true,34*scale);
  }
  drawBeam(s,p[0],t,true,false,27*scale);
  for(let i of tr)drawBeam(p[i],p[dirs[i]],t,true,route.loop&&i===tr.at(-1),dirs[i]===n?6:26*scale);
  const pick=controls.held>=0?controls.held:controls.hover;
  if(pick>=0&&!start)for(let j of level.links[pick])if(dirs[pick]!==j){
    env(.68,()=>drawBeam(p[pick],p[j],t,false,true,26*scale))
  }
  if(controls.held>=0&&controls.drag)drawBeam(p[controls.held],controls.drag,t,true,true,4);
  for(let i=0;i<n;i++)buoy(p[i],i,p[dirs[i]],t,live.has(i),i===pick||i===controls.focus,i===controls.near,i===controls.hint,controls.held===i?6:0);
  if(controls.hint>=0)for(let i=0;i<n;i++){
    let [x,y]=p[i];loc(x-23*scale,y-29*scale,0,scale,()=>{
      disk(0,0,14,'#0f2d40');ring(0,0,13,'#fbebc5',1.3);g.fillStyle='#ffefbb';g.font='bold 17px Arial, sans-serif';g.textAlign='center';g.fillText(String(i+1),0,6)
    })
  }
  const [tx,ty]=p[n];halo(tx,ty,28,'#ffcc6a',.65);
  ring(tx,ty,12+(sin(t*2)+1)*3,'#ffe39c',2);star(tx,ty,10,'#ffe9ac');
  caretaker(t,controls.done||start);
  if(!start)boat(72,s[1]-1,0,t,0,.98);
  else{
    const path=[s,...tr.map(i=>p[i]),p[n]];
    const u=Math.min((path.length-1)*controls.progress,path.length-1-.0001);
    const j=Math.floor(u),a=path[j],b=path[j+1],k=u-j;
    boat(lerp(a[0],b[0],k),lerp(a[1],b[1],k),Math.atan2(b[1]-a[1],b[0]-a[0]),t,controls.done?0:.84,1)
  }
}
function drawTitleArt(t,s){
  const a=[452,.696*H],b=[575,.543*H],c=[697,.645*H],dest=[904,.435*H];
  const arr=[a,b,c,dest];for(let i=0;i<3;i++)drawBeam(arr[i],arr[i+1],t,true,false,i===2?8:22);
  for(let i=0;i<3;i++){let [x,y]=arr[i];loc(x,y,0,.63,()=>buoy([0,0],i,[arr[i+1][0]-x,arr[i+1][1]-y],t,true,false,false,false))}
  drawBeam([230,.69*H],a,t,true,false,17);
  boat(238,.716*H,0,t,.58,2.48);
  caretaker(t,false);
}
