// SPDX-License-Identifier: GPL-3.0-or-later
// An offline two-character glTF assembler for the unmodified Town at Work 1.0.0 cast.
// Only the first take from each character is copied. No network or file-system API.
'use strict';
globalThis.Duet=(()=>{
  const decode=new TextDecoder(),encode=new TextEncoder();
  const widths={SCALAR:1,VEC3:3,VEC4:4,MAT4:16};
  const types={5121:Uint8Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array};
  const assert=(condition,reason)=>{if(!condition)throw Error(reason)};
  const ring=frame=>((frame%96)+96)%96;
  const angles=[0,24,48];
  const pad=n=>String(n).padStart(3,'0');
  function read(bytes){
    const view=new DataView(bytes),word=i=>view.getUint32(i,true);
    assert(word(0)===0x46546c67&&word(4)===2&&word(8)===bytes.byteLength&&word(16)===0x4e4f534a,'Missing binary glTF header.');
    const n=word(12),base=28+n,doc=JSON.parse(decode.decode(new Uint8Array(bytes,20,n)));
    assert(word(24+n)===0x004e4942&&word(20+n)===bytes.byteLength-base,'Incomplete binary chunk.');
    const array=id=>{
      const a=doc.accessors[id],v=doc.bufferViews[a.bufferView];
      assert(!a.sparse&&!v.byteStride&&!v.buffer&&types[a.componentType]&&widths[a.type],'Unexpected layout.');
      return new types[a.componentType](bytes,base+(v.byteOffset||0)+(a.byteOffset||0),a.count*widths[a.type]);
    };
    return {doc,array};
  }
  function pack(doc,sections,length){
    doc.buffers=[{byteLength:length}];
    const raw=encode.encode(JSON.stringify(doc)),len=(raw.byteLength+3)&~3;
    const out=new Uint8Array(28+len+length),header=new DataView(out.buffer),put=(i,n)=>header.setUint32(i,n,true);
    put(0,0x46546c67);put(4,2);put(8,out.length);put(12,len);put(16,0x4e4f534a);
    out.fill(32,20,20+len);out.set(raw,20);put(20+len,length);put(24+len,0x004e4942);
    for(const [start,data]of sections)out.set(new Uint8Array(data.buffer,data.byteOffset,data.byteLength),start+28+len);
    return out.buffer;
  }
  function layout(a,b,angle,extra){
    const k=angles.indexOf(angle);
    assert(k!==-1&&Number.isInteger(extra)&&extra>=0&&extra<=80,'Check angle and spacing.');
    assert(a.number!==b.number,'Choose two different characters.');
    // For any phase, reserve all the space occupied by either performance, including props.
    const approach=a.high[k]-b.low[k+3];
    const distance=Math.ceil(Math.max(960,approach+120)/10)*10+extra*10;
    const reach=Math.max(a.high[k],b.high[k+3],-a.low[k],-b.low[k+3]);
    return {mm:distance,gap:distance-approach,height:Math.max(a.height,b.height)/1000,
      width:(distance+2*reach+180)/1000,orbitWidth:(distance+2*Math.max(a.radius,b.radius)+180)/1000};
  }
  function assemble(a,b,first,second,delay,angle,extra){
    const stage=layout(a,b,angle,extra);
    assert(Number.isInteger(delay)&&Math.abs(delay)<=36,'Check the timing.');
    const label=pad(a.number)+'-'+pad(b.number);
    const take={name:label+' / Duet',channels:[],samplers:[]};
    const out={asset:{version:'2.0',generator:'Pajama Miniatures | Duets 1.0'},
      scene:0,scenes:[{name:label+' / '+a.person+' and '+b.person,nodes:[],extras:{
        rightDelayFrames:delay,inwardDegrees:angle,rootSpacingMM:stage.mm,fps:24}}],
      nodes:[],materials:[],meshes:[],skins:[],accessors:[],bufferViews:[],animations:[take]};
    const parts=[],matCache=new Map(),extensions=new Set();
    let used=0,timeline=null;
    function append(role,bytes,side){
      const {doc,array}=read(bytes),rig=doc.skins[0],main=doc.animations[0];
      const offset=out.nodes.length,meshOffset=out.meshes.length,root=doc.scenes[0].nodes[0],base=doc.nodes[root];
      const delta=side?delay:0,sign=side?1:-1,half=-sign*angle*Math.PI/360;
      const name=pad(role.number)+' / ';
      const mapped=new Map();
      assert(doc.nodes.length===68&&doc.meshes.length===10&&doc.skins.length===1&&rig.joints.length===57&&
        doc.animations.length===2&&base.extras?.tw_number===role.number&&!base.rotation&&!base.translation&&!base.matrix,
        'Use unmodified character files from Town at Work 1.0.0.');
      for(const extension of doc.extensionsUsed||[])extensions.add(extension);
      function use(index,animate=false){
        if(mapped.has(index))return mapped.get(index);
        const src=doc.accessors[index],old=doc.bufferViews[src.bufferView];
        let data=array(index);
        const acc={...src,bufferView:out.bufferViews.length};
        if(animate){
          const dim=widths[src.type];
          assert(src.componentType===5126&&src.count===97&&[3,4].includes(dim),'Unexpected key count.');
          // Include the loop key at 4 s. Shift whole keys before interpolating.
          if(delta){
            let copy=new Float32Array(data.length);
            for(let i=0;i<97;i++){
              const row=ring(i-delta)*dim;
              for(let j=0;j<dim;j++)copy[i*dim+j]=data[row+j];
            }
            data=copy;
            if(acc.min||acc.max){
              let min=Array(dim).fill(Infinity),max=Array(dim).fill(-Infinity);
              for(let j=0;j<data.length;j++){
                let i=j%dim;min[i]=Math.min(min[i],data[j]);max[i]=Math.max(max[i],data[j]);
              }
              acc.min=min;acc.max=max;
            }
          }
        }
        const ref=out.accessors.length;
        const bv={buffer:0,byteOffset:used,byteLength:data.byteLength};
        if(old.target)bv.target=old.target;
        delete acc.byteOffset;
        parts.push([used,data]);used=(used+data.byteLength+3)&~3;
        out.bufferViews.push(bv);out.accessors.push(acc);mapped.set(index,ref);
        return ref;
      }
      const mats=doc.materials.map(m=>{
        const key=JSON.stringify(m);
        if(!matCache.has(key)){matCache.set(key,out.materials.length);out.materials.push(m)}
        return matCache.get(key);
      });
      const jointMap=new Set(rig.joints);
      for(let i=0;i<doc.nodes.length;i++){
        const n=doc.nodes[i];
        if(n.children)n.children=n.children.map(j=>j+offset);
        if(n.mesh!=null)n.mesh+=meshOffset;
        if(n.skin!=null)n.skin=side;
        if(jointMap.has(i))n.name=name+n.name;
        if(i===root){
          n.translation=[sign*stage.mm/2000,0,0];n.rotation=[0,Math.sin(half),0,Math.cos(half)];
          n.extras={sourceCharacter:role.number,sourceTake:main.name};
        }
        out.nodes.push(n);
      }
      out.scenes[0].nodes.push(offset+root);
      out.skins.push({name:role.code+' / rig',joints:rig.joints.map(i=>offset+i),
        ...(rig.skeleton==null?{}:{skeleton:rig.skeleton+offset}),inverseBindMatrices:use(rig.inverseBindMatrices)});
      for(const mesh of doc.meshes){
        for(const p of mesh.primitives){
          p.material=mats[p.material];p.indices=use(p.indices);
          for(const key of Object.keys(p.attributes))p.attributes[key]=use(p.attributes[key]);
        }
        out.meshes.push(mesh);
      }
      const start=take.samplers.length;
      for(const s of main.samplers){
        assert(s.interpolation==='LINEAR'&&doc.accessors[s.input].count===97,'Unexpected animation timing.');
        if(timeline===null)timeline=use(s.input);
        take.samplers.push({input:timeline,output:use(s.output,true),interpolation:'LINEAR'});
      }
      for(const c of main.channels){
        assert(jointMap.has(c.target.node),'Unexpected non-bone channel.');
        take.channels.push({sampler:c.sampler+start,target:{node:c.target.node+offset,path:c.target.path}});
      }
    }
    append(a,first,0);append(b,second,1);
    if(extensions.size)out.extensionsUsed=[...extensions];
    const suffix=(delay<0?'early':delay>0?'late':'sync')+Math.abs(delay)+'-'+angle+'deg-'+stage.mm+'mm';
    return {bytes:pack(out,parts,used),name:'Duet-'+label+'-'+suffix+'.glb',stage};
  }
  return {assemble,read,layout,ring};
})();

