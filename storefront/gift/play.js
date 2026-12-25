const el=id=>document.getElementById(id),canvas=el('harbor'),panel=el('frame'),ctx=canvas.getContext('2d',{alpha:false});
const backdrop=document.createElement('canvas'),bg=backdrop.getContext('2d',{alpha:false});
let stage=0,phase='intro',level=routes[0],aim=level.state.slice(),state=trace(aim),changes=[];
let pins=[],audio=null,sound=false,startTime=0,rafAt=-1,dirty=true,sim=0,flight=0;
const reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const controls={held:-1,hover:-1,near:-1,focus:-1,hint:-1,drag:null,running:false,done:false,progress:0};
function tone(freq,life=.43,gain=.065,delay=0,type='sine'){
  if(!sound||!audio)return;
  const a=audio.currentTime+delay,osc=audio.createOscillator(),level=audio.createGain();
  osc.type=type;osc.frequency.value=freq;level.gain.setValueAtTime(.0001,a);
  level.gain.exponentialRampToValueAtTime(gain,a+.019);
  level.gain.exponentialRampToValueAtTime(.0001,a+life);
  osc.connect(level).connect(audio.destination);osc.start(a);osc.stop(a+life+.02)
}
function bell(n){let hz=[293.66,369.99,440,493.88,554.37,659.26,739.99,880][n%8];tone(hz,.75);tone(hz*2.01,.39,.014,.015)}
function won(){
  tone(196,1.5,.05,0,'triangle');tone(293.66,1.5,.042,.08);[0,2,4,5].forEach((n,i)=>tone([293.66,440,554.37,659.26][i],1.28,.056,.13*i))
}
el('sound').onclick=()=>{
  try{
    if(!audio)audio=new (window.AudioContext||window.webkitAudioContext)();
    if(audio.state==='suspended')audio.resume();
    sound=!sound;el('sound').setAttribute('aria-pressed',String(sound));if(sound)bell(2)
  }catch(_){el('sound').hidden=true}
};
function fit(){
  const ww=Math.max(1,window.innerWidth),hh=Math.max(1,window.innerHeight);
  let width=Math.min(1190,ww,hh*1000/589);
  H=Math.round(clamp(hh*1000/width,589,2220));
  const height=width*H/1000;
  panel.style.width=width+'px';panel.style.height=height+'px';
  const ratio=clamp((window.devicePixelRatio||1)*width/1000,.85,2);
  canvas.width=backdrop.width=Math.round(1000*ratio);canvas.height=backdrop.height=Math.round(H*ratio);
  ctx.setTransform(canvas.width/1000,0,0,canvas.height/H,0,0);bg.setTransform(canvas.width/1000,0,0,canvas.height/H,0,0);
  paintStatic(bg,H,stage);arrange();dirty=true
}
function arrange(){
  let side=clamp(8.7*H/839,8.3,12.8);
  pins.forEach((b,i)=>{
    b.style.left=(level.pts[i][0]/10)+'%';b.style.top=(level.pts[i][1]*100)+'%';
    b.style.width=side+'%';b.style.height=side*1000/H+'%'
  })
}
function gameMode(p){
  phase=p;
  for(const name of ['intro','play','post','sail'])el(name).hidden=p!==name;
  controls.running=p==='sail'||p==='post';controls.done=p==='post';
  dirty=true
}
function feedback(msg){
  const lit=state.order.length;
  el('target').textContent=lit+' / '+aim.length+' lit';
  el('undo').disabled=!changes.length;
  let primary='Light every buoy, then reach the pier.';
  if(changes.length&&state.loop)primary='The beam has turned back on itself.';
  if(changes.length&&state.dock&&!state.solved)primary='At the pier too soon. Light the dark buoys.';
  if(controls.hint>=0)primary='Try the buoy with the gold ring.';
  el('help').textContent=primary;
  el('hintline').textContent=msg||'Tap a buoy to turn it, or drag its arrow to a neighbour.';
  pins.forEach((b,i)=>{
    const a='Buoy '+(i+1)+', '+(state.order.includes(i)?'lit':'dark')+', points to '+(aim[i]===aim.length?'pier':'buoy '+(aim[i]+1));
    b.setAttribute('aria-label',a)
  });
  el('say').textContent=primary+' '+(msg||'');
  dirty=true
}
function release(){controls.held=-1;controls.near=-1;controls.drag=null;dirty=true}
function move(i,value){
  if(phase!=='play'||!level.links[i].includes(value)||value===aim[i])return;
  controls.hint=-1;changes.push(aim.slice());aim[i]=value;state=trace(aim);
  if(!state.solved){bell(i);feedback();return}
  flight=0;controls.progress=0;controls.hover=controls.focus=-1;
  el('say').textContent='All lights connected. The ferry can cross.';el('sail').textContent=level.line;gameMode('sail');won();
}
function localPoint(e){
  const b=canvas.getBoundingClientRect();return [(e.clientX-b.left)*1000/b.width,(e.clientY-b.top)*H/b.height]
}
function getChoice(e,i){
  const [x,y]=localPoint(e),p=anchors(level,H);
  let nearest=-1,score=91;
  for(let j of level.links[i]){
    let d=Math.hypot(p[j][0]-x,p[j][1]-y);if(d<score){nearest=j;score=d}
  }
  return nearest
}
function makePin(i){
  const b=document.createElement('button');b.className='pin';
  b.onfocus=()=>{controls.focus=i;dirty=true};
  b.onblur=()=>{controls.focus=-1;dirty=true};
  b.onpointerenter=e=>{if(e.pointerType==='mouse')controls.hover=i;dirty=true};
  b.onpointerleave=()=>{controls.hover=-1;dirty=true};
  b.onpointerdown=e=>{
    if(!e.isPrimary||e.button!==0||phase!=='play')return;
    controls.held=i;controls.origin=localPoint(e);b.setPointerCapture(e.pointerId);dirty=true
  };
  b.onpointermove=e=>{
    if(controls.held!==i||!e.isPrimary)return;
    let p=localPoint(e);if(Math.hypot(p[0]-controls.origin[0],p[1]-controls.origin[1])>26){
      controls.near=getChoice(e,i);controls.drag=p;dirty=true}
  };
  b.onpointerup=e=>{
    if(controls.held!==i||!e.isPrimary)return;
    const value=controls.drag?getChoice(e,i):nextAim(level,aim,i);
    release();if(value!==-1)move(i,value);else feedback("Drag to an adjacent buoy, or tap to turn.")
  };
  b.onlostpointercapture=b.onpointercancel=()=>{if(controls.held===i)release()};
  b.onclick=e=>{if(!e.detail&&phase==='play')move(i,nextAim(level,aim,i))};
  b.onkeydown=e=>{
    if(['ArrowUp','ArrowLeft','ArrowRight','ArrowDown'].includes(e.key)){
      e.preventDefault();move(i,nextAim(level,aim,i,['ArrowUp','ArrowRight'].includes(e.key)?1:-1))
    }
  };
  el('pins').appendChild(b);return b
}
function reset(i){
  stage=i;level=routes[i];aim=level.state.slice();state=trace(aim);changes=[];release();
  controls.hint=controls.focus=controls.hover=-1;
  el('pins').replaceChildren();pins=level.pts.map((p,j)=>makePin(j));
  el('leg').textContent='Crossing 0'+(i+1)+' of 03  ·  '+level.time;
  el('name').textContent=level.name;gameMode('play');feedback();fit();bell(0)
}
function finale(){
  controls.progress=1;gameMode('post');let finished=stage===routes.length-1;
  el('letter').textContent=finished?'Return ticket  •  For you':'Quayside Ferry  /  0'+(stage+1);
  el('message').textContent=finished?'I saved you the window seat.':stage===0?'One more passenger.':'A light in the snow.';
  el('under').textContent=finished?'For the one who waits up, keeps the kettle warm and listens for the door. Tonight, let me bring you home.':level.note;
  el('mark').textContent=finished?'With love, from Quayside':routes[stage+1].name+'  •  '+routes[stage+1].time;
  el('next').textContent=finished?'Play again':'Keep sailing';
  [...el('stamps').children].forEach((c,i)=>c.classList.toggle('punched',i<=stage));
  el('say').textContent=el('message').textContent+' '+el('under').textContent;
  el('next').focus({preventScroll:true});
  if(finished)won();else bell(4)
}
el('start').onclick=()=>reset(0);el('next').onclick=()=>{
  if(stage===2){stage=0;el('say').textContent='';gameMode('intro');fit();el('start').focus({preventScroll:true});return}
  reset(stage+1)
};
el('undo').onclick=()=>{
  if(phase!=='play'||!changes.length)return;aim=changes.pop();controls.hint=-1;state=trace(aim);tone(247);feedback()
};
el('hint').onclick=()=>{
  if(phase!=='play')return;const step=guide(level,aim);if(!step)return;
  const [i,v]=step;if(controls.hint===i){move(i,v);return}
  controls.hint=i;feedback('Aim '+(i+1)+' at '+(v===aim.length?'the pier':'buoy '+(v+1))+'. Tap Hint again to set it.');bell(i)
};
window.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||e.repeat)return;
  if(phase==='play'&&/^[1-7]$/.test(e.key)&&+e.key<=pins.length){let i=Number(e.key)-1;pins[i].focus({preventScroll:true});move(i,nextAim(level,aim,i))}
  if(phase==='play'&&e.key.toLowerCase()==='h')el('hint').click();
  if(phase==='play'&&e.key.toLowerCase()==='z')el('undo').click()
});
function frame(ts){
  requestAnimationFrame(frame);if(document.hidden)return;
  if(!dirty&&ts-rafAt<31)return;
  const dt=clamp((ts-rafAt)*.001,0,.074);rafAt=ts;
  if(reduced&&!dirty&&phase!=='sail')return;
  if(!reduced)sim+=dt;
  if(phase==='sail'){
    flight+=dt;const k=Math.min(1,flight/(reduced?1.1:3.1+stage*.4));
    controls.progress=reduced?1:k*k*(3-2*k);if(k===1)finale()
  }
  ctx.drawImage(backdrop,0,0,W,H);vignette(sim,H,stage,ctx);
  if(phase==='intro')drawTitleArt(sim,stage);
  else drawBoard(sim,level,aim,state,controls);
  dynamicFinish(sim,stage);dirty=false
}
window.addEventListener('resize',fit);document.addEventListener('visibilitychange',()=>dirty=true);
fit();requestAnimationFrame(frame)
