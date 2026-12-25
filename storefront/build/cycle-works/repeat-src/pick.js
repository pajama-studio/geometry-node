// SPDX-License-Identifier: MIT
'use strict';
const id=n=>document.getElementById(n);
const source=JSON.parse(id('data').textContent),N=source.edge;
const ctx=id('overlay').getContext('2d');id('overlay').width=N;id('overlay').height=N;
const toName=x=>x.replaceAll('-',' ');
const fmt=n=>Number(n).toFixed(5).replace(/\.?0+$/,'');
let scene,plan,owners,filtered=[],choice=null;
function decode(raw){
  const text=atob(raw),out=new Uint16Array(N*N);
  const num=i=>text.charCodeAt(i)+256*text.charCodeAt(i+1);
  let p=0;
  for(let i=0;i<text.length;i+=4){const c=num(i);out.fill(num(i+2),p,p+c);p+=c;}
  if(p!==N*N)throw Error('Invalid plan data');
  return out;
}
function highlight(row){
  const pixels=ctx.createImageData(N,N);
  const buf=pixels.data;
  let count=0;
  for(let i=0;i<owners.length;i++){
    if(owners[i]!==row.id)continue;
    const border=i<N||i>=N*N-N||owners[i+1]!==row.id||owners[i-1]!==row.id||owners[i+N]!==row.id||owners[i-N]!==row.id;
    buf.set(border?[14,42,34,245]:[244,174,33,135],i*4);
    count++;
  }
  ctx.putImageData(pixels,0,0);
  const s=N/source.span,x=N/2+(row.x-13.5)*s,y=N/2-(row.y-13.5)*s;
  ctx.beginPath();ctx.arc(x,y,10,0,Math.PI*2);ctx.strokeStyle='#f8f6e7';ctx.lineWidth=7;ctx.stroke();ctx.fillStyle='#922d14';ctx.fill();
  ctx.lineWidth=3;ctx.strokeStyle='#173f3a';ctx.stroke();ctx.beginPath();ctx.arc(x,y,2.5,0,Math.PI*2);ctx.fillStyle='#fffdf6';ctx.fill();
  return count;
}
function renderRow(num){
  choice=plan.rows[num-1];
  const n=choice.code,mod=source.lib[n],variant=n==='Service-Bell',count=highlight(choice);
  const ix=filtered.findIndex(item=>item.id===num);
  id('pick').value=String(num);
  id('total').textContent=(ix+1)+' of '+filtered.length;
  id('back').disabled=ix<=0;id('next').disabled=ix>=filtered.length-1;
  id('selected').hidden=false;id('where').textContent=toName(n);
  id('tag').textContent='#'+num+' · '+choice.group;
  for(const k of ['x','y','z','yaw'])id('value-'+k).textContent=fmt(choice[k])+(k==='yaw'?'°':' m');
  id('origin').textContent=mod.origin;
  id('reason').textContent=count?'The red pin marks the root. Gold shows the visible mesh.':'The roof or another part covers this piece. The red pin still marks its root.';
  id('explain').textContent=variant?'A worn Day Bell on the service lift. Find this complete setup in First Ring.':mod.description;
  id('preview').src='Guide/Parts/'+(variant?'Day-Bell':n)+'.jpg';
  id('preview').alt=variant?'Day Bell base model':toName(n);
  id('part').href=mod.path;id('part').textContent=variant?'First Ring GLB ↓':'Part GLB ↓';
  id('entry').textContent=variant?'Base model ↗':'In catalogue ↗';id('entry').href='Library.html#'+(variant?'Day-Bell':n);
  id('mapHint').textContent=toName(scene)+'  /  #'+num+'  /  '+toName(n)+'  ·  X '+fmt(choice.x)+'  ·  Y '+fmt(choice.y)+'  ·  Z '+fmt(choice.z)+'  ·  '+fmt(choice.yaw)+'°';
}
function filter(selectId=null){
 const words=id('search').value.trim().toLowerCase().replaceAll('-',' ').split(/\s+/);
 filtered=plan.rows.filter(p=>words.every(w=>('#'+p.id+' '+toName(p.code)+' '+p.group).toLowerCase().includes(w)));
 const select=id('pick');select.replaceChildren();
 for(const v of filtered)select.add(new Option(String(v.id).padStart(3,'0')+'   '+toName(v.code),String(v.id)));
 select.disabled=filtered.length===0;
 if(filtered.length){
    const wanted=filtered.find(p=>p.id===(selectId||choice?.id));
    renderRow(wanted?wanted.id:filtered[0].id);
 }else{
   ctx.clearRect(0,0,N,N);id('total').textContent='No matches';id('selected').hidden=true;
   select.add(new Option('Clear search to see all parts',''));id('mapHint').textContent='No matches. Clear the search field or pick a visible part.';
   id('next').disabled=true;id('back').disabled=true;
 }
}
function chooseScene(name,num=170){
 scene=name;plan=source.maps[scene];owners=decode(plan.tiles);
 id('image').src='Guide/Map-'+name+'.jpg';id('image').alt=toName(name)+' viewed from directly above';
 for(const b of document.querySelectorAll('[data-layout]'))b.setAttribute('aria-pressed',b.dataset.layout===name);
 id('blend').href='Scenes/'+name+'.blend';id('layout').href='GLB/'+name+'.glb';id('csv').href='Plans/'+name+'.csv';
 id('search').value='';filter(num);
}
id('search').oninput=()=>filter();id('pick').onchange=e=>renderRow(Number(e.target.value));
for(const [btn,delta] of [['next',1],['back',-1]])id(btn).onclick=()=>{
  const next=filtered[filtered.findIndex(v=>v.id===choice.id)+delta];if(next)renderRow(next.id);
};
for(const b of document.querySelectorAll('[data-layout]'))b.onclick=()=>chooseScene(b.dataset.layout);
id('map').onclick=e=>{
  const rect=id('overlay').getBoundingClientRect(),x=Math.floor((e.clientX-rect.left)*N/rect.width),y=Math.floor((e.clientY-rect.top)*N/rect.height);
  const num=owners[y*N+x];
  if(num){id('search').value='';filter(num);}
};
const parts=location.hash.slice(1).split('/');
chooseScene(parts[0]==='Hire-Row'?'Hire-Row':'Test-Loop',Number(parts[1])||170);
