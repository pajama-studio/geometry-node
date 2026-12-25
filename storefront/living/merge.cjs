/* Small glTF 2.0 composition helper. It handles the embedded-buffer models shipped here.
   All transformations are glTF right-handed and use metres. */
'use strict';
const codec=new TextEncoder(), decoder=new TextDecoder();
const b4=x=>Math.ceil(x/4)*4;
function decode(input){
 const bytes=input instanceof Uint8Array?input:new Uint8Array(input),view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);
 if(view.getUint32(0,true)!==0x46546c67||view.getUint32(4,true)!==2||view.getUint32(8,true)!==bytes.length)throw Error("This file is not an embedded glTF 2 asset.");
 let n=view.getUint32(12,true),doc=JSON.parse(decoder.decode(bytes.subarray(20,20+n)));
 if(doc.buffers?.length!==1||doc.buffers[0].uri||doc.images?.some(i=>i.uri))throw Error('A self-contained asset is required.');
 return {doc,bin:bytes.subarray(28+n,28+n+doc.buffers[0].byteLength)};
}
function encode(doc,parts){
 let binlen=parts.reduce((a,b)=>a+b4(b.byteLength),0);
 doc.buffers=[{byteLength:binlen}];
 for(let k of Object.keys(doc))if(Array.isArray(doc[k])&&!doc[k].length)delete doc[k];
 let h=codec.encode(JSON.stringify(doc)),p=b4(h.length),out=new Uint8Array(p+binlen+28),v=new DataView(out.buffer);
 [0x46546c67,2,out.length,p,0x4e4f534a].forEach((n,i)=>v.setUint32(i*4,n,true));
 out.fill(32,20,20+p);out.set(h,20);v.setUint32(p+20,binlen,true);v.setUint32(p+24,0x004e4942,true);
 let at=p+28;
 for(let b of parts){out.set(b,at);at+=b4(b.byteLength)}
 return out;
}
function lightPlan(hour=19){
 let f=Math.max(0,Math.sin(Math.PI*(hour-6)/13.6)), e=Math.max(0,Math.sin(Math.PI*(hour-4.5)/16));
 if(hour<5||hour>21)f=e=0;
 return [
 {type:'directional',color:[.53+.47*e,.67+.22*f,.98-.38*e],intensity:.38+f*2.71+e*.61,name:'StreetKey'},
 {type:'directional',color:[.97,.701+.165*f,.51+.29*f],intensity:.28+f*.82,name:'OppositeWall'}];
}
function pctRank(states,field,c,n) {
 return states.map((v,i)=>[c(i,v),i]).sort((a,b)=>a[0]-b[0]).reduce((arr,entry,i)=>{arr[entry[1]]=i<n;return arr},[])
}
function plan(ids,opts){
 const count=p=>Math.round(Math.max(0,Math.min(100,p))*ids.length/100);
 const lit=pctRank(ids,'light',(i,id)=>(id*337+i*501)%983,count(opts.lights??100)),active=pctRank(ids,'play',(i,id)=>(id*113+i*311)%997,count(opts.active??100));
 return ids.map((id,k)=>({id,lit:lit[k],active:active[k],offset:[(k%opts.columns)*3,(Math.floor(k/opts.columns))*3,0],phase:opts.stagger===false?0:((k*7)%48)}))
}
function rewriteTrack(doc,bin,accessorID,steps){
 const acc=doc.accessors[accessorID],view=doc.bufferViews[acc.bufferView];
 let N=acc.count,dim={SCALAR:1,VEC3:3,VEC4:4}[acc.type];
 if(!steps||!dim||N<3||acc.componentType!==5126||view.byteStride)return;
 let ptr=(view.byteOffset||0)+(acc.byteOffset||0);
 let src=new Float32Array(bin.buffer,bin.byteOffset+ptr,N*dim),prev=src.slice();
 for(let j=0;j<N;j++){
  let k=(j+Math.round(steps*(N-1)/48))%(N-1),negate=1;
  if(dim===4&&j>0){
   let d=0;for(let a=0;a<4;a++)d+=src[(j-1)*dim+a]*prev[k*dim+a];
   if(d<0)negate=-1;
  }
  for(let i=0;i<dim;i++)src[j*dim+i]=prev[k*dim+i]*negate;
 }
}
function combine(items,opts={}){
 const root={name:opts.name||'Arrangement',children:[],extras:{unit:'metre'}};
 let parts=[],pos=0,lights=[];
 let D={asset:{version:'2.0',generator:'Pajama Miniatures',copyright:'Pajama Miniatures'},scene:0,scenes:[{name:root.name,nodes:[0]}],nodes:[root],bufferViews:[],accessors:[],meshes:[],materials:[],textures:[],images:[],samplers:[],skins:[],animations:[]};
 const joint={name:opts.clip||'Together',samplers:[],channels:[]};
 const textureLookup=new Map(),materialLookup=new Map();
 const put=data=>{const idx=D.bufferViews.length;D.bufferViews.push({buffer:0,byteOffset:pos,byteLength:data.length});parts.push(data);pos+=b4(data.length);return idx};
 function addlight(node,meta){
  node.extensions={KHR_lights_punctual:{light:lights.length}};lights.push(meta);
 }
 items.forEach(({data,id,lit=true,active=true,offset=[0,0,0],rotate=0,phase=0,size=1},j)=>{
  const {doc:d,bin:orig}=decode(data);
  const bin=phase?new Uint8Array(orig):orig;
  const omit=new Set();if(!active)for(let an of d.animations||[])for(let sm of an.samplers) {omit.add(sm.input);omit.add(sm.output)}
  let kept=0;const map=d.accessors.map((v,i)=>omit.has(i)?null:D.accessors.length+kept++);
  const ni=D.nodes.length,nb=D.accessors.length,mi=D.meshes.length,si=D.skins.length;
  const name=(j+1).toString().padStart(2,'0')+'_'+(id+'').padStart(3,'0')+'_';
  const viewIds=new Map();
  function addview(index){
   if(!viewIds.has(index)){
    let v=d.bufferViews[index],off=v.byteOffset||0,n=put(bin.subarray(off,off+v.byteLength));
    if(v.target)D.bufferViews[n].target=v.target;
    if(v.byteStride)D.bufferViews[n].byteStride=v.byteStride;
    viewIds.set(index,n);
   }
   return viewIds.get(index);
  }
  function tex(index){
   let t=d.textures[index],im=d.images[t.source],key=im.name||name+index;
   if(!textureLookup.has(key)){
    let i=D.textures.length,v=addview(im.bufferView);
    D.images.push({...im,bufferView:v});D.samplers.push({...d.samplers[t.sampler]});D.textures.push({name:key,source:i,sampler:i});textureLookup.set(key,i);
   }
   return textureLookup.get(key);
  }
  const mats=d.materials.map(m=>{
   let p=m.pbrMetallicRoughness||{};
   if(p.baseColorTexture)p.baseColorTexture.index=tex(p.baseColorTexture.index);
   if(m.emissiveFactor&&!lit){
    m.emissiveFactor=[0,0,0];p.baseColorFactor=[.161,.214,.249,1];m.name+='Off'
   }
   const k=JSON.stringify(m);
   if(!materialLookup.has(k)){materialLookup.set(k,D.materials.length);D.materials.push(m)}
   return materialLookup.get(k);
  });
  for(let m of d.meshes){
   m.name=name+m.name;
   for(let p of m.primitives){
    p.material=mats[p.material];
    if(p.indices!=null)p.indices=map[p.indices];
    for(let at of [p.attributes,...p.targets||[]])for(let k in at)at[k]=map[at[k]];
   }
   D.meshes.push(m)
  }
  for(let r of d.skins||[]){
   r.joints=r.joints.map(n=>n+ni);if(r.skeleton!=null)r.skeleton+=ni;if(r.inverseBindMatrices!=null)r.inverseBindMatrices=map[r.inverseBindMatrices];D.skins.push(r)
  }
  const roots=d.scenes[d.scene||0].nodes,stageSkins=[];
  d.nodes.forEach((v,i)=>{
   v.name=name+v.name;
   if(v.children)v.children=v.children.map(c=>c+ni);
   if(v.mesh!=null)v.mesh+=mi;
   if(v.skin!=null)v.skin+=si;
   if(v.extensions?.KHR_lights_punctual){
    let l=d.extensions.KHR_lights_punctual.lights[v.extensions.KHR_lights_punctual.light];
    if(lit)addlight(v,{...l,name:name+l.name});else delete v.extensions;
   }
   if(roots.includes(i)){
    root.children.push(i+ni);v.translation=offset;
    if(rotate)v.rotation=[0,Math.sin(rotate/2),0,Math.cos(rotate/2)];
    if(size!==1)v.scale=[size,size,size];
    v.extras={...v.extras,id,slot:j+1,animated:!!active,lights:!!lit};
    if(v.skin!=null){
     // The mesh must stay at scene origin in glTF. Parent the skeleton to the placement transform.
     stageSkins.push({name:v.name+'Surface',mesh:v.mesh,skin:v.skin,extras:{...v.extras}});
     delete v.skin;delete v.mesh;
    }
   }
   D.nodes.push(v)
  });
  for(const surface of stageSkins){
   D.scenes[0].nodes.push(D.nodes.length);D.nodes.push(surface)
  }
  if(active)for(let clip of (d.animations||[]).slice(0,1)){
   const si=joint.samplers.length;
   for(let sm of clip.samplers){
    if(phase)rewriteTrack(d,bin,sm.output,phase);
    joint.samplers.push({...sm,input:sm.input+nb,output:sm.output+nb});
   }
   for(let ch of clip.channels){
    if(phase){
     const a=d.accessors[clip.samplers[ch.sampler].output],v=d.bufferViews[a.bufferView];
     const dim=a.type==='VEC4'?4:3;
     D.nodes[ch.target.node+ni][ch.target.path]=Array.from(new Float32Array(bin.buffer,bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),dim));
    }
    joint.channels.push({sampler:si+ch.sampler,target:{node:ch.target.node+ni,path:ch.target.path}});
   }
  }
  for(let [i,a] of d.accessors.entries()){
   if(omit.has(i))continue;
   if(a.bufferView!=null)a.bufferView=addview(a.bufferView);
   if(a.sparse)throw Error('Sparse attributes are not supported by this arrangement editor.');
   D.accessors.push(a)
  }
 });
 if(joint.channels.length)D.animations.push(joint);
 if(opts.hour!=null){
  const angles=[[-.276,-.374,-.121,.877],[-.126,.483,.07,.844]];
  lightPlan(opts.hour).forEach((l,i)=>{
   let v=angles[i],n={name:l.name,rotation:v.map(x=>x/Math.hypot(...v))};
   addlight(n,l);root.children.push(D.nodes.length);D.nodes.push(n)
  });
  root.extras.hour=opts.hour;
 }
 if(lights.length){D.extensionsUsed=['KHR_lights_punctual'];D.extensions={KHR_lights_punctual:{lights}}}
 return encode(D,parts);
}
module.exports={combine,decode,plan,encode,lightPlan};

