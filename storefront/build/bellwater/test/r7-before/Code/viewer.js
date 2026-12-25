// SPDX-License-Identifier: MIT
// Copyright 2026 Pajama Miniatures. The embedded models have a separate art licence.
'use strict';
const el=id=>document.getElementById(id), data=JSON.parse(el('library').textContent);
const keys=Object.keys(data.models), switches=['bullbar','beacon'], limit=50, memory=[], future=[];
const disabled={'Brush guard':'bullbar','Warning lights':'beacon'};
const notice=text=>el('status').textContent=text;
let state={...data.models.WATCH.preset,park:false,depth:300}, current=null, stage=null;
const cache=new Map();
function bytes(id) {
 if(!cache.has(id)){
   const raw=atob(data.blocks[id]),out=new Uint8Array(raw.length);
   for(let i=0;i<raw.length;i++) out[i]=raw.charCodeAt(i);
   cache.set(id,out);
 }
 return cache.get(id);
}
function make(spec){
 const template=data.presets[spec.model+'-'+spec.base],paint=data.colours[spec.paint];
 const {park,depth,...vehicle}=spec;
 const doc={asset:{version:'2.0',generator:'Bellwater Fleet Studio',copyright:'Pajama Miniatures'},scene:0,
    scenes:[{name:'Bellwater',nodes:[]}],nodes:[],meshes:[],materials:[],accessors:[],bufferViews:[],buffers:[],extensionsUsed:[]};
 const chunks=[];let size=0,triangles=0;
 function component(template,garage){
 const root=template.nodes[template.scenes[0].nodes[0]];
 const id=doc.nodes.length;
 const extras=garage?{...root.extras,bw_id:2}:{...root.extras,bw_id:1,bw_spec:JSON.stringify(vehicle),bw_studio:'1',bw_park:park,bw_depth:depth};
 const parent={...root,children:[],extras};
 if(!garage)parent.name='BW · '+data.models[spec.model].title;
 if(!garage&&park){parent.translation=[3,.06,-depth/100];parent.rotation=[0,-Math.SQRT1_2,0,Math.SQRT1_2];}
 doc.scenes[0].nodes.push(id);doc.nodes.push(parent);
 for(const ext of template.extensionsUsed||[]) if(!doc.extensionsUsed.includes(ext))doc.extensionsUsed.push(ext);
 const maps={materials:new Map(),accessors:new Map(),bufferViews:new Map()};
 const used=(group,idx,fn)=>{
   if(!maps[group].has(idx)){const ob=fn(template[group][idx]);maps[group].set(idx,doc[group].length);doc[group].push(ob);}
   return maps[group].get(idx);
 };
 const material=i=>used('materials',i,m=>{
   const parts=m.name.match(/^BW \| (Enamel|Stripe) /);
   if(!parts||garage)return m;
   const colour=parts[1]==='Stripe'?paint.stripe:paint.enamel;
   return {...m,name:'BW | '+parts[1]+' '+paint.name,extras:{...m.extras,bw_pigment:parts[1]==='Stripe'?paint.trim:paint.rgb},
     pbrMetallicRoughness:{...m.pbrMetallicRoughness,baseColorFactor:colour}};
 });
 const buffer=i=>used('bufferViews',i,v=>{
   const {block,...out}=v;
   out.byteOffset=size;chunks.push([size,bytes(block)]);size+=(out.byteLength+3)&~3;return out;
 });
 const access=i=>used('accessors',i,a=>({...a,bufferView:buffer(a.bufferView)}));
 for(const id of root.children){
   const node=template.nodes[id],key=disabled[node.extras.bw_layer];
   if(key&&!spec[key])continue;
   const mesh=template.meshes[node.mesh];
   parent.children.push(doc.nodes.length);doc.nodes.push({...node,mesh:doc.meshes.length});
   const primitives=mesh.primitives.map(p=>{
    const attributes={};for(const [k,v] of Object.entries(p.attributes))attributes[k]=access(v);
    triangles+=template.accessors[p.indices].count/3;
    return {...p,indices:access(p.indices),material:material(p.material),attributes};
   });
   doc.meshes.push({...mesh,primitives});
 }
 }
 component(template,false);
 if(park)component(data.presets.Garage,true);
 const binary=new Uint8Array(size);
 for(const [off,chunk] of chunks)binary.set(chunk,off);
 doc.buffers.push({byteLength:size});
 const json=new TextEncoder().encode(JSON.stringify(doc)),pad=(json.byteLength+3)&~3;
 const raw=new Uint8Array(28+pad+size),head=new DataView(raw.buffer);
 [0x46546c67,2,raw.length,pad,0x4e4f534a].forEach((v,i)=>head.setUint32(i*4,v,true));
 raw.fill(32,20,20+pad);raw.set(json,20);
 head.setUint32(20+pad,size,true);head.setUint32(24+pad,0x004e4942,true);raw.set(binary,28+pad);
 return {doc,binary,raw,triangles};
}
function restore(file){
 if(file.byteLength<48||file.byteLength>6e6)throw Error('size');
 const head=new DataView(file),int=i=>head.getUint32(i,true),n=int(12);
 if(int(0)!==0x46546c67||int(4)!==2||int(8)!==file.byteLength||int(16)!==0x4e4f534a||n%4||n>file.byteLength-28||int(24+n)!==0x004e4942||int(20+n)!==file.byteLength-28-n)throw Error('header');
 const doc=JSON.parse(new TextDecoder().decode(new Uint8Array(file,20,n)));
 if(doc.asset.generator!=='Bellwater Fleet Studio'||doc.nodes[0].extras.bw_studio!=='1')throw Error('editor');
 const input=JSON.parse(doc.nodes[0].extras.bw_spec);
 if(!keys.includes(input.model)||!Object.keys(data.colours).includes(input.paint)||
      !Object.keys(data.spacings).includes(input.base)||
      switches.some(k=>typeof input[k]!=='boolean'))throw Error('config');
 const spec={...data.models[input.model].preset};
 for(const k of ['paint','base',...switches])spec[k]=input[k];
 for(const k of Object.keys(spec))if(spec[k]!==input[k])throw Error('settings');
 const {bw_park:park,bw_depth:depth}=doc.nodes[0].extras;
 if(typeof park!=='boolean'||!Number.isInteger(depth)||depth<170||depth>390||depth%5)throw Error('position');
 // A settings file must match a complete download produced by this version.
 const settings={...spec,park,depth};
 const check=make(settings).raw,bytes=new Uint8Array(file);
 if(check.length!==bytes.length)throw Error('changed');
 for(let i=0;i<bytes.length;i++)if(bytes[i]!==check[i])throw Error('changed');
 return settings;
}
function save(){
 if(!current)return;
 const url=URL.createObjectURL(new Blob([current.raw],{type:'model/gltf-binary'}));
 const fname=['Bellwater',data.models[state.model].title,data.colours[state.paint].name,
   state.base,...switches.filter(k=>state[k]),...(state.park?['Bay',state.depth]:[])].join('-').replaceAll(' ','-')+'.glb';
 const a=document.createElement('a');a.href=url;a.download=fname;document.body.appendChild(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),30000);
 notice('Download requested. Open build can restore these settings.');
}
function apply(next,msg=''){
 if(JSON.stringify(next)!==JSON.stringify(state)){
    memory.push({...state});if(memory.length>limit)memory.shift();future.length=0;
 }
 state={...next};refresh();if(msg)notice(msg);
}
function historyMove(src,dest){if(src.length){dest.push({...state});state=src.pop();refresh();}}
function refresh(){
 const def=data.models[state.model],paint=data.colours[state.paint],spec=def.sizes[state.base];
 const length=(state.bullbar?spec.front:spec.nose)-spec.back,h=state.beacon?spec.height:spec.bare;
 el('name').textContent=def.title;
 el('number').textContent='Unit '+String(def.preset.number).padStart(2,'0')+' / '+def.type;
 el('info').textContent=def.description;
 el('base').value=state.base;
 el('depth').value=state.depth;
 el('metres').textContent=(state.depth/100).toFixed(2)+' m';
 el('park').checked=state.park;el('baySetup').hidden=el('lid').hidden=!state.park;
 el('fitText').textContent=state.park?'Door clearance · '+Math.floor((3.9-spec.width)*500)+' mm on each side and '+Math.floor((3.48-h)*1000)+' mm above. The download includes the full roof.':'Add the garage to preview the fit and export both pieces together.';
 el('buttonCopy').textContent=state.park?'Vehicle + bay GLB  ↓':'Vehicle GLB  ↓';
 for(const key of switches)el(key).checked=state[key];
 for(const b of el('models').children)b.setAttribute('aria-pressed',b.dataset.key===state.model);
 for(const b of el('swatches').children)b.setAttribute('aria-pressed',b.dataset.key===state.paint);
 el('undo').disabled=memory.length===0;el('redo').disabled=future.length===0;el('colour').textContent=paint.name;
 el('wb').textContent=spec.wb.toFixed(2)+' m';
 el('dimensions').textContent=length.toFixed(2)+' × '+h.toFixed(2)+' m';
 current=make(state);
 el('layers').textContent=current.doc.meshes.length;el('tris').textContent=current.triangles.toLocaleString('en-US');
 el('size').textContent=Math.ceil(current.raw.length/1024)+' KiB';el('save').disabled=false;
 notice(def.title+' · '+(state.park?'Lake Bay':'Vehicle only')+' · '+paint.name);
 if(stage)stage.update(current);
}
function bind(){
 for(const [i,k] of keys.entries()){
   const b=document.createElement('button'),num=document.createElement('span');num.textContent='0'+(i+1);num.setAttribute('aria-hidden','true');
   b.dataset.key=k;b.append(num,data.models[k].title);b.onclick=()=>{if(state.model!==k)apply({...data.models[k].preset,park:state.park,depth:state.depth});};el('models').appendChild(b);
 }
 for(const [k,p] of Object.entries(data.colours)){
   const b=document.createElement('button');b.title=p.name;b.setAttribute('aria-label',p.name);b.dataset.key=k;b.style.setProperty('--c','#'+p.rgb);
   b.onclick=()=>apply({...state,paint:k});el('swatches').appendChild(b);
 }
 for(const [key,length] of Object.entries(data.spacings))el('base').add(new Option(key[0]+key.slice(1).toLowerCase()+'  /  '+length.toFixed(2)+' m',key));
 el('base').onchange=e=>apply({...state,base:e.target.value});
 el('park').onchange=e=>apply({...state,park:e.target.checked});
 el('roof').onchange=()=>{if(stage)stage.update(current);};
 el('depth').oninput=e=>{el('metres').textContent=(+e.target.value/100).toFixed(2)+' m';};
 el('depth').onchange=e=>apply({...state,depth:+e.target.value});
 for(const k of switches)el(k).onchange=e=>apply({...state,[k]:e.target.checked});
 el('undo').onclick=()=>historyMove(memory,future);el('redo').onclick=()=>historyMove(future,memory);
 el('reset').onclick=()=>apply({...data.models[state.model].preset,park:state.park,depth:300});el('save').onclick=save;
 el('read').onclick=()=>el('file').click();
 el('file').onchange=async e=>{
   const file=e.target.files[0];e.target.value='';if(!file)return;
   try{ if(file.size>6e6)throw Error('size');
     const spec=restore(await file.arrayBuffer());apply(spec,'Restored the vehicle, finish, fittings and bay settings.');
   }catch(_){notice('Choose a GLB downloaded from Fleet Studio 1.0. Your build is unchanged.');}
 };
 document.addEventListener('keydown',e=>{
   if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='z'&&e.target.nodeName!=='SELECT'){
     e.preventDefault();el(e.shiftKey?'redo':'undo').click();
   }
 });
}

