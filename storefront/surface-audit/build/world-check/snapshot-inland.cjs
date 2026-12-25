var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __commonJS = (cb, mod) => function __require() {
  return mod || (0, cb[__getOwnPropNames(cb)[0]])((mod = { exports: {} }).exports, mod), mod.exports;
};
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

// build/world-check/casts-inland.cjs
var require_casts_inland = __commonJS({
  "build/world-check/casts-inland.cjs"(exports2, module2) {
    var __create2 = Object.create;
    var __defProp2 = Object.defineProperty;
    var __getOwnPropDesc2 = Object.getOwnPropertyDescriptor;
    var __getOwnPropNames2 = Object.getOwnPropertyNames;
    var __getProtoOf2 = Object.getPrototypeOf;
    var __hasOwnProp2 = Object.prototype.hasOwnProperty;
    var __export2 = (target, all) => {
      for (var name in all)
        __defProp2(target, name, { get: all[name], enumerable: true });
    };
    var __copyProps2 = (to, from, except, desc) => {
      if (from && typeof from === "object" || typeof from === "function") {
        for (let key of __getOwnPropNames2(from))
          if (!__hasOwnProp2.call(to, key) && key !== except)
            __defProp2(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc2(from, key)) || desc.enumerable });
      }
      return to;
    };
    var __toESM2 = (mod, isNodeMode, target) => (target = mod != null ? __create2(__getProtoOf2(mod)) : {}, __copyProps2(
      // If the importer is in node compatibility mode or this is not an ESM
      // file that has been converted to a CommonJS file using a Babel-
      // compatible transform (i.e. "__esModule" has not been set), then set
      // "default" to the CommonJS "module.exports" for node compatibility.
      isNodeMode || !mod || !mod.__esModule ? __defProp2(target, "default", { value: mod, enumerable: true }) : target,
      mod
    ));
    var __toCommonJS2 = (mod) => __copyProps2(__defProp2({}, "__esModule", { value: true }), mod);
    var stdin_exports2 = {};
    __export2(stdin_exports2, {
      addPart: () => addPart2,
      kit: () => kit2
    });
    module2.exports = __toCommonJS2(stdin_exports2);
    var T32 = __toESM2(require("three"));
    var import_RoundedBoxGeometry = require("three/addons/geometries/RoundedBoxGeometry.js");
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
    var T7 = __toESM2(require("three"), 1);
    var windTime2 = { value: 0 };
    var field2 = `
uniform float seconds;
float gust(vec2 p){
 float q=dot(p,vec2(.83,.56));
 float wave=.5+.5*sin(.61*seconds-.186*q+.59*sin(.27*seconds+p.y*.18));
 return .22+.74*wave*wave+.12*sin(1.28*seconds-.61*q);
}
`;
    function breeze2(shader, expression = "flex") {
      shader.uniforms.seconds = windTime2;
      const dressed = expression.includes("_wind");
      const declaration = dressed ? "attribute float _wind;\n" : expression === "flex" ? "attribute vec2 flex;\n" : "";
      const point = dressed ? "#include <skinning_vertex>" : "#include <begin_vertex>";
      shader.vertexShader = field2 + declaration + shader.vertexShader.replace(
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
    var leafyDepth2 = new T7.MeshDepthMaterial({ depthPacking: T7.RGBADepthPacking, side: T7.DoubleSide });
    leafyDepth2.onBeforeCompile = (s) => breeze2(s);
    var shadows2 = /* @__PURE__ */ new Map();
    var hooked2 = /* @__PURE__ */ new WeakSet();
    function movable2(object, expression) {
      const variant = object.material;
      if (!hooked2.has(variant)) {
        const prior = variant.onBeforeCompile;
        variant.onBeforeCompile = function(s, r) {
          prior.call(this, s, r);
          breeze2(s, expression);
        };
        variant.customProgramCacheKey = () => expression || "moving-foliage";
        hooked2.add(variant);
      }
      if (!expression) {
        object.customDepthMaterial = leafyDepth2;
        return;
      }
      if (!shadows2.has(expression)) {
        const depth = leafyDepth2.clone();
        depth.onBeforeCompile = (s) => breeze2(s, expression);
        depth.customProgramCacheKey = () => expression;
        shadows2.set(expression, depth);
      }
      object.customDepthMaterial = shadows2.get(expression);
    }
    var T22 = __toESM2(require("three"), 1);
    var night = { value: 0 };
    var waterTint2 = { value: new T22.Color(1, 1, 1) };
    var smooth3 = T22.MathUtils.smoothstep;
    var rgb2 = (r, g, b) => new T22.Color(r, g, b);
    var candle2 = rgb2(1, 0.41, 0.135);
    var white2 = rgb2(1, 0.774, 0.532);
    var moon2 = rgb2(0.32, 0.58, 1);
    var twilightWater2 = rgb2(1.38, 0.64, 0.39);
    var deepWater2 = rgb2(0.042, 0.117, 0.265);
    var blue2 = rgb2(0.28, 0.47, 0.96);
    var peach2 = rgb2(1, 0.83, 0.64);
    var sky2 = rgb2(0.72, 0.86, 1);
    var molds = {
      cliff: limestone,
      board: () => new import_RoundedBoxGeometry.RoundedBoxGeometry(1, 1, 1, 1, 0.044),
      timber: () => new T32.BoxGeometry(1, 1, 1),
      spool: () => new T32.CylinderGeometry(0.5, 0.5, 1, 20),
      pot: () => new T32.CylinderGeometry(0.43, 0.5, 1, 12),
      stone: () => new T32.DodecahedronGeometry(0.55),
      leaf: () => new T32.IcosahedronGeometry(0.5, 0),
      grain: () => new T32.OctahedronGeometry(0.5),
      glass: () => new T32.BoxGeometry(1, 1, 1),
      rim: () => new T32.TorusGeometry(0.466, 0.034, 5, 40)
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
    function addPart2(parent, mesh) {
      mesh.userData.owned = mesh.receiveShadow = true;
      parent.add(mesh);
      return mesh;
    }
    function kit2(parent) {
      const groups = /* @__PURE__ */ new Map(), matrix = new T32.Matrix4(), v = new T32.Vector3(), e = new T32.Euler(), paint = new T32.Color();
      function part(type, x, y, z, w, h, d, color, roll = 0, yaw = 0, pitch = 0, gain = 1) {
        if (!groups.has(type)) groups.set(type, []);
        matrix.makeRotationFromEuler(e.set(pitch, yaw, roll, "YXZ")).scale(v.set(w, h, d)).setPosition(x, y, z);
        groups.get(type).push([matrix.clone(), paint.set(color).multiplyScalar(gain).clone()]);
      }
      const box = (...args) => part("board", ...args);
      const rod = (...args) => part("spool", ...args);
      function mount(spin) {
        for (const [type, parts] of groups) {
          const mat = new T32.MeshStandardMaterial({ roughness: 0.85, vertexColors: type === "cliff" });
          mat.onBeforeCompile = wood;
          const mesh = addPart2(parent, new T32.InstancedMesh(molds[type](), mat, parts.length));
          mesh.userData.mold = type;
          mesh.castShadow = type !== "grain";
          parts.forEach(([m, c], i) => {
            mesh.setMatrixAt(i, m);
            mesh.setColorAt(i, c);
          });
          mesh.computeBoundingSphere();
          if (spin) mesh.userData.tick = (t) => spin(mesh, t);
          if (type === "grain") movable2(mesh, "vec2(1.,.85)");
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
      const geo = new T32.CylinderGeometry(0.36, 0.49, 1, 14, 16).toNonIndexed();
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
        const tint = new T32.Color(bands[layer]).multiplyScalar(0.96 + 0.04 * Math.cos(i * 1.3));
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
      geo.setAttribute("color", new T32.Float32BufferAttribute(colors, 3));
      return geo;
    }
  }
});

// <stdin>
var stdin_exports = {};
__export(stdin_exports, {
  T: () => T5,
  boundary: () => boundary,
  country: () => country,
  elevationAt: () => elevationAt,
  growMeadow: () => growMeadow,
  heightAt: () => heightAt,
  mainland: () => mainland,
  meadowCover: () => meadowCover,
  plains: () => plains,
  shore: () => shore,
  sprig: () => sprig,
  understory: () => understory
});
module.exports = __toCommonJS(stdin_exports);

// ../../../../../../Documents/pajama-studio/mini-world/web/reach.js
var T3 = __toESM(require("three"), 1);

// ../../../../../../Documents/pajama-studio/mini-world/web/reach.json
var reach_default = { name: "\u957F\u98CE\u539F", west: 2, north: -23, width: 24, height: 24 };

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

// ../../../../../../Documents/pajama-studio/mini-world/web/meadow.js
var T2 = __toESM(require("three"), 1);
var { sin, cos, PI, hypot, abs, min } = Math;
var tau = PI * 2;
var ease = T2.MathUtils.smoothstep;
var lane = (x, z) => min(
  abs(x - 1.1 * sin(0.29 * z)),
  abs(z - 0.91 * sin(0.36 * x)),
  hypot(x, z + 5.6) - 3.5,
  hypot(x, z) - 1.25
);
var patch = (x, z) => 0.49 + 0.22 * sin(0.53 * x + 0.27 * z) + 0.14 * cos(0.35 * z - 0.91 * x) + 0.1 * sin(0.88 * z + 2 * sin(0.97 * x)) + 0.05 * sin(3 * z + 2.3 * x);
function elevationAt(x, z) {
  const r2 = x * x + z * z;
  if (r2 >= 22 * 22) return 0;
  const hills = 0.77 + 0.24 * sin(x * 0.46 + z * 0.21) + 0.31 * cos(z * 0.42 - x * 0.17) + 0.13 * sin(0.8 * z + 0.39 * x);
  return hills * ease(lane(x, z), 0.8, 6.6) * (1 - ease(r2, 15 * 15, 22 * 22));
}
function surface(vertices, colors, indices) {
  const geo = new T2.BufferGeometry();
  geo.setAttribute("position", new T2.Float32BufferAttribute(vertices, 3));
  geo.setAttribute("color", new T2.Float32BufferAttribute(colors, 3));
  geo.setIndex(indices);
  geo.computeVertexNormals();
  return geo;
}
function add(parent, geo, count) {
  const mat = new T2.MeshStandardMaterial({ vertexColors: true, side: T2.DoubleSide, roughness: 0.95 });
  const mesh = count ? new T2.InstancedMesh(geo, mat, count) : new T2.Mesh(geo, mat);
  mesh.receiveShadow = true;
  mesh.userData.owned = true;
  parent.add(mesh);
  return mesh;
}
function* pasture(parent, coast, rng) {
  const n = coast.length * 10, rows = 66;
  const count = (1 + n * rows) * 3;
  const vertices = new Float32Array(count), colors = new Float32Array(count), normals = new Float32Array(count);
  const indices = new Uint16Array(n * (rows * 2 - 1) * 3);
  let vertex = 0, tri = 0;
  const clover = new T2.Color(4884542), straw = new T2.Color(11323728), sand = new T2.Color(15385996), ink = new T2.Color();
  function point(x, z) {
    const k = vertex;
    vertex += 3;
    const y = elevationAt(x, z);
    vertices[k] = x;
    vertices[k + 1] = y;
    vertices[k + 2] = z;
    normals[k + 1] = 1;
    if (y > 0) {
      const dx = elevationAt(x - 0.12, z) - elevationAt(x + 0.12, z);
      const dz = elevationAt(x, z - 0.12) - elevationAt(x, z + 0.12);
      const m = 1 / hypot(dx, 0.24, dz);
      normals[k] = dx * m;
      normals[k + 1] = 0.24 * m;
      normals[k + 2] = dz * m;
    }
    const d = lane(x, z) + 0.19 * sin(2 * x + 2.1 * z) + 0.22 * rng();
    ink.copy(clover).lerp(straw, patch(x, z)).lerp(sand, 1 - ease(d, 0.68, 1.58)).multiplyScalar(0.88 + 0.18 * rng());
    ink.toArray(colors, k);
  }
  point(0, 0);
  for (let i = 0; i < n; i++) {
    if (i % 12 === 0) yield;
    const k = Math.floor(i / 10), a = k * tau / coast.length, b = (k + 1) * tau / coast.length;
    const p = (coast[k] - 1.3) * (1 - i % 10 * 0.1), q = (coast[(k + 1) % coast.length] - 1.3) * (i % 10) * 0.1;
    const x = p * cos(a) + q * cos(b), z = p * sin(a) + q * sin(b);
    for (let j = 0; j < rows; j++) {
      point(x * (j + 1) / rows, z * (j + 1) / rows);
      const u = i * rows + j + 1, v = (i + 1) % n * rows + j + 1;
      if (j !== 0) {
        indices[tri++] = u - 1;
        indices[tri++] = v - 1;
        indices[tri++] = v;
      }
      indices[tri++] = j === 0 ? 0 : u - 1;
      indices[tri++] = v;
      indices[tri++] = u;
    }
  }
  yield;
  const geo = new T2.BufferGeometry();
  geo.setAttribute("position", new T2.BufferAttribute(vertices, 3));
  geo.setAttribute("color", new T2.BufferAttribute(colors, 3));
  geo.setAttribute("normal", new T2.BufferAttribute(normals, 3));
  geo.setIndex(new T2.BufferAttribute(indices, 1));
  add(parent, geo);
  yield;
}
function sprig(flower) {
  const v = [], c = [], indices = [];
  function vertex(x, y, z, rgb2) {
    v.push(x, y, z);
    c.push(...rgb2);
    return v.length / 3 - 1;
  }
  for (let i = 0; i < (flower ? 3 : 6); i++) {
    const a = 2.4 * i, w = 0.022 + i * 15e-4;
    const h = flower ? i === 0 ? 0.353 : 0.17 : 0.23 + 0.084 * sin(i * 4.7);
    const lean = flower && i === 0 ? 0 : 0.06 + 0.032 * i;
    const base = flower ? 0 : lean * 0.42;
    const leaf = (r, y, t, color) => vertex(r * cos(a) - t * sin(a), y, r * sin(a) + t * cos(a), color);
    const k = leaf(base, -0.025, -w, [0.17, 0.23, 0.06]);
    leaf(base, -0.025, w, [0.17, 0.23, 0.06]);
    leaf(base + lean * 0.29, 0.59 * h, w * 0.78, [0.62, 0.75, 0.25]);
    leaf(base + lean * 0.29, 0.59 * h, -w * 0.78, [0.64, 0.77, 0.31]);
    leaf(base + lean, h, 0, [1, 0.99, 0.64]);
    indices.push(k, k + 1, k + 2, k, k + 2, k + 3, k + 3, k + 2, k + 4);
  }
  if (flower) {
    const yellow = [1, 0.48, 0.03], white2 = [1, 1, 0.95];
    const center = vertex(0, 0.396, 0, yellow);
    for (let i = 0; i < 7; i++) {
      const a = i * tau / 7;
      const bud = (radius, t, h, color) => vertex(radius * cos(t), h + 0.22 * radius * cos(t), radius * sin(t), color);
      const k = bud(0.033, a, 0.363, yellow);
      bud(0.033, a + tau / 7, 0.363, yellow);
      bud(0.089, a + 0.16, 0.379, white2);
      bud(0.101, a + 0.46, 0.388, white2);
      bud(0.089, a + 0.76, 0.379, white2);
      indices.push(center, k + 1, k, k, k + 1, k + 4, k, k + 4, k + 2, k + 2, k + 4, k + 3);
    }
  }
  return surface(v, c, indices);
}
function* wildflowers(parent, coast, rng) {
  const grass = [], flowers = [], pebbles = [];
  const a = new T2.Color(7775554), b = new T2.Color(14146416);
  const cream = new T2.Color(16775390), gold = new T2.Color(16757568), blue2 = new T2.Color(11448831), coral = new T2.Color(16745828);
  const stone = new T2.Color(14596742);
  for (let i = 0; i < 19300; i++) {
    if (i % 768 === 0) yield;
    const x = rng() * 60 - 30, z = rng() * 60 - 30;
    const k = Math.floor((Math.atan2(z, x) / tau + 1) * coast.length) % coast.length;
    if (x * x + z * z > (min(coast[k], coast[(k + 1) % coast.length]) - 1.65) ** 2) continue;
    const d = lane(x, z), p = patch(x, z), s = rng();
    if (d < 0.94 + 0.46 * rng()) {
      if (d > 0.12 && s < 0.39)
        pebbles.push([x, z, 0.02 + 0.062 * rng(), stone.clone().multiplyScalar(0.74 + rng() * 0.72)]);
      continue;
    }
    const size = (0.54 + rng() * 0.72) * (0.78 + 0.44 * p) * ease(d, 0.81, 1.75);
    if (size < 0.12) continue;
    grass.push([x, z, size, a.clone().lerp(b, p * 0.77 + 0.23 * rng())]);
    if (p > 0.48 && s < 0.139) {
      const tone = sin(x * 0.78 + z * 0.54) + cos(z * 0.71);
      const color = tone > 1 ? gold : tone < -0.95 ? blue2 : tone < -0.65 ? coral : cream;
      for (let n = 0; n < 4; n++)
        flowers.push([x + 0.64 * rng() - 0.32, z + 0.64 * rng() - 0.32, 0.8 + rng() * 0.81, color]);
    }
  }
  const mat = new T2.Matrix4();
  for (const entries of [grass, flowers, pebbles]) {
    if (!entries.length) continue;
    yield;
    const rocks = entries === pebbles;
    const geo = rocks ? new T2.IcosahedronGeometry(1, 0) : sprig(entries === flowers);
    if (rocks)
      geo.setAttribute(
        "color",
        new T2.Float32BufferAttribute(new Float32Array(geo.attributes.position.count * 3).fill(1), 3)
      );
    const mesh = add(parent, geo, entries.length);
    for (const [i, [x, z, scale, color]] of entries.entries()) {
      if (i % 1024 === 0) yield;
      mat.makeRotationY(rng() * tau).scale(new T2.Vector3(scale, rocks ? 0.43 * scale : scale, rocks ? 1.39 * scale : scale));
      mesh.setMatrixAt(i, mat.setPosition(x, elevationAt(x, z), z));
      mesh.setColorAt(i, color);
    }
    if (!rocks) movable(mesh, "vec2(1.,smoothstep(.0,.36,position.y)*.74)");
  }
}
function understory(parent, rng) {
  const stones = [], tufts = [], blossoms = [];
  function cluster(x, z, radius, stone) {
    const k = stone ? 0.82 : 0.58;
    if (stone) {
      stones.push([x, z, radius, 0.69, 12825500]);
      const a = rng() * tau;
      stones.push([x + 0.75 * radius * cos(a), z + 0.75 * radius * sin(a), radius * 0.55, 0.58, 9736058]);
    }
    const color = rng() < 0.5 ? 16773566 : 16555909;
    const leaf = rng() > 0.48 ? 6787134 : 4555858;
    for (let i = 0; i < 15; i++) {
      const a = rng() * tau, r = radius * (k + 0.39 * rng() - 0.19), u = x + cos(a) * r, v = z + sin(a) * r;
      const size = radius * (0.21 + 0.26 * rng());
      const h = (stone ? 0.61 : 1.05) * (0.7 + rng() * 0.6);
      tufts.push([u, v, size, h, leaf]);
      if (i % 3 !== 1) continue;
      for (let t = 0; t < 6; t++) {
        const dx = 0.93 * size * (rng() - 0.5), dz = 0.93 * size * (rng() - 0.5);
        blossoms.push([u + dx, v + dz, 0.046 + 0.034 * rng(), 0.83, color, h * size * 0.9]);
      }
    }
  }
  function draw() {
    for (const batch of [stones, tufts, blossoms]) {
      if (!batch.length) continue;
      const rock = batch === stones;
      const geo = new T2.IcosahedronGeometry(1, rock ? 2 : batch === tufts ? 1 : 0);
      const p = geo.attributes.position, colors = [];
      for (let i = 0; i < p.count; i++) {
        const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
        const wobble = 1 + 0.1 * sin(5 * x + 7 * z) * cos(5 * y);
        p.setXYZ(i, x * wobble, y * wobble, z * wobble);
        const k = 0.46 + 0.61 * ease(y, -0.45, 1) + 0.92 * (wobble - 1);
        const moss = rock ? ease(y + 0.26 * sin(x * 6 + z * 2), 0.29, 0.87) : 0;
        colors.push(k * (1 - 0.57 * moss), k * (1 - 0.22 * moss), k * (1 - 0.78 * moss));
      }
      geo.setAttribute("color", new T2.Float32BufferAttribute(colors, 3));
      geo.computeVertexNormals();
      const mesh = add(parent, geo, batch.length);
      mesh.castShadow = rock || batch === tufts;
      const mat = new T2.Matrix4(), scale = new T2.Vector3(), tint = new T2.Color();
      for (const [i, [x, z, r, h, rgb2, lift = 0]] of batch.entries()) {
        mat.makeRotationY(rng() * tau).scale(scale.set(r, h * r, r * 0.82));
        mesh.setMatrixAt(i, mat.setPosition(x, parent.userData.groundHeight(x, z) + lift, z));
        mesh.setColorAt(i, tint.setHex(rgb2).multiplyScalar(0.8 + 0.47 * rng()));
      }
      if (!rock)
        movable(mesh, batch === tufts ? "vec2(1.,smoothstep(-.28,1.,position.y)*.36)" : "vec2(1.,.38)");
    }
  }
  return { cluster, draw };
}
function* meadowCover(parent, isle, rng) {
  yield* pasture(parent, isle.coast, rng);
  yield* wildflowers(parent, isle.coast, rng);
}
function growMeadow(parent, models, isle, rng, terrain = elevationAt) {
  parent.userData.groundHeight = terrain;
  const { fit } = models;
  const prop = (name, x, z, width, turn, h, drop = 0.025) => fit(name, x, z, width, turn, h, terrain(x, z) - drop);
  parent.userData.lightHeight = fit("tower" + isle.tower, 0, -6, 6.55, 0, 12, 0.014) * 0.86;
  prop("rail/Postbox", 1.93, -3.67, 0.71, -0.3, 1.62, 0);
  prop("qb/Gaslight", -2.19, -3.64, 0.63, 0.2, 3.25, 0);
  prop("lake/Dispatch-Bicycle", -1.26, -2.92, 1.69, -0.33, 1.41, 0);
  prop("qb/Bench", 0.84, -2.98, 1.65, 0.13, 1, 0);
  prop("light/H48-Hill-Signpost", -2.86, -3.94, 1.26, 0.19, 2, 0);
  const brush = understory(parent, rng);
  let stand = 0;
  for (const lot of isle.lots) {
    const x = lot.at[0] - isle.center[0], z = lot.at[1] - isle.center[1];
    if (!lot.asset) continue;
    if (lot.asset <= 16) {
      const species = [
        [50, 71, 51],
        [40, 24, 6],
        [0, 6, 2],
        [24, 43, 40]
      ][stand++];
      prop("grove/" + species[0], x, z, 5.55, rng() * tau, 7.6, 0.13);
      for (let j = 0; j < 10; j++) {
        const a = j * tau / 10 + 0.14;
        const u = x + 2.52 * cos(a), v = z + 2.52 * sin(a);
        if (j % 5 === 0) prop("grove/" + species[1 + j / 5], u, v, 3.45, rng() * tau, 5.1, 0.12);
        else brush.cluster(u, v, 1.09, j % 3 === 0);
      }
    } else if (lot.asset >= 39) brush.cluster(x, z, 1.21, true);
    else {
      const grove = x > 0 ? [6, 24, 40, 43, 2] : [24, 43, 50, 71, 40];
      prop("grove/" + grove[lot.asset % grove.length], x, z, 3.12 + rng() * 1.28, rng() * tau, 5.6, 0.08);
      brush.cluster(x, z, 0.65, false);
    }
  }
  brush.draw();
}

// ../../../../../../Documents/pajama-studio/mini-world/web/reach.js
var { abs: abs2, min: min2, max, sin: sin2, cos: cos2, round } = Math;
var smooth = T3.MathUtils.smoothstep;
function mainland(i, j) {
  return i >= reach_default.west && i < reach_default.west + reach_default.width && j >= reach_default.north && j < reach_default.north + reach_default.height;
}
var inset = (row, t) => {
  if (!row.length) return -96;
  const q = Math.min(16, Math.max(0, t / 6)), n = Math.min(15, Math.floor(q));
  return row[n] + (q - n) * (row[n + 1] - row[n]);
};
function shore(edges, u, v) {
  return min2(
    u - inset(edges[0], v),
    v - inset(edges[1], u),
    96 - u - inset(edges[2], v),
    96 - v - inset(edges[3], u)
  );
}
function boundary(isle) {
  const [cx, cz] = isle.center, dx = round(cx / 96) * 96 - cx, dz = round(cz / 96) * 96 - cz;
  const [l, t, r, b] = isle.upland;
  const a = [];
  for (let j = 0; j < 4; j++)
    for (let i = 0; i < 16; i++) {
      let x = [0, 6 * i, 96, 96 - 6 * i][j], z = [96 - 6 * i, 0, 6 * i, 96][j];
      for (let n = 0; n < 4; n++) {
        x = max(0, inset(l, z), min2(x, 96 - inset(r, z)));
        z = max(0, inset(t, x), min2(z, 96 - inset(b, x)));
      }
      a.push([dx + x - 48, dz + z - 48]);
    }
  return a;
}
function lane2(x, z, cx, cz) {
  const u = x - round(cx / 96) * 96, v = z - round(cz / 96) * 96;
  const track = (s, t, a) => abs2(s - a * (1 - smooth(abs2(t), 19, 42)) - 1.2 * sin2(t * Math.PI / 24));
  return min2(
    track(u, v, cx - round(cx / 96) * 96),
    track(v, u, cz - round(cz / 96) * 96),
    Math.hypot(x - cx, z - cz) - 1.85
  );
}
function edge(x, z) {
  return 48 - max(abs2(x - 96 * round(x / 96)), abs2(z - 96 * round(z / 96)));
}
var basin = (x, z) => Math.hypot(x / 19.6, (z + 17) / 14.24);
function heightAt(isle, x, z) {
  const [cx, cz] = isle.center;
  const d = shore(isle.upland, x - round(cx / 96) * 96 + 48, z - round(cz / 96) * 96 + 48);
  if (d <= 1.3) return min2(0, max(-1.4, (d - 1.3) * 0.62));
  const hills = 0.92 + 0.39 * sin2(x * 0.176 + 0.06 * z) + 0.44 * cos2(z * 0.184 - 0.105 * x) + 0.17 * sin2(0.33 * x + 0.14 * z);
  let amplitude = 1;
  if (isle.province) {
    const l = isle.province;
    const strength = l === "rail" ? smooth(x, 336, 352) * (1 - smooth(x, 2436, 2446)) : smooth(edge(x, z), 0, 9);
    const a = l === "salt" ? smooth(basin(x - cx, z - cz), 1.08, 1.4) * 0.35 : l === "rail" ? smooth(abs2(z - round(cz / 96) * 96 + 9), 1.7, 5) : l === "glen" ? 1 + 3.2 * smooth(abs2(x - cx), 5, 21) : l === "farm" ? 0.23 : 1.38;
    amplitude += strength * (a - 1);
  }
  return amplitude * hills * smooth(Math.hypot(x - cx, z - cz), 17, 36) * smooth(lane2(x, z, cx, cz), 1.2, 8) * smooth(d, 1.3, 6);
}
function owned(g, mesh) {
  mesh.userData.owned = mesh.receiveShadow = true;
  g.add(mesh);
}
var material = () => new T3.MeshStandardMaterial({ vertexColors: true, roughness: 0.98, side: T3.DoubleSide });
function* plains(g, isle, rng) {
  const [cx, cz] = isle.center, ox = round(cx / 96) * 96 - 48, oz = round(cz / 96) * 96 - 48;
  const n = 128, w = n + 1, geo = new T3.BufferGeometry(), p = new Float32Array(w * w * 3), c = new Float32Array(p.length), normals = new Float32Array(p.length), faces = new Uint16Array(n * n * 6);
  const oak2 = new T3.Color(4821070), rye = new T3.Color(12173142), sand = new T3.Color(15583635), ink = new T3.Color();
  const pigment = (x, z) => 0.5 + 0.22 * sin2(0.31 * x - 0.25 * z) + 0.17 * sin2(0.14 * x + 0.29 * z) + 0.1 * sin2(0.65 * z + 0.4 * x);
  const land = isle.province;
  const colors = {
    farm: [8561982, 14857800, 13011792],
    fir: [2250822, 7245886, 12223829],
    salt: [13019537, 16373147, 14920316],
    glen: [9204799, 14261600, 15381104],
    rail: [6521668, 12558677, 11764319]
  }[land]?.map((v) => new T3.Color(v));
  const chalk = new T3.Color(16774109), peat = new T3.Color(9459509), zone = new T3.Color();
  const bed = (x, z) => land === "farm" && abs2(x - cx) > 2.26 && abs2(x - cx) < 10.09 && z - cz > 1.76 && z - cz < 16;
  let f = 0;
  for (let j = 0; j <= n; j++) {
    if (!(j % 6)) yield;
    for (let i = 0; i <= n; i++) {
      const a = j * w + i, u = i * 96 / n, v = j * 96 / n, x = u + ox, z = v + oz, y = heightAt(isle, x, z);
      const d = shore(isle.upland, u, v);
      const track = lane2(x, z, cx, cz);
      p[a * 3] = x - cx;
      p[a * 3 + 1] = y;
      p[a * 3 + 2] = z - cz;
      const dx = heightAt(isle, x - 0.3, z) - heightAt(isle, x + 0.3, z), dz = heightAt(isle, x, z - 0.3) - heightAt(isle, x, z + 0.3);
      const inv = 1 / Math.hypot(dx, 0.6, dz);
      normals[a * 3] = dx * inv;
      normals[a * 3 + 1] = 0.6 * inv;
      normals[a * 3 + 2] = dz * inv;
      ink.copy(oak2).lerp(rye, pigment(x, z)).lerp(sand, max(1 - smooth(d, 1.3, 3.1), 1 - smooth(track + 0.14 * sin2(x * 3 + z), 0.73, 1.86))).multiplyScalar(0.95 + 0.05 * sin2(x * 3 - z * 8));
      if (colors) {
        zone.copy(colors[0]).lerp(colors[1], pigment(x, z)).lerp(colors[2], 1 - smooth(track, 0.74, 1.91));
        if (land === "salt") zone.lerp(chalk, 1 - smooth(basin(x - cx, z - cz), 1.05, 1.46));
        if (bed(x, z)) zone.copy(peat).multiplyScalar(0.9 + 0.16 * cos2((x - cx) * 8.37758));
        ink.lerp(zone, smooth(edge(x, z), 0, 7) * smooth(d, 2.4, 4));
      }
      ink.toArray(c, a * 3);
      if (i < n && j < n) {
        faces[f++] = a;
        faces[f++] = a + w;
        faces[f++] = a + 1;
        faces[f++] = a + 1;
        faces[f++] = a + w;
        faces[f++] = a + w + 1;
      }
    }
  }
  geo.setAttribute("position", new T3.BufferAttribute(p, 3));
  geo.setAttribute("normal", new T3.BufferAttribute(normals, 3));
  geo.setAttribute("color", new T3.BufferAttribute(c, 3));
  geo.setIndex(new T3.BufferAttribute(faces, 1));
  owned(g, new T3.Mesh(geo, material()));
  const matrix = new T3.Matrix4(), scale = new T3.Vector3();
  const pale = new T3.Color(16774879), gold = new T3.Color(16760145), lavender = new T3.Color(11775231);
  for (let k = 0; k < 16; k++) {
    yield;
    const batches = [[], []];
    for (let j = 0; j < 1250; j++) {
      const u = (k % 4 + rng()) * 24, v = (Math.floor(k / 4) + rng()) * 24, x = ox + u, z = oz + v;
      if (shore(isle.upland, u, v) < 2.6 || lane2(x, z, cx, cz) < 1.32) continue;
      if (bed(x, z) || land === "salt" && (basin(x - cx, z - cz) < 1.25 || rng() > 0.12)) continue;
      const t = pigment(x, z);
      if (rng() > 0.52 + t * 0.61) continue;
      const flower = t > 0.63 && rng() < 0.28;
      batches[Number(flower)].push([
        x,
        z,
        flower ? sin2(x * 0.32) > 0 ? pale : cos2(z * 0.35) > 0 ? lavender : gold : oak2.clone().lerp(rye, t),
        0.72 + 0.73 * rng()
      ]);
    }
    for (const [index, batch] of batches.entries()) {
      if (!batch.length) continue;
      const m = new T3.InstancedMesh(sprig(index === 1), material(), batch.length);
      for (const [i, [x, z, tint, s]] of batch.entries()) {
        matrix.makeRotationY(rng() * Math.PI * 2).scale(scale.setScalar(s)).setPosition(x - cx, heightAt(isle, x, z), z - cz);
        m.setMatrixAt(i, matrix);
        m.setColorAt(i, tint);
      }
      m.computeBoundingSphere();
      movable(m, "vec2(1.,smoothstep(.0,.36,position.y)*.74)");
      owned(g, m);
    }
  }
}

// <stdin>
var T5 = __toESM(require("three"));
var T6 = __toESM(require("three"));
var import_casts_inland = __toESM(require_casts_inland());

// ../../../../../../Documents/pajama-studio/mini-world/web/day.js
var T4 = __toESM(require("three"), 1);
var waterTint = { value: new T4.Color(1, 1, 1) };
var smooth2 = T4.MathUtils.smoothstep;
var rgb = (r, g, b) => new T4.Color(r, g, b);
var candle = rgb(1, 0.41, 0.135);
var white = rgb(1, 0.774, 0.532);
var moon = rgb(0.32, 0.58, 1);
var twilightWater = rgb(1.38, 0.64, 0.39);
var deepWater = rgb(0.042, 0.117, 0.265);
var blue = rgb(0.28, 0.47, 0.96);
var peach = rgb(1, 0.83, 0.64);
var sky = rgb(0.72, 0.86, 1);

// <stdin>
var { sin: sin3, cos: cos3, PI: PI2, abs: abs3, hypot: hypot2 } = Math;
var tau2 = 2 * PI2;
var pine = 2450276;
var tar = 2443342;
var iron = 3555649;
var brass = 15049792;
var milk = 16771777;
var red = 11944493;
var walnut = 7685419;
var oak = 13208148;
var sides = [-1, 1];
var palette = [14720354, 12285525, 13338725, 14658429, 10836026];
function shed({ box, part, rod }, raised) {
  const base = raised ? 2.42 : 0.19;
  const tall = raised ? 1.94 : 2.64;
  const roof = base + tall;
  const span = raised ? 1.69 : 2.48;
  const front = -4.24;
  const wall = raised ? oak : red;
  const border = raised ? 16703909 : milk;
  const pitch = raised ? 0.43 : 0.61;
  if (!raised) box(0, base / 2, -6, 2 * span + 0.18, 0.32, 3.73, 9601131);
  box(0, base + tall / 2, -6, span * 2, tall, 3.5, wall);
  for (let i = -10; i <= 10; i++) {
    const x = span * i / 10, h = tall + (span - abs3(x)) * Math.tan(pitch);
    part("timber", x, base + h / 2 + 6e-3, -6, span * 0.093, h - 0.012, 3.54, wall, 0, 0, 0, 0.83 + 0.14 * cos3(i * 32.7));
  }
  for (const side of sides) {
    const x = side * (span + 0.34) / 2, y = roof + (span - abs3(x)) * Math.tan(pitch);
    const a = -side * pitch, length = (span + 0.36) / cos3(pitch);
    box(x, y + 0.05, -6, length, 0.22, 4.46, tar, a);
    for (let i = -8; i <= 8; i++) box(x, y + 0.17, -6 + i * 0.26, length, 0.078, 0.058, pine, a);
    for (const z of [-3.74, -8.26]) box(x, y - 0.028, z, length, 0.16, 0.13, border, a);
    for (const z of [-4.18, -7.82]) box(side * span, base + tall / 2, z, 0.165, tall + 0.02, 0.17, border);
    for (let i = -6; i <= 6; i++) box(side * span, base + tall / 2, -6 + i * 0.259, 0.058, tall - 0.042, 0.04, wall);
    const u = side * span * 0.74, h = base + tall * 0.55;
    box(u, h, front + 0.044, 0.89, 1.02, 0.12, border);
    box(u, h, front + 0.11, 0.74, 0.87, 0.055, 4481121);
    for (const f of sides) {
      box(u + f * 0.175, h + 0.18, front + 0.143, 0.29, 0.35, 0.024, 16628053);
      box(u + f * 0.175, h - 0.18, front + 0.143, 0.29, 0.3, 0.024, 15042363);
    }
    box(u, h - 0.53, front + 0.13, 1, 0.094, 0.34, border);
  }
  box(0, roof + span * Math.tan(pitch) + 0.12, -6, 0.22, 0.17, 4.61, pine);
  box(0, roof - 0.035, front + 0.09, span * 2 + 0.21, 0.18, 0.14, border);
  if (raised) {
    box(0, base - 0.105, -6, 4.32, 0.22, 4.85, walnut);
    for (const side of sides) {
      for (const z of [-7.67, -4.27]) {
        box(side * 1.45, base / 2, z, 0.25, base - 0.038, 0.25, walnut);
        box(0, base / 2, z + side * 0.067, 3.62, 0.13, 0.125, oak, side * 0.605);
      }
      box(side * 0.34, base * 0.48, -3.38, 0.081, 2.6, 0.102, oak, 0, 0, -0.19);
    }
    for (let u = -3; u <= 3; u++) box(u * 0.645, base + 0.34, -3.56, 0.072, 0.8, 0.072, walnut);
    box(0, base + 0.69, -3.56, 4.2, 0.085, 0.1, border);
    for (let i = 0; i < 9; i++) box(0, 0.2 + i * 0.26, -3.18 - 0.05 * i, 0.78, 0.069, 0.095, border);
    box(0, base + 0.81, -4.15, 0.88, 1.68, 0.07, pine);
    box(0, base + 1.15, -4.1, 0.61, 0.58, 0.07, brass);
    rod(1.28, roof + 1, -6, 0.12, 2.45, 0.12, walnut);
    box(1.28, roof + 2.14, -6, 0.88, 0.14, 0.21, red);
    box(1.28, roof + 1.84, -6, 0.51, 0.12, 0.2, milk);
  } else {
    for (const sign of sides) {
      const x = 0.555 * sign;
      box(x, 1.3, -4.08, 1.09, 2.17, 0.12, 9317409);
      box(x, 1.3, -4.01, 2.29, 0.112, 0.064, milk, sign * 1.127);
      box(x, 1.3, -3.966, 2.29, 0.112, 0.054, milk, -sign * 1.127);
      for (const t of sides) box(x + 0.502 * t, 1.3, -3.97, 0.09, 2.21, 0.07, milk);
      box(x, 2.38, -4, 1.1, 0.117, 0.11, milk);
      rod(sign * 0.19, 1.24, -3.89, 0.117, 0.102, 0.117, brass, 0, 0, PI2 / 2);
    }
    box(0, 0.08, -3.88, 2.61, 0.18, 0.54, 13482919);
    box(0, 3.48, -4.14, 1, 0.92, 0.12, milk);
    for (let i = 0; i < 6; i++) box(0, 3.17 + 0.127 * i, -4.06, 0.81, 0.11, 0.07, pine, 0, 0, 0.35);
    box(-1.52, 4.12, -6.67, 0.41, 1.68, 0.47, 12016441);
    box(-1.52, 4.92, -6.67, 0.58, 0.21, 0.62, milk);
  }
}
function harvest(k, rng, terrain, isle) {
  const { box, part, rod } = k;
  for (const s of sides) {
    for (let row = 0; row < 10; row++) {
      const x = s * (2.65 + row * 0.75);
      for (let j = 0; j < 38; j++) {
        const z = 2.52 + j * 0.34 + rng() * 0.15, u = x + 0.14 * (rng() - 0.5);
        if (isle.lots.some(
          (l) => l.asset <= 16 && hypot2(l.at[0] - isle.center[0] - u, l.at[1] - isle.center[1] - z) < 3.87
        ))
          continue;
        const h = terrain(u, z);
        if (s === 1) {
          const hue = row % 2 ? 8626240 : 6717492;
          for (const a of [-0.8, 0, 0.8])
            part("leaf", u + a * 0.16, h + 0.154, z, 0.22, 0.39, 0.26, hue, -a, 0, 0, 0.75 + 0.52 * rng());
          if (j % 3 === 0) part("pot", u, h + 0.195, z + 0.14, 0.365, 0.32, 0.35, 15107880);
        } else
          for (let n = 0; n < 3; n++) {
            const v = u + rng() * 0.51 - 0.25, height = 0.48 + 0.27 * rng();
            part("timber", v, h + height * 0.45, z, 0.025, height, 0.026, 13211712);
            part(
              "grain",
              v,
              h + height,
              z,
              0.112,
              0.351,
              0.122,
              16761667,
              -0.22 + rng() * 0.43,
              0,
              0,
              0.7 + 0.54 * rng()
            );
          }
      }
    }
    for (let i = 0; i <= 7; i++) {
      const x = s * (2.1 + 1.52 * i);
      box(x, 0.45, 1.85, 0.14, 0.91, 0.14, walnut);
      if (i < 7) for (const h of [0.31, 0.69]) box(x + 0.76 * s, h, 1.85, 1.47, 0.12, 0.08, oak);
    }
  }
  for (let i = 0; i < 5; i++) {
    const x = 2.01 + 0.22 * (i % 3), h = 0.26 + Math.floor(i / 3) * 0.39;
    rod(x, h, -3.69, 0.196, 0.31, 0.196, 13072160);
    rod(x, h + 0.17, -3.69, 0.22, 0.062, 0.22, red);
    rod(x, h, -3.69, 0.202, 0.117, 0.202, milk);
  }
}
function trestle(k, parent, rng) {
  const { box, rod, part } = k;
  for (const s of sides) {
    box(0, 3.86, -6 + s * 0.49, 14, 0.58, 0.19, walnut);
    box(0, 4.13, -6 + s * 0.49, 14.28, 0.105, 0.22, oak);
    for (const x of [-5.7, -2.35, 2.35, 5.7]) {
      box(x, 1.85, -6 + s * 0.49, 0.25, 3.7, 0.24, walnut);
      box(x, 0.36, -6 + s * 0.49, 0.61, 0.73, 0.55, 12621426);
      for (const a of sides) box(x + 0.49 * a, 3, -6 + s * 0.49 + a * 0.057, 1.61, 0.16, 0.108, oak, 0.77 * a);
    }
  }
  for (let j = 0; j < 28; j++) box(j * 0.5 - 6.75, 3.62, -6, 0.48, 0.11, 1.21, oak);
  box(0, 3.99, -6, 13.95, 0.09, 0.87, 5678245);
  rod(0, 1.96, -5.25, 0.32, 2.6, 0.32, iron, 0, 0, PI2 / 2);
  const wheel = (0, import_casts_inland.kit)(parent);
  for (const s of sides) {
    wheel.part("rim", 0, 0, s * 0.385, 3.43, 3.43, 3.57, 8468767);
    wheel.part("rim", 0, 0, s * 0.39, 3.19, 3.19, 2.65, oak);
    for (let i = 0; i < 16; i++) {
      const a = i * PI2 / 8;
      wheel.box(0.9605 * cos3(a), 0.9605 * sin3(a), s * 0.31, 1.273, 0.118, 0.125, 11228201, a);
    }
  }
  for (let i = 0; i < 24; i++) {
    const a = i * tau2 / 24;
    wheel.box(cos3(a) * 1.64, sin3(a) * 1.64, 0, 0.35, 0.096, 1.03, 11625269, a + 0.16);
    wheel.rod(cos3(a) * 1.55, sin3(a) * 1.55, 0.46, 0.105, 0.08, 0.105, brass, 0, 0, PI2 / 2);
  }
  wheel.rod(0, 0, 0, 0.69, 1.24, 0.69, walnut, 0, 0, PI2 / 2);
  wheel.rod(0, 0, 0.68, 0.38, 0.13, 0.38, brass, 0, 0, PI2 / 2);
  wheel.mount((m, t) => {
    m.position.set(0, 1.96, -4.68);
    m.rotation.z = -t * 0.39;
  });
  for (let i = 0; i < 100; i++) {
    const x = 3.2 * (rng() - 0.5);
    part("stone", x, 0.05, -4 + rng() * 0.74, 0.18, 0.13, 0.26, 10211266, 0, i, 0, rng() + 0.38);
  }
}
function shorePool(k, parent, rng) {
  const { box, part, rod } = k;
  const water = (0, import_casts_inland.addPart)(
    parent,
    new T6.Mesh(
      new T6.CircleGeometry(1, 100),
      new T6.ShaderMaterial({
        uniforms: { seconds: windTime, tint: waterTint },
        vertexShader: `varying vec2 p; void main(){p = position.xy;gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.);}`,
        fragmentShader: `uniform float seconds;uniform vec3 tint; varying vec2 p;
      void main(){
        float r=length(p)+.014*sin(p.x*23.+sin(10.*p.y))+.011*cos(21.*p.y-12.*p.x);
        float a=sin(185.*p.y+seconds*1.75+1.1*sin(18.*p.x+seconds*.6));
        float b=sin(p.x*52.+p.y*119.-seconds*.8);
        float foam=smoothstep(.81,.83,r+.006*a)*(1.-smoothstep(.84,.856,r+.007*b));
        vec3 lake=mix(vec3(.048,.445,.53),vec3(.33,.81,.75),smoothstep(.15,.86,r));
        lake+=.036*a+.023*b+(.33*smoothstep(1.8,1.97,a+b)+.32*foam);
        lake=mix(lake,vec3(.95,.935,.805),smoothstep(.86,.92,r));
        gl_FragColor=vec4(lake*tint,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`
      })
    )
  );
  water.rotation.x = -PI2 / 2;
  water.scale.set(19.6, 14.24, 1);
  water.position.set(0, 0.024, -17);
  for (let i = 0; i < 470; i++) {
    const a = tau2 * rng(), r = 0.93 + 0.11 * rng(), h = 0.1 + rng() ** 4 * 0.45;
    part(
      "stone",
      cos3(a) * r * 19.6,
      h * 0.24,
      -17 + sin3(a) * 14.24 * r,
      h * 1.5,
      h,
      h * 1.36,
      16775135,
      0.3,
      i,
      0,
      0.88 + 0.2 * rng()
    );
  }
  for (const x of [-1.36, 1.36]) {
    rod(x, 1.05, -5.64, 0.21, 2.25, 0.21, walnut);
    for (let j = 0; j <= 2; j++) rod(x, 1.48 + j * 0.08, -5.64, 0.234, 0.056, 0.234, oak);
  }
  for (let i = 0; i < 7; i++) {
    box(0, 0.27 + i * 0.51, -5.76, 0.53, 0.513, 0.25, i % 2 ? milk : red);
    for (let n = 0; n < 5; n++)
      box(0.16, 0.082 + i * 0.51 + n * 0.1, -5.631, n ? 0.16 : 0.32, 0.028, 0.02, iron);
  }
  box(0, 3.68, -5.75, 0.86, 0.17, 0.64, tar);
  part("glass", 0, 3.95, -5.75, 0.49, 0.48, 0.46, brass);
  box(0, 4.25, -5.75, 0.76, 0.13, 0.72, tar);
  for (const s of sides) box(s * 0.7, 1.05, -5.75 + s * 0.063, 2.3, 0.15, 0.118, walnut, s * 0.9);
  for (let i = 0; i < 11; i++)
    box(0, 0.12, -3.05 - i * 0.39, 3.24, 0.18, 0.36, oak, 0, 0, 0, 0.8 + 0.21 * rng());
}
function line(k, models, isle, rng) {
  const { box, part, rod } = k;
  const [cx, cz] = isle.center, origin = Math.round(cx / 96) * 96 - cx, z = Math.round(cz / 96) * 96 - cz - 9;
  const tile = Math.round(cx / 96);
  const left = tile === 4 ? -15 : -48, right = tile === 25 ? 36 : 48;
  for (let x2 = left; x2 < right; x2 += 3) {
    const u = origin + x2;
    if (tile === 4 && x2 === 15) continue;
    models.fit("rail/Straight", u + 1.5, z, 3, 0, 1, -0.05);
    for (const a of sides) box(u + 1.5, 0.087, z + 0.47 * a, 2.994, 0.038, 0.062, 8538409);
    for (let j = 0; j < 7; j++) {
      part(
        "stone",
        u + rng() * 3,
        0.03,
        z + (rng() > 0.5 ? 1 : -1) * (0.53 + rng() * 0.43),
        0.27,
        0.15,
        0.23,
        9668210,
        0,
        rng() * 3
      );
    }
  }
  if (tile === 4) {
    for (const [i, m] of ["Pine", "Post", "Saloon", "Milk"].entries())
      models.fit("rail/" + m, (i - 1) * 2.64, z, 2.49, 0, 3, 0.092);
    models.fit("rail/Juniper-Halt", -10.45, z - 4.18, 6.64, 0, 6, -0.043);
    models.fit("rail/Baggage-shelf", -8.36, z - 1.4, 1.7, 0.05);
    models.fit("rail/Suitcase", -1.19, -4.26, 0.83, 0.2);
    models.fit("lake/Platform-Clock", 3.52, -4.54, 1.54, 0, 2.72);
    for (let i = 0; i < 10; i++) box(10.62 + i * 0.46, 0.039, z, 0.14, 0.1, 1.26, walnut, 0, 0.14 * sin3(i));
    for (let j = 0; j < 18; j++) {
      const q = -6.7 + j * 0.36;
      for (let n = 0; n < 11; n++) {
        const y = 0.18 + (0.34 + 0.36 * sin3(j * 0.72) + 0.26 * rng()) * n / 10;
        part(
          "leaf",
          q + 0.23 * rng(),
          y,
          z + 0.67 + 0.14 * rng(),
          0.22,
          0.17,
          0.238,
          n % 3 ? 4946230 : 9807668,
          rng() * 3
        );
      }
    }
    for (const side of sides)
      box(-4.05, 0.26, z + side * 0.48, 1.25, 0.09, 0.105, 9914917, side * 0.21, 0.18);
  } else {
    const side = z < -6 ? 1 : -1;
    const zz = -6 + side * 1.8;
    for (const u of sides) box(2 * u, 1.39, zz, 0.18, 2.83, 0.17, walnut);
    box(0, 2.9, zz, 5.61, 0.22, 2.74, tar);
    models.fit("rail/Park-bench", 0, zz, 2.25);
  }
  const x = tile === 4 ? -3.88 : 2.64;
  box(x, 1.98, -4.27, 0.18, 4, 0.18, tar);
  box(x - 0.59, 3.32, -4.27, 1.49, 0.31, 0.13, red, -0.2);
  box(x - 0.98, 3.39, -4.19, 0.26, 0.3, 0.075, milk, -0.2);
  box(x, 3.99, -4.27, 0.54, 0.63, 0.41, iron);
  part("glass", x, 4, -4.045, 0.316, 0.338, 0.09, brass);
  box(x, 4.37, -4.24, 0.71, 0.118, 0.61, tar);
  for (let i = 0; i < 10; i++) box(x, 0.42 + i * 0.26, -4.1, 0.45, 0.048, 0.094, brass);
  for (let i = 0; i < 200; i++) {
    const u = -5 + rng() * 9;
    const y = 0.035 + Math.pow(rng(), 2) * 0.37;
    part(
      "grain",
      u,
      y,
      z + 0.69 + rng() * 0.47,
      0.16,
      y * 2.5,
      0.13,
      i % 2 ? 8885816 : 13086539,
      rng() - 0.5
    );
  }
}
function country(parent, models, isle, rng, terrain, brush) {
  const {
    province: land,
    center: [cx, cz]
  } = isle;
  const k = (0, import_casts_inland.kit)(parent);
  const { box, part, rod } = k;
  parent.userData.groundHeight = terrain;
  const hero = { farm: [186, -91], fir: [197, -195], glen: [291, -188], salt: [385, -198], rail: [388, -99] }[land];
  const unique = cx === hero[0] && cz === hero[1];
  const prop = (key, x, z, w, h = 7, turn = 0, drop = 0) => models.fit(key, x, z, w, turn, h, terrain(x, z) - drop);
  if (land === "salt") shorePool(k, parent, rng);
  if (land === "rail") line(k, models, isle, rng);
  if (land === "farm") harvest(k, rng, terrain, isle);
  if (unique) {
    if (land === "glen") {
      trestle(k, parent, rng);
      spillway(k, parent, rng);
    }
    if (land === "salt") saltworks(k, parent, rng);
    if (land === "farm" || land === "fir") shed(k, land === "fir");
    if (land === "fir") {
      for (let j = 0; j < 3; j++)
        for (let i = 0; i < 4 - j; i++) {
          const x = -2.24 + 0.29 * (i + j * 0.5), y = 0.16 + j * 0.26;
          rod(x, y, -3.7, 0.29, 1.56, 0.29, walnut, 0, 0, PI2 / 2);
          rod(x, y, -2.91, 0.25, 0.035, 0.25, oak, 0, 0, PI2 / 2);
          rod(x, y, -2.88, 0.12, 0.026, 0.12, 11297590, 0, 0, PI2 / 2);
        }
    }
    if (land === "farm") {
      prop("qb/Handcart", -1.92, -3.21, 1.38, 1.6, -0.32);
      prop("qb/Orchard-crates", 2.72, -4.52, 1.14, 0.82, 0.12);
    }
    parent.userData.lightHeight = { fir: 5.48, farm: 4.62, salt: 4, rail: 2.34, glen: 4.17 }[land];
  } else if (land !== "salt" && land !== "rail") {
    const house = {
      farm: ["lake/Rose-Cottage", "rail/Tea-House", "market/Flower-House"],
      fir: ["house/05-*", "house/04-*"],
      glen: ["bell/Engine-Hall", "wheel/Cycle-Works"]
    }[land];
    parent.userData.lightHeight = prop(house[isle.tower % house.length], 0, -6, 5.81, 6.5) * 0.83;
  } else parent.userData.lightHeight = 4;
  prop("qb/Gaslight", land === "rail" ? 2.49 : -2.69, -2.46, 0.64, 3.1);
  prop("light/H48-Hill-Signpost", 2.97, -2.62, 1.21, 1.88, 0.3);
  const trees = {
    farm: [10, 11, 12, 13, 14, 17],
    fir: [50, 51, 52, 53, 54, 55, 59],
    glen: [43, 30, 35, 70, 71],
    salt: [47, 43, 70],
    rail: [31, 33, 40, 49, 72]
  }[land];
  for (const l of isle.lots) {
    if (!l.asset) continue;
    const x = l.at[0] - cx, z = l.at[1] - cz, h = terrain(x, z), big = l.asset <= 16;
    if (unique && land === "rail" && x === -10 && z === -6) continue;
    if (land === "glen" && (big || l.asset >= 39 || abs3(x) > 13 && rng() < 0.48)) {
      const width = big ? 6.85 : 1.92, H = big ? (z < 0 ? 6.35 : 3.8) + rng() * 1.47 : 1.91 + rng();
      part("cliff", x, h + H * 0.41, z, width, H, width * 0.97, 16777215, 0, rng() * tau2);
      if (big) {
        for (let j = 0; j < 12; j++) {
          const a = tau2 * j / 12, r = 2.91 + rng() * 0.48;
          const dx = x + r * cos3(a), dz = z + r * sin3(a);
          part("stone", dx, terrain(dx, dz) + 0.18, dz, 1.52, 0.85 + rng(), 1.38, palette[j % 5], 0.41, a);
          if (j % 3 === 0) brush.cluster(dx, dz, 1.14, false);
        }
        for (let j = 0; j < 18; j++) {
          const a = tau2 * j / 18;
          part(
            "leaf",
            x + cos3(a) * 1.98,
            h + H * 0.856,
            z + sin3(a) * 1.98,
            1.21,
            0.95,
            1.25,
            j % 2 ? 7570490 : 10136390,
            0.24,
            a
          );
        }
        models.fit("grove/71", x, z, 2.89, rng() * tau2, 3.62, h + H * 0.87);
      }
      continue;
    }
    if (land === "salt" && (big || rng() < 0.72)) {
      const m = big ? 3.71 : 1.31;
      for (let i = 0; i < (big ? 22 : 6); i++)
        part(
          "stone",
          x + (rng() - 0.5) * m,
          h,
          z + (rng() - 0.5) * m,
          m * 0.65,
          m * (0.38 + rng() * 0.66),
          m * 0.72,
          16773593,
          0.29 * rng(),
          tau2 * rng(),
          0,
          0.72 + rng() * 0.32
        );
      continue;
    }
    if (l.asset >= 39 && land !== "fir") {
      brush.cluster(x, z, 1.21, true);
      continue;
    }
    const tall = land === "fir";
    const tree = (x2, z2, w) => prop(
      "grove/" + trees[Math.floor(rng() * trees.length)],
      x2,
      z2,
      w,
      tall ? 9.34 : 5.48,
      rng() * tau2,
      0.067
    );
    if (big && land === "farm" && z > 0) {
      for (let i = 0; i < 5; i++) {
        const a = x + i % 3 * 1.48 - 1.5, b = z + Math.floor(i / 3) * 1.44;
        rod(a, 0.68, b, 1.382, 1.456, 1.382, 14193985, PI2 / 2);
        for (const side of sides) rod(a + side * 0.41, 0.68, b, 1.412, 0.05, 1.412, walnut, PI2 / 2);
      }
      prop("market/Stand-Honey", x, z - 1.8, 2.98, 3);
    } else if (big) {
      tree(x, z, tall ? 4.85 : 4.15);
      for (let j = 0; j < (tall ? 5 : 2); j++) {
        const a = j * (tall ? tau2 / 5 : PI2) + 0.31;
        tree(x + cos3(a) * 2.26, z + sin3(a) * 2.26, 2.46 + rng());
      }
    } else tree(x, z, (tall ? 3 : 2.55) + rng() * 1.59);
    brush.cluster(x, z, big ? 1.62 : 0.57, false);
  }
  brush.draw();
  k.mount();
}
function saltworks(k, parent, rng) {
  const { box, part, rod } = k;
  for (let i = 0; i < 3; i++)
    for (let j = 0; j < 3; j++) {
      const x2 = 4.67 + i * 2.55, z2 = -6.49 - j * 2.28 - i * 0.69;
      box(x2, 0.118, z2, 2.51, 0.16, 2.25, 9463878);
      box(x2, 0.206, z2, 2.29, 0.05, 2.02, [6468782, 15909293, 15918785][(i + j) % 3]);
      for (const s of sides)
        for (const t of sides) rod(x2 + s * 1.18, 0.196, z2 + t * 1.03, 0.109, 0.47, 0.109, walnut);
      if ((i + j) % 3 === 2)
        for (let m = 0; m < 68; m++) {
          const r = rng() * 0.85, a = tau2 * rng();
          part(
            "stone",
            x2 + r * sin3(a),
            0.22 + (0.9 - r) * 0.53,
            z2 + r * cos3(a),
            0.34,
            0.42,
            0.37,
            milk,
            0,
            a,
            0,
            0.94 + 0.27 * rng()
          );
        }
    }
  const x = -5.1, z = -7.2;
  for (const s of sides) {
    box(x + s * 0.63, 2.38, z, 0.21, 4.96, 0.2, walnut, s * 0.177);
    for (let j = 0; j < 3; j++) box(x, j + 1, z + s * 0.056, 1.99 - j * 0.26, 0.115, 0.104, oak, s * 0.65);
  }
  box(x, 4.71, z, 0.72, 0.64, 0.75, red);
  const blades = (0, import_casts_inland.kit)(parent);
  blades.part("rim", 0, 0, 0, 2.94, 2.94, 1.67, tar);
  for (let j = 0; j < 12; j++) {
    const a = j * tau2 / 12;
    blades.box(0.816 * cos3(a), 0.816 * sin3(a), 0, 1.262, 0.055, 0.06, iron, a);
    blades.box(1.22 * cos3(a), 1.22 * sin3(a), 0.053, 0.84, 0.33, 0.07, j % 3 ? milk : red, a + 0.11);
  }
  blades.rod(0, 0, 0.14, 0.48, 0.32, 0.48, brass, 0, 0, PI2 / 2);
  blades.mount((m, t) => {
    m.position.set(x, 4.67, z + 0.55);
    m.rotation.z = -t * 0.81 - 0.28 * sin3(t * 0.59);
  });
  for (let j = 0; j < 12; j++) box(-1.76 - 0.36 * j, 0.125, -6, 0.33, 0.128, 1.51, oak);
}
function spillway(k, parent, rng) {
  const { part, box, rod } = k;
  box(0, 0.041, -4.63, 4.49, 0.08, 2.36, 4427401);
  for (const sign of sides) box(sign * 2.26, 0.127, -4.63, 0.18, 0.25, 2.45, walnut);
  box(0, 0.12, -3.42, 4.64, 0.29, 0.169, oak);
  for (let i = 0; i < 13; i++) {
    const u = 1.745 + 0.122 * (i % 4) + 0.038 * rng();
    rod(u, 1.86, -5.045 + 0.129 * Math.floor(i / 4) + rng() * 0.046, 0.078, 3.64, 0.067, i % 3 ? 6864056 : 13890012);
  }
  box(1.91, 3.67, -5.27, 0.75, 0.115, 1.41, walnut);
  for (let j = 0; j < 42; j++) {
    const a = rng() * tau2, r = rng() * 0.5;
    part("stone", 1.85 + r * cos3(a), 0.19, -4.38 + r * sin3(a), 0.26, 0.21, 0.23, 15138797);
  }
  const drops = (0, import_casts_inland.addPart)(
    parent,
    new T6.InstancedMesh(
      new T6.IcosahedronGeometry(0.049, 0),
      new T6.MeshStandardMaterial({ color: 14286838 }),
      62
    )
  );
  const m = new T6.Matrix4();
  drops.userData.tick = (t) => {
    for (let j = 0; j < drops.count; j++) {
      const f = (j * 0.417 + t * 1.18) % 1;
      drops.setMatrixAt(
        j,
        m.makeScale(0.64, 1 + f * 3, 0.68).setPosition(1.91 + sin3(j) * 0.24, 3.72 - 3.58 * f * f, -4.56 - 0.16 * cos3(j) - 0.26 * f)
      );
    }
    drops.instanceMatrix.needsUpdate = true;
  };
  drops.boundingSphere = new T6.Sphere(new T6.Vector3(2, 2, -4.6), 2.6);
  part("glass", -2.39, 2.39, -5.29, 0.29, 0.37, 0.24, brass);
  box(-2.39, 2.62, -5.29, 0.45, 0.092, 0.44, tar);
}
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  T,
  boundary,
  country,
  elevationAt,
  growMeadow,
  heightAt,
  mainland,
  meadowCover,
  plains,
  shore,
  sprig,
  understory
});
