// Three aligned rows, from the far bank to the foreground. Water is stored first.
const selected=()=>slot-slot%3;
function chooseItem(id){
 let col=selected();
 if(id<16)slot=col;
 else if(tray.reserved(state,col)){
  toast('This crossing uses both banks. Choose a boat or remove the crossing first.',3700);return;
 }else if(slot===col){slot=col+(state.beds[col+1].hidden||!state.beds[col+2].hidden?1:2)}
 state.ids[slot]=id;state.beds[slot].hidden=false;
 if(id===1)state.beds[slot].flip=false;
 refresh(false,true)
}
function selectBed(i){
 slot=i;sync();by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'})
}
function syncPool(){
 const yes=!!state.beds;
 pressed(by('single'),!yes);pressed(by('wall'),yes);show('poolControls',yes);
 txt('adjustTitle',yes?'Canal builder':'Motion editor');
 txt('save',yes?'Save canal':'Save timing');txt('load',yes?'Load canal':'Load timing');
 txt('cycleTitle',yes?'All loops':'Loop length');
 if(!yes)return;
 const r=localTiming(),grid=by('beds'),parts=tray.prepare(state),route=tray.profile(state);
 const match=tray.presets.findIndex((p,i)=>{
  const base=tray.initial(i);
  return state.ids.length===base.ids.length&&state.ids.every((id,j)=>id===base.ids[j])&&state.beds.every((v,j)=>Object.keys(base.beds[j]).every(k=>base.beds[j][k]===v[k]))
 });
 by('pattern').value=String(match);
 grid.replaceChildren();grid.style.gridTemplateColumns='32px repeat('+route.length+',minmax(0,1fr))';
 const labels=['Water','Far','Near'];
 for(let place of[1,0,2]){
  insert(grid,'b',labels[place]);
  for(let {column,n,blocked} of route){
   const index=column+place,q=state.beds[index],stop=blocked&&place!==0,id=state.ids[index];
   const b=insert(grid,'button',stop?'·':q.hidden?'+':id===1?q.flip?'↓':'↑':seq(id),place===0?'water':'');
   b.dataset.slot=index;b.disabled=stop;b.title='Section '+(n+1)+' · '+(place===0?'Water':labels[place]+' bank')+' · '+(stop?'Reserved':q.hidden?'Empty':ref.get(id).title);
   b.setAttribute('aria-label',b.title);pressed(b,index===slot);b.onclick=()=>selectBed(index)
  }
 }
 const j=selected()/3,v=route[j],count=route.length;
 by('hideBed').disabled=!r.hidden&&state.beds.filter(q=>!q.hidden).length===1;
 txt('hideBed',r.hidden?'Put back':'Remove');show('turn',!(slot%3));
 by('turn').disabled=r.hidden;txt('turn',v.water===1?(r.flip?'Change to ascent':'Change to descent'):'Turn around');
 txt('which',v.blocked?'This crossing reserves both banks. Pick a boat or remove it to free them.':'Choose a cell and a model. Boats use the middle row. Buildings go on a bank.');
 txt('location','Section '+(j+1)+' · '+(slot%3===0?'Water':labels[slot%3]));
 const levels=(a)=>(.72+.42*a).toFixed(2);
 txt('height',levels(v.from)+(v.from!==v.to?' → '+levels(v.to):'')+' m');
 txt('length',count*6+' m');
 by('take').disabled=count===1||!state.beds.some((v,k)=>!v.hidden&&Math.floor(k/3)!==j);
 by('add').disabled=count===6;
 for(let k of ['phase','reverse'])by(k).disabled=r.hidden;
 const tris=parts.reduce((v,p)=>v+(typeof p.id==='string'?book.supports[p.id][p.level]:ref.get(p.id).files[p.level]).triangles,0);
 txt('stats',parts.filter(v=>v.active!==false).length+' models · '+tris.toLocaleString('en-US')+' triangles');
 txt('download','Export canal GLB');
 if(r.hidden){
  txt('groupName','SECTION '+(j+1)+'  /  '+(slot%3?labels[slot%3].toUpperCase()+' BANK':'WATER'));
  txt('headline',slot%3?'An empty bank':'Open water');txt('story','Pick a model or put the last selection back.');txt('original','Original '+seq(state.ids[slot])+' GLB')
 }
}
function chooseByRay(ev){
 const pt=renderer.domElement.getBoundingClientRect(),ray=new T.Raycaster();
 ray.setFromCamera(new T.Vector2(2*(ev.clientX-pt.left)/pt.width-1,1-2*(ev.clientY-pt.top)/pt.height),camera);
 let p=ray.intersectObject(group,true)[0]?.object;
 while(p&&!p.userData?.slot)p=p.parent;
 if(p){const part=tray.prepare(state)[p.userData.slot-1];if(part)selectBed(part.index)}
}
async function poolBytes(s){
 const parts=tray.prepare(s);
 let files=await Promise.all(parts.map(async p=>{
  const {phase,reverse,index,...place}=p,raw=await media(p.id,p.level);
  return {...place,data:p.active===false?raw:recut(raw,{cycle:s.cycle,phase,reverse})}
 }));
 return combine(files,{name:'Waterway',clip:'LockTime'})
}
function bindPool(){
 show('modes');txt('single','One model');txt('wall','Build a canal');
 by('single').onclick=()=>switchPool(false);by('wall').onclick=()=>switchPool(true);
 by('pattern').add(new Option('My canal','-1'));
 tray.presets.forEach(({title},i)=>by('pattern').add(new Option(title,String(i))));
 by('pattern').onchange=()=>{let i=+by('pattern').value;if(i<0){sync();return}state=poolFrom(i);slot=0;refresh(true,true)};
 by('hideBed').onclick=()=>{let item=localTiming();item.hidden=!item.hidden;refresh()};
 by('turn').onclick=()=>{let item=localTiming();item.flip=!item.flip;refresh()};
 by('add').onclick=()=>{
  if(state.ids.length>=18)return;
  const i=selected()+3;
  let d={ids:state.ids.slice(0,i),beds:state.beds.slice(0,i)};
  tray.append(d.ids,d.beds,[15]);
  for(let k of ['ids','beds'])state[k]=d[k].concat(state[k].slice(i));
  slot=i;refresh(true,true)
 };
 by('take').onclick=()=>{
  let i=selected();state.ids.splice(i,3);state.beds.splice(i,3);
  slot=Math.min(i,state.ids.length-3);refresh(true,true)
 };
 let down;
 stage.addEventListener('pointerdown',e=>{down=e});
 stage.addEventListener('pointerup',e=>{
  if(down&&renderer&&group&&state.beds&&!animPending&&e.button===0&&Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY)<4)chooseByRay(e);down=null
 })
}
