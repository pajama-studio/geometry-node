#version 300 es
precision highp float;
layout(location=0) in vec3 position;
uniform vec3 centre;
uniform mat3 sun;
void main(){
  vec3 q=sun*(position-centre);
  gl_Position=vec4(q*vec3(.586,.586,-.23),1.);
}