/** Retime our embedded LINEAR actions without a geometry roundtrip. Start offsets
 * use normalized forty-eighths of a cycle. Preserve quaternion shortest paths. */
function recut(input,{phase=0,cycle=6,reverse=false,repeat=1}={}){
 if(!Number.isInteger(repeat)||repeat<1||repeat>3)throw Error('Choose one, two or three passes.');
 if(!phase&&cycle===6&&!reverse&&repeat===1)return input;
 if(!Number.isInteger(phase)||phase<0||phase>47||!(cycle>=2&&cycle<=18))throw Error('Timing is out of range.');
 const {doc,bin:src}=decode(input),bin=new Uint8Array(src),done=new Set(),changed=new Set();
 function view(id){
  const a=doc.accessors[id],v=doc.bufferViews[a.bufferView],count=a.count,dim={VEC4:4,VEC3:3,SCALAR:1}[a.type];
  if(!dim||a.componentType!==5126||v.byteStride||count<2)throw Error('Expecting baked, uncompressed action keys.');
  const off=(v.byteOffset||0)+(a.byteOffset||0);
  return {a,count,dim,key:new Float32Array(bin.buffer,off,count*dim)}
 }
 for(let an of doc.animations||[])for(let {target,sampler} of an.channels){
  let s=an.samplers[sampler],{input:i,output:o}=s,{key:times,count:n,a}=view(i);
  if(!done.has(i)){
   const duration=times[n-1];
   for(let j=0;j<n;j++)times[j]*=cycle/duration;
   a.min=[0];a.max=[cycle];done.add(i);
  }
  let {key:k,count,dim}=view(o);
  if(n!==count)throw Error('Mismatched action lengths.');
  if(!changed.has(o)){
   let old=k.slice(),shift=Math.round(phase*(n-1)/48);
   for(let j=0;j<n;j++){
    const p=((shift+(reverse?-j:j))%(n-1)+(n-1))%(n-1);
    let s=1;
    if(j&&target.path==='rotation'){
     let dot=0;for(let c=0;c<dim;c++)dot+=old[dim*p+c]*k[(j-1)*dim+c];
     if(dot<0)s=-1;
    }
    for(let c=0;c<dim;c++)k[j*dim+c]=old[dim*p+c]*s;
   }
   changed.add(o);
  }
  doc.nodes[target.node][target.path]=Array.from(k.slice(0,dim))
 }
 if(repeat===1)return encode(doc,[bin]);
 // Preserve the action at full key density. Give all parts the same ending time.
 const expanded=new Map(),indices=new Map(),sourceViews=doc.bufferViews;
 for(const animation of doc.animations)for(const c of animation.channels){
   const sample=animation.samplers[c.sampler];
   indices.set(sample.input,'time');indices.set(sample.output,c.target.path)
 }
 for(const [idx,kind]of indices){
   const {a,count,dim,key}=view(idx),v=sourceViews[a.bufferView];
   if(a.byteOffset||a.count*dim*4!==v.byteLength||expanded.has(a.bufferView))throw Error('Use separate animation streams.');
   let each=count-1,total=repeat*each+1,arr=new Float32Array(total*dim);
   for(let j=0;j<total;j++){
    if(kind==='time'){arr[j]=cycle*j/(total-1);continue}
    const off=(j%each)*dim;
    let sign=1;
    if(kind==='rotation'&&j){
      let dot=0;
      for(let k=0;k<dim;k++)dot+=arr[(j-1)*dim+k]*key[off+k];
      if(dot<0)sign=-1
    }
    for(let k=0;k<dim;k++)arr[j*dim+k]=key[off+k]*sign
   }
   a.count=total;expanded.set(a.bufferView,new Uint8Array(arr.buffer))
 }
 let pos=0;
 const chunks=sourceViews.map((v,i)=>{
   const bytes=expanded.get(i)||bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);
   v.byteOffset=pos;v.byteLength=bytes.length;pos+=b4(bytes.length);return bytes
 });
 return encode(doc,chunks);
}
module.exports.recut=recut;

