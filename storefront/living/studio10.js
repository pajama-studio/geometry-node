
// Display transforms are separate from the keyed motion and never enter the exported GLB.
const memory=new Map();
let floorCard;
function framing(){
 const box=new T.Box3();
 for(const p of wind.slots(state,book)){
  const [a,b]=ref.get(p.id).files[p.level].windBox;
  let mat=new T.Matrix4().makeRotationY(p.rotate).scale(new T.Vector3(p.size,p.size,p.size)).setPosition(...p.offset);
  box.union(new T.Box3(new T.Vector3(...a),new T.Vector3(...b)).applyMatrix4(mat));
 }
 if(state.mode==='scene'&&group)box.union(new T.Box3().setFromObject(group,true));
 return box
}
function setupLight(){
 renderer.shadowMap.enabled=true;
 renderer.shadowMap.type=T.PCFShadowMap;
 lights.key.castShadow=true;
 lights.key.shadow.mapSize.set(1024,1024);
 lights.key.shadow.bias=-.00026;
 lights.key.shadow.normalBias=.005;
 lights.key.shadow.intensity=.55;
 lights.key.shadow.radius=2.43;
 scene.add(lights.key.target);
 floorCard=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShadowMaterial({opacity:.29,color:0x392a21}));
 floorCard.receiveShadow=true;
 floorCard.rotation.x=-Math.PI*.5;
 scene.add(floorCard)
}
function placeLights(){
 group.updateMatrixWorld(true);
 const box=framing(),c=box.getCenter(new T.Vector3()),r=.68*box.getSize(new T.Vector3()).length();
 const light=lights.key;
 light.position.copy(c).addScaledVector(new T.Vector3(-1.51,2.11,1.38),r);
 light.target.position.copy(c);
 Object.assign(light.shadow.camera,{left:-r,right:r,top:r,bottom:-r,near:.05*r,far:6*r});
 light.shadow.normalBias=.00146*r;
 light.shadow.camera.updateProjectionMatrix();
 floorCard.position.set(c.x,-.001,c.z);
 floorCard.scale.setScalar(5*r)
}
function focus(){
 if(!group)return;
 const box=framing(),c=box.getCenter(new T.Vector3());
 let face;
 if(state.mode==='scene')face=new T.Vector3(...[[.314,.54,1],[-.106,.567,1],[.097,.622,1],[-.211,.626,1]][state.scene]);
 else if(state.mode==='row')face=new T.Vector3(.044,.221,1);
 else face=new T.Vector3(...({1:[.331,.257,1],5:[-.233,.216,1],11:[-.321,.31,1],18:[-.515,.325,1],23:[-.443,.651,1],24:[.45,.267,1]}[state.ids[0]]||[.354,.257,1]));
 face.normalize();
 const right=new T.Vector3().crossVectors(new T.Vector3(0,1,0),face).normalize(),up=new T.Vector3().crossVectors(face,right);
 let distance=0,t=Math.tan(.5*camera.fov*Math.PI/180);
 for(let i=0;i<8;i++){
  const u=new T.Vector3((i&1?box.min:box.max).x,(i&2?box.min:box.max).y,(i&4?box.min:box.max).z).sub(c);
  distance=Math.max(distance,face.dot(u)+Math.max(Math.abs(up.dot(u)),Math.abs(right.dot(u))/camera.aspect)*1.062/t)
 }
 camera.position.copy(c).addScaledVector(face,distance);
 camera.near=distance*.001;camera.far=distance*50;camera.updateProjectionMatrix();
 controls.target.copy(c);controls.minDistance=distance*.021;controls.maxDistance=distance*6;controls.update();dirty=true
}
function chooseItem(id){
 if(state.mode==='scene'){
  memory.set('scene',state);state=wind.fresh(id);slot=0
 }else state.ids[slot]=id;
 refresh(true,true)
}
function switchTo(mode){
 if(mode===state.mode)return;
 memory.set(state.mode,state);
 const old=state;
 if(mode==='single'){
  state={...wind.fresh(old.ids[slot]),level:old.level,turns:[old.turns[slot]],cycle:old.cycle,phase:old.phase,gain:old.gain,reverse:old.reverse}
 }else state=memory.get(mode)||(mode==='row'?wind.rowState():wind.sceneState(0,book));
 slot=0;refresh(true,true)
}
function activatePlace(i){
 slot=i;
 sync();
 by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'})
}
function sync(){
 current();
 const row=state.mode==='row',stageMode=state.mode==='scene',count=state.ids.length;
 pressed(by('wall'),row);pressed(by('single'),!row&&!stageMode);pressed(by('scenes'),stageMode);
 show('stock',row||stageMode);show('rowSlots',row);show('rowSpacing',row);show('standInfo',stageMode);
 show('headingControls',!stageMode);show('levels',!stageMode);show('lodSection',!stageMode);
 const menu=by('starting');
 if(row||stageMode){
  if(menu.dataset.last!==state.mode){
   menu.replaceChildren();menu.dataset.last=state.mode;
   if(row)menu.add(new Option('Custom row','-1'));
   for(const [j,p] of (stageMode?book.examples:wind.rows).entries())menu.add(new Option(p.title||p.label,String(j)));
  }
  menu.value=String(stageMode?state.scene:wind.rows.findIndex(x=>['ids','turns','delay','gap'].every(k=>String(x[k])===String(state[k]))));
 }
 if(row){
  const holder=by('places');
  holder.style.setProperty('--count',count);
  if(holder.children.length!==count){
   holder.replaceChildren();
   state.ids.forEach((id,j)=>{
    const bt=insert(holder,'button');bt.type='button';bt.onclick=()=>activatePlace(j);
    insert(bt,'img').alt='';insert(bt,'span')
   })
  }
  state.ids.forEach((id,j)=>{
   const b=holder.children[j],name='Guide/Thumbs/'+seq(id)+'.jpg';
   if(b.firstChild.getAttribute('src')!==name)b.firstChild.src=name;
   b.lastChild.textContent=seq(id);
   b.title='Place '+(j+1)+' · '+ref.get(id).title;b.setAttribute('aria-label',b.title);pressed(b,j===slot)
  });
  by('less').disabled=count===2;by('more').disabled=count===6;
  txt('groupName','PLACE '+(slot+1)+' OF '+count+'   /   '+seq(state.ids[slot]))
 }
 const files=state.ids.map(i=>ref.get(i).files[state.level]);
 const ct=files.reduce((v,f)=>v+f.triangles,0)+(stageMode?book.supports[book.examples[state.scene].base].triangles:0);
 const haveRig=files.some(a=>a.joints);
 show('rig',haveRig);if(!haveRig)rigging=false;
 const fixed=!files.some(a=>a.response);
 by('gain').disabled=fixed;
 const labels=['Export GLB','Export row GLB','Export scene GLB'];
 txt('download',labels[stageMode?2:row?1:0]);
 txt('adjustTitle',row?'Wind row':stageMode?'Scene settings':'Wind settings');
 txt('turnTitle',row?'Heading · '+seq(state.ids[slot]):'Heading');
 txt('gainInfo',fixed?'Full turns and crank travel stay intact. Change loop length to set the speed.':'Sway changes cloth and swinging parts. Full turns stay intact.');
 txt('gainLabel',fixed?'Fixed':state.gain+'%');
 txt('cycleLabel',state.cycle.toFixed(1)+' s');txt('phaseLabel',state.phase+' / 48');
 txt('turnLabel',state.turns[slot]+'°');txt('gapLabel',state.gap+' cm');
 txt('delayLabel',state.delay?Math.abs(state.delay)+' / 48  '+(state.delay>0?'→':'←'):'Together');
 for(const k of ['cycle','phase','gain','delay','gap'])by(k).value=state[k];
 by('turn').value=state.turns[slot];by('reverse').checked=state.reverse;
 for(const [j,p] of wind.breezes.entries())pressed(by('air').children[j],state.gain===p.gain&&state.cycle===p.cycle);
 txt('detail','LOD '+state.level);
 for(const b of by('levels').children){pressed(b,+b.dataset.level===state.level);b.hidden=+b.dataset.level>=2}
 txt('stats',count+(count>1?' models':' model')+'  ·  LOD '+state.level+'  ·  '+ct.toLocaleString('en-US')+' triangles');
 if(stageMode){
  const e=book.examples[state.scene];txt('headline',e.title);txt('groupName','EXAMPLE 0'+(state.scene+1)+'   /   WINDWARD');
  txt('story',['The mill catches a gust while a kite pulls at its reel.','Signals stir along the timber landing.','The curtains part and an apron stirs beside the picnic.','A parcel holds down the map by the gull post.'][state.scene]);
  by('original').href='Examples/'+e.name+'.glb';by('original').download=e.name+'.glb';txt('original','Original scene GLB')
 }
}


