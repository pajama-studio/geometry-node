from pathlib import Path
p=Path('viewer.js')
s=p.read_text().replace("uniform vec3 origins[151];","uniform vec3 origins[151];\n    uniform vec4 foot;")
s=s.replace("      pos=p;", """      if(stage==3){
        int k=gl_VertexID;
        vec2 xy=vec2((k==1 || k==2 || k==4)?1.:-1.,(k==2 || k==4 || k==5)?1.:-1.);
        p=foot.xyz+vec3(xy*foot.w,0.);
      }
      pos=p;""")
s=s.replace("      vec4 paint=palette[swatch];", """      if(stage==3){
        if(any(lessThan(sunCoords.xy,vec2(0.))) || any(greaterThan(sunCoords.xy,vec2(1.))))discard;
        float d=0.;
        for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)d+=blocker(sunCoords+vec3(float(i),float(j),0.)*shadowTexel*1.799,.83);
        color=vec4(dusk?vec3(.035,.073,.093):vec3(.221,.184,.135),(1.-d/9.)*(dusk?.4:.245));
        return;
      }
      vec4 paint=palette[swatch];""").replace("vec3(.68,.712,.742)","vec3(.721,.743,.772)").replace("vec3(.017,.012,.006)","vec3(.034,.025,.019)").replace("['origins[0]','palette[0]'","['foot','origins[0]','palette[0]'")
s=s.replace("Math.max(542,aspect*441)","Math.max(543,aspect*421)").replace("Math.max(r*2.5,aspect*(2*r)*1.52)","Math.max(r*2.34,aspect*(item.high[2]-item.low[2])*1.42+aspect*(item.high[1]-item.low[1])*.369,aspect*r*1.6)")
s=s.replace("    const [a,n,b,m]=this.ranges();","""    if(!pick && this.el>.065){
      let ground=[0,19,-5.836,312];
      if(this.single){
        const item=this.meta.catalog[this.active-1];
        ground=[item.centre[0],item.centre[1],item.at[2]+item.low[2]-.004,item.radius*1.78];
      }
      g.uniform4fv(u.foot,ground);g.uniform1i(u.stage,3);
      g.depthMask(false);g.drawArrays(g.TRIANGLES,0,6);g.depthMask(true);g.uniform1i(u.stage,0);
    }
    const [a,n,b,m]=this.ranges();""")
p.write_text(s)

