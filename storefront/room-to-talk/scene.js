// SPDX-License-Identifier: GPL-3.0-or-later
// Room to Talk 1.0.0 | local layout and binary glTF export, Pajama Miniatures.
'use strict';
globalThis.RTScene=(function(data){
  const {parts,rooms,themes,labels,presets}=data;
  const degrees=Math.PI/180;
  const normalize=n=>Math.round(n*1e6)/1e6||0;
  const err=s=>{throw Error(s)};
  const valid=(k,map)=>typeof k==='string'&&Object.hasOwn(map,k);
  const cuts=['studio','open','closed','lift'];
  const spins=[0,90,180,270];
  const turn=([x,y],a)=>[[x,y],[-y,x],[-x,-y],[y,-x]][(((a%360)+360)%360)/90]||err('Turn the room in quarter turns.');
  const structure=new Set(['Shell','Front','Door','Roof','Wing']);
  const loose=new Set(['Call graphic','Board sketch','Shelf contents','Cart supplies','Painting','Tiny rooms']);
  function footprint(id){
    if(valid(id,rooms))return {plots:[{x:0,y:0,deg:0,theme:id,back:true,front:true,cutaway:false}],extra:[]};
    if(valid(id,presets))return presets[id];
    if(!/^Row[1-4]$/.test(id))err('Choose a preset plan.');
    const n=Number(id.at(-1)),plots=[],extra=[];
    for(let i=0;i<n;i++){
      const x=6*(i-(n-1)/2);
      plots.push({theme:themes[i],x,y:4.5,deg:0,back:true,front:true});
      plots.push({theme:themes[i+4],x,y:-4.5,deg:180,back:true,front:true});
      extra.push([data.lane,x,0,0,0,'Gallery'],[data.corridorRoof,x,0,0,data.roof_at,'Gallery']);
    }
    extra.push(['Welcome-Arch',-3*n,0,-90,0,'Gallery'],['Garden-Gate',3*n,0,90,0,'Gallery']);
    for(const y of [-4.5,4.5])extra.push(['Arch-Trellis',-3*n,y,-90,0,'End walls'],['Arch-Trellis',3*n,y,90,0,'End walls']);
    return {plots,extra};
  }
  function options(id){
    return {id,cut:valid(id,rooms)||id==='First-Visit'?'studio':id==='Garden-Practice'||id==='Kit'?'closed':'open',
      furnished:true,people:true,contents:true,doors:false,rotate:0,assignment:footprint(id).plots.map(x=>x.theme)};
  }
  // Stable two-digit IDs refer to the part order in this edition only.
  const itemKeys=Object.keys(parts);
  function trayCode(keys){
    if(!keys.length||new Set(keys).size!==keys.length)err('Choose one or more different parts.');
    return keys.map(key=>{
      const i=itemKeys.indexOf(key);
      if(i<0)err('Unknown part in the selection.');
      return i.toString(36).padStart(2,'0');
    }).join('');
  }
  function trayKeys(code){
    if(typeof code!=='string'||!/^(?:[a-z0-9]{2}){1,400}$/i.test(code))err('Start a new tray in the catalogue.');
    const keys=code.toLowerCase().match(/../g).map(id=>itemKeys[parseInt(id,36)]);
    if(keys.includes(undefined)||new Set(keys).size!==keys.length)err('Invalid selection. Choose each part once.');
    return keys;
  }
  function tray(code){
    const items=trayKeys(code).map((id,i)=>({id,i,...data.items[id]}));
    // Low props in front, taller pieces behind. Keep every object at its original scale.
    items.sort((a,b)=>a.extent[2]-b.extent[2]||a.i-b.i);
    const gap=Math.min(.62,Math.max(.045,.17*Math.sqrt(items.reduce((s,a)=>s+a.extent[0]*a.extent[1],0)/items.length)));
    const width=Math.max(...items.map(t=>t.extent[0]),Math.sqrt(1.47*items.reduce((s,t)=>s+(t.extent[0]+gap)*(t.extent[1]+gap),0)));
    let x=0,y=0,depth=0,w=0;
    const result=[];
    for(const {id,extent:[a,b],minimum:lo} of items){
      if(x>0&&x+a>width){y+=depth+gap;x=0;depth=0}
      result.push([id,x-lo[0],y-lo[1],0,-lo[2],parts[id][1]]);
      w=Math.max(w,x+a);x+=a+gap;depth=Math.max(depth,b);
    }
    const h=y+depth;
    for(const r of result){r[1]=normalize(r[1]-w/2);r[2]=normalize(r[2]-h/2)}
    return {rows:result,size:[w,h],gap};
  }

  function prepare(state){
    const {id,cut='studio',furnished=true,people=true,contents=true,doors=false,rotate=0,assignment=[]}=state;
    if(!spins.includes(rotate)||!cuts.includes(cut))err('Unsupported room view.');
    const rows=[];
    function add([key,x,y,angle,z,desc],plot=-1,slot=null,area='Collection'){
      if(!valid(key,parts))err('Unknown asset.');
      const type=parts[key][1];
      let deg=angle;
      const standalone=!!state.tray||!!state.part;
      if(!standalone){
        if(type==='People'&&(!people||(!furnished&&slot)))return;
        if(slot&&!furnished&&!structure.has(type)&&key!=='Window-Box'&&key!=='Sun-Louvres')return;
        if(type==='Roof'){
          if(cut==='open'||cut==='studio')return;
          if(cut==='lift')z+=1.6;
        }
        if(cut==='studio'&&(['Wing','Door','Front','Portal','Cladding'].includes(type)||key==='Window-Box'||key==='Sun-Louvres'))return;
      }
      if(slot){
        [x,y]=turn([x,y],slot.deg);
        x+=slot.x;y+=slot.y;deg+=slot.deg;
      }
      [x,y]=turn([x,y],rotate);
      rows.push({key,index:rows.length+1,plot,area:slot?area:desc||area,x:normalize(x),y:normalize(y),z:normalize(z),
        deg:normalize(deg+rotate),contents:standalone||contents,cut:standalone?'asset':cut});
    }
    if(state.part){add([state.part,0,0,0,0]);return rows}
    if(state.tray){for(const r of tray(state.tray).rows)add(r);return rows}
    const {plots,extra}=footprint(id);
    if(assignment.length&&assignment.length!==plots.length)err('This plan needs a different number of rooms.');
    for(let i=0;i<plots.length;i++){
      const p=plots[i],theme=assignment[i]||p.theme,book=rooms[theme];
      if(!valid(theme,rooms))err('Unknown room type.');
      const place=r=>add(r,i,p,labels[theme]);
      for(const r of book.inside)place(r);
      if(cut==='studio')continue;
      for(const r of book.walls)place(r);
      if(doors)place(data.door);
      if(p.back)for(const r of book.back)place(r);
      place([book.roof,0,0,0,data.roof_at]);
    }
    for(const r of extra)add(r);
    if(!rows.length)err('The selection has no objects.');
    return rows;
  }
  function keep(item,layer){return item.contents!==false||!loose.has(layer)}
  function rise(){return 0}
  function stats(rows){
    let triangles=0,unique=0,people=0,building=0;
    const used=new Set(),keys=new Set();
    for(const r of rows){
      const cat=parts[r.key][1];keys.add(r.key);
      if(cat==='People')people++;
      if(cat==='Shell')building++;
      for(const [layer,count] of Object.entries(data.layers[r.key])){
        if(!keep(r,layer))continue;
        const id=r.key+' | '+layer;triangles+=count;
        if(!used.has(id)){unique+=count;used.add(id)}
      }
    }
    return {triangles,unique,people,rooms:building,placed:rows.length,meshes:used.size,distinct:keys.size};
  }
  function csv(rows){
    const quote=a=>'"'+String(a).replaceAll('"','""')+'"';
    const head='ID,Module,Blender X (m),Blender Y (m),Blender Z (m),Yaw (deg),Room index,Area,View,Extra details';
    return [head,...rows.map(r=>[r.index,r.key,r.x,r.y,r.z,r.deg,r.plot+1,quote(r.area),r.cut,r.contents?'yes':'no'].join(','))].join('\r\n')+'\r\n';
  }
  const wrong='Choose the original Library / Catalogue.glb included in this edition.';
  function unpack(buffer){
    if(buffer.byteLength!==data.catalogueBytes)err(wrong);
    const header=new DataView(buffer);
    if(header.getUint32(0,true)!==0x46546c67||header.getUint32(4,true)!==2||
        header.getUint32(8,true)!==buffer.byteLength||header.getUint32(16,true)!==0x4e4f534a)err(wrong);
    const n=header.getUint32(12,true),offset=28+n;
    if(offset>=buffer.byteLength||header.getUint32(24+n,true)!==0x004e4942||
      header.getUint32(20+n,true)!==buffer.byteLength-offset)err(wrong);
    const source=JSON.parse(new TextDecoder().decode(new Uint8Array(buffer,20,n)));
    if(source.buffers.length!==1||source.buffers[0].uri||source.images||source.textures)err(wrong);
    const models=new Map();
    for(const node of source.nodes){
      if(!node.extras?.rt_code)continue;
      const name=node.extras.rt_code;
      if(!Object.hasOwn(parts,name)||models.has(name)||!node.children?.length)err(wrong);
      const layers=node.children.map(i=>{
        const ch=source.nodes[i],layer=ch?.extras?.rt_layer;
        if(!ch||ch.rotation||ch.translation||ch.scale||ch.matrix||!source.meshes[ch.mesh]||
           !Object.hasOwn(data.layers[name],layer))err(wrong);
        return {id:ch.mesh,layer};
      });
      models.set(name,{layers,extras:node.extras});
    }
    if(models.size!==itemKeys.length||source.meshes.length!==data.catalogueMeshes)err(wrong);
    function accessor(i){
      const a=source.accessors[i],v=source.bufferViews[a.bufferView];
      const Type=({5126:Float32Array,5123:Uint16Array,5125:Uint32Array})[a.componentType];
      return new Type(buffer,offset+(v.byteOffset||0)+(a.byteOffset||0),a.count*({VEC3:3,VEC2:2,SCALAR:1}[a.type]||1));
    }
    return {source,buffer,offset,models,accessor};
  }
  async function open(file){
    if(!file||file.size!==data.catalogueBytes)err(wrong);
    const bytes=await file.arrayBuffer();
    if(globalThis.crypto?.subtle){
      const check=new Uint8Array(await crypto.subtle.digest('SHA-256',bytes));
      const hash=Array.from(check,x=>x.toString(16).padStart(2,'0')).join('');
      if(hash!==data.catalogueSHA)err(wrong);
    }
    return unpack(bytes);
  }
  // Copy only the meshes referenced by visible layers. All copies of a mesh
  // reference the same binary vertex and index blocks in the output file.
  function glb(lib,rows,title){
    if(!lib||!rows.length)err(wrong);
    const {source,buffer,offset,models}=lib;
    const root={asset:{version:'2.0',generator:'Room to Talk 1.0.0'},scene:0,
      scenes:[{name:title,nodes:[]}],nodes:[],materials:[],meshes:[],accessors:[],bufferViews:[],buffers:[]};
    const chunks=[],extensions=new Set();
    let length=0;
    function remap(type,transform){
      const ids=new Map();
      return function(id){
        if(!ids.has(id)){
          const value=transform(source[type][id]);
          ids.set(id,root[type].push(value)-1);
        }
        return ids.get(id);
      }
    }
    const view=remap('bufferViews',v=>{
      if(v.buffer!==0||!Number.isInteger(v.byteLength))err(wrong);
      const chunk=new Uint8Array(buffer,offset+(v.byteOffset||0),v.byteLength);
      const x={...v,byteOffset:length};
      chunks.push([length,chunk]);
      length+=Math.ceil(chunk.length/4)*4;
      return x;
    });
    const acc=remap('accessors',a=>({...a,bufferView:view(a.bufferView)}));
    const mat=remap('materials',m=>{
      for(const key of Object.keys(m.extensions||{}))extensions.add(key);
      return m;
    });
    const mesh=remap('meshes',m=>({...m,primitives:m.primitives.map(p=>({
      ...p,attributes:Object.fromEntries(Object.entries(p.attributes).map(([k,i])=>[k,acc(i)])),
      indices:acc(p.indices),material:mat(p.material)}))}));
    for(const item of rows){
      const {key,x,y,z,deg,index,area,plot}=item;
      const {layers,extras}=models.get(key);
      const a=deg*degrees*.5;
      const label=key+' #'+index;
      const node={name:label,translation:[x,z,-y],rotation:[0,Math.sin(a),0,Math.cos(a)],
        extras:{...extras,rt_id:index,rt_zone:area,rt_plot:plot},children:[]};
      root.scenes[0].nodes.push(root.nodes.push(node)-1);
      for(const {id,layer} of layers){
        if(!keep(item,layer))continue;
        const child={name:label+' | '+layer,mesh:mesh(id),extras:{rt_layer:layer}};
        const height=rise(item,layer);
        if(height)child.translation=[0,height,0];
        node.children.push(root.nodes.push(child)-1);
      }
      if(!node.children.length)err('A layer is missing in '+key);
    }
    if(extensions.size)root.extensionsUsed=[...extensions];
    root.buffers.push({byteLength:length});
    const json=new TextEncoder().encode(JSON.stringify(root));
    const size=Math.ceil(json.length/4)*4, base=28+size;
    const result=new Uint8Array(base+length),h=new DataView(result.buffer);
    const w=(i,v)=>h.setUint32(i,v,true);
    w(0,0x46546c67);w(4,2);w(8,result.length);w(12,size);w(16,0x4e4f534a);
    result.set(json,20);result.fill(32,20+json.length,20+size);
    w(20+size,length);w(24+size,0x004e4942);
    for(const [i,chunk] of chunks)result.set(chunk,base+i);
    return result;
  }

  return {footprint,options,prepare,stats,csv,trayCode,trayKeys,tray,keep,rise,open,unpack,glb};
})(globalThis.RT_DATA);
