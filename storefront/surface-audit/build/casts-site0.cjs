var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// <stdin>
var stdin_exports = {};
__export(stdin_exports, {
  addPart: () => addPart,
  kit: () => kit
});
module.exports = __toCommonJS(stdin_exports);
var T3 = __toESM(require("three"));
var import_RoundedBoxGeometry = require("three/addons/geometries/RoundedBoxGeometry.js");

// ../../../../../../Documents/pajama-studio/mini-world/web/sight.js
var import_three = require("three");
var subject = { value: new import_three.Vector3() };
function reveal(s) {
  s.uniforms.courierView = subject;
  s.fragmentShader = "uniform vec3 courierView;\n" + s.fragmentShader.replace(
    "#include <clipping_planes_fragment>",
    `
  #include <clipping_planes_fragment>
  float ahead=courierView.z-vViewPosition.z;
  if (ahead>.42) {
    float gap=length(vViewPosition.xy*courierView.z/vViewPosition.z-courierView.xy);
    float feather=smoothstep(.48,.85,gap);
    if (feather<1. && feather<=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))) discard;
  }
  `
  );
}

// ../../../../../../Documents/pajama-studio/mini-world/web/wind.js
var T = __toESM(require("three"), 1);
var windTime = { value: 0 };
var field = `
uniform float seconds;
float gust(vec2 p){
 float q=dot(p,vec2(.83,.56));
 float wave=.5+.5*sin(.61*seconds-.186*q+.59*sin(.27*seconds+p.y*.18));
 return .22+.74*wave*wave+.12*sin(1.28*seconds-.61*q);
}
`;
function breeze(shader, expression = "flex") {
  shader.uniforms.seconds = windTime;
  const dressed = expression.includes("_wind");
  const declaration = dressed ? "attribute float _wind;\n" : expression === "flex" ? "attribute vec2 flex;\n" : "";
  const point = dressed ? "#include <skinning_vertex>" : "#include <begin_vertex>";
  shader.vertexShader = field + declaration + shader.vertexShader.replace(
    point,
    `
   ${point}
   vec2 bend=${expression};
   if(bend.y>0.){
     mat4 basis=modelMatrix;
     #ifdef USE_INSTANCING
       basis*=instanceMatrix;
     #endif
     vec3 wp=(basis*vec4(transformed,1.)).xyz;
     float q=dot(wp.xz,vec2(.83,.56));
     float w=gust(wp.xz), flutter=sin(5.6*seconds-q*2.3+wp.y*2.62);
     vec3 wind=vec3(.83,0.,.56);
     float slow=sin(seconds*1.94-q*.71);
     vec3 delta=wind*(.058+.043*slow+.035*flutter);
     if(bend.x>4.5){
       float flap=sin(seconds*6.2-q*5.91+wp.y*1.9);
       delta=wind*(.055+.046*slow)+vec3(-.175*flap,.084*flutter,.25*flap);
     }else if(bend.x>3.5){
       delta=wind*(.20+.092*slow+.034*flutter)+vec3(.0,.016*flutter,.0);
     }else if(bend.x>2.5){
       delta=wind*(.23+.076*slow+.071*flutter);
     }else if(bend.x>1.5){
       delta=wind*(.23+.095*slow)+vec3(-.115*flutter,.11+.115*flutter,.135*flutter);
     }
     // Convert displacement back to the mesh's basis, including scale.
     mat3 m=mat3(basis);
     transformed+=((delta*m)/max(vec3(.0001),vec3(dot(m[0],m[0]),dot(m[1],m[1]),dot(m[2],m[2]))))*w*bend.y;
   }
 `
  );
}
var leafyDepth = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, side: T.DoubleSide });
leafyDepth.onBeforeCompile = (s) => breeze(s);
var shadows = /* @__PURE__ */ new Map();
var hooked = /* @__PURE__ */ new WeakSet();
function movable(object, expression) {
  const variant = object.material;
  if (!hooked.has(variant)) {
    const prior = variant.onBeforeCompile;
    variant.onBeforeCompile = function(s, r) {
      prior.call(this, s, r);
      breeze(s, expression);
    };
    variant.customProgramCacheKey = () => expression || "moving-foliage";
    hooked.add(variant);
  }
  if (!expression) {
    object.customDepthMaterial = leafyDepth;
    return;
  }
  if (!shadows.has(expression)) {
    const depth = leafyDepth.clone();
    depth.onBeforeCompile = (s) => breeze(s, expression);
    depth.customProgramCacheKey = () => expression;
    shadows.set(expression, depth);
  }
  object.customDepthMaterial = shadows.get(expression);
}

// ../../../../../../Documents/pajama-studio/mini-world/web/day.js
var T2 = __toESM(require("three"), 1);
var night = { value: 0 };
var waterTint = { value: new T2.Color(1, 1, 1) };
var smooth = T2.MathUtils.smoothstep;
var rgb = (r, g, b) => new T2.Color(r, g, b);
var candle = rgb(1, 0.41, 0.135);
var white = rgb(1, 0.795, 0.595);
var moon = rgb(0.31, 0.54, 1);
var twilightWater = rgb(1.38, 0.64, 0.39);
var deepWater = rgb(0.042, 0.117, 0.265);
var blue = rgb(0.28, 0.47, 0.96);
var peach = rgb(1, 0.83, 0.64);
var sky = rgb(0.88, 0.935, 1);

