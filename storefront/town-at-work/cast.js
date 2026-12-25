// SPDX-License-Identifier: GPL-3.0-or-later
// Town at Work. A small glTF reader and character assembler for this particular cast.
// Inputs are the verified, unmodified GLBs on Catalogue.json. No filesystem or network API.
'use strict';
globalThis.TownCast=(()=>{
  const decoder=new TextDecoder(),encoder=new TextEncoder();
  const sizes={VEC3:3,VEC4:4,SCALAR:1,MAT4:16};
  const types={5121:Uint8Array,5123:Uint16Array,5126:Float32Array};
  const requireValue=(condition,reason)=>{if(!condition)throw Error(reason)};
  const clone=o=>structuredClone(o);
  function read(buffer){
    const info=new DataView(buffer);
    const word=i=>info.getUint32(i,true);
    requireValue(word(0)===0x46546c67&&word(4)===2&&word(8)===buffer.byteLength&&word(16)===0x4e4f534a,'Please use the original Town at Work GLBs.');
    let n=word(12),doc=JSON.parse(decoder.decode(new Uint8Array(buffer,20,n)));
    const base=28+n;
    requireValue(word(24+n)===0x004e4942&&word(20+n)===buffer.byteLength-base,'Incomplete binary chunk.');
    requireValue(doc.skins?.[0]?.joints.length===57&&doc.animations?.length===2,'This file has no character rig and clips.');
    const array=i=>{
      let a=doc.accessors[i],v=doc.bufferViews[a.bufferView];
      requireValue(!v.byteStride&&types[a.componentType]&&sizes[a.type],'Unsupported accessor.');
      return new types[a.componentType](buffer,base+(v.byteOffset||0)+(a.byteOffset||0),a.count*sizes[a.type]);
    };
    const root=doc.nodes[doc.scenes[0].nodes[0]];
    return {buffer,doc,array,root,scale:root.scale?.[0]||1,
      joints:doc.skins[0].joints.map(i=>doc.nodes[i].name),
      layers:Object.fromEntries(doc.nodes.filter(n=>n.mesh!=null).map(n=>[n.extras.tw_layer,doc.meshes[n.mesh]]))};
  }
  function pack(d,buffers,length){
    d.buffers=[{byteLength:length}];
    const text=encoder.encode(JSON.stringify(d)),size=(text.length+3)&~3;
    const output=new Uint8Array(28+size+length),header=new DataView(output.buffer);
    const put=(i,val)=>header.setUint32(i,val,true);
    put(0,0x46546c67);put(4,2);put(8,output.length);put(12,size);put(16,0x4e4f534a);
    output.fill(32,20,20+size);output.set(text,20);put(20+size,length);put(24+size,0x004e4942);
    for(const [addr,v]of buffers)output.set(new Uint8Array(v.buffer,v.byteOffset,v.byteLength),28+size+addr);
    return output.buffer;
  }
  // glTF vertices already include each actor's height scale. Socket tables use Blender axes before scale.
  function place(points,normal,base,source,into,from,key,label){
    const a=into[key],b=from[key];
    const mirror=key==='socket'&&[54,72].includes(from.number)&&into.hand!==from.hand;
    const factor=normal?1:base.scale,flip=mirror?-1:1;
    for(let i=0;i<points.length;i+=3){
      let x=points[i],y=-points[i+2],z=points[i+1];
      if(!normal){x/=source.scale;y/=source.scale;z/=source.scale}
      if(key){
        if(!normal){x-=b[3];y-=b[7];z-=b[11]}
        // Relative rotations are orthonormal. The transpose maps into socket space.
        const X=flip*(b[0]*x+b[4]*y+b[8]*z),Y=flip*(b[1]*x+b[5]*y+b[9]*z),Z=b[2]*x+b[6]*y+b[10]*z;
        x=a[0]*X+a[1]*Y+a[2]*Z;y=a[4]*X+a[5]*Y+a[6]*Z;z=a[8]*X+a[9]*Y+a[10]*Z;
        if(!normal){x+=a[3];y+=a[7];z+=a[11]}
      }
      const scale=normal?1/Math.hypot(x,y,z):factor;
      points[i]=x*scale;points[i+1]=z*scale;points[i+2]=-y*scale;
    }
  }
  function build(index,bank,options){
    const {number,face,hair,coat,lower,tool}=options;
    const card=id=>index.roles[(id||number)-1],b=card(number),f=card(face),h=card(hair),c=card(coat),l=card(lower),t=card(tool);
    requireValue(tool===-1||b.fit===t.fit,'Equipment must fit the original grip.');
    const base=bank.get(number);
    if(!face&&!hair&&!coat&&!lower&&!tool)return base;
    const d=clone(base.doc),buffers=[],materials=new Map(),records=new Map();
    d.materials=[];d.meshes=[];d.accessors=[];d.bufferViews=[];delete d.extensionsUsed;
    let pos=0;
    function add(src,id,semantic,from,layer){
      const fk=from.number+'.'+id+'.'+(semantic==='POSITION'||semantic==='NORMAL'?layer:'');
      if(records.has(fk))return records.get(fk);
      const acc=clone(src.doc.accessors[id]),v=src.doc.bufferViews[acc.bufferView];
      let array=src.array(id);
      if(src!==base){
        const anchor=layer==='Equipment'?'socket':(layer==='Face'||layer==='Hair and hat')?'head':null;
        if(semantic==='POSITION'||semantic==='NORMAL'){
          array=array.slice();
          place(array,semantic==='NORMAL',base,src,b,from,anchor,layer);
          if(semantic==='POSITION'){
            let lo=[Infinity,Infinity,Infinity],hi=lo.map(x=>-x);
            for(let i=0;i<array.length;i++){const j=i%3;if(array[i]<lo[j])lo[j]=array[i];if(array[i]>hi[j])hi[j]=array[i]}
            acc.min=lo;acc.max=hi;
          }
        }
        if(semantic==='JOINTS_0'){
          const remap=src.joints.map(k=>base.joints.indexOf(k));
          requireValue(!remap.includes(-1),'The joint names do not match.');
          array=array.map(i=>remap[i]);
        }
      }
      const view={buffer:0,byteOffset:pos,byteLength:array.byteLength};
      if(v.target)view.target=v.target;
      buffers.push([pos,array]);pos=(pos+array.byteLength+3)&~3;
      delete acc.byteOffset;
      acc.bufferView=d.bufferViews.push(view)-1;
      let out=d.accessors.push(acc)-1;records.set(fk,out);return out;
    }
    const bind=id=>add(base,id,'',b,'');
    d.skins[0].inverseBindMatrices=bind(d.skins[0].inverseBindMatrices);
    for(const clip of d.animations)for(const s of clip.samplers){s.input=bind(s.input);s.output=bind(s.output)}
    function assign(key){
      if(!materials.has(key)){
        const m=clone(index.pigments[key]);
        requireValue(!!m,'A swatch is missing.');
        materials.set(key,d.materials.push(m)-1);
        if(m.extensions)d.extensionsUsed=[...new Set([...(d.extensionsUsed||[]),...Object.keys(m.extensions)])];
      }
      return materials.get(key);
    }
    for(const node of d.nodes){
      if(node.mesh==null)continue;
      const layer=node.extras.tw_layer;
      if(tool===-1&&layer==='Equipment'){delete node.mesh;delete node.skin;node.name=b.code+' | Empty socket';delete node.extras;continue}
      const from=({Face:f,'Hair and hat':h,Coat:c,Equipment:t})[layer]||b;
      const src=bank.get(from.number);
      requireValue(!!src,'Open the corresponding character GLB first.');
      const mesh=clone(src.layers[layer]);
      mesh.name=node.name;node.mesh=d.meshes.push(mesh)-1;
      const map=new Map(),swap=(a,z)=>a.forEach((key,i)=>{if(!map.has(key))map.set(key,z[i])});
      if(['Neck','Left hand','Right hand'].includes(layer))swap(['Tone'+b.tone,'Nail'+b.tone],['Tone'+f.tone,'Nail'+f.tone]);
      if(layer==='Sleeves')swap([...b.sleeve,...b.dyes.slice(0,2)],[...c.sleeve,...c.dyes.slice(0,2)]);
      if(['Trousers','Shoes'].includes(layer))swap([...b.dyes.slice(3),b.dyes[1]],[...l.dyes.slice(3),l.dyes[1]]);
      for(const p of mesh.primitives){
        for(const a of Object.keys(p.attributes))p.attributes[a]=add(src,p.attributes[a],a,from,layer);
        p.indices=add(src,p.indices,'INDICES',from,layer);
        let yarn=src.doc.materials[p.material].extras.tw_key;
        p.material=assign(map.get(yarn)||yarn);
      }
    }
    const root=d.nodes[d.scenes[0].nodes[0]];
    Object.assign(root.extras,{tw_face:f.number,tw_tone:f.tone,tw_person:f.person,tw_hair:h.number,tw_wardrobe:c.number,tw_trousers:l.number,
      tw_colours:c.sleeve.join('|'),tw_tool_id:tool===-1?0:t.number,tw_equipment:tool===-1?'Empty hands':t.kit,
      tw_rig:'Town at Work | 57 deform joints',tw_recipe:[number,f.number,h.number,c.number,l.number,tool===-1?0:t.number].join('/')});
    d.asset.generator='Town at Work | Pajama Miniatures';
    return read(pack(d,buffers,pos));
  }
  return {build,read};
})();

