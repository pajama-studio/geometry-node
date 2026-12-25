// SPDX-License-Identifier: GPL-3.0-or-later
// Lakeside Life / local layout and binary glTF writer, Pajama Miniatures.
// The separately licensed catalogue file is read from an explicit file selection.
'use strict';
globalThis.LLScene = (function(data) {
  const {blocks,rooms,sets,parts,people,labels}=data;
  const streets={'Street-3x6':[3,6],'Junction-6x6':[6,6]};
  const degrees=Math.PI/180;
  const names=new Set(people);
  const normalize=r=>Math.round(r*1e6)/1e6 || 0;
  const roofLayers=new Set(data.roof_layers);
  const houses=new Set(data.buildings);
  const quarter=([x,y],q)=>[[x,y],[-y,x],[-x,-y],[y,-x]][q];
  const err=message=>{throw new Error(message)};
  function read(text) {
    text=text.trim().toUpperCase();
    if(!text.startsWith('LL1-'))err('Start the code with LL1-');
    const rows=text.slice(4).split('-');
    if(rows.length>3||rows.some(row=>row.length!==rows[0].length))err('Use one to three rows of the same length.');
    if(!rows.every(row=>/^(?:[GRPBVMFTI][0-3]){1,3}$/.test(row)))err('Each row takes one to three letter and turn pairs, like R0G1.');
    return rows.map(row=>row.match(/../g));
  }
  const write=rows=>'LL1-'+rows.map(row=>row.join('')).join('-');
  function plan(code){
    const rows=read(code), steps=[], shared=new Set();
    rows.forEach((row,j)=>row.forEach(([letter,a],i)=>{
      const q=Number(a), label=String.fromCharCode(i+65)+(j+1)+' '+letter+a;
      const X=39*i+[0,27,27,0][q],Y=39*j+[0,0,27,27][q];
      for(const [name,px,py,angle,z,area] of blocks[letter]){
        const [dx,dy]=quarter([px,py],q);
        const x=normalize(X+dx),y=normalize(Y+dy),turn=angle+90*q;
        if(streets[name]){
          const [w,h]=quarter(streets[name],((Math.round(turn/90)%4)+4)%4);
          const key=name+'|'+(2*x+w)+'|'+(2*y+h);
          if(shared.has(key))continue;
          shared.add(key);
        }
        steps.push([name,x,y,turn,z,area,label]);
      }
    }));
    return steps;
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
  function prepare(kind,name,options={}){
    const {figures=true,traffic=true,cut='whole',turn=0,lift=0}=options;
    if(!Number.isFinite(lift)||lift<0||lift>6||lift*4!==Math.round(lift*4)||(lift&&(kind!=='rooms'||cut!=='whole')))err('For a complete Building, choose 0 to 6 m in 0.25 m steps.');
    let rows;
    if(kind==='town')rows=plan(name);
    else if(kind==='tray')rows=tray(name).rows;
    else if(kind==='part'&&Object.hasOwn(parts,name))rows=[[name,0,0,0,0,name]];
    else if(kind==='rooms'&&Object.hasOwn(rooms,name))rows=rooms[name];
    else if(kind==='sets'&&Object.hasOwn(sets,name))rows=sets[name];
    else err('Select an item from this edition.');
    const items=[];
    for(const [key,x,y,deg,z,area,plot=''] of rows){
      if(kind!=='part'&&!figures&&names.has(key))continue;
      if(!traffic&&area==='Traffic')continue;
      if(cut==='ground'&&area==='Lakeside-Inn'&&z>=data.upper-0.0001)continue;
      const q=kind==='town'?0:turn;
      const [px,py]=quarter([x,y],q);
      const upstairs=lift&&area==='Lakeside-Inn'&&z>=data.upper-0.0001;
      const row={key,x:px,y:py,z:upstairs?normalize(z+lift):z,deg:deg+q*90,area,plot,index:items.length+1,cut};
      if(lift&&key===rows[0][0])row.lift=lift;
      items.push(row);
    }
    return items;
  }
  // Vertical assembly spacing never changes any vertex data. Ceiling pendants in
  // the lobby hang under the upper floor. Roof framing follows the roof above.
  function rise(item,layer){
    if(!item.lift)return 0;
    if(item.key==='Lakeside-Inn'){
      if(layer==='Upper floor'||layer==='Ceiling lights')return item.lift;
      return roofLayers.has(layer)?item.lift*2:0;
    }
    return roofLayers.has(layer)?item.lift:0;
  }
  function keep(item,layer){
    if(item.cut==='whole')return true;
    if(houses.has(item.key)&&roofLayers.has(layer))return false;
    if(item.key==='Darkroom-Booth'&&layer==='Roof')return false;
    if(item.cut==='ground'&&item.key==='Lakeside-Inn'&&layer==='Upper floor')return false;
    return true;
  }
  function stats(rows){
    const used=new Set();
    let triangles=0,unique=0,people=0,buildings=0,roads=0;
    for(const item of rows){
      const mod=parts[item.key];
      people+=Number(names.has(item.key));
      buildings+=Number(mod[1]==='Building');
      roads+=Number(item.key==='Junction-6x6');
      for(const [k,tris] of Object.entries(data.layers[item.key])){
        if(!keep(item,k))continue;
        triangles+=tris;
        const id=item.key+'|'+k;
        if(!used.has(id)){unique+=tris;used.add(id)}
      }
    }
    return {triangles,unique,people,buildings,roads,placed:rows.length,meshes:used.size,distinct:new Set(rows.map(r=>r.key)).size};
  }
  function csv(rows){
    const quote=a=>'"'+String(a).replaceAll('"','""')+'"';
    let head='ID,Module,Blender X (m),Blender Y (m),Blender Z (m),Yaw (deg),District,Group,View';
    const layers=rows.some(r=>r.lift)?['Upper floor','Ceiling lights','Roof','Trusses','Gables']:[];
    for(const layer of layers)head+=','+layer+' local Z offset (m)';
    const values=rows.map(r=>[r.index,r.key,r.x,r.y,r.z,r.deg,quote(r.plot),quote(r.area),r.cut,...layers.map(k=>Object.hasOwn(data.layers[r.key],k)?rise(r,k):0)].join(','));
    return [head,...values].join('\r\n')+'\r\n';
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
      if(!node.extras?.ll_code)continue;
      const name=node.extras.ll_code;
      if(!Object.hasOwn(parts,name)||models.has(name)||!node.children?.length)err(wrong);
      const layers=node.children.map(i=>{
        const ch=source.nodes[i],layer=ch?.extras?.ll_layer;
        if(!ch||ch.rotation||ch.translation||ch.scale||ch.matrix||!source.meshes[ch.mesh]||
           !Object.hasOwn(data.layers[name],layer))err(wrong);
        return {id:ch.mesh,layer};
      });
      models.set(name,{layers,extras:node.extras});
    }
    if(models.size!==400||source.meshes.length!==688)err(wrong);
    function accessor(i){
      const a=source.accessors[i],v=source.bufferViews[a.bufferView];
      const Type=({5126:Float32Array,5123:Uint16Array,5125:Uint32Array})[a.componentType];
      return new Type(buffer,offset+v.byteOffset,v.byteLength/Type.BYTES_PER_ELEMENT);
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
    const root={asset:{version:'2.0',generator:'Lakeside Life 1.0.2'},scene:0,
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
      const chunk=new Uint8Array(buffer,offset+v.byteOffset,v.byteLength);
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
        extras:{...extras,ll_id:index,ll_zone:area,ll_plot:plot},children:[]};
      root.scenes[0].nodes.push(root.nodes.push(node)-1);
      for(const {id,layer} of layers){
        if(!keep(item,layer))continue;
        const child={name:label+' | '+layer,mesh:mesh(id),extras:{ll_layer:layer}};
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
  return {plan,read,write,tray,trayCode,trayKeys,prepare,keep,rise,stats,csv,open,unpack,glb,quarter};
})(globalThis.LL_DATA);
