/* One tin on a continuous line. All moving parts share a cell clock.
   Input sampling follows the native rig keys, with an eased turnaround at either end. */
'use strict';
const {combine,decode,encode}=require('./merge.cjs');
const pitch=2.4,datum=.86;
const presets=[
 {title:'Bluebird finishing line',name:'Bluebird',ids:[1,11,25],tin:'BlueTin',cycle:12},
 {title:'The sorting desk',name:'Side-Trip',ids:[8,16],tin:'RedTin',cycle:6},
 {title:'At the weigh house',name:'Weigh-House',ids:[6,17,18,20],tin:'BlueTin',cycle:18},
 {title:'Last shift',name:'Last-Shift',ids:[4,7,9,12,19,22],tin:'RedTin',cycle:27}
];
function initial(i=0){
 const {ids,tin,cycle}=presets[i];
 return {ids:ids.slice(),beds:{tin},cycle,phase:0,reverse:false}
}
function check(s){
 if(!s||!Array.isArray(s.ids)||s.ids.length<2||s.ids.length>6||!s.ids.every(x=>Number.isInteger(x)&&x>=1&&x<=25))throw Error('A line needs 2 to 6 stations from this set.');
 if(!['RedTin','BlueTin'].includes(s.beds?.tin)||s.phase!==0||s.columns!==1||typeof s.reverse!=='boolean'||typeof s.cycle!=='number'||!Number.isInteger(s.cycle*2)||s.cycle<4||s.cycle>60)throw Error('This is not a valid line recipe. Use one of the two tins and a 4 to 60 second round trip.');
 return {tin:s.beds.tin}
}
function prepare(s){
 const r=s.ids.map((id,i)=>({id,offset:[(i-(s.ids.length-1)*.5)*pitch,0,0],level:s.level??0}));
 r.push({id:s.beds.tin,offset:carrier(s,s.reverse?s.ids.length-.6875:.3125).position,level:s.level??0});
 return r
}
function smooth(t){t=Math.min(1,Math.max(t,0));return t*t*(3-2*t)}
function carrier(s,u){
 const i=Math.floor(u),t=u-i,beat=smooth((t-.315)/.134)*(1-smooth((t-.551)/.134)),id=s.ids[i];
 const run=t<=.3125?1.2*(Math.sin(Math.PI*.5*t/.3125)-1):t<.6875?0:1.2*(1-Math.cos(Math.PI*.5*(t-.6875)/.3125));
 const z=id===16?(s.beds.tin==='RedTin'?.36:-.36)*beat:0;
 const lift=({9:.529,17:-.044,18:.723}[id]||0)*beat;
 const a=id===8?Math.PI*smooth((t-.322)/.356):0;
 return {slot:i,position:[(i-(s.ids.length-1)/2)*pitch+run,datum+lift,z],rotation:[0,Math.sin(a),0,Math.cos(a)]}
}
// A short acceleration from the dwell at each end preserves the velocity through every joint.
function elapsed(k,forward,seconds){
 const x=Math.min(k,forward*2-k)/forward,d=.052/forward*96; // callers supply the sample count at 96 keys per pitch
 const u=x<d?Math.sqrt(4*d*x)/(1+2*d):x>1-d?1-Math.sqrt(4*d*(1-x))/(1+2*d):(x+d)/(1+2*d);
 return seconds*(k<=forward?u*.5:1-u*.5)
}
function bake(s,parts,title='Clockwork'){
 check({...s,columns:s.columns??1});
 const {doc,bin}=decode(combine(parts,{name:title,clip:title+'-Round-Trip'}));
 const clip=doc.animations[0],traveller=doc.nodes.findIndex(nd=>nd.name.endsWith('_Carrier'));
 if(traveller<0)throw Error('Tin not found.');
 const n=s.ids.length,turns=n-.625,changed=new Map(),table=new Map();
 function replace(k,arr){
  const a=doc.accessors[k];if(a.byteOffset)throw Error('Unexpected accessor alignment');
  a.count=arr.length/({SCALAR:1,VEC3:3,VEC4:4}[a.type]);changed.set(a.bufferView,new Uint8Array(arr.buffer));
 }
 function append(type,arr){
  doc.bufferViews.push({buffer:0});
  const k=doc.accessors.push({bufferView:doc.bufferViews.length-1,componentType:5126,type})-1;
  replace(k,arr);return k
 }
 function schedule(each){
  if(!table.has(each)){
   const half=turns*each,N=2*half+1,time=new Float32Array(N),pose=new Int32Array(N);
   for(let j=0;j<N;j++){
    let clock=Math.min(j,2*half-j);
    pose[j]=.3125*each+(s.reverse?half-clock:clock);
    time[j]=elapsed(j*96/each,half*96/each,s.cycle)
   }
   table.set(each,{time,pose,N})
  }
  return table.get(each)
 }
 function initialValues(target,array,dim){
  doc.nodes[target.node][target.path]=Array.from(array.slice(0,dim));
 }
 function orient(arr,off){
  if(!off)return;
  let dot=0;
  for(let k=0;k<4;k++)dot+=arr[off-4+k]*arr[off+k];
  if(dot<0)for(let k=0;k<4;k++)arr[off+k]*=-1
 }
 const inputs=new Map();
 for(let {target,sampler}of clip.channels){
  const {input,output}=clip.samplers[sampler],a=doc.accessors[output],v=doc.bufferViews[a.bufferView];
  const dim=target.path==='rotation'?4:3,each=a.count-1;
  if(each%16||a.componentType!==5126||v.byteStride)throw Error('Unexpected factory track.');
  const {time,pose,N}=schedule(each);
  if(!inputs.has(input)){
   replace(input,time);
   doc.accessors[input].min=[0];doc.accessors[input].max=[s.cycle];inputs.set(input,each)
  }
  const src=new Float32Array(bin.buffer,bin.byteOffset+(v.byteOffset||0),dim*(each+1));
  const result=new Float32Array(dim*N),flip=doc.nodes[target.node].name.endsWith('_SortDeck')&&s.beds.tin==='RedTin';
  for(let j=0;j<N;j++){
   let key=(pose[j]%each)*dim,off=j*dim;
   for(let a=0;a<dim;a++)result[off+a]=src[key+a];
   if(flip)result[off+2]*=-1;
   if(dim===4)orient(result,off)
  }
  initialValues(target,result,dim);replace(output,result)
 }
 const each=96,{time,pose,N}=schedule(each);
 let input=Array.from(inputs.keys()).find(i=>inputs.get(i)===each);
 if(input==null){input=append('SCALAR',time);doc.accessors[input].min=[0];doc.accessors[input].max=[s.cycle]}
 const pos=new Float32Array(N*3),quat=new Float32Array(N*4);
 for(let j=0;j<N;j++){
  const q=carrier(s,pose[j]/each);pos.set(q.position,j*3);quat.set(q.rotation,j*4);orient(quat,j*4)
 }
 for(let [path,keys,dim]of [['translation',pos,3],['rotation',quat,4]]){
  if(path==='rotation'&&!s.ids.includes(8))continue;
  const output=append(dim===3?'VEC3':'VEC4',keys);
  const sampler=clip.samplers.push({input,output,interpolation:'LINEAR'})-1,target={node:traveller,path};
  clip.channels.push({sampler,target});initialValues(target,keys,dim)
 }
 doc.nodes[traveller].extras={...doc.nodes[traveller].extras,animated:true,datum:'base centre',payload:true};
 doc.nodes[0].extras={unit:'metre',pitch,tableHeight:datum,stations:s.ids,tin:s.beds.tin,first:s.reverse?'right':'left',seconds:s.cycle};
 let offset=0;
 const chunks=doc.bufferViews.map((v,i)=>{
  const k=v.byteOffset||0,bytes=changed.get(i)||bin.subarray(k,k+v.byteLength);
  v.byteOffset=offset;v.byteLength=bytes.length;offset+=4*Math.ceil(bytes.length/4);
  return bytes
 });
 return encode(doc,chunks)
}
module.exports={pitch,datum,carrier,elapsed,initial,prepare,check,presets,bake}

