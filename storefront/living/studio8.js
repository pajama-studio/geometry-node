let following=false,anchor=null,tail=null;
function followTin(prime=false){
 if(!state.beds||!following||!anchor)return;
 const target=anchor.position.clone();target.y+=.194;
 if(!tail||prime){
  controls.target.copy(target);
  camera.position.copy(target).addScaledVector(new T.Vector3(-.58,.69,1).normalize(),Math.max(4.88,4.2/camera.aspect));
 }else{
  const move=target.clone().sub(tail);camera.position.add(move);controls.target.add(move)
 }
 tail=target;controls.update();dirty=true
}
function stopTrail(){
 following=false;tail=null;pressed(by('follow'),false)
}
function selectBed(i){
 slot=i;sync();by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'})
}
function chooseItem(id){
 state.ids[slot]=id;refresh(true,true)
}
function syncPool(){
 const yes=!!state.beds;
 pressed(by('single'),!yes);pressed(by('wall'),yes);show('poolControls',yes);
 txt('adjustTitle',yes?'Conveyor builder':'Motion editor');
 txt('save',yes?'Save line':'Save timing');txt('load',yes?'Load line':'Load timing');
 txt('cycleTitle',yes?'Round trip':'Loop length');
 by('phase').closest('.field').hidden=yes;by('reverse').nextElementSibling.textContent=yes?'Start from the right':'Reverse action';
 const slider=by('cycle');slider.min=yes?4:2;slider.max=yes?60:18;slider.value=state.cycle;
 if(!yes){stopTrail();return}
 const grid=by('beds'),parts=tray.prepare(state);
 const match=tray.presets.findIndex((p,i)=>{
  return p.ids.length===state.ids.length&&p.ids.every((id,j)=>id===state.ids[j])&&state.beds.tin===p.tin&&p.cycle===state.cycle&&!state.reverse
 });
 by('pattern').value=String(match);
 grid.replaceChildren();grid.style.gridTemplateColumns='repeat('+state.ids.length+',1fr)';
 state.ids.forEach((id,i)=>{
  const b=insert(grid,'button',seq(id));
  b.dataset.slot=i;b.title='Station '+(i+1)+' · '+ref.get(id).title;b.setAttribute('aria-label',b.title);
  pressed(b,i===slot);b.onclick=()=>selectBed(i)
 });
 const red=state.beds.tin==='RedTin';
 pressed(by('red'),red);pressed(by('blue'),!red);
 by('take').disabled=state.ids.length===2;by('add').disabled=state.ids.length===6;by('move').disabled=slot===0;
 txt('location','Station '+(slot+1)+' of '+state.ids.length);txt('length',(state.ids.length*2.4).toFixed(1)+' m');
 txt('which',state.ids.includes(16)?'Station 016 visits the '+(red?'front red':'rear blue')+' marker.':'Add 016 to sort the tin by colour.');
 const tris=parts.reduce((q,p)=>q+(typeof p.id==='string'?book.supports[p.id][p.level]:ref.get(p.id).files[p.level]).triangles,0);
 txt('stats',state.ids.length+' stations + tin · '+tris.toLocaleString('en-US')+' triangles');
 txt('download','Export line GLB')
}
function chooseByRay(ev){
 const pt=renderer.domElement.getBoundingClientRect(),ray=new T.Raycaster();
 ray.setFromCamera(new T.Vector2(2*(ev.clientX-pt.left)/pt.width-1,1-2*(ev.clientY-pt.top)/pt.height),camera);
 let p=ray.intersectObject(group,true)[0]?.object;
 while(p&&!p.userData?.slot)p=p.parent;
 if(p&&p.userData.slot<=state.ids.length)selectBed(p.userData.slot-1)
}
async function poolBytes(s){
 const parts=tray.prepare(s);
 const files=await Promise.all(parts.map(async p=>({...p,data:await media(p.id,p.level)})));
 return tray.bake(s,files)
}
function bindPool(){
 show('modes');txt('single','One machine');txt('wall','Build a line');
 by('single').onclick=()=>switchPool(false);by('wall').onclick=()=>switchPool(true);
 by('pattern').add(new Option('My line','-1'));
 tray.presets.forEach(({title},i)=>by('pattern').add(new Option(title,String(i))));
 by('pattern').onchange=()=>{let i=+by('pattern').value;if(i<0){sync();return}state=poolFrom(i);slot=0;cursor=0;refresh(true,true)};
 by('add').onclick=()=>{
  if(state.ids.length>=6)return;
  state.ids.splice(slot+1,0,6);slot++;state.cycle=Math.min(60,state.cycle+4);refresh(true,true)
 };
 by('take').onclick=()=>{
  if(state.ids.length<=2)return;
  state.ids.splice(slot,1);slot=Math.min(slot,state.ids.length-1);state.cycle=Math.max(4,state.cycle-4);refresh(true,true)
 };
 by('move').onclick=()=>{
  if(slot<1)return;
  [state.ids[slot-1],state.ids[slot]]=[state.ids[slot],state.ids[slot-1]];slot--;refresh(false,true)
 };
 by('red').onclick=()=>{state.beds.tin='RedTin';refresh()};by('blue').onclick=()=>{state.beds.tin='BlueTin';refresh()};
 by('follow').onclick=()=>{
  if(following){stopTrail();focus()}
  else{following=true;pressed(by('follow'),true);followTin(true)}
 };
 by('fit').onclick=()=>{stopTrail();focus()};
 let down;
 stage.addEventListener('pointerdown',e=>{down=e});
 stage.addEventListener('pointerup',e=>{
  if(down&&renderer&&group&&state.beds&&!animPending&&e.button===0&&Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY)<4)chooseByRay(e);down=null
 })
}

