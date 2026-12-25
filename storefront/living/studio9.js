import {pose,labels} from './pose9.cjs';
import {extract} from './fitting9.cjs';
const jumps=['broken','apart','fixed'],part=by('partSelect');
const fileName=()=>label+'-'+seq(state.ids[0])+'-LOD'+state.level;
const wrap=t=>((t%1)+1)%1;
const phaseAt=t=>{
 const f=wrap(state.phase/48+(state.reverse?-1:1)*t/period);
 return Math.round(1e8*Math.min(f,1-f))/1e8
};
const when=f=>wrap((f-state.phase/48)*(state.reverse?-1:1))*period;
const nicePart=name=>name.replace(/([a-z])([A-Z])/g,'$1 $2');
let chosenID=-1,ghost=new T.MeshBasicMaterial({color:0x806d56,opacity:.11,transparent:true,depthWrite:false,side:T.FrontSide}),cacheMaterials=new Map();
function clearFigure(){
 for(let [o,m]of cacheMaterials)o.material=m;
 cacheMaterials.clear()
}
function isolate(){
 clearFigure();
 by('partFile').disabled=!part.value||by('download').disabled;
 show('clearPart',!!part.value);
 if(part.value&&group){
  const parts=ref.get(state.ids[0]).fittings;
  group.traverse(o=>{
   if(!o.isMesh)return;
   let par=o;
   while(par&&!parts.includes(par.name))par=par.parent;
   if(par?.name!==part.value){cacheMaterials.set(o,o.material);o.material=ghost}
  });
 }
 dirty=true
}
function updateRepair(){
 const r=ref.get(state.ids[0]);
 by('compare').href='Guide/States/'+seq(r.id)+'.jpg';
 if(chosenID!==r.id){
  part.replaceChildren(new Option('Whole prop',''));
  for(let name of r.fittings)part.add(new Option(nicePart(name),name));
  chosenID=r.id
 }
 txt('duration9',(state.cycle/2)+' s');txt('download','Export loop GLB');
}
function repairReady(ok){
 for(let i of ['oneWay','poseFile','partSelect',...jumps])by(i).disabled=!ok;
 by('partFile').disabled=!ok||!part.value;
 if(ok)isolate();
}
function markPose(t){
 const v=phaseAt(t);
 jumps.forEach((id,j)=>{
   const el=by(id),now=String(Math.abs(v-j*.25)<.00005);
   if(el.getAttribute('aria-pressed')!==now)el.setAttribute('aria-pressed',now);
 })
}
function jump(j){
 if(by('download').disabled)return;
 if(zoomPose)focus();play(false);tick(when(j*.25))
}
let zoomPose=false;
function frameSelection(){
 if(!camera||!group||by('download').disabled)return;
 play(false);group.updateMatrixWorld(true);
 const q=camera.quaternion.clone(),inv=q.clone().invert(),box=new T.Box3(),temp=new T.Vector3();
 const angle=Math.tan(camera.fov*Math.PI/360),x=angle*camera.aspect;
 function each(apply){
  group.traverse(o=>{
   if(!o.isMesh||o.material===ghost)return;
   const a=o.geometry.getAttribute('position');
   for(let j=0;j<a.count;j++)apply(temp.fromBufferAttribute(a,j).applyMatrix4(o.matrixWorld).applyQuaternion(inv))
  })
 }
 each(p=>box.expandByPoint(p));if(box.isEmpty())return;
 const c=box.getCenter(new T.Vector3());
 let far=0;
 each(p=>{far=Math.max(far,p.z-c.z+1.21*Math.max(Math.abs(p.x-c.x)/x,Math.abs(p.y-c.y)/angle))});
 const dist=Math.max(.02,far),target=c.clone().applyQuaternion(q);
 camera.position.set(0,0,dist).applyQuaternion(q).add(target);
 camera.near=Math.max(.0002,dist/2000);camera.far=Math.max(5,dist*120);
 camera.updateProjectionMatrix();controls.target.copy(target);controls.minDistance=dist*.055;controls.maxDistance=Math.max(4,dist*18);controls.update();dirty=true;zoomPose=true
}
function bindRepair(){
 by('detailFit').onclick=frameSelection;
 txt('adjustTitle','Repair bench');txt('directions','Drag to orbit. Shift-drag to pan. Click a loose component to highlight it. Clear the selection to see the whole prop.');
 part.onchange=()=>{if(part.value)jump(1);isolate()};
 by('clearPart').onclick=()=>{part.value='';isolate();if(zoomPose)focus()};
 const rootFile=()=>media(state.ids[0],state.level);
 jumps.forEach((id,j)=>by(id).onclick=()=>jump(j));
 const send=async(action)=>{
  if(by('download').disabled)return;
  if(action==='poseFile')play(false);
  const token=renderToken,name=fileName(),p=phaseAt(cursor),id=part.value;
  try{
   const bytes=await rootFile();if(token!==renderToken)return;
   const body=action==='partFile'?extract(pose(bytes,.5),id):action==='oneWay'?pose(bytes,0,false,state.cycle/2):pose(bytes,p);
   const which=action==='partFile'?id:action==='oneWay'?'Repair':labels[p*4]||'Pose-'+Math.round(p*1000);
   saveAs(name+'-'+which+'.glb',body,'model/gltf-binary')
  }catch(e){toast(e.message,3200)}
 };
 for(let k of ['poseFile','oneWay','partFile'])by(k).onclick=()=>send(k);
 const ray=new T.Raycaster();let startAt=null;
 stage.addEventListener('pointerdown',e=>{startAt=e.button===0?[e.clientX,e.clientY]:null});
 stage.addEventListener('pointerup',e=>{
  if(!startAt||!group||!camera||!renderer||by('download').disabled||Math.hypot(e.clientX-startAt[0],e.clientY-startAt[1])>4)return;
  const box=renderer.domElement.getBoundingClientRect();
  ray.setFromCamera(new T.Vector2((e.clientX-box.left)*2/box.width-1,1-(e.clientY-box.top)*2/box.height),camera);
  const hit=ray.intersectObject(group,true)[0];
  let obj=hit?.object;
  const choices=ref.get(state.ids[0]).fittings;
  while(obj&&!choices.includes(obj.name))obj=obj.parent;
  part.value=obj&&part.value!==obj.name?obj.name:'';
  if(part.value)play(false);
  isolate()
 });
}

