/* Beacon Atlas, WebGL2 island viewer. See SOFTWARE-LICENCE.txt. */
"use strict";
class Island {
  constructor(canvas,config,choose,report){
    this.canvas=canvas;this.meta=config;this.choose=choose;this.report=report;
    this.el=.634;this.az=.148;this.zoom=1;this.center=[0,18,11];this.fitMode="all";
    this.active=0;this.single=false;this.night=false;this.top=false;this.pending=0;
    this.camera=null;this.drag=null;this.started=false;
  }
  async start(){
    if(!window.DecompressionStream)throw Error("This browser lacks local decompression.");
    const canvas=this.canvas;
    const g=canvas.getContext("webgl2",{alpha:true,antialias:true,preserveDrawingBuffer:false,powerPreference:'high-performance',premultipliedAlpha:false});
    if(!g)throw Error('WebGL 2 is unavailable.');
    this.gl=g;
    canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();this.started=false;this.report("The 3D view paused. Reload the page to restore it.")});
    const unpack=window.ATLAS_GEOMETRY.map(s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)));
    const data=new Uint8Array(await new Response(new Blob(unpack).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
    const n=this.meta.length;if(data.length!==8*n)throw Error("The preview could not be read. Extract the full archive first.");
    // In each vertex, 3 signed shorts for coordinates, then palette and model bytes.
    const coords=new Uint8Array(n*8);
    for(let i=0;i<8;i++)for(let j=0,k=n*i;j<n;j++)coords[8*j+i]=data[k+j];
    let vert=`#version 300 es
    precision highp float;
    precision highp int;
    layout(location=0) in vec3 xyz;
    layout(location=1) in vec2 flags;
    uniform vec3 origins[151];
    uniform vec4 foot;
    uniform vec3 lamp[100];
    uniform float haloAspect;
    uniform vec3 rightDir,upDir,frontDir,aim;
    uniform vec2 extent;
    uniform vec3 sunX,sunY,sunZ,sunTarget;
    uniform float sunWidth;
    uniform int stage;
    flat out int number;
    flat out int swatch;
    out vec3 pos;
    out vec3 sunCoords;
    out vec2 distGlow;
    void main(){
      int id=int(flags.y+.1);number=id;swatch=int(flags.x+.1);
      vec3 p=id==0?xyz/vec3(142.,151.,326.):origins[id]+xyz/1024.;
      if(stage==4){
        int i=gl_VertexID/6;int k=gl_VertexID%6;
        vec2 t=vec2((k==1 || k==2 || k==4)?1.:-1.,(k==2 || k==4 || k==5)?1.:-1.);
        vec3 d=lamp[i]-aim+frontDir*1.063;
        distGlow=t;
        vec2 r=max(vec2(3.5)*extent,vec2(.028,.028*haloAspect));
        r=min(r,vec2(.257,.257*haloAspect));
        gl_Position=vec4(vec2(dot(rightDir,d),dot(upDir,d))*extent+r*t,-dot(frontDir,d)/533.,1.);
        return;
      }
      distGlow=vec2(0.);
      if(stage==3){
        int k=gl_VertexID;
        vec2 xy=vec2((k==1 || k==2 || k==4)?1.:-1.,(k==2 || k==4 || k==5)?1.:-1.);
        p=foot.xyz+vec3(xy*foot.w,0.);
      }
      pos=p;
      vec3 d=p-sunTarget;
      vec3 l=vec3(dot(d,sunX),dot(d,sunY),-dot(d,sunZ))*2./sunWidth;
      sunCoords=l*.5+.5;
      vec3 rel=p-aim;
      gl_Position=stage==1 ? vec4(l,1.) : vec4(dot(rightDir,rel)*extent.x,dot(upDir,rel)*extent.y,-dot(frontDir,rel)/533.,1.);
    }`;
    let frag=`#version 300 es
    precision highp float;
    precision highp int;
    precision highp sampler2DShadow;
    flat in int swatch;
    flat in int number;
    uniform vec4 palette[96];
    uniform vec3 sunZ,frontDir;
    uniform float shadowTexel, sunWidth;
    uniform int stage,selected;
    uniform bool dusk;
    uniform sampler2DShadow shadeMap;
    in vec3 pos;
    in vec3 sunCoords;
    in vec2 distGlow;
    out vec4 color;
    float blocker(vec3 q,float light){
      float total=0.;
      float slope=sqrt(max(0.,1.-light*light))/max(.25,light);
      q.z-=shadowTexel*(.61+min(slope,2.8)*.81);
      for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
        total+=texture(shadeMap,q+vec3(float(i),float(j),0.)*shadowTexel*.912);
      }
      return total/9.;
    }
    void main(){
      if(stage==4){
        float r=length(distGlow);
        float l=.53*exp(-r*r*74.)+.235*pow(max(0.,1.-r),2.);
        color=vec4(1.,.535,.074,l);
        return;
      }
      if(stage==1){color=vec4(1.);return;}
      if(stage==2){color=vec4(float(number)/255.,0.,0.,1.);return;}
      if(stage==3){
        if(any(lessThan(sunCoords,vec3(0.))) || any(greaterThan(sunCoords,vec3(1.))))discard;
        float d=0.;
        for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)d+=blocker(sunCoords+vec3(float(i),float(j),0.)*shadowTexel*1.799,.83);
        color=vec4(dusk?vec3(.035,.073,.093):vec3(.221,.184,.135),(1.-d/9.)*(dusk?.4:.245));
        return;
      }
      vec4 paint=palette[swatch];vec3 albedo=paint.rgb;
      vec3 norm=normalize(cross(dFdx(pos),dFdy(pos)));
      float light=max(0.,dot(sunZ,norm));
      float sky=.5+.5*norm.z;
      float lit=light>.012?blocker(sunCoords,light):0.;
      float edge=pow(1.-clamp(dot(norm,frontDir),0.,1.),3.);
      vec3 cool=vec3(.721,.743,.772)*(.65+.35*sky);
      vec3 direct=vec3(1.,.89,.71)*((.37+.46*light)*lit*sqrt(light));
      vec3 day=albedo*(cool+direct*.567)+vec3(.034,.025,.019)+edge*.023;
      vec3 evening=albedo*vec3(.383,.462,.616)*(.73+.27*sky)+albedo*vec3(.216,.132,.087)*lit*light;
      vec3 c=dusk?evening:day;
      float alpha=1.;
      if(paint.a<.8){
        float reflection=.28+.5*edge+.18*lit;
        c=dusk?vec3(.27,.47,.63):vec3(.64,.847,.855)+reflection*.134;
        alpha=paint.a*(.79+.67*edge);
      }else if(paint.a>1.6){
        c=dusk?vec3(1.,.878,.538):vec3(1.,.93,.729);
      }else if(paint.a>1.1 && dusk)c=vec3(1.,.736,.347);
      if(selected>0 && number==selected)c=c*1.038+vec3(.023,.008,.002);
      color=vec4(c,alpha);
    }`;
    const program=g.createProgram();
    for(const [type,src] of [[g.VERTEX_SHADER,vert],[g.FRAGMENT_SHADER,frag]]){
      const sh=g.createShader(type);g.shaderSource(sh,src);g.compileShader(sh);
      if(!g.getShaderParameter(sh,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(sh));g.attachShader(program,sh)
    }
    g.linkProgram(program);
    if(!g.getProgramParameter(program,g.LINK_STATUS))throw Error(g.getProgramInfoLog(program));
    g.useProgram(program);
    const u={};this.keys=u;
    for(let k of ['foot','haloAspect','lamp[0]','origins[0]','palette[0]','aim','rightDir','upDir','frontDir','extent','stage','selected','dusk','sunTarget','sunWidth','sunX','sunY','sunZ','shadeMap','shadowTexel'])u[k]=g.getUniformLocation(program,k);
    g.uniform3fv(u['origins[0]'],[0,0,0,...this.meta.catalog.flatMap(e=>e.centre)]);
    g.uniform3fv(u['lamp[0]'],this.meta.catalog.slice(0,100).flatMap(e=>[e.at[0],e.at[1],e.at[2]+e.lens]));
    let swatches=[];
    for(let {key,rgb} of this.meta.mat){
      let a=1;
      if(key==='Glass')a=.326;
      if(key==='Clear')a=.21;
      if(['Flame','Lamp','Light','Prism'].includes(key))a=2;
      if(key==='Dusk')a=1.3;
      swatches.push(...[0,2,4].map(i=>parseInt(rgb.slice(i,i+2),16)/255),a);
    }
    g.uniform4fv(u['palette[0]'],swatches);
    this.mesh=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,this.mesh);
    g.bufferData(g.ARRAY_BUFFER,coords,g.STATIC_DRAW);
    g.enableVertexAttribArray(0);g.vertexAttribPointer(0,3,g.SHORT,false,8,0);
    g.enableVertexAttribArray(1);g.vertexAttribPointer(1,2,g.UNSIGNED_BYTE,false,8,6);
    g.enable(g.DEPTH_TEST);g.enable(g.CULL_FACE);g.cullFace(g.BACK);
    g.blendFuncSeparate(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA,g.ONE,g.ONE_MINUS_SRC_ALPHA);
    this.shadowRes=Math.min(g.getParameter(g.MAX_TEXTURE_SIZE),window.innerWidth<770?1536:3072);
    this.lightMap=g.createTexture();g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,this.lightMap);
    const S=this.shadowRes;
    g.texImage2D(g.TEXTURE_2D,0,g.DEPTH_COMPONENT24,S,S,0,g.DEPTH_COMPONENT,g.UNSIGNED_INT,null);
    for(const [p,v] of [[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_COMPARE_MODE,g.COMPARE_REF_TO_TEXTURE],[g.TEXTURE_COMPARE_FUNC,g.LEQUAL]])g.texParameteri(g.TEXTURE_2D,p,v);
    this.fbo=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,this.fbo);
    g.framebufferTexture2D(g.FRAMEBUFFER,g.DEPTH_ATTACHMENT,g.TEXTURE_2D,this.lightMap,0);
    g.drawBuffers([g.NONE]);g.readBuffer(g.NONE);
    if(g.checkFramebufferStatus(g.FRAMEBUFFER)!==g.FRAMEBUFFER_COMPLETE)throw Error('This device cannot create a depth map.');
    g.bindFramebuffer(g.FRAMEBUFFER,null);
    this.stub=g.createTexture();g.bindTexture(g.TEXTURE_2D,this.stub);
    g.texImage2D(g.TEXTURE_2D,0,g.DEPTH_COMPONENT24,1,1,0,g.DEPTH_COMPONENT,g.UNSIGNED_INT,null);
    g.texParameteri(g.TEXTURE_2D,g.TEXTURE_COMPARE_MODE,g.COMPARE_REF_TO_TEXTURE);
    g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.NEAREST);
    g.uniform1i(u.shadeMap,0);g.uniform1f(u.shadowTexel,1/S);
    this.started=true;this.needShadow=true;
    this.events();this.render();
    if(g.getError()!==g.NO_ERROR)throw Error('The local graphics driver could not draw the island.');
  }
  basis(a,t){
    const s=Math.sin(a),c=Math.cos(a),q=Math.sin(t),r=Math.cos(t);
    return [[c,s,0],[-s*q,c*q,r],[s*r,-c*r,q]];
  }
  project(p){
    const [r,u]=this.dirs(),m=p.map((v,i)=>v-this.center[i]);
    const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
    const w=this.canvas.clientWidth,h=this.canvas.clientHeight,px=w/this.width();
    return [w/2+dot(m,r)*px,h/2-dot(m,u)*px];
  }
  dirs(){return this.basis(this.az,this.el)}
  width(){
    const w=this.canvas.clientWidth,h=this.canvas.clientHeight||1,aspect=w/h;
    if(this.fitMode==='all')return Math.max(543,aspect*421)*this.zoom;
    if(this.fitMode==='map')return Math.max(475,aspect*451)*this.zoom;
    const r=this.meta.catalog[this.active-1].radius;
    const item=this.meta.catalog[this.active-1];
    const base=Math.max(2*r*1.17,(item.high[2]-item.low[2])*1.58);
    return (this.single?Math.max(r*2.34,aspect*(item.high[2]-item.low[2])*1.42+aspect*(item.high[1]-item.low[1])*.369,aspect*r*1.6):Math.max(r*3.1,aspect*base*1.12))*this.zoom;
  }
  ranges(){
    if(!this.single)return this.meta.shown;
    const e=this.meta.catalog[this.active-1];
    return [...e.solid,...e.clear];
  }
  shadow(){
    const g=this.gl,u=this.keys,sz=this.shadowRes;
    g.bindTexture(g.TEXTURE_2D,this.stub);g.bindFramebuffer(g.FRAMEBUFFER,this.fbo);g.viewport(0,0,sz,sz);
    const [x,y,z]=this.basis(-.68,.886);
    g.uniform3fv(u.sunX,x);g.uniform3fv(u.sunY,y);g.uniform3fv(u.sunZ,z);
    g.uniform3fv(u.sunTarget,this.single?this.meta.catalog[this.active-1].centre:[0,19,24]);
    g.uniform1f(u.sunWidth,this.single?this.meta.catalog[this.active-1].radius*4.18:678);
    g.uniform1i(u.stage,1);
    g.clear(g.DEPTH_BUFFER_BIT);
    const [a,n]=this.ranges();g.drawArrays(g.TRIANGLES,a,n);
    g.bindFramebuffer(g.FRAMEBUFFER,null);g.bindTexture(g.TEXTURE_2D,this.lightMap);
    this.needShadow=false;
  }
  render(pick=null){
    if(!this.started)return;
    const g=this.gl,u=this.keys,canvas=this.canvas,w=canvas.clientWidth,h=canvas.clientHeight;
    if(!w||!h)return;
    const dpr=Math.min(2,window.devicePixelRatio||1,2350/Math.max(w,h));
    if(canvas.width!==Math.round(w*dpr)||canvas.height!==Math.round(h*dpr)){
      canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr);
    }
    if(this.needShadow)this.shadow();
    const X=canvas.width,Y=canvas.height;
    g.viewport(0,0,X,Y);
    let px,py;
    if(pick){
      px=Math.min(X-1,Math.max(0,Math.floor(pick[0]*X/w)));
      py=Math.min(Y-1,Math.max(0,Y-Math.floor(pick[1]*Y/h)-1));
      g.enable(g.SCISSOR_TEST);g.scissor(px,py,1,1);g.disable(g.DITHER);
    }
    g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);
    const [r,v,t]=this.dirs(),alpha=2/this.width();
    g.uniform3fv(u.rightDir,r);g.uniform3fv(u.upDir,v);g.uniform3fv(u.frontDir,t);
    g.uniform2f(u.extent,alpha,alpha*w/h);g.uniform3fv(u.aim,this.center);
    g.uniform1i(u.stage,pick?2:0);g.uniform1i(u.dusk,this.night?1:0);g.uniform1i(u.selected,this.active);
    if(!pick && this.el>.065){
      let ground=[0,19,-5.836,312];
      if(this.single){
        const item=this.meta.catalog[this.active-1];
        ground=[item.centre[0],item.centre[1],item.at[2]+item.low[2]-.004,item.radius*2.44];
      }
      g.uniform4fv(u.foot,ground);g.uniform1i(u.stage,3);
      g.depthMask(false);g.drawArrays(g.TRIANGLES,0,6);g.depthMask(true);g.uniform1i(u.stage,0);
    }
    const [a,n,b,m]=this.ranges();
    g.drawArrays(g.TRIANGLES,a,n);
    if(pick){
      g.drawArrays(g.TRIANGLES,b,m);
      const pixel=new Uint8Array(4);g.readPixels(px,py,1,1,g.RGBA,g.UNSIGNED_BYTE,pixel);
      g.disable(g.SCISSOR_TEST);g.enable(g.DITHER);
      this.refresh();
      return pixel[0];
    }
    g.enable(g.BLEND);g.depthMask(false);g.drawArrays(g.TRIANGLES,b,m);g.depthMask(true);g.disable(g.BLEND);
    if(this.night&&(!this.single||this.active<=100)){
      g.uniform1i(u.stage,4);g.uniform1f(u.haloAspect,w/h);
      g.enable(g.BLEND);g.depthMask(false);
      g.blendFuncSeparate(g.SRC_ALPHA,g.ONE,g.ONE,g.ONE_MINUS_SRC_ALPHA);
      g.drawArrays(g.TRIANGLES,this.single?6*(this.active-1):0,this.single?6:600);
      g.blendFuncSeparate(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA,g.ONE,g.ONE_MINUS_SRC_ALPHA);
      g.depthMask(true);g.disable(g.BLEND);
    }
    if(this.onrender)this.onrender();
  }
  refresh(){
    if(!this.pending)this.pending=requestAnimationFrame(()=>{this.pending=0;this.render()});
  }
  see(id=0,solo=false,map=false){
    if(this.single||solo)this.needShadow=true;
    this.active=id;this.single=!!solo&&!!id;this.top=!!map;
    this.zoom=1;this.fitMode=id?'object':map?'map':'all';
    if(id){
      const item=this.meta.catalog[id-1];
      this.center=item.centre.slice();
      this.az=item.angle+(item.id===123?.51:.452);
      if([40,62,68,69,76,78,100].includes(id))this.az=item.angle-.46;
      this.el=solo?(item.id===123?.717:.355):.561;
      if(!solo)this.center[2]-=item.radius*.078;
    }else{
      this.center=map?[0,19,0]:[0,17,11];
      this.az=map?0:.17;this.el=map?Math.PI*.5:.652;
    }
    this.refresh();
  }
  scale(m){
    this.zoom=Math.min(this.active?8:1.77,Math.max(this.active?.204:.032,this.zoom*m));this.refresh();
  }
  move(x,y,pan){
    if(pan){
      const factor=this.width()/this.canvas.clientWidth;
      const [r,u]=this.dirs();
      this.center=this.center.map((v,i)=>v+factor*(-x*r[i]+y*u[i]));
    }else{
      this.az-=x*.0061;
      this.el=Math.max(this.single?-.26:.082,Math.min(Math.PI*.5,this.el+y*.0056));
    }
    this.refresh();
  }
  events(){
    const c=this.canvas;let pointers=new Map(),gesture=null;
    const dist=()=>{const [a,b]=[...pointers.values()];return Math.hypot(a.x-b.x,a.y-b.y)};
    c.addEventListener("wheel",e=>{e.preventDefault();const n=(e.deltaY||e.deltaX)*(e.deltaMode===1?18:1);this.scale(Math.exp(Math.min(1,Math.max(-1,n*.00154))))},{passive:false});
    c.addEventListener("contextmenu",e=>e.preventDefault());
    c.addEventListener("pointerdown",e=>{
      const p={x:e.clientX,y:e.clientY};pointers.set(e.pointerId,p);
      gesture={...p,moved:0,pan:e.shiftKey||e.button!==0||this.top,sep:pointers.size===2?dist():0};
      c.setPointerCapture(e.pointerId);c.classList.add('grabbing')
    });
    c.addEventListener("pointermove",e=>{
      if(!gesture||!pointers.has(e.pointerId))return;
      const cur={x:e.clientX,y:e.clientY};pointers.set(e.pointerId,cur);
      if(pointers.size===2){let gap=dist();if(gesture.sep&&gap)this.scale(gesture.sep/gap);gesture.sep=gap;gesture.moved=99;return}
      const dx=cur.x-gesture.x,dy=cur.y-gesture.y;gesture.moved+=Math.hypot(dx,dy);
      gesture.x=cur.x;gesture.y=cur.y;
      this.move(dx,dy,gesture.pan||e.shiftKey);
    });
    const end=e=>{
      const tap=gesture&&gesture.moved<5&&pointers.size===1&&!this.single;
      pointers.delete(e.pointerId);gesture=null;c.classList.remove('grabbing');
      if(tap&&e.type==='pointerup'){
        const rect=c.getBoundingClientRect(),x=e.clientX-rect.left,y=e.clientY-rect.top;
        const id=this.render([x,y]);if(id&&id<=100)this.choose(id,false);
      }
    };
    c.addEventListener('pointerup',end);c.addEventListener('pointercancel',end);
    new ResizeObserver(()=>this.refresh()).observe(c);
  }
}
