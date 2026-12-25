// Read only the small, known GLB subset written by the studio. All binary views
// in these models are private to one accessor. No codecs, parsers or I/O needed.
const decoder = new TextDecoder(), encoder=new TextEncoder();
export function split(raw) {
 const view = new DataView(raw);
 if (view.getUint32(0,true)!==0x46546c67 || view.getUint32(4,true)!==2 || view.getUint32(8,true)!==raw.byteLength) throw new Error('Incomplete model');
 const n=view.getUint32(12,true);
 return {doc:JSON.parse(decoder.decode(new Uint8Array(raw,20,n))),bin:new Uint8Array(raw,28+n)};
}
export function join(doc,bytes){
 const data=encoder.encode(JSON.stringify(doc)),n=(data.length+3)&~3;
 const out=new ArrayBuffer(28+n+bytes.byteLength), v=new DataView(out);
 [0x46546c67,2,out.byteLength,n,0x4e4f534a].forEach((e,i)=>v.setUint32(i*4,e,true));
 new Uint8Array(out,20,n).fill(32).set(data);
 v.setUint32(20+n,bytes.byteLength,true); v.setUint32(24+n,0x004e4942,true);
 new Uint8Array(out,28+n).set(bytes);
 return out;
}
function group(name){
 if(!name.startsWith('Unit_'))return '';
 const [,id,slot]=name.split('_').map(Number);
 if((id>=41&&id<=46)||[48,49,50,67,81,82,97].includes(id)||(id===96&&slot!==24))return 'shops';
 if([89,91,92,93,94,95,98,99].includes(id))return 'green';
 if([61,62,63,64,65,66,68,70,83].includes(id))return 'signal';
 if([71,72,74,75,76,78,79,80,88].includes(id))return 'freight';
 return '';
}
function prune(doc,source,include){

 function compact(field,indices) {
  const objects=doc[field],map=new Map();
  const compacted=[];
  for(let i=0;i<objects.length;i++)if(indices.has(i)){map.set(i,compacted.length);compacted.push(objects[i])}
  doc[field]=compacted;
  return i=>{if(!map.has(i))throw Error('Dependency is missing');return map.get(i)};
 }
 const selected=new Set();
 doc.nodes.forEach((n,i)=>{if(include(n))selected.add(i)});
 const node=compact('nodes',selected);
 for(const entry of [...doc.scenes,...doc.nodes]){
  const k=entry.children?'children':entry.nodes?'nodes':null;
  if(k){entry[k]=entry[k].filter(i=>selected.has(i)).map(node);if(!entry[k].length)delete entry[k]}
 }
 const mesh=compact('meshes',new Set(doc.nodes.map(o=>o.mesh)));
 for(const o of doc.nodes)if(o.mesh!=null)o.mesh=mesh(o.mesh);
 const primitives=doc.meshes.flatMap(m=>m.primitives);
 const material=compact('materials',new Set(primitives.map(o=>o.material)));
 for(const p of primitives)p.material=material(p.material);
 const used=new Set(primitives.flatMap(p=>[p.indices,...Object.values(p.attributes)]));
 for(const a of doc.animations||[]){
  for(const c of a.channels)c.target.node=node(c.target.node);
  for(const s of a.samplers) {used.add(s.input);used.add(s.output)}
 }
 const accessor=compact('accessors',used);
 for(const p of primitives){
  p.indices=accessor(p.indices);
  for(const k in p.attributes)p.attributes[k]=accessor(p.attributes[k]);
 }
 for(const a of doc.animations||[])for(const s of a.samplers){s.input=accessor(s.input);s.output=accessor(s.output)}
 const buffer=compact('bufferViews',new Set(doc.accessors.map(a=>a.bufferView)));
 for(const a of doc.accessors)a.bufferView=buffer(a.bufferView);
 const bytes=new Uint8Array(doc.bufferViews.reduce((n,b)=>n+((b.byteLength+3)&~3),0));
 let cursor=0;
 for(const b of doc.bufferViews){
  const base=b.byteOffset||0;
  bytes.set(source.subarray(base,base+b.byteLength),cursor);
  b.byteOffset=cursor;cursor+=(b.byteLength+3)&~3;
 }
 doc.buffers[0].byteLength=bytes.length;
 return bytes;
}
function code([r,g,b]){return r*4294967296+g*65536+b}
export function finish(raw,swatches,layers=null,diagram=null){
 if(!layers&&!swatches.length&&!diagram)return {bytes:raw,painted:0};
 let {doc,bin}=split(raw);
 if(diagram){
  if(diagram.nodeOrder.length!==doc.nodes.length)throw Error('Study mismatch');
  doc.nodes.forEach((n,i)=>{
   const spec=diagram.nodeOrder[i];if(spec.name!==n.name)throw Error('Missing study node');
   const [x,y,z]=spec.diagramLocation;
   n.translation=[x,z,-y];
  })
 }
 if(layers)bin=prune(doc,bin,n=>layers[group(n.name)]!==false);
 else bin=bin.slice();
 let painted=0;
 if(swatches.length){
  const key=new Map(swatches.map(([a,b])=>[code(a),b]));
  const seen=new Set();
  for(const m of doc.meshes)for(const p of m.primitives){
   const id=p.attributes.COLOR_0;if(seen.has(id))continue;seen.add(id);
   const a=doc.accessors[id],v=doc.bufferViews[a.bufferView];
   if(a.type!=='VEC4'||a.componentType!==5123||v.byteStride)throw Error('Unexpected paint format');
   const c=new Uint16Array(bin.buffer,bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),4*a.count);
   for(let i=0;i<c.length;i+=4){
    const tint=key.get(c[i]*4294967296+c[i+1]*65536+c[i+2]);
    if(tint){c.set(tint,i);painted++}
   }
  }
 }
 return {bytes:join(doc,bin),painted};
}
export async function unpack(data){
 const a=atob(data),bytes=new Uint8Array(a.length);
 for(let i=0;i<a.length;i++)bytes[i]=a.charCodeAt(i);
 return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()
}
export function stats(raw){
 const {doc}=split(raw);
 const tris=doc.nodes.reduce((sum,n)=>sum+(n.mesh==null?0:doc.meshes[n.mesh].primitives.reduce((s,p)=>s+doc.accessors[p.indices].count/3,0)),0);
 let units=0;for(const n of doc.nodes)if(n.name.startsWith('Unit_'))units++;
 return {tris,units,clips:(doc.animations||[]).map(a=>a.name)};
}
