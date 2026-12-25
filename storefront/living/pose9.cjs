/* Save a single pose or a forward repair clip from the original closed action.
   Keep the object hierarchy and all local axes. No mesh is resampled. */
'use strict';
const {decode,encode}=require('./merge.cjs');
const labels=['Broken','Separated','Repaired'];
function pose(input,fraction,omitAnimation=true,seconds=3){
 if(!(Number.isFinite(fraction)&&fraction>=0&&fraction<=1&&seconds>=1&&seconds<=18))throw Error('Choose a pose on this action.');
 const {doc:d,bin}=decode(input);
 const clip=d.animations?.[0],view=new Map(),skip=new Set(),buffers=new Set();
 if(!clip||d.animations.length>1||d.skins)throw Error('Choose an original repair model.');
 const track=i=>{
  const a=d.accessors[i],v=d.bufferViews[a.bufferView],dims={VEC3:3,VEC4:4,SCALAR:1}[a.type];
  if(a.componentType!==5126||v.byteStride||a.sparse||!dims)throw Error('Unexpected model layout.');
  const ptr=bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0);
  return {a,dims,array:new Float32Array(bin.buffer,ptr,a.count*dims)}
 };
 for(let {target,sampler}of clip.channels){
  const {output}=clip.samplers[sampler],{a,dims,array}=track(output);
  const t=(a.count-1)*fraction,j=Math.floor(t),k=Math.min(a.count-1,j+1),u=t-j;
  let A=Array.from(array.slice(j*dims,(j+1)*dims)),B=Array.from(array.slice(k*dims,(k+1)*dims));
  let v=A.map((x,i)=>x+(B[i]-x)*u);
  if(dims===4&&u>0){
   let dot=A.reduce((sum,a,i)=>sum+a*B[i],0);
   if(dot<0){B=B.map(x=>-x);dot=-dot}
   let q=Math.acos(Math.min(1,dot));
   v=q<1e-5?A:A.map((x,i)=>(x*Math.sin((1-u)*q)+B[i]*Math.sin(u*q))/Math.sin(q));
   let length=Math.hypot(...v);v=v.map(x=>x/length)
  }
  d.nodes[target.node][target.path]=v
 }
 for(let s of clip.samplers){
  for(let i of [s.input,s.output]){
   if(skip.has(i))continue;skip.add(i);
   const {a,dims,array}=track(i),id=a.bufferView;
   if(omitAnimation){buffers.add(id);continue}
   const n=1+(a.count-1)*.5;
   if(!Number.isInteger(n)||fraction!==0)throw Error('A repair starts at the fault.');
   let part=array.slice(0,n*dims);
   if(i===s.input){
    for(let k=0;k<n;k++)part[k]=seconds*k/(n-1);
    a.min=[0];a.max=[seconds]
   }
   a.count=n;view.set(id,new Uint8Array(part.buffer))
  }
 }
 if(omitAnimation){
  delete d.animations;
  const map=[],kept=[];
  for(let [i,a] of d.accessors.entries())if(!skip.has(i))map[i]=kept.push(a)-1;
  for(let m of d.meshes)for(let p of m.primitives){
   if(p.indices!=null)p.indices=map[p.indices];
   for(let k in p.attributes)p.attributes[k]=map[p.attributes[k]]
  }
  d.accessors=kept;
  d.nodes[0].extras={...d.nodes[0].extras,repairPose:labels[fraction*4]||'Custom',phase:fraction}
 }else clip.name+='-Repair';
 const keep=[],chunks=[],idx=[];
 let pos=0;
 for(let [i,v]of d.bufferViews.entries()){
  if(buffers.has(i))continue;
  const j=v.byteOffset||0,bytes=view.get(i)||bin.subarray(j,j+v.byteLength);
  idx[i]=keep.push({...v,byteOffset:pos,byteLength:bytes.length})-1;
  pos+=4*Math.ceil(bytes.length/4);chunks.push(bytes)
 }
 d.bufferViews=keep;
 for(let a of d.accessors)a.bufferView=idx[a.bufferView];
 for(let image of d.images||[])image.bufferView=idx[image.bufferView];
 return encode(d,chunks)
}
module.exports={pose,labels};

