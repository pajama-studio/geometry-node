/* Extract exactly one service part at its own local pivot.
   Repaired offsets are measured in the prop root's space. */
'use strict';
const {decode,encode}=require('./merge.cjs');
function extract(repaired,part){
 const {doc:d,bin}=decode(repaired),a=d.nodes.findIndex(o=>o.name===part);
 if(a<=0 || d.nodes[a].mesh==null || d.animations||d.nodes[0]?.extras?.repairPose!=='Repaired')throw Error('Choose a service part.');
 const n=d.nodes[a],base=d.nodes[0],p=[0,0,0];
 for(let j=a;j>=0;){
  const o=d.nodes[j];
  if((o.rotation||[]).some((x,k)=>Math.abs(x-[0,0,0,1][k])>1e-6)||(o.scale||[]).some(x=>Math.abs(x-1)>1e-6))throw Error('The assembled axes are no longer aligned.');
  p.forEach((_,k)=>p[k]+=o.translation?.[k]||0);
  j=d.nodes.findIndex(u=>u.children?.includes(j));
 }
 const mesh=d.meshes[n.mesh],name=base.name+'-'+part;
 const h={asset:d.asset,scene:0,scenes:[{name,nodes:[0]}],nodes:[{name:part,mesh:0,extras:{partOf:base.name,assembledOffset:p}}],meshes:[mesh]};
 const bins=[],maps={},chunks=[];let pos=0;
 function remap(collection,id,visit){
  const map=maps[collection]??=new Map();
  if(map.has(id))return map.get(id);
  const orig=d[collection][id],l=h[collection]??=[],i=l.length;l.push(orig);map.set(id,i);visit?.(orig);return i
 }
 function view(id){return remap('bufferViews',id,v=>{
  const bytes=bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);
  v.byteOffset=pos;pos+=4*Math.ceil(v.byteLength/4);chunks.push(bytes)
 })}
 function remapAttribute(i){return remap('accessors',i,x=>x.bufferView=view(x.bufferView))}
 function material(i){return remap('materials',i,m=>{
  for(let item of [m.pbrMetallicRoughness?.baseColorTexture,m.pbrMetallicRoughness?.metallicRoughnessTexture,m.normalTexture,m.emissiveTexture,m.occlusionTexture]){
   if(item)item.index=remap('textures',item.index,t=>{
    if(t.sampler!=null)t.sampler=remap('samplers',t.sampler);
    t.source=remap('images',t.source,k=>k.bufferView=view(k.bufferView))
   })
  }
 })}
 for(let p of mesh.primitives){
  for(let k in p.attributes)p.attributes[k]=remapAttribute(p.attributes[k]);
  if(p.indices!=null)p.indices=remapAttribute(p.indices);
  if(p.material!=null)p.material=material(p.material)
 }
 return encode(h,chunks)
}
module.exports={extract}

