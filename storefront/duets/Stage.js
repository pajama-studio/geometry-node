// SPDX-License-Identifier: GPL-3.0-or-later
// Orthographic preview of both skins in a combined GLB. The overlay uses the current joint positions.
'use strict';
globalThis.PairView=(canvas,overlay)=>{
  const gl=canvas.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'low-power'});
  if(!gl)throw Error('WebGL 2 is unavailable. Use the controls to assemble and download a GLB for Blender.');
  const ink=overlay.getContext('2d');
  const V=`#version 300 es
    precision highp float;
    layout(location=0) in vec3 point;
    layout(location=1) in vec3 normal;
    layout(location=2) in vec4 paint;
    layout(location=3) in vec4 joints;
    layout(location=4) in vec4 weight;
    uniform highp sampler2D pose;
    mat4 joint(int i){
      return mat4(texelFetch(pose,ivec2(0,i),0),texelFetch(pose,ivec2(1,i),0),
                  texelFetch(pose,ivec2(2,i),0),texelFetch(pose,ivec2(3,i),0));
    }
    uniform mat4 camera;
    uniform mat4 sun;
    out vec3 n;
    out vec4 color;
    out vec3 shade;
    out vec3 location;
    void main(){
      mat4 skin=joint(int(joints.x))*weight.x+joint(int(joints.y))*weight.y+joint(int(joints.z))*weight.z+joint(int(joints.w))*weight.w;
      vec4 world=skin*vec4(point,1.);
      gl_Position=camera*world;
      location=world.xyz;
      n=mat3(skin)*normal;
      color=paint;
      shade=(sun*world).xyz*.5+.5;
    }`;
  const F=`#version 300 es
    precision highp float;
    in vec3 n;in vec4 color;in vec3 shade;in vec3 location;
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
          vec2 q=vec2(float(i),float(j))*1.25*texel;
          s+=texture(depthMap,vec3(p.xy+q,p.z-bias));
        }
      }
      return s/9.;
    }
    void main(){
      vec3 unit=normalize(n);
      if(!gl_FrontFacing)unit=-unit;
      float direct=max(0.,dot(unit,light));
      float ambient=.64+.126*unit.y;
      float sun=direct*shadow(shade,texel*max(.55,1.83*(1.-direct)));
      float back=max(0.,dot(unit,normalize(vec3(.61,.43,-.73))));
      vec3 c=color.rgb*(vec3(.97,1.,1.04)*ambient+vec3(1.07,.94,.79)*sun*.58+vec3(.38,.305,.223)*back);
      float edge=pow(1.-abs(dot(unit,eye)),3.);
      c+=vec3(.035,.033,.026)*edge;
      c=mix(c,vec3(.825,.785,.69),.033);
      c+=vec3(.025,.021,.016)*pow(max(0.,dot(unit,normalize(eye+light))),21.);
      if(color.a<0.){
        float h=clamp(length(location.xz)*.24,0.,1.);
        c=mix(vec3(.815,.762,.65),vec3(.8,.795,.705),h);
        c*=.85+.15*sun;
        c*=1.-.145*exp(-9.*dot(location.xz,location.xz));
      }
      if(pane)c+=vec3(.06,.078,.085)*(1.+edge);
      ink=vec4(pow(min(c,vec3(1.)),vec3(.45454545)),pane?min(.75,color.a+.16*edge):1.);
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
    return {handle:program,...Object.fromEntries(['pose','camera','sun','eye','light','texel','depthMap','useShadow','pane']
       .map(q=>[q,gl.getUniformLocation(program,q)]))};
  }
  const pass=program(F),shadow=program(Z);
  const joints=gl.createTexture();
  gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,joints);
  gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA32F,4,115);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
  gl.activeTexture(gl.TEXTURE0);
  const dsize=Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),1536);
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

  function basis(a,b){
    let u=Math.cos(a),v=Math.sin(a),s=Math.sin(b),c=Math.cos(b);
    return [[u,0,-v],[-s*v,c,-s*u],[v*c,s,u*c]];
  }
  function projection([r,t,w],centre,width,height,reach){
    let R=mult(r,2/width),T=mult(t,2/height),W=mult(w,-1/reach);
    return [R[0],T[0],W[0],0,R[1],T[1],W[1],0,R[2],T[2],W[2],0,-dot(R,centre),-dot(T,centre),-dot(W,centre),1];
  }
  const sunlight=basis(-.774,.985),sun=projection(sunlight,[0,.87,.08],5.32,5.32,6.18);
  const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
  const vao=gl.createVertexArray(),vbo=gl.createBuffer(),idx=gl.createBuffer();
  gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,idx);
  function attr(i,n,o){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,72,o*4)}
  attr(0,3,0);attr(1,3,3);attr(2,4,6);attr(3,4,10);attr(4,4,14);
  gl.bindVertexArray(null);
  const namedViews={};
  let planned,shotKey='';
  let opaque=0,clear=0,motion,sample,clip=-1,when=0;
  let yaw=0,elev=.095,stage,offset=[0,0],zoom=1,scale=.01,focus='all',drawRig=false,restHeight=1.87,frame=0;
  function load(model){
    const opaquePrims=[],panes=[],skinOffsets=new Map();let count=0,num=0;
    const {doc,array}=model;stage=model.stage;
    const scene=doc.scenes[0],ids=scene.nodes.map(i=>doc.nodes[i].extras.sourceCharacter);
    const key=[...ids,scene.extras.inwardDegrees,stage.mm].join('/');
    planned=namedViews[key]||null;
    if(shotKey!==key){shotKey=key;home()}
    for(const node of doc.nodes)if(node.mesh!=null)
      for(const p of doc.meshes[node.mesh].primitives)skinOffsets.set(p,57*node.skin);
    for(const mesh of doc.meshes)for(const p of mesh.primitives){
      const glass=doc.materials[p.material].alphaMode==='BLEND';
      (glass?panes:opaquePrims).push(p);
      count+=doc.accessors[p.attributes.POSITION].count;num+=doc.accessors[p.indices].count;
    }
    const vertices=new Float32Array((4+count)*18),indices=new Uint32Array(num+6);
    let base=0,cursor=0;
    function append(p){
      const {POSITION,NORMAL,JOINTS_0,WEIGHTS_0}=p.attributes,pts=array(POSITION),n=array(NORMAL),j=array(JOINTS_0),wt=array(WEIGHTS_0);
      const rgba=doc.materials[p.material].pbrMetallicRoughness.baseColorFactor||[1,1,1,1];
      const start=skinOffsets.get(p);
      for(let k=0;k<pts.length/3;k++){
        let t=(k+base)*18;
        for(let m=0;m<3;m++){vertices[t+m]=pts[k*3+m];vertices[t+3+m]=n[k*3+m]}
        for(let m=0;m<4;m++){vertices[t+6+m]=rgba[m];vertices[t+10+m]=j[k*4+m]+start;vertices[t+14+m]=wt[k*4+m]}
      }
      for(const i of array(p.indices))indices[cursor++]=base+i;
      base+=pts.length/3;
    }
    opaquePrims.forEach(append);opaque=cursor;
    panes.forEach(append);clear=cursor-opaque;
    restHeight=stage.height;
    const ground=[[-28,-28],[-28,28],[28,28],[28,-28]];
    ground.forEach(([x,z],k)=>vertices.set([x,-.0005,z,0,1,0,.8,.78,.72,-1,114,0,0,0,1,0,0,0],(base+k)*18));
    indices.set([base,base+1,base+2,base,base+2,base+3],cursor);
    gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);
    gl.bufferData(gl.ARRAY_BUFFER,vertices,gl.STATIC_DRAW);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,indices,gl.STATIC_DRAW);gl.bindVertexArray(null);
    motion=PairMotion(model);pose(clip,when);
  }
  function depthPass(){
    if(!supportsShadow)return;
    gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,framebuffer);
    gl.viewport(0,0,dsize,dsize);gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.useProgram(shadow.handle);gl.uniformMatrix4fv(shadow.camera,false,sun);gl.uniform1i(shadow.pose,1);
    gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.4,2.1);
    gl.drawElements(gl.TRIANGLES,opaque,gl.UNSIGNED_INT,0);
    gl.disable(gl.POLYGON_OFFSET_FILL);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    gl.bindTexture(gl.TEXTURE_2D,depth);
  }
  function skeleton(P,w,h,pixel){
    ink.clearRect(0,0,w,h);
    if(!drawRig)return;
    const px=sample.points.map(([x,y,z])=>[(P[0]*x+P[4]*y+P[8]*z+P[12]+1)*.5*w,(1-P[1]*x-P[5]*y-P[9]*z-P[13])*.5*h]);
    ink.lineCap='round';
    for(const [start,end,name] of motion.lines){
      if(name==='Hips'||name.startsWith('Twist')||name==='Equipment')continue;
      let thin=/\.0[123]\./.test(name),d=pixel*(thin?1.35:2.45);
      let c=name.endsWith('.L')?'#92fed8':name.endsWith('.R')?'#ffcf72':'#fffde9';
      ink.beginPath();ink.moveTo(...px[start]);ink.lineTo(...px[end]);ink.lineWidth=d+pixel*1.5;ink.strokeStyle='#133a39c0';ink.stroke();
      ink.strokeStyle=c;ink.lineWidth=d;ink.stroke();
      ink.beginPath();ink.arc(...px[end],d*1.46,0,2*Math.PI);ink.strokeStyle='#133a39';ink.lineWidth=pixel;ink.stroke();ink.fillStyle=c;ink.fill();
    }
  }
  function paint(){
    frame=0;
    if(!sample||canvas.clientWidth<5||canvas.clientHeight<5)return;
    const pixel=Math.min(2,window.devicePixelRatio||1,Math.sqrt(1480000/(canvas.clientWidth*canvas.clientHeight)));
    let w=Math.round(canvas.clientWidth*pixel),h=Math.round(canvas.clientHeight*pixel);
    if(w!==canvas.width||h!==canvas.height){canvas.width=overlay.width=w;canvas.height=overlay.height=h}
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,joints);
    gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,4,115,gl.RGBA,gl.FLOAT,sample.bones);gl.activeTexture(gl.TEXTURE0);
    gl.bindVertexArray(vao);depthPass();gl.viewport(0,0,w,h);
    gl.clearColor(.901,.897,.861,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const view=basis(yaw,elev),aspect=w/h;
    const turn=Math.abs(Math.sin(yaw)),tilt=Math.abs(Math.sin(elev));
    let target=[0,restHeight*.50,.06];
    const safeWidth=Math.min(stage.orbitWidth,stage.width*Math.abs(Math.cos(yaw))+turn*(stage.orbitWidth-stage.mm*.001));
    const safeHeight=restHeight*Math.cos(elev)+tilt*(stage.orbitWidth-stage.mm*.001*(1-turn))+.23;
    let width=Math.max(safeWidth,aspect*safeHeight);
    if(planned){
      // Ease into the larger orbit bounds as the user leaves the saved camera.
      const blend=clamp(4*Math.abs(Math.sin((yaw-planned.yaw)/2))+2*Math.abs(elev-planned.tilt),0,1);
      target=planned.target.map((q,i)=>q+(target[i]-q)*blend);
      const framed=1.16*Math.max(planned.width,planned.height*aspect);
      width=framed+(width-framed)*blend;
    }
    if(focus!=='all'){
      const [side,what]=focus.split('-'),xyz=sample.locations[Number(side)];
      if(what==='grip'){
        target=xyz.Equipment;width=Math.max(.76,.645*aspect);
      }else if(what==='knees'){
        target=mult(vector(xyz['Shin.L'],xyz['Shin.R']),.5);width=Math.max(.87,.834*aspect);
      }else if(what==='face'){
        target=vector(xyz.Head,[0,.115,.04]);width=Math.max(.69,.735*aspect);
      }else if(what==='feet'){
        target=mult(vector(xyz['Foot.L'],xyz['Foot.R']),.5);width=Math.max(1.13,.719*aspect);
      }else if(what==='L'||what==='R'){
        target=mult(vector(xyz['Hand.'+what],xyz['Middle.02.'+what]),.5);width=Math.max(.48,.45*aspect);
      }
    }
    const span=width/zoom;scale=span/canvas.clientWidth;
    const pivot=vector(vector(target,view[0],offset[0]),view[1],offset[1]);
    const P=projection(view,pivot,span,span/aspect,18);
    gl.useProgram(pass.handle);
    gl.uniform1i(pass.pose,1);gl.uniformMatrix4fv(pass.camera,false,P);
    gl.uniformMatrix4fv(pass.sun,false,sun);gl.uniform3fv(pass.eye,view[2]);gl.uniform3fv(pass.light,sunlight[2]);
    gl.uniform1f(pass.texel,1/dsize);gl.uniform1i(pass.depthMap,0);gl.uniform1i(pass.useShadow,supportsShadow?1:0);
    gl.uniform1i(pass.pane,0);gl.drawElements(gl.TRIANGLES,opaque,gl.UNSIGNED_INT,0);
    if(elev>=0)gl.drawElements(gl.TRIANGLES,6,gl.UNSIGNED_INT,(clear+opaque)*4);
    if(clear>0){
      gl.enable(gl.BLEND);gl.depthMask(false);gl.uniform1i(pass.pane,1);
      gl.drawElements(gl.TRIANGLES,clear,gl.UNSIGNED_INT,opaque*4);
      gl.disable(gl.BLEND);gl.depthMask(true);
    }
    gl.bindVertexArray(null);skeleton(P,w,h,pixel);
  }
  function request(){if(!frame)frame=requestAnimationFrame(paint)}
  function pose(mode,seconds){clip=mode;when=seconds;if(motion){sample=motion.evaluate(clip,seconds);request()}}
  function home(){yaw=planned?.yaw??0;elev=planned?.tilt??.095;focusAt('all')}
  function angle(a){yaw=a;elev=.086;offset=[0,0];request()}
  function focusAt(target){focus=target;zoom=1;offset=[0,0];request()}
  function magnify(m){zoom=clamp(zoom*m,.44,9);request()}
  function orbit(x,y){yaw-=x*.008;elev=clamp(elev+y*.007,-1.435,1.5);request()}
  function pan(x,y){offset[0]=clamp(offset[0]-x*scale,-2,2);offset[1]=clamp(offset[1]+y*scale,-2,2);request()}
  let active=null;
  canvas.addEventListener('pointerdown',e=>{
    active={id:e.pointerId,x:e.clientX,y:e.clientY,pan:e.shiftKey||e.button!==0};
    canvas.setPointerCapture(e.pointerId);canvas.focus({preventScroll:true});
  });
  canvas.addEventListener('pointermove',e=>{
    if(!active||active.id!==e.pointerId)return;
    const dx=e.clientX-active.x,dy=e.clientY-active.y;
    if(active.pan)pan(dx,dy);else orbit(dx,dy);
    active.x=e.clientX;active.y=e.clientY;
  });
  canvas.addEventListener('lostpointercapture',()=>{active=null});
  canvas.addEventListener('wheel',e=>{e.preventDefault();magnify(Math.exp(-clamp(e.deltaY,-300,300)*.0019))},{passive:false});
  canvas.addEventListener('contextmenu',e=>e.preventDefault());
  canvas.addEventListener('keydown',e=>{
    let move={ArrowLeft:[-10,0],ArrowRight:[10,0],ArrowUp:[0,-10],ArrowDown:[0,10]}[e.key];
    if(move){e.preventDefault();if(e.shiftKey)pan(...move);else orbit(...move)}
    else if(e.key==='+'||e.key==='=')magnify(1.2);
    else if(e.key==='-')magnify(1/1.2);
  });
  new ResizeObserver(request).observe(canvas);
  function clearModel(){
    motion=sample=stage=planned=null;shotKey='';opaque=clear=0;
    gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);
    gl.bufferData(gl.ARRAY_BUFFER,0,gl.STATIC_DRAW);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,0,gl.STATIC_DRAW);
    gl.bindVertexArray(null);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    ink.clearRect(0,0,overlay.width,overlay.height);
  }
  return {load,pose,home,angle,magnify,focusAt,clear:clearModel,rig:val=>{drawRig=val;request()}};
};

