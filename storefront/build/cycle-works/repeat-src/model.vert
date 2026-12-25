#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec3 surface;
layout(location=2) in vec3 paint;
layout(location=3) in vec2 finish;
uniform vec3 centre;
uniform mat3 eye;
uniform vec2 zoom;
uniform mat3 sun;
uniform bool floorPass;
out vec3 world;
out vec3 normal;
out vec3 enamel;
out vec3 lightCoord;
out vec2 style;
void main(){
  world=position;
  normal=surface;
  enamel=paint;
  style=finish;
  lightCoord=(sun*(position-centre))*vec3(.293,.293,-.115)+.5;
  vec3 view=eye*(position-centre);
  gl_Position=vec4(zoom*view.xy,-view.z*.135,1.);
}
