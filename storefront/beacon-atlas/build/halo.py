from pathlib import Path
p=Path('viewer.js');s=p.read_text().replace("uniform vec4 foot;","uniform vec4 foot;\n    uniform vec3 lamp[100];\n    uniform float haloAspect;")
s=s.replace("out vec3 sunCoords;","out vec3 sunCoords;\n    out vec2 distGlow;")
s=s.replace("      if(stage==3){","""      if(stage==4){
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
      if(stage==3){""",1)
s=s.replace('    in vec3 sunCoords;','    in vec3 sunCoords;\n    in vec2 distGlow;')
s=s.replace("      if(stage==1){color","""      if(stage==4){
        float r=length(distGlow);
        float l=.53*exp(-r*r*74.)+.235*pow(max(0.,1.-r),2.);
        color=vec4(1.,.535,.074,l);
        return;
      }
      if(stage==1){color""")
s=s.replace("vec3(.33,.39,.54)","vec3(.383,.462,.616)").replace("vec3(.18,.109,.077)","vec3(.216,.132,.087)").replace("['foot','origins[0]'","['foot','haloAspect','lamp[0]','origins[0]'")
s=s.replace('    let swatches=[];','''    g.uniform3fv(u['lamp[0]'],this.meta.catalog.slice(0,100).flatMap(e=>[e.at[0],e.at[1],e.at[2]+e.lens]));
    let swatches=[];''')
s=s.replace("    if(this.onrender)this.onrender();","""    if(this.night&&(!this.single||this.active<=100)){
      g.uniform1i(u.stage,4);g.uniform1f(u.haloAspect,w/h);
      g.enable(g.BLEND);g.depthMask(false);
      g.blendFuncSeparate(g.SRC_ALPHA,g.ONE,g.ONE,g.ONE_MINUS_SRC_ALPHA);
      g.drawArrays(g.TRIANGLES,this.single?6*(this.active-1):0,this.single?6:600);
      g.blendFuncSeparate(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA,g.ONE,g.ONE_MINUS_SRC_ALPHA);
      g.depthMask(true);g.disable(g.BLEND);
    }
    if(this.onrender)this.onrender();""")
p.write_text(s)