function prepare(canvas){
 const gl=canvas.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
 if(!gl)throw Error('WebGL 2');
 const VERT=__MODEL_VERT__,FRAG=__MODEL_FRAG__,SUN=__SUN_VERT__,DEPTH=__SUN_FRAG__;
 function program(vertex,fragment){
   const p=gl.createProgram();
   for(const [type,source] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){
     const shader=gl.createShader(type);gl.shaderSource(shader,source);gl.compileShader(shader);
     if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
     gl.attachShader(p,shader);gl.deleteShader(shader);
   }
   gl.linkProgram(p);
   if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
   return p;
 }
 const prog=program(VERT,FRAG), depthProg=program(SUN,DEPTH);
 const location=(p,key)=>gl.getUniformLocation(p,key);
 const depthMap=gl.createTexture(),fbo=gl.createFramebuffer(),resolution=2048;
 gl.bindTexture(gl.TEXTURE_2D,depthMap);
 gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,resolution,resolution,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
 for(const [param,value] of [[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,param,value);
 gl.bindFramebuffer(gl.FRAMEBUFFER,fbo);
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,depthMap,0);
 gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);
 if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('Shadow buffer');
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 const vao=gl.createVertexArray(),vb=gl.createBuffer(),ib=gl.createBuffer();
 gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);
 for(let i=0;i<4;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,i===3?2:3,gl.FLOAT,false,44,i*12);}
 let count=0,solid=0,glass=0,inBay=false,centre=[0,0,0],span=1,tilt=.384,azimuth=.765,scale=1,frame=0,currentView='angle',box=null,dirtySun=true;
 const pi=Math.PI;
 function axes(a,b){
    const x=Math.sin(a),z=Math.cos(a),s=Math.sin(b),c=Math.cos(b);
    return [z,-x*s,x*c,0,c,s,-x,-z*s,z*c];
 }
 const sun=axes(.725,.939);
 function facing(b){return [b[2],b[5],b[8]];}
 function update({doc,binary}){
   const vertices=[],faces=[],panes=[],lo=[1e5,1e5,1e5],hi=[-1e5,-1e5,-1e5];
   function read(i){
     const accessor=doc.accessors[i],part=doc.bufferViews[accessor.bufferView];
     const ArrayType=accessor.componentType===5126?Float32Array:Uint16Array;
     return new ArrayType(binary.buffer,part.byteOffset+(accessor.byteOffset||0),accessor.count*(accessor.type==='VEC3'?3:1));
   }
   const bay=doc.scenes[0].nodes.length>1;
   if(bay!==inBay){inBay=bay;view('angle');}
   const truck=new Set(doc.nodes[0].children.map(i=>doc.nodes[i]));
   for(const n of doc.nodes)if(n.mesh!==undefined){
     const parked=bay&&truck.has(n);
     if(bay&&!el('roof').checked&&n.extras.bw_layer.startsWith('Roof'))continue;
     const off=n.translation||[0,0,0];
     for(const p of doc.meshes[n.mesh].primitives){
       const pos=read(p.attributes.POSITION),norm=read(p.attributes.NORMAL),idx=read(p.indices);
       const mat=doc.materials[p.material].pbrMetallicRoughness||{},colour=mat.baseColorFactor||[1,1,1,1];
       const base=vertices.length/11;
       for(let j=0;j<pos.length;j+=3){
          let x=pos[j]+off[0],y=pos[j+1]+off[1],z=pos[j+2]+off[2],a=norm[j],b=norm[j+1],c=norm[j+2];
          if(parked){const t=doc.nodes[0].translation; [x,y,z]=[t[0]-z,t[1]+y,t[2]+x];[a,c]=[-c,a];}
          for(const [k,v] of [[0,x],[1,y],[2,z]]){lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v);}
          vertices.push(x,y,z,a,b,c,colour[0],colour[1],colour[2],mat.metallicFactor??1,mat.roughnessFactor??1);
       }
       const bucket=colour[3]<1?panes:faces;
       for(const i of idx)bucket.push(i+base);
     }
   }
   solid=faces.length;glass=panes.length;for(const v of panes)faces.push(v);count=faces.length;centre=lo.map((v,i)=>(v+hi[i])/2);box=[lo,hi];span=hi[0]-lo[0];
   const floor=vertices.length/11;
   for(const [x,z] of [[-120,-120],[120,-120],[120,120],[-120,120]])vertices.push(x,-.001,z,0,1,0,1,1,1,0,1);
   faces.push(floor,floor+2,floor+1,floor,floor+3,floor+2);
   gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vb);
   gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW);
   gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(faces),gl.STATIC_DRAW);
   dirtySun=true;queue();
 }
 function queue(){if(!frame)frame=requestAnimationFrame(draw);}
 function draw(){
   frame=0;if(!count)return;
   const dpr=Math.min(2.4,window.devicePixelRatio||1);
   const width=Math.max(1,Math.round(canvas.clientWidth*dpr)),height=Math.max(1,Math.round(canvas.clientHeight*dpr));
   if(canvas.width!==width||canvas.height!==height){canvas.width=width;canvas.height=height;}
   gl.bindVertexArray(vao);gl.enable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);
   if(dirtySun){
     gl.bindFramebuffer(gl.FRAMEBUFFER,fbo);gl.viewport(0,0,resolution,resolution);gl.clear(gl.DEPTH_BUFFER_BIT);
     gl.useProgram(depthProg);gl.uniform3fv(location(depthProg,'centre'),centre);
     gl.uniformMatrix3fv(location(depthProg,'sun'),false,sun);
     gl.drawElements(gl.TRIANGLES,solid,gl.UNSIGNED_INT,0);gl.bindFramebuffer(gl.FRAMEBUFFER,null);dirtySun=false;
   }
   gl.viewport(0,0,width,height);gl.clearColor(.902,.914,.86,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(prog);
   const eye=axes(azimuth,tilt),aspect=width/height;
   const size=box[0].map((x,i)=>box[1][i]-x);
   const projected=j=>Math.abs(eye[j])*size[0]+Math.abs(eye[3+j])*size[1]+Math.abs(eye[6+j])*size[2];
   const fit=Math.max(span*.66,projected(0)*.923,aspect*projected(1)*.887);
   const zx=1.702*scale/fit;
   gl.uniformMatrix3fv(location(prog,'eye'),false,eye);gl.uniformMatrix3fv(location(prog,'sun'),false,sun);
   gl.uniform2f(location(prog,'zoom'),zx,zx*aspect);gl.uniform2f(location(prog,'canvas'),width,height);
   gl.uniform3fv(location(prog,'centre'),centre);gl.uniform3fv(location(prog,'facing'),facing(eye));gl.uniform3fv(location(prog,'light'),facing(sun));
   gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,depthMap);gl.uniform1i(location(prog,'depths'),0);
   gl.uniform1i(location(prog,'floorPass'),1);gl.drawElements(gl.TRIANGLES,6,gl.UNSIGNED_INT,count*4);
   gl.uniform1i(location(prog,'floorPass'),0);gl.drawElements(gl.TRIANGLES,solid,gl.UNSIGNED_INT,0);
   gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);
   gl.uniform1i(location(prog,'panePass'),1);gl.drawElements(gl.TRIANGLES,glass,gl.UNSIGNED_INT,solid*4);
   gl.uniform1i(location(prog,'panePass'),0);gl.disable(gl.BLEND);gl.depthMask(true);
   for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-pressed',b.dataset.view===currentView);
 }
 function view(key){
   [azimuth,tilt]=({angle:inBay?[.517,.866]:[.765,.384],drive:[inBay?pi/2:0,.026],brake:[inBay?pi:-pi/2,.026],top:[0,pi/2]})[key];
   scale=1;currentView=key;queue();
 }
 function zoom(f){scale=Math.min(3,Math.max(.59,scale*f));queue();}
 function orbit(x,y){azimuth-=x;tilt=Math.min(pi/2,Math.max(.022,tilt+y));currentView='';queue();}
 let last=null;
 canvas.onpointerdown=e=>{if(e.button!==0||last)return;last=[e.clientX,e.clientY,e.pointerId];canvas.setPointerCapture(e.pointerId);};
 canvas.onpointermove=e=>{if(last&&e.pointerId===last[2]){orbit((e.clientX-last[0])*.009,(e.clientY-last[1])*.009);last=[e.clientX,e.clientY,e.pointerId];}};
 canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=e=>{if(last&&last[2]===e.pointerId)last=null;};
 canvas.addEventListener('wheel',e=>{if(e.ctrlKey||e.metaKey)return;e.preventDefault();zoom(Math.exp(-Math.sign(e.deltaY)*.096));},{passive:false});
 canvas.onkeydown=e=>{
   const fn={ArrowUp:()=>orbit(0,.111),ArrowDown:()=>orbit(0,-.111),ArrowLeft:()=>orbit(-.144,0),ArrowRight:()=>orbit(.144,0),
   Home:()=>view('angle'),'+':()=>zoom(1.16),'=':()=>zoom(1.16),'-':()=>zoom(1/1.16)}[e.key];
   if(fn){fn();e.preventDefault();}
 };
 for(const b of document.querySelectorAll('[data-view]'))b.onclick=()=>view(b.dataset.view);
 el('out').onclick=()=>zoom(1/1.19);el('in').onclick=()=>zoom(1.19);el('home').onclick=()=>view('angle');
 new ResizeObserver(queue).observe(canvas);window.addEventListener('resize',queue);
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();el('fallback').hidden=false;});
 canvas.addEventListener('webglcontextrestored',()=>{el('fallback').hidden=true;stage=prepare(canvas);stage.update(current);});
 return {update};
}
bind();
try{stage=prepare(el('viewport'));}
catch(error){console.warn('Preview unavailable',String(error));el('fallback').hidden=false;for(const b of document.querySelectorAll('.moves button,.views button'))b.disabled=true;}
refresh();
