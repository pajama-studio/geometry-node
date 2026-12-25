// SPDX-License-Identifier: GPL-3.0-or-later
// A small instanced, orthographic WebGL 2 preview for the supplied untextured GLB.
// No network, plug-ins, external libraries, camera or device permissions.
'use strict';
globalThis.RTViewer=function(canvas,model,feedback){
  const gl=canvas.getContext('webgl2',{antialias:true,alpha:false,preserveDrawingBuffer:false,powerPreference:'low-power'});
  if(!gl)throw Error('WebGL 2 is unavailable. The plan and GLB exporter still work.');
  const V=`#version 300 es
    precision highp float;
    layout(location=0) in vec3 point;
    layout(location=1) in vec3 normal;
    layout(location=2) in vec4 paint;
    layout(location=3) in vec3 origin;
    layout(location=4) in vec2 cs;
    uniform mat4 camera;
    uniform mat4 sun;
    out vec3 n;
    out vec4 color;
    out vec3 shade;
    vec3 turn(vec3 p){return vec3(cs.x*p.x+cs.y*p.z,p.y,cs.x*p.z-cs.y*p.x);}
    void main(){
      vec4 world=vec4(turn(point)+origin,1.0);
      gl_Position=camera*world;
      n=turn(normal);
      color=paint;
      shade=(sun*world).xyz*.5+.5;
    }`;
  const F=`#version 300 es
    precision highp float;
    in vec3 n;in vec4 color;in vec3 shade;
    out vec4 ink;
    uniform vec3 eye;
    uniform highp sampler2DShadow depthMap;
    uniform vec3 light;
    uniform float texel;
    uniform bool useShadow;
    uniform bool pane;
    float shadow(vec3 p,float bias){
      if(!useShadow||any(lessThan(p,vec3(0.)))||any(greaterThan(p,vec3(1.))))return 1.;
      float s=0.;
      for(int i=-1;i<=1;i++){
        for(int j=-1;j<=1;j++){
          vec2 q=vec2(float(i),float(j))*.86*texel;
          s+=texture(depthMap,vec3(p.xy+q,p.z-bias));
        }
      }
      return s/9.;
    }
    void main(){
      vec3 unit=normalize(n);
      if(!gl_FrontFacing)unit=-unit;
      float direct=max(0.,dot(unit,light));
      float ambient=.515+.151*unit.y;
      float sun=direct*shadow(shade,texel*max(.31,1.33*(1.-direct)));
      float back=max(0.,dot(unit,normalize(vec3(.47,.37,-.84))));
      vec3 c=color.rgb*(vec3(.94,.98,1.04)*ambient+vec3(1.07,.93,.72)*sun*.53+vec3(.18,.139,.109)*back);
      float edge=pow(1.-abs(dot(unit,eye)),4.);
      c+=vec3(.044,.045,.052)*edge;
      if(pane)c+=vec3(.071,.084,.106)*(1.+edge);
      ink=vec4(min(c,vec3(1.)),pane?min(.79,color.a+.095*edge):1.);
    }`;
  const Z=`#version 300 es
    precision highp float;
    void main(){}`;
  function shader(type,src){
    let sh=gl.createShader(type);gl.shaderSource(sh,src);gl.compileShader(sh);
    if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));
    return sh;
  }
  function program(src){
    const program=gl.createProgram(),vs=shader(gl.VERTEX_SHADER,V),fs=shader(gl.FRAGMENT_SHADER,src);
    gl.attachShader(program,vs);gl.attachShader(program,fs);gl.linkProgram(program);gl.deleteShader(vs);gl.deleteShader(fs);
    if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
    return {handle:program,...Object.fromEntries(['camera','sun','eye','light','texel','depthMap','useShadow','pane']
       .map(q=>[q,gl.getUniformLocation(program,q)]))};
  }
  const pass=program(F),shadow=program(Z);
  const dsize=Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),2048);
  const depth=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,depth);
  gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,dsize,dsize);
  for(const [target,value] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],
          [gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],
          [gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])
    gl.texParameteri(gl.TEXTURE_2D,target,value);
  const framebuffer=gl.createFramebuffer();
  gl.bindFramebuffer(gl.FRAMEBUFFER,framebuffer);
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,depth,0);
  gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);
  const supportsShadow=gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);
  gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LESS);gl.disable(gl.CULL_FACE);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const vector=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]);
  const mult=(a,s)=>a.map(x=>x*s);
  const box=()=>({lo:[1e10,1e10,1e10],hi:[-1e10,-1e10,-1e10]});
  const corners=({lo,hi})=>Array.from({length:8},(_,i)=>lo.map((n,j)=>(i&(1<<j))?hi[j]:n));
  function expand({lo,hi},p){for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],p[i]);hi[i]=Math.max(hi[i],p[i])}}
  function basis(a,b){
    let u=Math.cos(a),v=Math.sin(a),s=Math.sin(b),c=Math.cos(b);
    return [[u,0,-v],[-s*v,c,-s*u],[v*c,s,u*c]];
  }
  function projection([r,t,w],centre,width,height,reach){
    let R=mult(r,2/width),T=mult(t,2/height),W=mult(w,-1/reach);
    return [R[0],T[0],W[0],0,R[1],T[1],W[1],0,R[2],T[2],W[2],0,-dot(R,centre),-dot(T,centre),-dot(W,centre),1];
  }
  let cache=new Map(),draws=[],edges=[],centre=[0,0,0],radius=1,sun,viewport;
  let yaw=.477,elev=.51,zoom=1,offset=[0,0],width=10,scale=1,frame=0,active=false,busy=false;
  let queued=false,focus=false,sceneID='',interaction,originMode='practice';
  const sunlight=basis(.653,1.007);
  const color=(rgba,i)=>Math.round(255*Math.min(1,Math.max(0,Math.pow(rgba[i]??1,i===3?1:1/2.2))));
  function buffer(target,array,usage=gl.STATIC_DRAW){
    const obj=gl.createBuffer();gl.bindBuffer(target,obj);gl.bufferData(target,array,usage);return obj;
  }
  function attr(id,size,type,norm,stride,offset,divisor=0){
    gl.enableVertexAttribArray(id);gl.vertexAttribPointer(id,size,type,norm,stride,offset);gl.vertexAttribDivisor(id,divisor);
  }
  function sourceMesh(id){
    if(cache.has(id))return cache.get(id);
    const {meshes,materials,accessors}=model.source;
    const mesh=meshes[id],solid=[],glass=[],bounds=box();
    let nv=0,ni=0;
    for(const p of mesh.primitives){
      const positions=accessors[p.attributes.POSITION];
      nv+=positions.count;ni+=accessors[p.indices].count;
      expand(bounds,positions.min);expand(bounds,positions.max);
      (materials[p.material].alphaMode==='BLEND'?glass:solid).push(p);
    }
    const vertices=new ArrayBuffer(nv*28), paints=new Uint8Array(vertices),coords=new Float32Array(vertices);
    const ids=new Uint32Array(ni);
    let first=0,idx=0;
    function fill(p){
      const pos=model.accessor(p.attributes.POSITION),nor=model.accessor(p.attributes.NORMAL);
      const ink=materials[p.material].pbrMetallicRoughness?.baseColorFactor||[1,1,1,1];
      const rgba=[0,1,2,3].map(i=>color(ink,i));
      for(let i=0,q=first*7;i<pos.length;i+=3,q+=7){
        coords[q]=pos[i];coords[q+1]=pos[i+1];coords[q+2]=pos[i+2];
        coords[q+3]=nor[i];coords[q+4]=nor[i+1];coords[q+5]=nor[i+2];
        paints.set(rgba,q*4+24);
      }
      const ix=model.accessor(p.indices);
      for(let j=0;j<ix.length;j++)ids[idx++]=first+ix[j];
      first+=pos.length/3;
    }
    solid.forEach(fill);
    const opaque=idx;glass.forEach(fill);
    const vao=gl.createVertexArray();gl.bindVertexArray(vao);
    const v=buffer(gl.ARRAY_BUFFER,new Uint8Array(vertices));
    attr(0,3,gl.FLOAT,false,28,0);attr(1,3,gl.FLOAT,false,28,12);attr(2,4,gl.UNSIGNED_BYTE,true,28,24);
    const t=buffer(gl.ELEMENT_ARRAY_BUFFER,ids);
    const instance=buffer(gl.ARRAY_BUFFER,new Float32Array(5),gl.DYNAMIC_DRAW);
    attr(3,3,gl.FLOAT,false,20,0,1);attr(4,2,gl.FLOAT,false,20,12,1);
    gl.bindVertexArray(null);
    const out={vao,v,t,instance,opaque,glass:ni-opaque,corners:corners(bounds),size:Math.hypot(...vector(bounds.hi,bounds.lo,-1))};
    cache.set(id,out);return out;
  }
  function renderPart(alpha,min=0){
    for(const m of draws){
      const count=alpha?m.glass:m.opaque;
      if(count===0||m.size<min)continue;
      gl.bindVertexArray(m.vao);
      gl.drawElementsInstanced(gl.TRIANGLES,count,gl.UNSIGNED_INT,alpha?m.opaque*4:0,m.instances);
    }
    gl.bindVertexArray(null);
  }
  function depthPass(){
    sun=projection(sunlight,centre,radius*2.03,radius*2.03,radius*1.1);
    if(!supportsShadow)return;
    gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,framebuffer);
    gl.viewport(0,0,dsize,dsize);gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.useProgram(shadow.handle);gl.uniformMatrix4fv(shadow.camera,false,sun);
    gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.2,2);renderPart(false);
    gl.disable(gl.POLYGON_OFFSET_FILL);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    gl.bindTexture(gl.TEXTURE_2D,depth);
  }
  function paint(){
    frame=0;
    if(!active||canvas.clientWidth<5||canvas.clientHeight<5)return;
    const pixel=Math.min(1.82,window.devicePixelRatio||1,Math.sqrt(1550000/(canvas.clientWidth*canvas.clientHeight)));
    let w=Math.round(canvas.clientWidth*pixel),h=Math.round(canvas.clientHeight*pixel);
    if(w!==canvas.width||h!==canvas.height){canvas.width=w;canvas.height=h}
    gl.viewport(0,0,w,h);gl.clearColor(.908,.879,.793,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const view=basis(yaw,elev),aspect=w/h;
    if(focus||!width){
      const viewBox=box();
      for(const p of edges)expand(viewBox,[dot(view[0],p),dot(view[1],p),0]);
      const [x,y]=vector(viewBox.hi,viewBox.lo,-1);
      width=Math.max(x,y*aspect,.035)*1.133;
      const mid=mult(vector(viewBox.lo,viewBox.hi),.5);
      offset=[mid[0]-dot(centre,view[0]),mid[1]-dot(centre,view[1])];
      focus=false;
    }
    const span=width/zoom;
    scale=span/canvas.clientWidth;
    const pivot=vector(vector(centre,view[0],offset[0]),view[1],offset[1]);
    gl.useProgram(pass.handle);
    gl.uniformMatrix4fv(pass.camera,false,projection(view,pivot,span,span/aspect,radius*1.12));
    gl.uniformMatrix4fv(pass.sun,false,sun);gl.uniform3fv(pass.eye,view[2]);gl.uniform3fv(pass.light,sunlight[2]);
    gl.uniform1f(pass.texel,1/dsize);gl.uniform1i(pass.depthMap,0);gl.uniform1i(pass.useShadow,supportsShadow?1:0);
    gl.uniform1i(pass.pane,0);
    const limit=busy&&draws.length>200?span*.011:0;
    renderPart(false,limit);
    gl.enable(gl.BLEND);gl.depthMask(false);gl.uniform1i(pass.pane,1);
    renderPart(true,limit);gl.disable(gl.BLEND);gl.depthMask(true);
  }
  function request(){if(!frame)frame=requestAnimationFrame(paint)}
  function moving(){
    busy=true;clearTimeout(interaction);
    interaction=setTimeout(()=>{busy=false;request()},125);
    request();
  }
  function home(top=false){
    yaw=top?0:originMode==='practice'?.419:.513;
    elev=top?Math.PI/2:(originMode==='practice'?.937:originMode==='part'?.456:originMode==='tray'?.73:.558);
    zoom=1;focus=true;offset=[0,0];request();
  }
  function update(rows,name,mode='practice'){
    const groups=new Map(),bounds=box();
    for(const item of rows){
      const t=item.deg*Math.PI/180;
      for(const {id,layer} of model.models.get(item.key).layers){
        if(!RTScene.keep(item,layer))continue;
        if(!groups.has(id))groups.set(id,[]);
        groups.get(id).push(item.x,item.z+RTScene.rise(item,layer),-item.y,Math.cos(t),Math.sin(t));
      }
    }
    draws=[];edges=[];
    for(const [id,items] of groups){
      const mesh=sourceMesh(id);
      mesh.instances=items.length/5;
      for(let i=0;i<items.length;i+=5){
        const c=items[i+3],s=items[i+4];
        for(const [px,py,pz] of mesh.corners){
          const corner=[items[i]+c*px+s*pz,items[i+1]+py,items[i+2]+c*pz-s*px];
          expand(bounds,corner);edges.push(corner);
        }
      }
      gl.bindBuffer(gl.ARRAY_BUFFER,mesh.instance);
      gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(items),gl.DYNAMIC_DRAW);
      draws.push(mesh);
    }
    centre=mult(vector(bounds.hi,bounds.lo),.5);
    radius=Math.max(.001,Math.hypot(...vector(bounds.hi,centre)));
    active=true;originMode=mode;
    depthPass();
    if(sceneID!==name){sceneID=name;home()}
    else if(mode==='rooms')focus=true;
    request();
  }
  let drag=null;
  const clamp=(x,l,h)=>Math.max(l,Math.min(h,x));
  function magnify(n){zoom=clamp(zoom*n,.31,40);moving()}
  function orbit(dx,dy){yaw-=dx*.008;elev=clamp(elev+dy*.007,-1.52,Math.PI/2);moving()}
  const events=new AbortController();
  const on=(name,handler,opts={})=>canvas.addEventListener(name,handler,{...opts,signal:events.signal});
  on('pointerdown',e=>{
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,pan:e.shiftKey||e.button!==0};
    canvas.setPointerCapture(e.pointerId);canvas.focus({preventScroll:true});
  });
  on('pointermove',e=>{
    if(!drag||drag.id!==e.pointerId)return;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    drag.x=e.clientX;drag.y=e.clientY;
    if(drag.pan){offset[0]-=dx*scale;offset[1]+=dy*scale;moving()}
    else orbit(dx,dy);
  });
  on('pointerup',()=>drag=null);on('lostpointercapture',()=>drag=null);
  on('contextmenu',e=>e.preventDefault());
  on('wheel',e=>{e.preventDefault();magnify(Math.exp(-clamp(e.deltaY,-230,230)*.0025))},{passive:false});
  on('dblclick',()=>home());
  on('keydown',e=>{
    const binding={ArrowLeft:()=>orbit(-23,0),ArrowRight:()=>orbit(23,0),ArrowUp:()=>orbit(0,22),
      ArrowDown:()=>orbit(0,-22),'+':()=>magnify(1.25),'=':()=>magnify(1.25),'-':()=>magnify(.8),
      Home:()=>home(),t:()=>home(true)}[e.key];
    if(typeof binding==='function'){e.preventDefault();binding()}
  });
  on('webglcontextlost',()=>feedback('Preview paused. Reload the catalogue to restore it. You can still export.'));
  const watch=new ResizeObserver(()=>{focus=true;request()});
  watch.observe(canvas);
  function dispose(){
    active=false;events.abort();watch.disconnect();clearTimeout(interaction);cancelAnimationFrame(frame);
    for(const entry of cache.values()){
      gl.deleteVertexArray(entry.vao);
      for(const p of [entry.v,entry.t,entry.instance])gl.deleteBuffer(p);
    }
    cache.clear();gl.deleteTexture(depth);gl.deleteFramebuffer(framebuffer);
    gl.deleteProgram(pass.handle);gl.deleteProgram(shadow.handle);
  }
  return {update,home,magnify,request,dispose};
}