function heading(){
 for(const [i,g] of book.groups.entries())by('group').add(new Option(g,String(i)));
 for(const preset of wind.breezes){
  const b=insert(by('air'),'button',preset.label);
  b.title=preset.cycle+' second loop · '+preset.gain+'% sway';
  b.onclick=()=>{state.gain=preset.gain;state.cycle=preset.cycle;refresh()}
 }
 show('extra');
}
function bind(){
 by('group').onchange=()=>{renderCards();sync()};
 by('search').oninput=by('group').onchange;
 by('play').onclick=()=>play(!playing);
 by('time').oninput=()=>{play(false);tick(+by('time').value)};
 by('speed').onchange=()=>rate=+by('speed').value;
 by('single').onclick=()=>switchTo('single');by('wall').onclick=()=>switchTo('row');by('scenes').onclick=()=>switchTo('scene');
 by('starting').onchange=()=>{
  const i=+by('starting').value;if(i<0){sync();return}
  state=state.mode==='scene'?wind.sceneState(i,book):{...state,...Object.fromEntries(['ids','turns','delay','gap'].map(k=>[k,wind.rowState(i)[k]]))};
  slot=0;refresh(true,true)
 };
 by('less').onclick=()=>{
  if(state.ids.length<=2)return;
  for(const list of [state.ids,state.turns])list.splice(slot,1);
  slot=Math.min(slot,state.ids.length-1);refresh(true)
 };
 by('more').onclick=()=>{
  if(state.ids.length>=6)return;
  for(const list of [state.ids,state.turns])list.splice(slot+1,0,list[slot]);
  slot++;refresh(true)
 };
 by('rig').onclick=()=>{rigging=!rigging;swing()};
 stage.addEventListener('pointermove',jointName);
 stage.addEventListener('pointerleave',()=>{if(lines)txt('spot',lines.bones.length+' joints · Point at a joint for its name')});
 let down;
 stage.addEventListener('pointerdown',e=>{down=e});
 stage.addEventListener('pointerup',e=>{
  if(state.mode!=='row'||!group||animPending||!down||down.pointerId!==e.pointerId||Math.hypot(e.clientX-down.clientX,e.clientY-down.clientY)>5)return;
  const box=renderer.domElement.getBoundingClientRect(),ray=new T.Raycaster();
  ray.setFromCamera(new T.Vector2(2*(e.clientX-box.left)/box.width-1,1-2*(e.clientY-box.top)/box.height),camera);
  group.traverse(o=>{if(o.isSkinnedMesh)o.computeBoundingSphere()});
  let p=ray.intersectObject(group,true)[0]?.object;
  while(p&&!p.userData?.slot)p=p.parent;
  if(p?.userData?.slot>=1&&p.userData.slot<=state.ids.length)activatePlace(p.userData.slot-1)
 });
 by('fit').onclick=focus;
 by('reset').onclick=()=>{
  memory.clear();rigging=false;state=defaults();slot=0;
  by('group').value='-1';by('search').value='';by('speed').value='1';rate=1;cursor=2.5;play(true);renderCards();
  by('library').querySelector('[aria-pressed="true"]')?.scrollIntoView({block:'nearest'});
  refresh(true,true)
 };
 for(const key of ['cycle','phase','gain','turn','delay','gap'])by(key).oninput=()=>{
  const v=+by(key).value;
  if(key==='turn')state.turns[slot]=v;else state[key]=v;
  if(key==='phase'){play(false);cursor=0}
  clearTimeout(drawRefresh);++renderToken;
  by('download').disabled=true;by('saveImage').disabled=true;
  sync();animPending=true;
  drawRefresh=setTimeout(()=>refresh(key==='turn'||key==='gap'),85)
 };
 by('reverse').onchange=()=>{state.reverse=by('reverse').checked;refresh()};
 for(const b of by('levels').children)b.onclick=()=>{state.level=+b.dataset.level;refresh(true,true)};
 by('save').onclick=()=>saveAs(label+'-'+state.mode+'.json',JSON.stringify(state,null,2),'application/json');
 by('load').onclick=()=>by('loadfile').click();
 by('loadfile').onchange=async e=>{
  const input=e.currentTarget,f=input.files[0];input.value='';
  if(!f)return;
  let clean;
  try{
   if(f.size>32768)throw Error('Recipe too large');
   clean=wind.check(JSON.parse(await f.text()),book)
  }catch{toast('Choose a saved Windward recipe. Your current view is unchanged.',3400);return}
  memory.set(state.mode,state);state=clean;slot=0;
  by('group').value='-1';by('search').value='';renderCards();refresh(true,true)
 };
 by('saveImage').onclick=()=>{
  if(animPending)return;
  renderer.render(scene,camera);
  renderer.domElement.toBlob(img=>{if(img)saveAs(label+'-view.png',img);else toast('Could not create the image.',2800)},'image/png')
 };
 by('download').onclick=()=>{
  if(animPending||!exportBytes)return;
  const out=state.mode==='scene'?book.examples[state.scene].name:state.mode==='row'?'Row-'+state.ids.map(seq).join('-'):seq(state.ids[0]);
  saveAs(label+'-'+out+'-LOD'+state.level+'.glb',exportBytes,'model/gltf-binary')
 };
}
try{heading();renderCards();bind();boot();refresh(true,true)}catch(e){fail(e)}

