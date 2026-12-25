#version 300 es
precision highp float;
precision highp sampler2D;
in vec3 world;
in vec3 normal;
in vec3 enamel;
in vec3 lightCoord;
in vec2 style;
uniform bool floorPass;
uniform bool panePass;
uniform sampler2D depths;
uniform vec3 light;
uniform vec3 facing;
uniform vec3 centre;
uniform vec2 canvas;
out vec4 pixel;
const vec2 disk[12]=vec2[12](vec2(.29,.12),vec2(-.33,.17),vec2(.13,-.43),vec2(-.64,-.41),vec2(-.88,.24),vec2(-.24,.72),vec2(.54,.69),vec2(.78,-.22),vec2(.53,-.75),vec2(-.18,-.82),vec2(.105,.92),vec2(.932,.244));
float shadow(float bias){
  if(any(greaterThan(abs(lightCoord.xy-.5),vec2(.495)))) return 1.;
  float accum=0.;
  float r=floorPass?.00115:.00078;
  for(int i=0;i<12;i++){
    float d=texture(depths,lightCoord.xy+disk[i]*r).r;
    accum+=step(lightCoord.z-bias,d);
  }
  return accum/12.;
}
void main(){
  vec3 n=normalize(normal), v=normalize(facing), l=normalize(light);
  if(floorPass) {
    vec2 uv=gl_FragCoord.xy/canvas;
    float spot=exp(-dot(uv-.5,uv-.5)*2.87);
    float a=shadow(.00019);
    vec2 q=(world.xz-centre.xz)*vec2(.29,.61);
    float foot=exp(-dot(q,q)*1.6);
    vec3 col=mix(vec3(.83,.855,.798),vec3(.973,.945,.858),.22+spot*.86);
    col*=mix(vec3(.724,.771,.759),vec3(1.),a)*(1.-foot*.147);
    pixel=vec4(col,1.);
    return;
  }
  float nl=max(0.,dot(n,l));
  float ao=shadow(.00023+.00076*(1.-nl));
  float metal=style.x, gloss=clamp(1.-style.y,.01,.99);
  vec3 h=normalize(l+v);
  float rim=pow(1.-max(0.,dot(n,v)),3.);
  float spec=pow(max(0.,dot(h,n)),mix(16.,96.,gloss));
  vec3 fill=vec3(.48,.536,.55)*(.75+.34*n.y+.07*n.x);
  vec3 diff=vec3(.989,.916,.751)*nl*(.21+.79*ao);
  vec3 highlight=mix(vec3(.997,.93,.74),enamel,metal)*spec*(.08+.53*pow(gloss,2.))*(.35+.65*ao);
  vec3 bounced=vec3(.37,.262,.191)*max(0.,dot(n,normalize(vec3(.7,-.44,-.51))));
  vec3 col=enamel*(fill+diff+bounced)+highlight+rim*(.022+.11*metal);
  col=col/(.924+.244*col);
  col=pow(max(col,vec3(0)),vec3(1./2.2));
  pixel=panePass?vec4(mix(col,vec3(.63,.84,.89),.23),.208):vec4(col,1.);
}