// <stdin>
var molds = {
  cliff: limestone,
  board: () => new import_RoundedBoxGeometry.RoundedBoxGeometry(1, 1, 1, 1, 0.044),
  timber: () => new T3.BoxGeometry(1, 1, 1),
  spool: () => new T3.CylinderGeometry(0.5, 0.5, 1, 20),
  pot: () => new T3.CylinderGeometry(0.43, 0.5, 1, 12),
  stone: () => new T3.DodecahedronGeometry(0.55),
  leaf: () => new T3.IcosahedronGeometry(0.5, 0),
  grain: () => new T3.OctahedronGeometry(0.5),
  glass: () => new T3.BoxGeometry(1, 1, 1),
  rim: () => new T3.TorusGeometry(0.466, 0.034, 5, 40)
};
var wood = (s) => {
  reveal(s);
  s.vertexShader = "varying vec3 part;\n" + s.vertexShader.replace(
    "#include <begin_vertex>",
    `
    #include <begin_vertex>
    part=position;
  `
  );
  s.fragmentShader = "varying vec3 part;\n" + s.fragmentShader.replace(
    "#include <color_fragment>",
    `
    #include <color_fragment>
    vec3 cell=fract(floor(part*91.)*vec3(.1573,.1761,.1137));
    cell+=dot(cell,cell.zyx+33.33);
    float tooth=fract(cell.x*(cell.y+cell.z));
    diffuseColor.rgb*=(.952+.096*tooth)*(.965+.07*part.y);
  `
  );
};
function addPart(parent, mesh) {
  mesh.userData.owned = mesh.receiveShadow = true;
  parent.add(mesh);
  return mesh;
}
function kit(parent) {
  const groups = /* @__PURE__ */ new Map(), matrix = new T3.Matrix4(), v = new T3.Vector3(), e = new T3.Euler(), paint = new T3.Color();
  function part(type, x, y, z, w, h, d, color, roll = 0, yaw = 0, pitch = 0, gain = 1) {
    if (!groups.has(type)) groups.set(type, []);
    matrix.makeRotationFromEuler(e.set(pitch, yaw, roll, "YXZ")).scale(v.set(w, h, d)).setPosition(x, y, z);
    groups.get(type).push([matrix.clone(), paint.set(color).multiplyScalar(gain).clone()]);
  }
  const box = (...args) => part("board", ...args);
  const rod = (...args) => part("spool", ...args);
  function mount(spin) {
    for (const [type, parts] of groups) {
      const mat = new T3.MeshStandardMaterial({ roughness: 0.85, vertexColors: type === "cliff" });
      mat.onBeforeCompile = wood;
      const mesh = addPart(parent, new T3.InstancedMesh(molds[type](), mat, parts.length));
      mesh.userData.mold = type;
      mesh.castShadow = type !== "grain";
      parts.forEach(([m, c], i) => {
        mesh.setMatrixAt(i, m);
        mesh.setColorAt(i, c);
      });
      mesh.computeBoundingSphere();
      if (spin) mesh.userData.tick = (t) => spin(mesh, t);
      if (type === "grain") movable(mesh, "vec2(1.,.85)");
      if (type === "glass") {
        mat.emissive.set(16755273);
        mesh.userData.tick = (t) => {
          const q = t % 6;
          const pulse = q < 1.8 ? q % 0.6 < 0.26 : q > 2 && q < 3.45;
          mat.emissiveIntensity = 0.2 + night.value * 0.75 + (pulse ? 1.8 : 0);
        };
      }
    }
    groups.clear();
  }
  return { part, box, rod, mount };
}
function limestone() {
  const geo = new T3.CylinderGeometry(0.36, 0.49, 1, 14, 16).toNonIndexed();
  const pos = geo.attributes.position;
  const colors = [];
  const bands = [
    12548435,
    13864028,
    14259560,
    13009501,
    15183479,
    14655852,
    14655090,
    12152397,
    13139544,
    15377522,
    14920568,
    15119233,
    12746581,
    13863261,
    15910282,
    10854993,
    8951883
  ];
  for (let i = 0; i < pos.count; i += 3) {
    const face = (pos.getY(i) + pos.getY(i + 1) + pos.getY(i + 2)) / 3;
    const layer = Math.floor((face + 0.5) * 16);
    const tint = new T3.Color(bands[layer]).multiplyScalar(0.96 + 0.04 * Math.cos(i * 1.3));
    for (let j = i; j < i + 3; j++) {
      const x = pos.getX(j), y = pos.getY(j), z = pos.getZ(j), a = Math.atan2(z, x);
      const s = 1 + 0.1 * Math.sin(3 * a + y) + 0.072 * Math.sin(5 * a - y) + 0.044 * Math.cos(8 * a + y * 4) + 0.039 * Math.sin(42 * y);
      pos.setXYZ(
        j,
        x * s,
        y + 0.05 * x + 0.032 * Math.sin(z * 6 + x * 5) + 9e-3 * Math.cos(9 * x - y),
        z * s
      );
      colors.push(tint.r, tint.g, tint.b);
    }
  }
  geo.computeVertexNormals();
  geo.setAttribute("color", new T3.Float32BufferAttribute(colors, 3));
  return geo;
}
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  addPart,
  kit
});
