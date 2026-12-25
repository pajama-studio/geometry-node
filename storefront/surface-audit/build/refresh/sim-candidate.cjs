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
  cultivar: () => cultivar,
  district: () => district,
  geometry: () => geometry,
  library: () => library_default
});
module.exports = __toCommonJS(stdin_exports);

// ../../../../../../Documents/pajama-studio/mini-world/web/day.js
var T = __toESM(require("three"), 1);
var night = { value: 0 };
var waterTint = { value: new T.Color(1, 1, 1) };
var lamps = /* @__PURE__ */ new Set();
var smooth = T.MathUtils.smoothstep;
var lampOffsets = {
  "qb/Gaslight": [[0, 2.87, 0]],
  "rail/Street-lamp": [[0, 2.71, 0.66]],
  "market/Twin-lantern": [
    [-0.63, 3.07, 0],
    [0.63, 3.07, 0]
  ],
  "light/H45-Quay-Lamp": [[0, 3.06, 0]],
  "quay/Pier-lantern": [[0, 0.34, 0]]
};
var rgb = (r, g, b) => new T.Color(r, g, b);
var candle = rgb(1, 0.41, 0.135);
var white = rgb(1, 0.774, 0.532);
var moon = rgb(0.32, 0.58, 1);
var twilightWater = rgb(1.38, 0.64, 0.39);
var deepWater = rgb(0.042, 0.117, 0.265);
var blue = rgb(0.28, 0.47, 0.96);
var peach = rgb(1, 0.83, 0.64);
var sky = rgb(0.72, 0.86, 1);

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
var T2 = __toESM(require("three"), 1);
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
var leafyDepth = new T2.MeshDepthMaterial({ depthPacking: T2.RGBADepthPacking, side: T2.DoubleSide });
leafyDepth.onBeforeCompile = (s) => breeze(s);
function petals(parent, roots) {
  if (!roots.length) return null;
  const geom = new T2.IcosahedronGeometry(1, 0);
  const mat = new T2.MeshStandardMaterial({ roughness: 0.85 });
  const m = new T2.InstancedMesh(geom, mat, roots.length * 5);
  m.frustumCulled = false;
  parent.add(m);
  const temp = new T2.Object3D();
  for (let i = 0; i < m.count; i++) m.setColorAt(i, new T2.Color(roots[Math.floor(i / 5)][3]));
  return {
    update(x, z, t) {
      for (let n = 0; n < m.count; n++) {
        const [a, b, h] = roots[Math.floor(n / 5)];
        const phase = (t * (0.122 + 0.014 * (n % 4)) + n * 0.755 + a * 7.23 + b * 0.11) % 1;
        const f = phase < 0 ? phase + 1 : phase;
        const s = Math.min(1, Math.sin(Math.PI * f) * 3.9);
        const dx = a + parent.position.x, dz = b + parent.position.z;
        const q = dx * 0.83 + dz * 0.56;
        const w = 0.5 + 0.5 * Math.sin(0.61 * t - 0.186 * q + 0.59 * Math.sin(0.27 * t + dz * 0.18));
        const r = 3.28 * f + 1.64 * w * f;
        temp.position.set(
          a + r * 0.83 + 0.6 * Math.sin(n * 14 + t * 1.54),
          0.12 + h * (1 - f) + 0.1 * Math.sin(t * 3 + n),
          b + 0.56 * r + 0.57 * Math.sin(t * 1.23 + n)
        );
        temp.rotation.set(n + t * 2.19, n * 16 + t * 1.74, t * 2.84);
        temp.scale.set(0.058 * s, 0.011 * s, 0.032 * s);
        temp.updateMatrix();
        m.setMatrixAt(n, temp.matrix);
      }
      m.instanceMatrix.needsUpdate = true;
    },
    close() {
      geom.dispose();
      mat.dispose();
      m.dispose();
    }
  };
}

// ../../../../../../Documents/pajama-studio/mini-world/web/grow.js
var T3 = __toESM(require("three"), 1);
var V = T3.Vector3;
var up = new V(0, 1, 0);
var tau = Math.PI * 2;
var radial = (a, d, y) => new V(Math.cos(a) * d, y, Math.sin(a) * d);
var tint = (color, k) => color.clone().multiplyScalar(k);
var ivory = new T3.Color(16770988);
var hull = new T3.IcosahedronGeometry(1, 0).attributes.position.array;
var points = [];
var triangles = [];
for (let i = 0; i < hull.length; i += 3) {
  const q = new V().fromArray(hull, i);
  let j = points.findIndex((p) => p.equals(q));
  if (j < 0) j = points.push(q) - 1;
  triangles.push(j);
}
function treeBuffers(meta) {
  let seed = Math.imul(meta.id + 17, 234917) + meta.variant * 137;
  const rand = () => {
    seed = Math.imul(seed, 1664525) + 1013904223 >>> 0;
    return seed / 4294967296;
  };
  const { id, shape, n, base } = meta;
  const h = meta.max[1], r = meta.max[0], start = rand() * tau;
  const birch = [30, 40, 41, 49, 66].includes(id);
  const fir = shape === "fir", pine = shape === "pine", palm = shape === "palm", weep = shape === "weeping";
  const flower = !!meta.accent && shape !== "fruit";
  const bark = new T3.Color(birch ? 15190170 : palm ? 12024143 : pine ? 8735795 : 9459256);
  const leaf = new T3.Color(meta.color), dark = tint(leaf, 0.56), sun = leaf.clone().lerp(ivory, 0.25);
  const accent = new T3.Color(meta.petal), gold = new T3.Color(16761923);
  const pos = [], normal = [], color = [], flex = [], bud = [], ix = [[], [], []];
  let tier = 0;
  function vertex(p, n2, c, light, anchor = null, soft = 1) {
    const i = pos.length / 3;
    pos.push(p.x, p.y, p.z);
    normal.push(n2.x, n2.y, n2.z);
    color.push(c.r * light, c.g * light, c.b * light);
    flex.push(4, Math.min(1, Math.max(0, (tier ? anchor.y : p.y) / h)) ** 2 * soft);
    if (tier) bud.push(p.x - anchor.x, p.y - anchor.y, p.z - anchor.z, tier);
    else bud.push(0, 0, 0, 0);
    return i;
  }
  function stem(a, b, w, e, paint = bark, count = 5, anchor = a) {
    const dir = b.clone().sub(a).normalize(), side = new V(1, 0, 0);
    if (Math.abs(dir.x) > 0.9) side.set(0, 0, 1);
    const axis = side.cross(dir).normalize(), other = dir.clone().cross(axis);
    const k = pos.length / 3;
    for (let j = 0; j < count; j++) {
      const angle = tau * j / count, axisN = axis.clone().multiplyScalar(Math.cos(angle)).addScaledVector(other, Math.sin(angle));
      const v = 0.78 + 0.24 * rand();
      vertex(a.clone().addScaledVector(axisN, w), axisN, paint, v * 0.88, anchor, 0.8);
      vertex(b.clone().addScaledVector(axisN, e), axisN, paint, v * 1.04, anchor, 0.8);
      const u = k + 2 * j, l = k + 2 * ((j + 1) % count);
      ix[tier].push(u, l, u + 1, l, l + 1, u + 1);
    }
  }
  function lump(at, x, y, z, c, rough = 0.16, anchor = at) {
    const k = pos.length / 3;
    for (const a of points) {
      const f = 1 + rough * (rand() - 0.5) * 2;
      const p = new V(a.x * x * f, a.y * y * f, a.z * z * f).add(at);
      const N = new V(a.x / x, a.y / y, a.z / z).normalize();
      vertex(p, N, c, 0.83 + 0.21 * N.y + 0.05 * f, anchor);
    }
    for (const t of triangles) ix[tier].push(k + t);
  }
  function blade(a, b, w, c, normalHint = up, anchor = a, petal = false) {
    const dir = b.clone().sub(a), side = dir.clone().cross(normalHint);
    if (side.lengthSq() < 1e-8) side.set(1, 0, 0);
    side.normalize();
    const N = side.clone().cross(dir).normalize();
    const m = a.clone().lerp(b, 0.51);
    const k = vertex(a, N, c, 0.66, anchor);
    if (petal || tier === 1 && !fir && !palm && !pine) {
      const center = m.clone().addScaledVector(N, w * 0.41);
      const edge = (t, rim, light) => {
        const n2 = N.clone().addScaledVector(side, rim * 0.32).normalize();
        vertex(
          a.clone().lerp(b, t).addScaledVector(side, rim * w),
          n2,
          c,
          light,
          anchor
        );
      };
      edge(0.36, 0.8, 0.86);
      edge(0.69, 1, 0.98);
      edge(0.92, petal ? 0.74 : 0.42, 1.06);
      edge(1, 0, 1.12);
      edge(0.92, petal ? -0.74 : -0.42, 1.04);
      edge(0.69, -1, 0.95);
      edge(0.36, -0.8, 0.83);
      const mid = vertex(center, N, c, 1.13, anchor);
      for (let j = 0; j < 8; j++) ix[tier].push(k + j, k + (j + 1) % 8, mid);
      return;
    }
    vertex(m.clone().addScaledVector(side, w), N, c, 0.9, anchor);
    vertex(b, N, c, 1.14, anchor);
    vertex(m.clone().addScaledVector(side, -w), N, c, 1, anchor);
    vertex(m.addScaledVector(N, w * 0.46), N, c, 1.16, anchor);
    ix[tier].push(k, k + 1, k + 4, k + 1, k + 2, k + 4, k + 2, k + 3, k + 4, k + 3, k, k + 4);
  }
  function flowerAt(a, size, angle) {
    const out = radial(angle, 1, 0.45 + rand() * 0.64).normalize();
    const side = new V().crossVectors(out, up).normalize(), lift = side.clone().cross(out);
    for (let j = 0; j < 5; j++) {
      const u = j * tau / 5 + 0.27;
      const end = a.clone().addScaledVector(side, Math.cos(u) * size).addScaledVector(lift, Math.sin(u) * size).addScaledVector(out, size * 0.33);
      blade(a, end, size * 0.46, j % 2 ? accent : tint(accent, 0.91), out, a, true);
    }
    lump(a.clone().addScaledVector(out, size * 0.28), size * 0.23, size * 0.23, size * 0.23, gold, 0.06, a);
  }
  const bent = shape === "pine" || shape === "umbrella" || palm;
  const tilt = (bent ? 0.235 : fir ? 0.038 : 0.083) * r * (0.76 + 0.12 * (id % 5));
  function spine(t) {
    const lean = tilt * (0.7 * Math.sin(t * 6) + t);
    return radial(start, lean, h * t).add(radial(start + 1.57, tilt * 0.43 * Math.sin(t * 8.6), 0));
  }
  const trunk = Math.min(0.21, r * 0.083) * (birch ? 0.72 : 1), tip = palm ? base : 0.885;
  const joints = palm ? 15 : 7;
  for (let j = 0; j < joints; j++) {
    const t = j / joints;
    const radius = (f) => trunk * (palm ? 1 - 0.36 * f : 1 - 0.845 * f);
    stem(
      spine(t * tip),
      spine((t + 1 / joints) * tip),
      radius(t) * (j ? 1.06 : 1.45),
      radius(t + 1 / joints),
      tint(bark, palm && j % 2 ? 0.8 : 1),
      9
    );
    if (palm) {
      tier = 1;
      stem(
        spine(t * tip),
        spine((t + 0.13 / joints) * tip),
        radius(t) * 1.13,
        radius(t) * 1.1,
        tint(bark, 0.58),
        9
      );
      tier = 0;
    }
  }
  for (let i = 0; i < 6; i++)
    stem(spine(0.076), radial(start + i * tau / 6, trunk * 2.38, 0.012), trunk * 0.62, 0.017, bark, 5);
  if (birch) {
    tier = 1;
    for (let j = 0; j < 19; j++) {
      const f = 0.04 + 0.49 * rand(), q = spine(f), a = rand() * tau;
      q.add(radial(a, trunk * (1 - f), 0));
      lump(q, 0.064, 0.018, 0.055, new T3.Color(8870981), 0.18);
    }
    tier = 0;
  }
  const phase = start + rand() * 0.31;
  for (let i = 0; i < n; i++) {
    const f = i / (n - 1), angle = phase + i * 2.399963 + (rand() - 0.5) * 0.42;
    if (palm) {
      const crown = spine(base);
      const spread = r * (1 - 0.54 * f), dip = h * (0.21 - 0.1 * f);
      const palmPoint = (t) => crown.clone().add(radial(angle, spread * t, dip * (0.54 * Math.sin(t * 3.1) + t * (1.78 * f - 0.81))));
      const shade = leaf.clone().lerp(sun, f * 0.73);
      for (let j = 0; j < 5; j++) {
        const a = palmPoint(j / 5), b = palmPoint((j + 1) / 5);
        const cross = radial(angle + Math.PI / 2, 1, 0);
        const from = pos.length / 3;
        for (const h2 of [j, j + 1]) {
          const pivot = h2 === j ? a : b;
          const width2 = r * (0.018 + 0.094 * Math.sin(h2 * 0.6));
          for (const sign of [-1, 0, 1]) {
            const pt = pivot.clone().addScaledVector(cross, sign * width2);
            pt.y -= Math.abs(sign) * width2 * 0.35;
            vertex(
              pt,
              up.clone().addScaledVector(cross, sign * 0.3).normalize(),
              shade,
              sign ? 0.77 + h2 * 0.045 : 1.07
            );
          }
        }
        for (const k of [from, from + 1]) ix[0].push(k, k + 1, k + 3, k + 1, k + 4, k + 3);
        tier = 1;
        for (const side of [-1, 1]) {
          const v = angle + side * (0.9 - j * 0.09);
          const len = r * (0.25 - 0.032 * j);
          blade(a, b.clone().add(radial(v, len, -0.13)), 0.095, shade);
          tier = 2;
          blade(a.clone().lerp(b, 0.5), b.clone().add(radial(v + 0.09, len * 1.11, -0.15)), 0.065, sun);
          tier = 1;
        }
        tier = 0;
      }
      if (i < 5) lump(crown.clone().add(radial(angle, 0.175, -0.12)), 0.128, 0.165, 0.128, tint(bark, 0.67));
      continue;
    }
    const narrow = shape === "upright";
    const y = base + (0.89 - base) * f + (rand() - 0.5) * 0.047;
    const profile = fir ? 0.635 * (1 - 0.93 * f) : narrow ? 0.49 * (0.58 + 0.42 * Math.sin(f * 3.65)) : pine ? 0.71 * (1 - 0.52 * f) : shape === "umbrella" ? 0.705 * (1 - f ** (1.65 + id % 4 * 0.45)) : 0.58 - 0.51 * f ** (1.25 + id % 5 * 0.39);
    const width = r * profile * (0.9 + 0.19 * rand());
    const origin = spine(Math.max(0.11, y - (fir ? 0.038 : narrow ? 0.22 : 0.183)));
    const end = spine(y).add(radial(angle, width, 0));
    const elbow = origin.clone().lerp(end, 0.57).add(radial(angle + 1.57, 0.065, (fir ? 0.025 : -0.045) * h));
    const branchW = trunk * (0.39 - 0.18 * f);
    stem(origin, elbow, branchW, branchW * 0.68, bark, 5);
    stem(elbow, end, branchW * 0.72, 0.018, bark, 4);
    const size = r * (fir ? 0.4 * (1 - 0.72 * f) : narrow ? 0.51 : pine ? 0.38 : 0.37) * (0.9 + rand() * 0.22);
    const tall = (pine ? 0.061 : fir ? 0.08 : narrow ? 0.115 : 0.092) * h * (0.87 + 0.26 * rand());
    const paint = dark.clone().lerp(leaf, 0.28 + 0.72 * f).multiplyScalar(0.88 + 0.23 * rand());
    if (fir || pine) {
      const heart = elbow.clone().lerp(end, 0.22);
      lump(heart, size * 1.02, tall * (fir ? 1.32 : 0.9), size, paint, 0.2);
      if (fir) lump(spine(y + 0.025), size * 0.83, tall * 1.22, size * 0.78, paint, 0.19);
    }
    for (let j = 0; j < (fir ? 3 : 4); j++) {
      const u = angle + j * 2.39996;
      const c = end.clone().add(radial(u, size * (j ? 0.57 : 0.13), j ? tall * (0.47 * rand() - 0.29) : tall * 0.36));
      const extent = size * (0.68 + rand() * 0.16);
      const col = paint.clone().lerp(j === 0 ? sun : leaf, j === 0 ? 0.48 : 0.26);
      lump(c, extent, tall * 0.86, extent * 0.92, col, 0.225);
      tier = 1;
      if (j === 2) stem(elbow, c, 0.022, 9e-3, bark, 4);
      if (weep && j > 0) {
        let prev = c;
        const length = h * (0.17 + 0.24 * rand());
        for (let q = 1; q <= 6; q++) {
          const t = q / 6;
          const next = c.clone().add(radial(u, size * 0.85 * Math.sin(t * 1.8), -length * t));
          tier = 0;
          blade(prev, next, 0.077, paint, radial(u, 1, 0.15));
          tier = 1;
          for (const side of [-1, 1])
            blade(prev, next.clone().add(radial(u + side, 0.115, -0.109)), 0.046, side === 1 ? leaf : sun);
          prev = next;
        }
      }
      for (let m = 0; m < 9; m++) {
        const az = u + 2.39996 * m, dy = rand() * 1.65 - 0.68;
        const v = radial(az, Math.sqrt(1 - dy * dy), dy);
        const startLeaf = c.clone().add(new V(v.x * extent, v.y * tall * 0.75, v.z * extent).multiplyScalar(0.74));
        const len = Math.min(0.295, extent * 0.74) * (0.75 + rand() * 0.51);
        const target = startLeaf.clone().addScaledVector(v, len);
        target.y += fir ? -0.086 : 0.034;
        const ink = col.clone().lerp(dy < -0.32 ? dark : sun, rand() * 0.6);
        blade(startLeaf, target, len * (fir ? 0.255 : 0.369), ink);
        tier = 2;
        for (const side of [-1, 1]) {
          const p = startLeaf.clone().lerp(target, 0.68);
          const q = p.clone().add(radial(az + side * 0.78, len * 0.61, len * (fir ? -0.24 : 0.34)));
          blade(p, q, len * (fir ? 0.115 : 0.189), side > 0 ? ink : tint(ink, 0.91));
        }
        if (m === 0 && j !== 0 && flower) flowerAt(target, 0.09 + 0.043 * rand(), az);
        if (m === 2 && j !== 0 && shape === "fruit" && rand() < 0.79) {
          const q = target.clone().add(new V(0, -0.112, 0));
          stem(target, q, 0.013, 9e-3, bark, 3);
          lump(q, 0.09, id === 10 ? 0.125 : 0.09, 0.087, accent, 0.08, target);
          blade(target, target.clone().add(radial(az + 0.7, 0.135, 0.04)), 0.046, dark);
        }
        tier = 1;
      }
      tier = 0;
    }
  }
  const Index = pos.length / 3 < 65536 ? Uint16Array : Uint32Array;
  const index = new Index(ix[0].length + ix[1].length + ix[2].length);
  index.set(ix[0]);
  index.set(ix[1], ix[0].length);
  index.set(ix[2], ix[0].length + ix[1].length);
  return {
    pos: new Float32Array(pos),
    normal: new Float32Array(normal),
    color: new Float32Array(color),
    flex: new Float32Array(flex),
    bud: new Float32Array(bud),
    index,
    ranges: new Uint32Array([ix[0].length, ix[0].length + ix[1].length])
  };
}

// ../../../../../../Documents/pajama-studio/mini-world/web/trees.js
var T4 = __toESM(require("three"), 1);

// ../../../../../../Documents/pajama-studio/mini-world/web/arboretum.js
var rows = {
  blossom: [
    ["\u67D3\u4E95\u6A31", 3.62, 3.08, 14, 0.48, 16755886, 16773085],
    ["\u516B\u91CD\u6A31", 3.98, 3.36, 17, 0.43, 15959958, 16766147],
    ["\u767D\u6885", 3.1, 2.68, 11, 0.54, 13159587, 16774863],
    ["\u7EA2\u6885", 3.32, 2.56, 12, 0.51, 13917798, 16759455],
    ["\u7389\u5170", 4.25, 2.59, 14, 0.39, 9743970, 16771541],
    ["\u6843\u82B1", 3.12, 3.1, 12, 0.43, 15633547, 16765124],
    ["\u6D77\u68E0", 3.8, 2.89, 15, 0.56, 12168053, 16751523],
    ["\u674F\u82B1", 3.48, 3.06, 13, 0.49, 16300704, 16772558],
    ["\u7D2B\u8587", 4.6, 3.25, 15, 0.47, 10068558, 15628704],
    ["\u84DD\u82B1\u6979", 5.26, 4.7, 18, 0.56, 10064067, 14537716]
  ],
  fruit: [
    ["\u9999\u68A8", 3.13, 2.64, 13, 0.48, 9481798, 16764504],
    ["\u91D1\u6A58", 3.3, 2.8, 14, 0.38, 5408337, 16748592],
    ["\u7EA2\u82F9\u679C", 3.74, 3.25, 15, 0.48, 8431430, 14958898],
    ["\u9752\u82F9\u679C", 3.52, 3.1, 13, 0.42, 5605719, 12835420],
    ["\u67E0\u6AAC", 3.21, 2.76, 14, 0.39, 6328902, 16768330],
    ["\u6787\u6777", 4.26, 3.13, 16, 0.47, 4817500, 16757572],
    ["\u674E\u5B50", 3.9, 3.26, 12, 0.5, 8562245, 6900060],
    ["\u79CB\u67FF", 3.85, 3.47, 12, 0.55, 11310144, 16084518],
    ["\u82B1\u6978", 5.93, 4.21, 18, 0.46, 8759370, 16079427],
    ["\u77F3\u69B4", 3.06, 2.42, 12, 0.33, 7639618, 14177085]
  ],
  broad: [
    ["\u83E9\u63D0", 5.52, 3.21, 17, 0.55, 8758859],
    ["\u82F1\u56FD\u680E", 6.32, 5.47, 20, 0.52, 7902275],
    ["\u6989\u6728", 5.9, 4.07, 19, 0.41, 7773266],
    ["\u6986\u6811", 5.42, 4.22, 15, 0.55, 6590541],
    ["\u60AC\u94C3\u6728", 6.32, 5.11, 19, 0.54, 9478477],
    ["\u6817\u6811", 5.93, 4.63, 16, 0.39, 8496467],
    ["\u6734\u6811", 5.7, 4.74, 14, 0.41, 8561735],
    ["\u6934\u6811", 6.17, 4.1, 17, 0.44, 7574858],
    ["\u9999\u6A1F", 5.79, 4.73, 19, 0.46, 5540185],
    ["\u767D\u8721", 5.86, 3.98, 17, 0.52, 10070615]
  ],
  autumn: [
    ["\u91D1\u6866", 4.12, 2.23, 14, 0.41, 16297021],
    ["\u7CD6\u67AB", 4.94, 3.76, 15, 0.43, 14705966],
    ["\u9E21\u722A\u69ED", 3.72, 3.81, 15, 0.47, 12866103],
    ["\u94F6\u674F", 5.83, 3.14, 18, 0.34, 15123781],
    ["\u9EC4\u680C", 3.89, 3.12, 11, 0.4, 13928009],
    ["\u5C71\u6BDB\u6989", 5.15, 3.74, 16, 0.38, 12747841],
    ["\u4E4C\u6855", 4.65, 3.51, 15, 0.51, 12145725],
    ["\u67AB\u9999", 5.56, 3.25, 18, 0.45, 15434563],
    ["\u91D1\u53F6\u6986", 4.88, 3.36, 16, 0.56, 13677630],
    ["\u94DC\u53F6\u674E", 3.91, 2.94, 12, 0.47, 11033680]
  ],
  upright: [
    ["\u767D\u6866", 6.61, 3.27, 15, 0.32, 11190353],
    ["\u94F6\u767D\u6768", 7.09, 3.11, 17, 0.39, 10597745],
    ["\u9752\u6768", 6.35, 2.49, 15, 0.29, 8104024],
    ["\u5854\u67CF", 7.45, 2.32, 19, 0.19, 4685136],
    ["\u610F\u5927\u5229\u67CF", 7.85, 1.69, 18, 0.16, 3765344],
    ["\u7BAD\u5F62\u6768", 7.12, 1.85, 16, 0.28, 9480769],
    ["\u6B27\u6D32\u5C71\u6768", 6.33, 2.98, 16, 0.4, 12237386],
    ["\u94C5\u7B14\u67CF", 6.92, 1.45, 17, 0.23, 4089940],
    ["\u8D64\u6768", 5.92, 2.71, 14, 0.36, 7512422],
    ["\u767D\u76AE\u6866", 6.86, 2.82, 14, 0.42, 14857563]
  ],
  fir: [
    ["\u4E91\u6749", 7.7, 4.1, 24, 0.2, 3700841],
    ["\u84DD\u6749", 6.89, 3.54, 23, 0.17, 5409161],
    ["\u51B7\u6749", 7.74, 3.21, 25, 0.14, 3961186],
    ["\u96EA\u677E", 6.93, 4.68, 22, 0.27, 3767137],
    ["\u94C1\u6749", 7.23, 3.74, 25, 0.23, 5602645],
    ["\u7EA2\u6749", 8.63, 3.68, 27, 0.22, 3567710],
    ["\u843D\u53F6\u677E", 6.9, 3.04, 19, 0.25, 11966781],
    ["\u6C34\u6749", 7.85, 3.66, 24, 0.28, 8165711],
    ["\u67F3\u6749", 7.12, 3.29, 22, 0.19, 5936227],
    ["\u82B1\u65D7\u677E", 7.52, 4.2, 20, 0.31, 5142615]
  ],
  weeping: [
    ["\u5782\u67F3", 5.54, 4.74, 13, 0.54, 10138964],
    ["\u91D1\u4E1D\u67F3", 4.94, 4.01, 11, 0.49, 12826441],
    ["\u9F99\u722A\u67F3", 5.42, 4.16, 13, 0.52, 7511383],
    ["\u5782\u679D\u6A31", 4.34, 3.7, 12, 0.5, 15701915, 16768466],
    ["\u5782\u679D\u6885", 3.65, 3.33, 10, 0.5, 12419163, 16756120],
    ["\u94F6\u67F3", 4.72, 3.94, 11, 0.55, 9681031],
    ["\u5782\u679D\u6866", 5.72, 3.46, 14, 0.44, 10073160],
    ["\u9F99\u722A\u69D0", 4.51, 4.38, 13, 0.57, 7447899],
    ["\u5782\u6986", 4.21, 3.86, 12, 0.52, 9614941],
    ["\u5782\u679D\u5C71\u6BDB\u6989", 5.41, 3.99, 14, 0.45, 12748616]
  ],
  pine: [
    ["\u6D77\u5CB8\u677E", 5.62, 4.42, 12, 0.49, 4421207],
    ["\u8D64\u677E", 5.88, 4.11, 14, 0.55, 5410901],
    ["\u9ED1\u677E", 4.81, 4.02, 11, 0.44, 3434324],
    ["\u4F1E\u677E", 5.04, 4.61, 12, 0.68, 5473354],
    ["\u7F57\u6C49\u677E", 4.43, 3.11, 13, 0.36, 4093009],
    ["\u5043\u677E", 3.3, 3.92, 9, 0.4, 4814163],
    ["\u9EC4\u5C71\u677E", 5.09, 4.52, 10, 0.54, 5146447],
    ["\u523A\u67CF", 3.91, 2.92, 12, 0.3, 5278077],
    ["\u6CB9\u677E", 5.34, 3.69, 13, 0.53, 5731904],
    ["\u9A6C\u5C3E\u677E", 5.81, 4.02, 15, 0.44, 5278809]
  ],
  palm: [
    ["\u6930\u5B50\u6811", 6.54, 4.61, 14, 0.77, 6854729],
    ["\u84B2\u8475", 4.78, 3.91, 17, 0.73, 7445070],
    ["\u6D77\u67A3", 6.16, 4.28, 19, 0.71, 6853997],
    ["\u68D5\u6988", 5.16, 3.78, 15, 0.68, 6721602],
    ["\u69DF\u6994", 6.87, 3.76, 12, 0.82, 7381074],
    ["\u7687\u540E\u8475", 6.42, 4.48, 15, 0.76, 6460758],
    ["\u84DD\u68D5", 4.16, 3.47, 16, 0.66, 6921618],
    ["\u8896\u73CD\u6930\u5B50", 3.44, 3.46, 12, 0.63, 8627783],
    ["\u5927\u738B\u6930", 7.21, 4.92, 18, 0.8, 6329416],
    ["\u7CD6\u68D5", 5.93, 4.85, 15, 0.72, 5602622]
  ],
  umbrella: [
    ["\u5408\u6B22", 4.97, 4.64, 13, 0.61, 9483349, 16028802],
    ["\u91D1\u5408\u6B22", 4.87, 4.91, 14, 0.63, 7444804, 16764740],
    ["\u51E4\u51F0\u6728", 5.36, 5.23, 14, 0.56, 8890185, 15954243],
    ["\u6728\u68C9", 5.83, 4.73, 12, 0.57, 8824912, 15762502],
    ["\u9EC4\u82B1\u98CE\u94C3\u6728", 4.56, 4.44, 13, 0.58, 15383621, 16767846],
    ["\u706B\u7130\u6728", 5.39, 4.37, 14, 0.49, 5867350, 16219466],
    ["\u6D0B\u7D2B\u8346", 4.63, 4.58, 13, 0.56, 7775313, 15044773],
    ["\u9E21\u86CB\u82B1", 3.49, 3.79, 10, 0.52, 5542494, 16772543],
    ["\u523A\u69D0", 5.61, 4.7, 15, 0.59, 8889171, 16772553],
    ["\u6995\u6811", 5.19, 5.45, 18, 0.48, 6460245]
  ]
};
var atlas = Object.entries(rows).flatMap(
  ([shape, types]) => types.map(([name, h, d, n, base, color, accent]) => ({ shape, name, h, d, n, base, color, accent }))
);
var familiar = {
  "garden/Pink-Cherry": [0, 1, 0],
  "garden/Gold-Birch": [30, 33, 30],
  "qb/Linden": [20, 27, 23],
  "lake/Pear-Tree": [10, 12, 13],
  "lake/Silver-Birch": [40, 41, 49],
  "rail/Shade-tree": [18, 25, 26],
  d19: [11, 14, 15],
  d25: [10, 12, 13],
  "light/H26-Spruce-Large": [50, 51, 52, 53, 54, 55, 57, 58, 59],
  "light/H29-Cypress-Large": [43, 44, 47, 45],
  "light/H32-Rowan-Large": [18, 28, 20, 42, 46, 48, 71, 72]
};
function cultivar(name, x, z) {
  const seed = (Math.imul(Math.floor(x * 317), 73856093) ^ Math.imul(Math.floor(z * 617), 19349663)) >>> 0;
  const options = familiar[name];
  const id = name.startsWith("grove/") ? Number(name.slice(6)) : options?.[seed % options.length];
  if (!atlas[id]) return;
  const spec = atlas[id], variant = (seed >>> 10) % 2;
  const height = spec.h * (variant ? 1.027 : 0.973);
  return {
    ...spec,
    id,
    variant,
    file: "tree/" + id + "/" + variant,
    type: spec.shape,
    flex: true,
    min: [-spec.d / 2, 0, -spec.d / 2],
    max: [spec.d / 2, height, spec.d / 2],
    petal: spec.accent || spec.color
  };
}

// ../../../../../../Documents/pajama-studio/mini-world/web/trees.js
var eye = { value: new T4.Vector3() };
function treeShader(s) {
  breeze(s);
  if (s.fragmentShader.includes("#include <color_fragment>")) {
    s.vertexShader = "varying vec3 grainPos;\n" + s.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\ngrainPos=position;");
    s.fragmentShader = "varying vec3 grainPos;\n" + s.fragmentShader.replace(
      "#include <color_fragment>",
      `
      #include <color_fragment>
      vec3 q=grainPos*54.;
      float band=1.-smoothstep(.45,1.6,length(fwidth(q)));
      vec3 cell=fract(floor(q)*vec3(.1031,.103,.0973));
      cell+=dot(cell,cell.yzx+33.33);
      diffuseColor.rgb*=1.+.135*band*(fract((cell.x+cell.y)*cell.z)-.5);
    `
    );
  }
  s.uniforms.groveEye = eye;
  s.vertexShader = "uniform vec3 groveEye;attribute vec4 bud;\n" + s.vertexShader.replace(
    "#include <begin_vertex>",
    `
 #include <begin_vertex>
 float d=distance(groveEye.xy,modelMatrix[3].xz)*groveEye.z;
 float endAt=bud.w>1.5?13.:25.;
 float remove=smoothstep(endAt-8.,endAt,d);
 if(bud.w>0.) transformed-=bud.xyz*remove;
 `
  );
}
var treeDepth = new T4.MeshDepthMaterial({ depthPacking: T4.RGBADepthPacking, side: T4.DoubleSide });
treeDepth.onBeforeCompile = treeShader;
function treeRange(x, z, span) {
  const k = T4.MathUtils.clamp(span / 17, 0.64, 1.65);
  eye.value.set(x, z, k);
  return k;
}
function assembleTree({ pos, normal, color, flex, bud, index, ranges }) {
  const mesh = new T4.BufferGeometry();
  for (const [k, data, width] of [
    ["position", pos, 3],
    ["normal", normal, 3],
    ["color", color, 3],
    ["flex", flex, 2],
    ["bud", bud, 4]
  ])
    mesh.setAttribute(k, new T4.BufferAttribute(data, width));
  mesh.setIndex(new T4.BufferAttribute(index, 1));
  mesh.computeBoundingSphere();
  function level(count) {
    const g = new T4.BufferGeometry();
    for (const [key, attr] of Object.entries(mesh.attributes)) g.setAttribute(key, attr);
    g.setIndex(mesh.index);
    g.setDrawRange(0, count);
    g.boundingSphere = mesh.boundingSphere;
    return g;
  }
  return { near: mesh, mid: level(ranges[1]), far: level(ranges[0]) };
}

// <stdin>
var T5 = __toESM(require("three"));

// ../../../../../../Documents/pajama-studio/mini-world/node_modules/meshoptimizer/meshopt_decoder.mjs
var MeshoptDecoder = (function() {
  var wasm_base = "b9H79Tebbbe8Fv9Gbb9Gvuuuuueu9Giuuub9Geueu9Giuuueuixkbeeeddddillviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbeY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVbdE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbiL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtblK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WboY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbrl79IV9Rbwq:VZkdbk:XYi5ud9:du8Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxcj;abad9Uc;WFbGcjdadca0EhmaialfgPar9Rgoadfhsavaoadz:jjjjbgzceVhHcbhOdndninaeaO9nmeaPax9RaD6mdamaeaO9RaOamfgoae6EgAcsfglc9WGhCabaOad2fhXaAcethQaxaDfhiaOaeaoaeao6E9RhLalcl4cifcd4hKazcj;cbfaAfhYcbh8AazcjdfhEaHh3incbh5dnawTmbaxa8Acd4fRbbh5kcbh8Eazcj;cbfhqinaih8Fdndndndna5a8Ecet4ciGgoc9:fPdebdkaPa8F9RaA6mrazcj;cbfa8EaA2fa8FaAz:jjjjb8Aa8FaAfhixdkazcj;cbfa8EaA2fcbaAz:kjjjb8Aa8FhixekaPa8F9RaK6mva8FaKfhidnaCTmbaPai9RcK6mbaocdtc:q:G:cjbfcj:G:cjbawEhaczhrcbhlinargoc9Wfghaqfhrdndndndndndnaaa8Fahco4fRbbalcoG4ciGcdtfydbPDbedvivvvlvkar9cb83bwar9cb83bbxlkarcbaiRbdai8Xbb9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbaqaofgrcGfcbaicdfa8J9c8N1:NfghRbbag9cjjjjjw:dg8J9qE86bbarcVfcbaha8J9c8M1:NfghRbbag9cjjjjjl:dg8J9qE86bbarc7fcbaha8J9c8L1:NfghRbbag9cjjjjjd:dg8J9qE86bbarctfcbaha8J9c8K1:NfghRbbag9cjjjjje:dg8J9qE86bbarc91fcbaha8J9c8J1:NfghRbbag9cjjjj;ab:dg8J9qE86bbarc4fcbaha8J9cg1:NfghRbbag9cjjjja:dg8J9qE86bbarc93fcbaha8J9ch1:NfghRbbag9cjjjjz:dgg9qE86bbarc94fcbahag9ca1:NfghRbbai8Xbe9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbarc95fcbaha8J9c8N1:NfgiRbbag9cjjjjjw:dg8J9qE86bbarc96fcbaia8J9c8M1:NfgiRbbag9cjjjjjl:dg8J9qE86bbarc97fcbaia8J9c8L1:NfgiRbbag9cjjjjjd:dg8J9qE86bbarc98fcbaia8J9c8K1:NfgiRbbag9cjjjjje:dg8J9qE86bbarc99fcbaia8J9c8J1:NfgiRbbag9cjjjj;ab:dg8J9qE86bbarc9:fcbaia8J9cg1:NfgiRbbag9cjjjja:dg8J9qE86bbarcufcbaia8J9ch1:NfgiRbbag9cjjjjz:dgg9qE86bbaiag9ca1:NfhixikaraiRblaiRbbghco4g8Ka8KciSg8KE86bbaqaofgrcGfaiclfa8Kfg8KRbbahcl4ciGg8La8LciSg8LE86bbarcVfa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc7fa8Ka8Lfg8KRbbahciGghahciSghE86bbarctfa8Kahfg8KRbbaiRbeghco4g8La8LciSg8LE86bbarc91fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc4fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc93fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc94fa8Kahfg8KRbbaiRbdghco4g8La8LciSg8LE86bbarc95fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc96fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc97fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc98fa8KahfghRbbaiRbigico4g8Ka8KciSg8KE86bbarc99faha8KfghRbbaicl4ciGg8Ka8KciSg8KE86bbarc9:faha8KfghRbbaicd4ciGg8Ka8KciSg8KE86bbarcufaha8KfgrRbbaiciGgiaiciSgiE86bbaraifhixdkaraiRbwaiRbbghcl4g8Ka8KcsSg8KE86bbaqaofgrcGfaicwfa8Kfg8KRbbahcsGghahcsSghE86bbarcVfa8KahfghRbbaiRbeg8Kcl4g8La8LcsSg8LE86bbarc7faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarctfaha8KfghRbbaiRbdg8Kcl4g8La8LcsSg8LE86bbarc91faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc4faha8KfghRbbaiRbig8Kcl4g8La8LcsSg8LE86bbarc93faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc94faha8KfghRbbaiRblg8Kcl4g8La8LcsSg8LE86bbarc95faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc96faha8KfghRbbaiRbvg8Kcl4g8La8LcsSg8LE86bbarc97faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc98faha8KfghRbbaiRbog8Kcl4g8La8LcsSg8LE86bbarc99faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc9:faha8KfghRbbaiRbrgicl4g8Ka8KcsSg8KE86bbarcufaha8KfgrRbbaicsGgiaicsSgiE86bbaraifhixekarai8Pbw83bwarai8Pbb83bbaiczfhikdnaoaC9pmbalcdfhlaoczfhraPai9RcL0mekkaoaC6moaimexokaCmva8FTmvkaqaAfhqa8Ecefg8Ecl9hmbkdndndndnawTmbasa8Acd4fRbbgociGPlbedrbkaATmdaza8Afh8Fazcj;cbfhhcbh8EaEhaina8FRbbhraahocbhlinaoahalfRbbgqce4cbaqceG9R7arfgr86bbaoadfhoaAalcefgl9hmbkaacefhaa8Fcefh8FahaAfhha8Ecefg8Ecl9hmbxikkaATmeaza8Afhaazcj;cbfhhcbhoceh8EaYh8FinaEaofhlaa8Vbbhrcbhoinala8FaofRbbcwtahaofRbbgqVc;:FiGce4cbaqceG9R7arfgr87bbaladfhlaLaocefgofmbka8FaQfh8FcdhoaacdfhaahaQfhha8EceGhlcbh8EalmbxdkkaATmbaocl4h8Eaza8AfRbbhqcwhoa3hlinalRbbaotaqVhqalcefhlaocwfgoca9hmbkcbhhaEh8FaYhainazcj;cbfahfRbbhrcwhoaahlinalRbbaotarVhralaAfhlaocwfgoca9hmbkara8E94aq7hqcbhoa8Fhlinalaqao486bbalcefhlaocwfgoca9hmbka8Fadfh8FaacefhaahcefghaA9hmbkkaEclfhEa3clfh3a8Aclfg8Aad6mbkaXazcjdfaAad2z:jjjjb8AazazcjdfaAcufad2fadz:jjjjb8AaAaOfhOaihxaimbkc9:hoxdkcbc99aPax9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaok:ysezu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgDce0mbavc;abfcFecjez:kjjjb8Aav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhqaicefgwarfhldnaeTmbcmcsaDceSEhkcbhxcbhmcbhrcbhicbhoindnalaq9nmbc9:hoxikdndnawRbbgDc;Ve0mbavc;abfaoaDcu7gPcl4fcsGcitfgsydlhzasydbhHdndnaDcsGgsak9pmbavaiaPfcsGcdtfydbaxasEhDaxasTgOfhxxekdndnascsSmbcehOasc987asamffcefhDxekalcefhDal8SbbgscFeGhPdndnascu9mmbaDhlxekalcvfhlaPcFbGhPcrhsdninaD8SbbgOcFbGastaPVhPaOcu9kmeaDcefhDascrfgsc8J9hmbxdkkaDcefhlkcehOaPce4cbaPceG9R7amfhDkaDhmkavc;abfaocitfgsaDBdbasazBdlavaicdtfaDBdbavc;abfaocefcsGcitfgsaHBdbasaDBdlaocdfhoaOaifhidnadcd9hmbabarcetfgsaH87ebasclfaD87ebascdfaz87ebxdkabarcdtfgsaHBdbascwfaDBdbasclfazBdbxekdnaDcpe0mbavaiaqaDcsGfRbbgscl4gP9RcsGcdtfydbaxcefgOaPEhDavaias9RcsGcdtfydbaOaPTgzfgOascsGgPEhsaPThPdndnadcd9hmbabarcetfgHax87ebaHclfas87ebaHcdfaD87ebxekabarcdtfgHaxBdbaHcwfasBdbaHclfaDBdbkavaicdtfaxBdbavc;abfaocitfgHaDBdbaHaxBdlavaicefgicsGcdtfaDBdbavc;abfaocefcsGcitfgHasBdbaHaDBdlavaiazfgicsGcdtfasBdbavc;abfaocdfcsGcitfgDaxBdbaDasBdlaocifhoaiaPfhiaOaPfhxxekaxcbalRbbgsEgHaDc;:eSgDfhOascsGhAdndnascl4gCmbaOcefhzxekaOhzavaiaC9RcsGcdtfydbhOkdndnaAmbazcefhxxekazhxavaias9RcsGcdtfydbhzkdndnaDTmbalcefhDxekalcdfhDal8SbegPcFeGhsdnaPcu9kmbalcofhHascFbGhscrhldninaD8SbbgPcFbGaltasVhsaPcu9kmeaDcefhDalcrfglc8J9hmbkaHhDxekaDcefhDkasce4cbasceG9R7amfgmhHkdndnaCcsSmbaDhsxekaDcefhsaD8SbbglcFeGhPdnalcu9kmbaDcvfhOaPcFbGhPcrhldninas8SbbgDcFbGaltaPVhPaDcu9kmeascefhsalcrfglc8J9hmbkaOhsxekascefhskaPce4cbaPceG9R7amfgmhOkdndnaAcsSmbashlxekascefhlas8SbbgDcFeGhPdnaDcu9kmbascvfhzaPcFbGhPcrhDdninal8SbbgscFbGaDtaPVhPascu9kmealcefhlaDcrfgDc8J9hmbkazhlxekalcefhlkaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabarcetfgDaH87ebaDclfaz87ebaDcdfaO87ebxekabarcdtfgDaHBdbaDcwfazBdbaDclfaOBdbkavc;abfaocitfgDaOBdbaDaHBdlavaicdtfaHBdbavc;abfaocefcsGcitfgDazBdbaDaOBdlavaicefgicsGcdtfaOBdbavc;abfaocdfcsGcitfgDaHBdbaDazBdlavaiaCTaCcsSVfgicsGcdtfazBdbaiaATaAcsSVfhiaocifhokawcefhwaocsGhoaicsGhiarcifgrae6mbkkcbc99alaqSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:Lvoeue99dud99eud99dndnadcl9hmbaeTmeindndnabcdfgd8Sbb:Yab8Sbbgi:Ygl:l:tabcefgv8Sbbgo:Ygr:l:tgwJbb;:9cawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai86bbdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad86bbdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad86bbabclfhbaecufgembxdkkaeTmbindndnabclfgd8Ueb:Yab8Uebgi:Ygl:l:tabcdfgv8Uebgo:Ygr:l:tgwJb;:FSawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai87ebdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad87ebdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad87ebabcwfhbaecufgembkkk:4ioiue99dud99dud99dnaeTmbcbhiabhlindndnal8Uebgv:YgoJ:ji:1Salcof8UebgrciVgw:Y:vgDNJbbbZJbbb:;avcu9kEMgq:lJbbb9p9DTmbaq:Ohkxekcjjjj94hkkalclf8Uebhvalcdf8UebhxalarcefciGcetfak87ebdndnax:YgqaDNJbbbZJbbb:;axcu9kEMgm:lJbbb9p9DTmbam:Ohxxekcjjjj94hxkabaiarciGgkfcd7cetfax87ebdndnav:YgmaDNJbbbZJbbb:;avcu9kEMgP:lJbbb9p9DTmbaP:Ohvxekcjjjj94hvkalarcufciGcetfav87ebdndnawaw2:ZgPaPMaoaoN:taqaqN:tamamN:tgoJbbbbaoJbbbb9GE:raDNJbbbZMgD:lJbbb9p9DTmbaD:Ohrxekcjjjj94hrkalakcetfar87ebalcwfhlaiclfhiaecufgembkkk9mbdnadcd4ae2gdTmbinababydbgecwtcw91:Yaece91cjjj98Gcjjj;8if::NUdbabclfhbadcufgdmbkkk:Tvirud99eudndnadcl9hmbaeTmeindndnabRbbgiabcefgl8Sbbgvabcdfgo8Sbbgrf9R:YJbbuJabcifgwRbbgdce4adVgDcd4aDVgDcl4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax86bbdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao86bbdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai86bbdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad86bbabclfhbaecufgembxdkkaeTmbindndnab8Vebgiabcdfgl8Uebgvabclfgo8Uebgrf9R:YJbFu9habcofgw8Vebgdce4adVgDcd4aDVgDcl4aDVgDcw4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax87ebdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao87ebdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai87ebdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad87ebabcwfhbaecufgembkkk9teiucbcbyd:K:G:cjbgeabcifc98GfgbBd:K:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabkk83dbcj:Gdk8Kbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbc:K:Gdkl8W:qbb";
  var wasm_simd = "b9H79TebbbeKl9Gbb9Gvuuuuueu9Giuuub9Geueuixkbbebeeddddilve9Weeeviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbdY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVblE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtboK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbrL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WbwY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbDl79IV9Rbqq:W9Dklbzik94evu8Jjjjjbcz9Rhbcbheincbhdcbhiinabcwfadfaicjuaead4ceGglE86bbaialfhiadcefgdcw9hmbkaeai86b:q:W:cjbaecitab8Piw83i:q:G:cjbaecefgecjd9hmbkk:JBl8Aud97dur978Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaialfgxar9RhodnadTgmmbavaoad;8qbbkaicefhPcj;abad9Uc;WFbGcjdadca0EhsdndndnadTmbaoadfhzcbhHinaeaH9nmdaxaP9RaD6miabaHad2fhOaPaDfhAasaeaH9RaHasfae6EgCcsfgocl4cifcd4hXavcj;cbfaoc9WGgQcetfhLavcj;cbfaQci2fhKavcj;cbfaQfhYcbh8Aaoc;ab6hEincbh3dnawTmbaPa8Acd4fRbbh3kcbh5avcj;cbfh8Eindndndndna3a5cet4ciGgoc9:fPdebdkaxaA9RaQ6mwdnaQTmbavcj;cbfa5aQ2faAaQ;8qbbkaAaCfhAxdkaQTmeavcj;cbfa5aQ2fcbaQ;8kbxekaxaA9RaX6moaoclVcbawEhraAaXfhocbhidnaEmbaxao9Rc;Gb6mbcbhlina8EalfhidndndndndndnaAalco4fRbbgqciGarfPDbedibledibkaipxbbbbbbbbbbbbbbbbpklbxlkaiaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaiaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaiaopbbbpklbaoczfhoxekaiaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqcd4ciGarfPDbedibledibkaiczfpxbbbbbbbbbbbbbbbbpklbxlkaiczfaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaiczfaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaiczfaopbbbpklbaoczfhoxekaiczfaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqcl4ciGarfPDbedibledibkaicafpxbbbbbbbbbbbbbbbbpklbxlkaicafaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaicafaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaicafaopbbbpklbaoczfhoxekaicafaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqco4arfPDbedibledibkaic8Wfpxbbbbbbbbbbbbbbbbpklbxlkaic8Wfaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbaiaoclffaqRb:q:W:cjbfhoxikaic8Wfaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbaiaocwffaqRb:q:W:cjbfhoxdkaic8Wfaopbbbpklbaoczfhoxekaic8WfaopbbdaoRbbgicitpbi:q:G:cjbaiRb:q:W:cjbgipsaoRbegqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbaiaocdffaqRb:q:W:cjbfhokalc;abfhialcjefaQ0meaihlaxao9Rc;Fb0mbkkdnaiaQ9pmbaici4hlinaxao9RcK6mwa8EaifhqdndndndndndnaAaico4fRbbalcoG4ciGarfPDbedibledibkaqpxbbbbbbbbbbbbbbbbpkbbxlkaqaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spkbbahaoclffagRb:q:W:cjbfhoxikaqaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spkbbahaocwffagRb:q:W:cjbfhoxdkaqaopbbbpkbbaoczfhoxekaqaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpkbbahaocdffagRb:q:W:cjbfhokalcdfhlaiczfgiaQ6mbkkaohAaoTmoka8EaQfh8Ea5cefg5cl9hmbkdndndndnawTmbaza8Acd4fRbbglciGPlbedwbkaQTmdavcjdfa8Afhlava8Afpbdbh8Jcbhoinalavcj;cbfaofpblbg8KaYaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaLaofpblbg8NaKaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLg8Fcep9Ta8Fpxeeeeeeeeeeeeeeeegap9op9Hp9rg8Fa8Jp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ma8PpmwDKYqk8AExm35Ps8E8Fg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ka8LpmwDKYqk8AExm35Ps8E8Fg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ugap9Abbbaladfglaaa8Fa8Fpmlvorlvorlvorlvorp9Ugap9Abbbaladfglaaa8Fa8FpmwDqkwDqkwDqkwDqkp9Ugap9Abbbaladfglaaa8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9AbbbaladfhlaoczfgoaQ6mbxikkaQTmeavcjdfa8Afhlava8Afpbdbh8Jcbhoinalavcj;cbfaofpblbg8KaYaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaLaofpblbg8NaKaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLg8Fcep:nea8Fpxebebebebebebebebgap9op:bep9rg8Fa8Jp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ma8PpmwDKYqk8AExm35Ps8E8Fg8Fcep:nea8Faap9op:bep9rg8Fp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLg8Fcep:nea8Faap9op:bep9rg8Fp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ka8LpmwDKYqk8AExm35Ps8E8Fg8Fcep:nea8Faap9op:bep9rg8Fp:oegap9Abbbaladfglaaa8Fa8Fpmlvorlvorlvorlvorp:oegap9Abbbaladfglaaa8Fa8FpmwDqkwDqkwDqkwDqkp:oegap9Abbbaladfglaaa8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9AbbbaladfhlaoczfgoaQ6mbxdkkaQTmbcbhocbalcl4gl9Rc8FGhiavcjdfa8Afhrava8Afpbdbhainaravcj;cbfaofpblbg8JaYaofpblbg8KpmbzeHdOiAlCvXoQrLg8LaLaofpblbg8MaKaofpblbg8NpmbzeHdOiAlCvXoQrLgypmbezHdiOAlvCXorQLg8Faip:Rea8Falp:Tep9qg8Faap9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8LaypmwDKYqk8AExm35Ps8E8Fg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8Ja8KpmwKDYq8AkEx3m5P8Es8Fg8Ja8Ma8NpmwKDYq8AkEx3m5P8Es8Fg8KpmbezHdiOAlvCXorQLg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8Ja8KpmwDKYqk8AExm35Ps8E8Fg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9AbbbaradfhraoczfgoaQ6mbkka8Aclfg8Aad6mbkdnaCad2goTmbaOavcjdfao;8qbbkdnammbavavcjdfaCcufad2fad;8qbbkaCaHfhHc9:hoaAhPaAmbxlkkaeTmbaDalfhrcbhocuhlinaralaD9RglfaD6mdasaeao9Raoasfae6Eaofgoae6mbkaial9RhPkcbc99axaP9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaokwbz:bjjjbkNsezu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgDce0mbavc;abfcFecje;8kbav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhqaicefgwarfhldnaeTmbcmcsaDceSEhkcbhxcbhmcbhrcbhicbhoindnalaq9nmbc9:hoxikdndnawRbbgDc;Ve0mbavc;abfaoaDcu7gPcl4fcsGcitfgsydlhzasydbhHdndnaDcsGgsak9pmbavaiaPfcsGcdtfydbaxasEhDaxasTgOfhxxekdndnascsSmbcehOasc987asamffcefhDxekalcefhDal8SbbgscFeGhPdndnascu9mmbaDhlxekalcvfhlaPcFbGhPcrhsdninaD8SbbgOcFbGastaPVhPaOcu9kmeaDcefhDascrfgsc8J9hmbxdkkaDcefhlkcehOaPce4cbaPceG9R7amfhDkaDhmkavc;abfaocitfgsaDBdbasazBdlavaicdtfaDBdbavc;abfaocefcsGcitfgsaHBdbasaDBdlaocdfhoaOaifhidnadcd9hmbabarcetfgsaH87ebasclfaD87ebascdfaz87ebxdkabarcdtfgsaHBdbascwfaDBdbasclfazBdbxekdnaDcpe0mbavaiaqaDcsGfRbbgscl4gP9RcsGcdtfydbaxcefgOaPEhDavaias9RcsGcdtfydbaOaPTgzfgOascsGgPEhsaPThPdndnadcd9hmbabarcetfgHax87ebaHclfas87ebaHcdfaD87ebxekabarcdtfgHaxBdbaHcwfasBdbaHclfaDBdbkavaicdtfaxBdbavc;abfaocitfgHaDBdbaHaxBdlavaicefgicsGcdtfaDBdbavc;abfaocefcsGcitfgHasBdbaHaDBdlavaiazfgicsGcdtfasBdbavc;abfaocdfcsGcitfgDaxBdbaDasBdlaocifhoaiaPfhiaOaPfhxxekaxcbalRbbgsEgHaDc;:eSgDfhOascsGhAdndnascl4gCmbaOcefhzxekaOhzavaiaC9RcsGcdtfydbhOkdndnaAmbazcefhxxekazhxavaias9RcsGcdtfydbhzkdndnaDTmbalcefhDxekalcdfhDal8SbegPcFeGhsdnaPcu9kmbalcofhHascFbGhscrhldninaD8SbbgPcFbGaltasVhsaPcu9kmeaDcefhDalcrfglc8J9hmbkaHhDxekaDcefhDkasce4cbasceG9R7amfgmhHkdndnaCcsSmbaDhsxekaDcefhsaD8SbbglcFeGhPdnalcu9kmbaDcvfhOaPcFbGhPcrhldninas8SbbgDcFbGaltaPVhPaDcu9kmeascefhsalcrfglc8J9hmbkaOhsxekascefhskaPce4cbaPceG9R7amfgmhOkdndnaAcsSmbashlxekascefhlas8SbbgDcFeGhPdnaDcu9kmbascvfhzaPcFbGhPcrhDdninal8SbbgscFbGaDtaPVhPascu9kmealcefhlaDcrfgDc8J9hmbkazhlxekalcefhlkaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabarcetfgDaH87ebaDclfaz87ebaDcdfaO87ebxekabarcdtfgDaHBdbaDcwfazBdbaDclfaOBdbkavc;abfaocitfgDaOBdbaDaHBdlavaicdtfaHBdbavc;abfaocefcsGcitfgDazBdbaDaOBdlavaicefgicsGcdtfaOBdbavc;abfaocdfcsGcitfgDaHBdbaDazBdlavaiaCTaCcsSVfgicsGcdtfazBdbaiaATaAcsSVfhiaocifhokawcefhwaocsGhoaicsGhiarcifgrae6mbkkcbc99alaqSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk;Toio97eue97aec98Ghedndnadcl9hmbaeTmecbhdinababpbbbgicKp:RecKp:Sep;6eglaicwp:RecKp:Sep;6ealp;Geaiczp:RecKp:Sep;6egvp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgwp9op9rp;Keglpxbb;:9cbb;:9cbb;:9cbb;:9calalp;Meaoaop;Meavaravawp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFbbbFbbbFbbbFbbbp9oaipxbbbFbbbFbbbFbbbFp9op9qalavp;Mearp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaoavp;Mearp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgDaDpbbbgipxbbbbbbFFbbbbbbFFgwp9oabpbbbgoaipmbediwDqkzHOAKY8AEgvczp:Reczp:Sep;6eglaoaipmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;6eavczp:Sep;6egvp;Gealp;Gep;Kep;Legipxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgqp9op9rp;Keglpxb;:FSb;:FSb;:FSb;:FSalalp;Meaiaip;Meavaravaqp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbp9oaiavp;Mearp;Keczp:Rep9qgialavp;Mearp;KepxFFbbFFbbFFbbFFbbp9oglpmwDKYqk8AExm35Ps8E8Fp9qpkbbabaoawp9oaialpmbezHdiOAlvCXorQLp9qpkbbabcafhbadclfgdae6mbkkk;2ileue97euo97dnaec98GgiTmbcbheinabcKfpx:ji:1S:ji:1S:ji:1S:ji:1SabpbbbglabczfgvpbbbgopmlvorxmPsCXQL358E8Fgrczp:Segwpxibbbibbbibbbibbbp9qp;6egDp;NegqaDaDp;MegDaDp;KealaopmbediwDqkzHOAKY8AEgDczp:Reczp:Sep;6eglalp;MeaDczp:Sep;6egoaop;Mearczp:Reczp:Sep;6egrarp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jep;Mepxbbn0bbn0bbn0bbn0gDp;KepxFFbbFFbbFFbbFFbbgkp9oaqaop;MeaDp;Keczp:Rep9qgoaqalp;MeaDp;Keakp9oaqarp;MeaDp;Keczp:Rep9qgDpmwDKYqk8AExm35Ps8E8Fglp5eawclp:RegqpEi:T:j83ibavalp5baqpEd:T:j83ibabcwfaoaDpmbezHdiOAlvCXorQLgDp5eaqpEe:T:j83ibabaDp5baqpEb:T:j83ibabcafhbaeclfgeai6mbkkkuee97dnadcd4ae2c98GgeTmbcbhdinababpbbbgicwp:Recwp:Sep;6eaicep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepkbbabczfhbadclfgdae6mbkkk:Sodw97euaec98Ghedndnadcl9hmbaeTmecbhdinabpxbbuJbbuJbbuJbbuJabpbbbgicKp:TeglaicYp:Tep9qgvcdp:Teavp9qgvclp:Teavp9qgop;6ep;Negvaicwp:RecKp:SegraipxFbbbFbbbFbbbFbbbgwp9ogDp:Uep;6ep;Mepxbbn0bbn0bbn0bbn0gqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9oavaDarp:Xeaiczp:RecKp:Segip:Uep;6ep;Meaqp;Keawp9op9qavaDaraip:Uep:Xep;6ep;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qavaoalcep:Rep9oalpxebbbebbbebbbebbbp9op9qp;6ep;Meaqp;KecKp:Rep9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgkpxbFu9hbFu9hbFu9hbFu9habpbbbglakpbbbgrpmlvorxmPsCXQL358E8Fgvczp:TegqavcHp:Tep9qgicdp:Teaip9qgiclp:Teaip9qgicwp:Teaip9qgop;6ep;NegialarpmbediwDqkzHOAKY8AEgDpxFFbbFFbbFFbbFFbbglp9ograDczp:Segwp:Ueavczp:Reczp:SegDp:Xep;6ep;Mepxbbn0bbn0bbn0bbn0gvp;Kealp9oaiarawaDp:Uep:Xep;6ep;Meavp;Keczp:Rep9qgwaiaoaqcep:Rep9oaqpxebbbebbbebbbebbbp9op9qp;6ep;Meavp;Keczp:ReaiaDarp:Uep;6ep;Meavp;Kealp9op9qgipmwDKYqk8AExm35Ps8E8FpkbbabawaipmbezHdiOAlvCXorQLpkbbabcafhbadclfgdae6mbkkk9teiucbcbydj:G:cjbgeabcifc98GfgbBdj:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikkxebcj:Gdklz:zbb";
  var detector = new Uint8Array([
    0,
    97,
    115,
    109,
    1,
    0,
    0,
    0,
    1,
    4,
    1,
    96,
    0,
    0,
    3,
    3,
    2,
    0,
    0,
    5,
    3,
    1,
    0,
    1,
    12,
    1,
    0,
    10,
    22,
    2,
    12,
    0,
    65,
    0,
    65,
    0,
    65,
    0,
    252,
    10,
    0,
    0,
    11,
    7,
    0,
    65,
    0,
    253,
    15,
    26,
    11
  ]);
  var wasmpack = new Uint8Array([
    32,
    0,
    65,
    2,
    1,
    106,
    34,
    33,
    3,
    128,
    11,
    4,
    13,
    64,
    6,
    253,
    10,
    7,
    15,
    116,
    127,
    5,
    8,
    12,
    40,
    16,
    19,
    54,
    20,
    9,
    27,
    255,
    113,
    17,
    42,
    67,
    24,
    23,
    146,
    148,
    18,
    14,
    22,
    45,
    70,
    69,
    56,
    114,
    101,
    21,
    25,
    63,
    75,
    136,
    108,
    28,
    118,
    29,
    73,
    115
  ]);
  if (typeof WebAssembly !== "object") {
    return {
      supported: false
    };
  }
  var wasm = WebAssembly.validate(detector) ? unpack2(wasm_simd) : unpack2(wasm_base);
  var instance;
  var ready = WebAssembly.instantiate(wasm, {}).then(function(result) {
    instance = result.instance;
    instance.exports.__wasm_call_ctors();
  });
  function unpack2(data) {
    var result = new Uint8Array(data.length);
    for (var i = 0; i < data.length; ++i) {
      var ch = data.charCodeAt(i);
      result[i] = ch > 96 ? ch - 97 : ch > 64 ? ch - 39 : ch + 4;
    }
    var write = 0;
    for (var i = 0; i < data.length; ++i) {
      result[write++] = result[i] < 60 ? wasmpack[result[i]] : (result[i] - 60) * 64 + result[++i];
    }
    return result.buffer.slice(0, write);
  }
  function decode2(instance2, fun, target, count, size, source, filter) {
    var sbrk = instance2.exports.sbrk;
    var count4 = count + 3 & ~3;
    var tp = sbrk(count4 * size);
    var sp = sbrk(source.length);
    var heap = new Uint8Array(instance2.exports.memory.buffer);
    heap.set(source, sp);
    var res = fun(tp, count, size, sp, source.length);
    if (res == 0 && filter) {
      filter(tp, count4, size);
    }
    target.set(heap.subarray(tp, tp + count * size));
    sbrk(tp - sbrk(0));
    if (res != 0) {
      throw new Error("Malformed buffer data: " + res);
    }
  }
  var filters = {
    NONE: "",
    OCTAHEDRAL: "meshopt_decodeFilterOct",
    QUATERNION: "meshopt_decodeFilterQuat",
    EXPONENTIAL: "meshopt_decodeFilterExp",
    COLOR: "meshopt_decodeFilterColor"
  };
  var decoders = {
    ATTRIBUTES: "meshopt_decodeVertexBuffer",
    TRIANGLES: "meshopt_decodeIndexBuffer",
    INDICES: "meshopt_decodeIndexSequence"
  };
  var workers = [];
  var requestId = 0;
  function createWorker(url) {
    var worker = {
      object: new Worker(url),
      pending: 0,
      requests: {}
    };
    worker.object.onmessage = function(event) {
      var data = event.data;
      worker.pending -= data.count;
      worker.requests[data.id][data.action](data.value);
      delete worker.requests[data.id];
    };
    return worker;
  }
  function initWorkers(count) {
    var source = "self.ready = WebAssembly.instantiate(new Uint8Array([" + new Uint8Array(wasm) + "]), {}).then(function(result) { result.instance.exports.__wasm_call_ctors(); return result.instance; });self.onmessage = " + workerProcess.name + ";" + decode2.toString() + workerProcess.toString();
    var blob = new Blob([source], { type: "text/javascript" });
    var url = URL.createObjectURL(blob);
    for (var i = workers.length; i < count; ++i) {
      workers[i] = createWorker(url);
    }
    for (var i = count; i < workers.length; ++i) {
      workers[i].object.postMessage({});
    }
    workers.length = count;
    URL.revokeObjectURL(url);
  }
  function decodeWorker(count, size, source, mode, filter) {
    var worker = workers[0];
    for (var i = 1; i < workers.length; ++i) {
      if (workers[i].pending < worker.pending) {
        worker = workers[i];
      }
    }
    return new Promise(function(resolve, reject) {
      var data = new Uint8Array(source);
      var id = ++requestId;
      worker.pending += count;
      worker.requests[id] = { resolve, reject };
      worker.object.postMessage({ id, count, size, source: data, mode, filter }, [data.buffer]);
    });
  }
  function workerProcess(event) {
    var data = event.data;
    self.ready.then(function(instance2) {
      if (!data.id) {
        return self.close();
      }
      try {
        var target = new Uint8Array(data.count * data.size);
        decode2(instance2, instance2.exports[data.mode], target, data.count, data.size, data.source, instance2.exports[data.filter]);
        self.postMessage({ id: data.id, count: data.count, action: "resolve", value: target }, [target.buffer]);
      } catch (error) {
        self.postMessage({ id: data.id, count: data.count, action: "reject", value: error });
      }
    });
  }
  return {
    ready,
    supported: true,
    useWorkers: function(count) {
      initWorkers(count);
    },
    decodeVertexBuffer: function(target, count, size, source, filter) {
      decode2(instance, instance.exports.meshopt_decodeVertexBuffer, target, count, size, source, instance.exports[filters[filter]]);
    },
    decodeIndexBuffer: function(target, count, size, source) {
      decode2(instance, instance.exports.meshopt_decodeIndexBuffer, target, count, size, source);
    },
    decodeIndexSequence: function(target, count, size, source) {
      decode2(instance, instance.exports.meshopt_decodeIndexSequence, target, count, size, source);
    },
    decodeGltfBuffer: function(target, count, size, source, mode, filter) {
      decode2(instance, instance.exports[decoders[mode]], target, count, size, source, instance.exports[filters[filter]]);
    },
    decodeGltfBufferAsync: function(count, size, source, mode, filter) {
      if (workers.length > 0) {
        return decodeWorker(count, size, source, decoders[mode], filters[filter]);
      }
      return ready.then(function() {
        var target = new Uint8Array(count * size);
        decode2(instance, instance.exports[decoders[mode]], target, count, size, source, instance.exports[filters[filter]]);
        return target;
      });
    }
  };
})();

// ../../../../../../Documents/pajama-studio/mini-world/web/decode.js
async function unpack(meta, bytes) {
  await MeshoptDecoder.ready;
  const [tag, count, n, f, start, split] = new Uint32Array(bytes, 0, 6);
  if (tag !== 3299149) throw Error("Unknown model");
  const data = new Uint8Array(count * 16);
  MeshoptDecoder.decodeVertexBuffer(data, count, 16, new Uint8Array(bytes, 24, start));
  const pos = new Float32Array(count * 3), normal = new Int8Array(count * 3), color = new Float32Array(count * 3), finish = new Uint8Array(count * 4), weights = meta.flex ? new Float32Array(count * 2) : null;
  for (let i = 0; i < count; i++) {
    const k = i * 16;
    for (let j = 0; j < 3; j++) {
      const x = data[k + j * 2] + 256 * data[k + j * 2 + 1];
      pos[i * 3 + j] = meta.min[j] + x * (meta.max[j] - meta.min[j]) / 65535;
      normal[i * 3 + j] = Math.max(-127, data[k + 12 + j] - 128);
      color[i * 3 + j] = (data[k + 8 + j] / 255) ** 2;
    }
    finish[i * 4] = data[k + 6];
    finish[i * 4 + 1] = data[k + 7];
    finish[i * 4 + 2] = data[k + 11];
    finish[i * 4 + 3] = data[k + 15] > 127 ? 255 : 0;
    if (!weights) continue;
    weights[2 * i] = data[k + 15] >> 5 & 3;
    weights[2 * i + 1] = (data[k + 15] & 31) / 31;
  }
  const index = (cnt, source) => {
    const v = count < 65536 ? new Uint16Array(cnt) : new Uint32Array(cnt);
    MeshoptDecoder.decodeIndexBuffer(new Uint8Array(v.buffer), cnt, v.BYTES_PER_ELEMENT, source);
    return v;
  };
  const near = index(n, new Uint8Array(bytes, 24 + start, split));
  const far = f ? index(f, new Uint8Array(bytes, 24 + start + split)) : null;
  return { pos, normal, color, finish, weights, near, far };
}

// <stdin>
var import_GLTFLoader = require("three/addons/loaders/GLTFLoader.js");
var import_SkeletonUtils = require("three/addons/utils/SkeletonUtils.js");
var import_BufferGeometryUtils = require("three/addons/utils/BufferGeometryUtils.js");
var import_RoundedBoxGeometry = require("three/addons/geometries/RoundedBoxGeometry.js");

// ../../../../../../Documents/pajama-studio/mini-world/web/library.json
var library_default = { registry: { boat: { file: "boat.mesh.gz", flex: true, min: [-0.9985216856002808, -0.10400000214576721, -6.11400032043457], max: [6.061636924743652, 8.140999794006348, 0.27643153071403503], near: 81988, far: 18808 }, "qb/Pavement-3x3": { file: "qb_Pavement-3x3.mesh.gz", flex: false, min: [0, -0.3449999988079071, -3], max: [3, 0.004999995231628418, 0], near: 2358, far: 542 }, "qb/Mooring-post": { file: "qb_Mooring-post.mesh.gz", flex: false, min: [-0.16699999570846558, 0, -0.16699999570846558], max: [0.16699999570846558, 0.8464789390563965, 0.16699999570846558], near: 304, far: 304 }, "light/001-Barber-Cape": { file: "light_001-Barber-Cape-v2.mesh.gz", flex: false, min: [-4.053999900817871, 0, -4.053999900817871], max: [4.053999900817871, 31.038389205932617, 4.65500020980835], near: 40814, far: 9386 }, "light/H46-Lookout-Bench": { file: "light_H46-Lookout-Bench.mesh.gz", flex: false, min: [-0.8694999814033508, 0, -0.4153292775154114], max: [0.8694999814033508, 1.07010817527771, 0.3310000002384186], near: 384, far: 384 }, "light/H45-Quay-Lamp": { file: "light_H45-Quay-Lamp.mesh.gz", flex: false, min: [-0.35199999809265137, 0, -0.35199999809265137], max: [0.35199999809265137, 3.755000114440918, 0.35199999809265137], near: 476, far: 476 }, "light/H48-Hill-Signpost": { file: "light_H48-Hill-Signpost.mesh.gz", flex: false, min: [-1.124394178390503, 0, -0.21699999272823334], max: [1.1449999809265137, 2.8510000705718994, 0.38782116770744324], near: 328, far: 328 }, "quay/Pier-lantern": { file: "quay_Pier-lantern.mesh.gz", flex: false, min: [-0.1792173832654953, 0, -0.21444228291511536], max: [0.17921747267246246, 0.7760474681854248, 0.21444228291511536], near: 2082, far: 478 }, "lake/Quay-Gull": { file: "lake_Quay-Gull.mesh.gz", flex: false, min: [-0.13197898864746094, 0, -0.3307841718196869], max: [0.13282160460948944, 0.527999997138977, 0.4150203466415405], near: 1854, far: 980 }, "market/Rack-of-oars": { file: "market_Rack-of-oars.mesh.gz", flex: false, min: [-0.703000009059906, 0, -0.320499986410141], max: [0.703000009059906, 2.1561059951782227, 0.320499986410141], near: 1148, far: 1148 }, "light/H50-Regatta-Flags": { file: "light_H50-Regatta-Flags.mesh.gz", flex: true, min: [-3.203000068664551, 0, -0.2029999941587448], max: [3.203000068664551, 4.254000186920166, 0.2029999941587448], near: 600, far: 600 }, "light/H17-Blue-Cutter": { file: "light_H17-Blue-Cutter.mesh.gz", flex: true, min: [-1.8635294437408447, -0.3625200092792511, -5.393943786621094], max: [1.8635294437408447, 14.135025978088379, 5.393943786621094], near: 1284, far: 294 }, "light/H21-Little-Tug": { file: "light_H21-Little-Tug.mesh.gz", flex: true, min: [-2.1098411083221436, -0.4457400143146515, -4.567935943603516], max: [2.1098411083221436, 6.513999938964844, 4.567935943603516], near: 2466, far: 742 }, "light/H22-Red-Sail": { file: "light_H22-Red-Sail.mesh.gz", flex: true, min: [-1.5281565189361572, -0.3055199980735779, -3.995419979095459], max: [1.5281565189361572, 10.7998046875, 3.995419979095459], near: 1284, far: 294 }, "light/H20-Long-Ferry": { file: "light_H20-Long-Ferry.mesh.gz", flex: true, min: [-2.6689443588256836, -0.5521399974822998, -8.367267608642578], max: [2.6689443588256836, 6.794000148773193, 8.367267608642578], near: 3198, far: 734 }, "light/H19-Lemon-Tender": { file: "light_H19-Lemon-Tender.mesh.gz", flex: false, min: [-1.0471954345703125, -0.25231999158859253, -2.8300681114196777], max: [1.0471954345703125, 1.0820000171661377, 2.8300681114196777], near: 556, far: 556 }, "light/H18-Tall-Order": { file: "light_H18-Tall-Order.mesh.gz", flex: true, min: [-2.2950947284698486, -0.4506799876689911, -6.537960052490234], max: [2.2950947284698486, 16.97258949279785, 6.537960052490234], near: 1284, far: 294 }, "lake/Mute-Swan": { file: "lake_Mute-Swan.mesh.gz", flex: false, min: [-0.3659999966621399, 0, -0.6639060378074646], max: [0.3659999966621399, 1.1064813137054443, 0.8203613758087158], near: 2834, far: 1418 }, "market/Mooring-buoy": { file: "market_Mooring-buoy.mesh.gz", flex: false, min: [-0.2759999930858612, 0, -0.2759999930858612], max: [0.2759999930858612, 0.46624496579170227, 0.2759999930858612], near: 622, far: 622 }, "house/02-*": { file: "house_02-_.mesh.gz", flex: true, min: [-0.06220850348472595, -0.08949995040893555, -6.11400032043457], max: [5.943236827850342, 12.20300006866455, 0.11399996280670166], near: 91277, far: 20909 }, "house/03-*": { file: "house_03-_.mesh.gz", flex: true, min: [-0.06176114082336426, -0.08949995040893555, -6.11400032043457], max: [5.943236827850342, 9.569999694824219, 0.7070000171661377], near: 82513, far: 18880 }, "house/04-*": { file: "house_04-_.mesh.gz", flex: true, min: [-0.7069999575614929, -0.08949995040893555, -6.11400032043457], max: [6.020980358123779, 6.500999927520752, 0.7070000767707825], near: 60172, far: 13814 }, "house/05-*": { file: "house_05-_.mesh.gz", flex: true, min: [0.056763410568237305, -0.08949995040893555, -6.11400032043457], max: [5.943236827850342, 6.480000019073486, 0.7070000767707825], near: 37105, far: 8523 }, "house/06-*": { file: "house_06-_.mesh.gz", flex: true, min: [-0.061761051416397095, -0.08949995040893555, -6.11400032043457], max: [6.020980358123779, 9.065999984741211, 0.45149993896484375], near: 93372, far: 21469 }, "house/07-*": { file: "house_07-_.mesh.gz", flex: true, min: [0.056763410568237305, -0.08949995040893555, -6.11400032043457], max: [5.943236827850342, 7.361672401428223, 1.0145000219345093], near: 42059, far: 9563 }, "house/08-*": { file: "house_08-_.mesh.gz", flex: true, min: [-0.06220844388008118, -0.08949995040893555, -6.11400032043457], max: [5.943236827850342, 8.442000389099121, 0.11399996280670166], near: 77865, far: 17821 }, "rail/Juniper-Halt": { file: "rail_Juniper-Halt.mesh.gz", flex: false, min: [0.014999866485595703, 0, -6.000783443450928], max: [8.985000610351562, 7.51800012588501, 7838420569896698e-19], near: 18632, far: 4284 }, "rail/Tea-House": { file: "rail_Tea-House.mesh.gz", flex: false, min: [0.015000104904174805, 0, -5.997499942779541], max: [5.984999656677246, 4.769220352172852, -0.0024999999441206455], near: 11928, far: 2874 }, "lake/Parcel-Post": { file: "lake_Parcel-Post.mesh.gz", flex: false, min: [0.14299972355365753, 0, -8.922499656677246], max: [8.856999397277832, 7.7129998207092285, -0.026499999687075615], near: 37916, far: 8694 }, "wheel/Cycle-Works": { file: "wheel_Cycle-Works-glass.mesh.gz", flex: false, min: [0.1593065857887268, 0, -5.921999931335449], max: [8.840693473815918, 5.117000102996826, -0.014000000432133675], near: 50266, far: 11468 }, "bell/Lake-Bay": { file: "bell_Lake-Bay.mesh.gz", flex: false, min: [0.0625, 0, -8.970000267028809], max: [5.96999979019165, 6.566163539886475, -0.016810908913612366], near: 25414, far: 5794 }, "bell/Engine-Hall": { file: "bell_Engine-Hall.mesh.gz", flex: false, min: [0.0625, 0, -8.970000267028809], max: [11.970000267028809, 6.670163631439209, -0.016810908913612366], near: 44222, far: 10108 }, "market/Flower-House": { file: "market_Flower-House-glass.mesh.gz", flex: true, min: [0.10249999910593033, 0, -5.959499835968018], max: [5.897500038146973, 4.9629998207092285, -0.04050000011920929], near: 16542, far: 3804 }, "lake/Palm-House": { file: "lake_Palm-House-glass.mesh.gz", flex: false, min: [0.2840000092983246, 0, -8.851999282836914], max: [11.7160005569458, 7.875, -0.14800000190734863], near: 19696, far: 4462 }, "market/Coffee-Mill": { file: "market_Coffee-Mill-glass.mesh.gz", flex: true, min: [0.13099999725818634, 0, -5.959499835968018], max: [5.881499767303467, 6.519999980926514, -0.01899999938905239], near: 43678, far: 9990 }, "lake/Rose-Cottage": { file: "lake_Rose-Cottage.mesh.gz", flex: true, min: [0.10450000315904617, 0, -5.915064811706543], max: [5.895500659942627, 6.408999919891357, -0.06512570381164551], near: 17200, far: 4872 }, "board/Boardwalk-Shop": { file: "board_Boardwalk-Shop-v2.mw", native: true, min: [-1.9600000381469727, -0.1445283544243601, -1.3220098334705295], max: [1.9600000381469727, 2.5740668319763036, 1.2980207129801313] }, "ferry/Ferry-Stop": { file: "ferry_Ferry-Stop.mesh.gz", flex: true, min: [0.25993311405181885, 0, -2.6656317710876465], max: [2.740126132965088, 4.122607231140137, -0.5090000629425049], near: 20166, far: 4637 }, "rail/Straight": { file: "rail_Straight.mesh.gz", flex: false, min: [0, 0, -0.6200000047683716], max: [3, 0.15000000596046448, 0.6200000047683716], near: 1376, far: 316 }, "rail/Pine": { file: "rail_Pine.mesh.gz", flex: false, min: [-1.246999979019165, 0, -0.6589999794960022], max: [1.246999979019165, 2.1670000553131104, 0.6589999794960022], near: 8976, far: 2052 }, "rail/Saloon": { file: "rail_Saloon.mesh.gz", flex: false, min: [-1.246999979019165, 0, -0.6060000061988831], max: [1.246999979019165, 2.060499906539917, 0.6060000061988831], near: 6474, far: 1484 }, "rail/Post": { file: "rail_Post.mesh.gz", flex: false, min: [-1.246999979019165, 0, -0.5652907490730286], max: [1.246999979019165, 1.2355000972747803, 0.5652908086776733], near: 6672, far: 1446 }, "rail/Milk": { file: "rail_Milk.mesh.gz", flex: false, min: [-1.246999979019165, 0, -0.5652837157249451], max: [1.246999979019165, 1.3565000295639038, 0.5652837157249451], near: 7590, far: 1732 }, "light/H29-Cypress-Large": { file: "light_H29-Cypress-Large.mesh.gz", flex: true, min: [-1.3368548154830933, -0.5764784812927246, -1.3574779033660889], max: [1.3368548154830933, 8.11976146697998, 1.2756119966506958], near: 110, far: 110 }, "light/H32-Rowan-Large": { file: "light_H32-Rowan-Large.mesh.gz", flex: true, min: [-2.2449162006378174, -0.4818378984928131, -2.507479190826416], max: [3.0358736515045166, 7.541810512542725, 3.023707389831543], near: 286, far: 286 }, "light/H26-Spruce-Large": { file: "light_H26-Spruce-Large.mesh.gz", flex: true, min: [-2.019718885421753, -0.5233280062675476, -2.019718885421753], max: [2.019718885421753, 8.733036041259766, 2.019718885421753], near: 156, far: 156 }, "light/H01-*": { file: "light_H01-_.mesh.gz", flex: true, min: [-3.131808042526245, 0, -3.496999979019165], max: [3.131808042526245, 8.446512222290039, 4.413000106811523], near: 5220, far: 1300 }, "light/H02-*": { file: "light_H02-_.mesh.gz", flex: true, min: [-2.898949384689331, 0, -3.50600004196167], max: [2.898949384689331, 8.497018814086914, 4.629110813140869], near: 4240, far: 1030 }, "light/H03-*": { file: "light_H03-_.mesh.gz", flex: true, min: [-2.78641676902771, 0, -3.1115000247955322], max: [2.78641676902771, 8.428733825683594, 4.234610557556152], near: 3336, far: 880 }, "light/H04-*": { file: "light_H04-_.mesh.gz", flex: true, min: [-2.638164520263672, 0, -3.1700000762939453], max: [3.325993061065674, 5.692115306854248, 3.6600000858306885], near: 2866, far: 880 }, "light/H05-*": { file: "light_H05-_.mesh.gz", flex: true, min: [-2.8147222995758057, 0, -3.2950000762939453], max: [2.8147222995758057, 5.811185359954834, 4.210999965667725], near: 3450, far: 918 }, "light/H06-*": { file: "light_H06-_.mesh.gz", flex: true, min: [-2.9386274814605713, 0, -3.3299999237060547], max: [2.9386274814605713, 8.16343879699707, 3.819999933242798], near: 4204, far: 966 }, "light/H07-*": { file: "light_H07-_.mesh.gz", flex: true, min: [-2.7135777473449707, 0, -2.9560000896453857], max: [2.7135777473449707, 8.057306289672852, 3.871999979019165], near: 4588, far: 1182 }, "light/H08-*": { file: "light_H08-_.mesh.gz", flex: true, min: [-3.6937484741210938, 0, -3.549999952316284], max: [4.370349884033203, 8.519572257995605, 4.202000141143799], near: 5438, far: 1250 }, "lake/Silver-Birch": { file: "lake_Silver-Birch.mesh.gz", flex: false, min: [-1.9967372417449951, 0, -1.5861097574234009], max: [2.0354206562042236, 7.203773021697998, 1.605299949645996], near: 7596, far: 4364 }, "qb/Gaslight": { file: "qb_Gaslight.mesh.gz", flex: false, min: [-0.28999999165534973, 0, -0.2511473596096039], max: [0.28999999165534973, 3.448239803314209, 0.2511473596096039], near: 688, far: 688 }, "rail/Postbox": { file: "rail_Postbox.mesh.gz", flex: false, min: [-0.3070000112056732, 0, -0.3070000112056732], max: [0.3070000112056732, 1.437000036239624, 0.3774999976158142], near: 1292, far: 324 }, "qb/Linden": { file: "qb_Linden.mesh.gz", flex: true, min: [-1.4332606792449951, -0.008999943733215332, -1.4280288219451904], max: [1.4332044124603271, 5.703326225280762, 1.4175841808319092], near: 28340, far: 18036 }, "garden/Daisy-Bed": { file: "garden_Daisy-Bed.mesh.gz", flex: true, min: [-0.9319999814033508, 0, -0.25450000166893005], max: [0.9319999814033508, 0.8057366609573364, 0.25450000166893005], near: 5234, far: 1202 }, "market/Stand-Florist": { file: "market_Stand-Florist.mesh.gz", flex: true, min: [-1.2649999856948853, 0, -0.5009999871253967], max: [1.2649999856948853, 2.510999917984009, 0.8398000001907349], near: 9538, far: 2192 }, "lake/Ice-Cream-Trike": { file: "lake_Ice-Cream-Trike.mesh.gz", flex: true, min: [-1.3170000314712524, 0, -1.2044999599456787], max: [1.3040000200271606, 2.7780001163482666, 0.624500036239624], near: 5250, far: 1200 }, "market/Stand-Orchard": { file: "market_Stand-Orchard.mesh.gz", flex: true, min: [-1.3799999952316284, 0, -0.5009999871253967], max: [1.3799999952316284, 2.510999917984009, 0.8859999775886536], near: 7706, far: 1772 }, "market/Stand-Honey": { file: "market_Stand-Honey.mesh.gz", flex: true, min: [-1.1799999475479126, 0, -0.5009999871253967], max: [1.1799999475479126, 2.510999917984009, 0.8859999775886536], near: 9144, far: 2044 }, "market/Stand-Tea": { file: "market_Stand-Tea.mesh.gz", flex: true, min: [-1.274999976158142, 0, -0.5009999871253967], max: [1.274999976158142, 2.510999917984009, 0.8444200158119202], near: 6020, far: 1532 }, "market/Stand-Berry": { file: "market_Stand-Berry.mesh.gz", flex: true, min: [-1.065000057220459, 0, -0.5009999871253967], max: [1.065000057220459, 2.510999917984009, 0.8120800256729126], near: 8330, far: 1904 }, "lake/Bunting-6m": { file: "lake_Bunting-6m.mesh.gz", flex: true, min: [0, 0, -0.19877080619335175], max: [6, 3.7790000438690186, 0.19877080619335175], near: 1114, far: 1114 }, "lake/Pear-Tree": { file: "lake_Pear-Tree.mesh.gz", flex: false, min: [-1.308780312538147, 0, -1.3684654235839844], max: [1.4312450885772705, 3.9621481895446777, 1.3433654308319092], near: 5966, far: 4168 }, "qb/Bench": { file: "qb_Bench.mesh.gz", flex: false, min: [-0.8815000057220459, -0.008961200714111328, -0.3318142294883728], max: [0.8815000057220459, 1.058687448501587, 0.3167339563369751], near: 2540, far: 584 }, "market/Flower-cart": { file: "market_Flower-cart.mesh.gz", flex: true, min: [-1.0863202810287476, 0, -0.550000011920929], max: [0.6449999809265137, 1.3964799642562866, 0.550000011920929], near: 7824, far: 1798 }, "qb/Handcart": { file: "qb_Handcart.mesh.gz", flex: false, min: [-0.6679999828338623, -0.010999977588653564, -0.6019999980926514], max: [1.4938430786132812, 1.0880000591278076, 0.6019999980926514], near: 2968, far: 1278 }, "garden/Pink-Cherry": { file: "garden_Pink-Cherry.mesh.gz", flex: false, min: [-1.156718134880066, 0, -0.985591471195221], max: [1.2266547679901123, 3.385896921157837, 0.9980939030647278], near: 4338, far: 1942 }, "market/Price-board": { file: "market_Price-board.mesh.gz", flex: false, min: [-0.42100000381469727, 0, -0.24250000715255737], max: [0.42100000381469727, 1.0279819965362549, 0.21620744466781616], near: 1588, far: 364 }, "quay/Rosemary": { file: "quay_Rosemary.mesh.gz", flex: true, min: [-0.3391011953353882, 0, -0.3478613793849945], max: [0.33910131454467773, 1.2387717962265015, 0.3478613495826721], near: 6090, far: 1876 }, "lake/Shop-Spaniel": { file: "lake_Shop-Spaniel.mesh.gz", flex: false, min: [-0.22440795600414276, 0, -0.5509443879127502], max: [0.24787013232707977, 0.8367232084274292, 0.5642348527908325], near: 2718, far: 1540 }, "qb/Flower-trough": { file: "qb_Flower-trough.mesh.gz", flex: true, min: [-0.780500054359436, 0.0015000104904174805, -0.4514999985694885], max: [0.7804999351501465, 0.8438810706138611, 0.027500003576278687], near: 5898, far: 1802 }, "garden/Gold-Birch": { file: "garden_Gold-Birch.mesh.gz", flex: false, min: [-0.7993451952934265, 0, -0.7534981966018677], max: [0.702438235282898, 3.86989688873291, 0.6355900168418884], near: 3048, far: 1624 }, "lake/Dispatch-Bicycle": { file: "lake_Dispatch-Bicycle.mesh.gz", flex: false, min: [-1.0823272466659546, 0, -0.413246214389801], max: [1.0823272466659546, 1.2599081993103027, 0.4133017063140869], near: 3544, far: 934 }, "lake/Town-Notices": { file: "lake_Town-Notices.mesh.gz", flex: false, min: [-1.065999984741211, 0, -0.39080142974853516], max: [1.065999984741211, 2.5149998664855957, 0.39080142974853516], near: 1152, far: 1152 }, "play/Bollard": { file: "play_Bollard.mesh.gz", flex: false, min: [-0.15000000596046448, 0, -0.15000000596046448], max: [0.15000000596046448, 1, 0.15000000596046448], near: 60, far: 60 }, "wheel/Day-Bell": { file: "wheel_Day-Bell.mesh.gz", flex: false, min: [-0.392764151096344, 0, -0.3248806297779083], max: [1.4780000448226929, 1.165000081062317, 0.3249727189540863], near: 15492, far: 3448 }, "wheel/Deckhand": { file: "wheel_Deckhand.mesh.gz", flex: false, min: [-0.38898205757141113, 0, -0.4008805751800537], max: [2.1649999618530273, 1.165000081062317, 0.4009726941585541], near: 16024, far: 3600 }, "rail/Baggage-shelf": { file: "rail_Baggage-shelf.mesh.gz", flex: false, min: [-0.621999979019165, 0, -0.31049999594688416], max: [0.621999979019165, 0.824999988079071, 0.31049999594688416], near: 372, far: 372 }, "rail/Suitcase": { file: "rail_Suitcase.mesh.gz", flex: false, min: [-0.304500013589859, 0, -0.14000000059604645], max: [0.304500013589859, 0.483821302652359, 0.16600000858306885], near: 612, far: 612 }, "lake/Platform-Clock": { file: "lake_Platform-Clock.mesh.gz", flex: false, min: [-0.4181320071220398, 0, -0.2491920292377472], max: [0.4181320071220398, 3.630000114440918, 0.2491920292377472], near: 2068, far: 472 }, "rail/Park-bench": { file: "rail_Park-bench.mesh.gz", flex: false, min: [-0.8815000057220459, 0, -0.3316807746887207], max: [0.8815000057220459, 0.9576840400695801, 0.296999990940094], near: 1450, far: 332 }, "bell/Quay-Truck": { file: "bell_Quay-Truck.mesh.gz", flex: false, min: [-3.8440001010894775, 0, -1.2384999990463257], max: [1.125, 2.36899995803833, 1.2384999990463257], near: 19494, far: 4478 }, "encore/One-More-Turn": { file: "encore_One-More-Turn-v2.mw", native: true, min: [-2.0420000553131104, -1.01600005237839, -1.3818997397682882], max: [2.075444706658984, 1.0160000307032861, 1.5365745138424587] }, "lake/Postal-Van": { file: "lake_Postal-Van.mesh.gz", flex: false, min: [-2.253000020980835, 0, -1.152999997138977], max: [2.2685000896453857, 2.5880000591278076, 1.152999997138977], near: 5288, far: 1210 }, "garden/Willow-Fountain": { file: "garden_Willow-Fountain.mesh.gz", flex: false, min: [-0.9890000224113464, 0, -0.9890000224113464], max: [0.9890000224113464, 0.9959999918937683, 0.9890000224113464], near: 2372, far: 550 }, "garden/Curve-Bench": { file: "garden_Curve-Bench.mesh.gz", flex: false, min: [-1.2689660787582397, 0, -0.3448978066444397], max: [1.2689660787582397, 0.949163019657135, 0.5618237257003784], near: 2478, far: 568 }, "garden/Heather-Bed": { file: "garden_Heather-Bed.mesh.gz", flex: true, min: [-0.7475000023841858, 0, -0.25450000166893005], max: [0.7475000023841858, 0.9270966649055481, 0.25450000166893005], near: 3100, far: 712 }, "garden/Arch-Trellis": { file: "garden_Arch-Trellis.mesh.gz", flex: false, min: [-2.9784998893737793, 0, 0], max: [2.9784998893737793, 3.068000078201294, 0.19949999451637268], near: 5372, far: 1234 }, "market/Twin-lantern": { file: "market_Twin-lantern.mesh.gz", flex: false, min: [-0.8529999852180481, 0, -0.2039032131433487], max: [0.8529999852180481, 3.4779999256134033, 0.2039032131433487], near: 1636, far: 364 }, "rail/Shade-tree": { file: "rail_Shade-tree.mesh.gz", flex: false, min: [-1.5955522060394287, 0, -1.682725429534912], max: [1.731488823890686, 5.1714701652526855, 1.4867783784866333], near: 12874, far: 2960 }, "lake/Clipped-Hedge-3m": { file: "lake_Clipped-Hedge-3m.mesh.gz", flex: true, min: [0, 0, -0.3863866329193115], max: [3, 1.2364150285720825, 0.3863866329193115], near: 2200, far: 1088 }, "rail/Street-lamp": { file: "rail_Street-lamp.mesh.gz", flex: false, min: [-0.3240000009536743, 0, -0.210999995470047], max: [0.3240000009536743, 3.24979829788208, 0.906000018119812], near: 1574, far: 338 }, "lake/Letter-Cart": { file: "lake_Letter-Cart.mesh.gz", flex: false, min: [-0.7619999647140503, 0, -0.39899998903274536], max: [0.44200000166893005, 1.0740000009536743, 0.39899998903274536], near: 2016, far: 712 }, "qb/Orchard-crates": { file: "qb_Orchard-crates.mesh.gz", flex: false, min: [-0.6855000257492065, -50008296966552734e-21, -0.25999999046325684], max: [0.6855000257492065, 0.8990362286567688, 0.25999999046325684], near: 7332, far: 1686 }, "market/Stand-Garden": { file: "market_Stand-Garden.mesh.gz", flex: true, min: [-1.3200000524520874, 0, -0.5009999871253967], max: [1.3200000524520874, 2.510999917984009, 0.7977579832077026], near: 8946, far: 2020 }, "market/Letter-box": { file: "market_Letter-box.mesh.gz", flex: false, min: [-0.31299999356269836, 0, -0.31299999356269836], max: [0.31299999356269836, 1.4570000171661377, 0.3499999940395355], near: 1108, far: 1108 }, "market/Fishing-basket": { file: "market_Fishing-basket.mesh.gz", flex: false, min: [-0.29999247193336487, 0, -0.23580937087535858], max: [0.30478435754776, 0.6755722165107727, 0.23580937087535858], near: 3048, far: 1744 }, "market/Dinghy": { file: "market_Dinghy.mesh.gz", flex: false, min: [-1.465000033378601, 0, -0.6588947176933289], max: [1.5519866943359375, 0.7472237944602966, 0.6589226126670837], near: 3956, far: 892 }, d0: { file: "d0.mesh.gz", flex: true, min: [0.07100000232458115, 0, -5.959499835968018], max: [5.928999900817871, 6.038000106811523, -0.03515908122062683], near: 34334, far: 7892 }, d1: { file: "d1.mesh.gz", flex: true, min: [0.07750000059604645, 0, -5.960999965667725], max: [5.936971187591553, 5.909588813781738, -0.039000000804662704], near: 29594, far: 6770 }, d2: { file: "d2-glass.mesh.gz", flex: false, min: [0.08250000327825546, 0, -5.959499835968018], max: [5.917500019073486, 5.497971534729004, -0.04050000011920929], near: 41634, far: 9488 }, d3: { file: "d3.mesh.gz", flex: false, min: [0.22350002825260162, 0, -5.959499835968018], max: [5.7764997482299805, 6.320000171661377, -0.04050000011920929], near: 22926, far: 5994 }, d4: { file: "market_Flower-House-glass.mesh.gz", flex: true, min: [0.10249999910593033, 0, -5.959499835968018], max: [5.897500038146973, 4.9629998207092285, -0.04050000011920929], near: 16542, far: 3804 }, d5: { file: "d5.mesh.gz", flex: false, min: [0.09117034822702408, 0, -5.959499835968018], max: [5.908830165863037, 5.405888080596924, -0.04050000011920929], near: 17154, far: 3916 }, d6: { file: "d6.mesh.gz", flex: false, min: [0.2084999978542328, 0, -5.959499835968018], max: [5.791500091552734, 6.190999984741211, -0.028999999165534973], near: 36446, far: 8300 }, d7: { file: "market_Coffee-Mill-glass.mesh.gz", flex: true, min: [0.13099999725818634, 0, -5.959499835968018], max: [5.881499767303467, 6.519999980926514, -0.01899999938905239], near: 43678, far: 9990 }, d8: { file: "market_Stand-Tea.mesh.gz", flex: true, min: [-1.274999976158142, 0, -0.5009999871253967], max: [1.274999976158142, 2.510999917984009, 0.8444200158119202], near: 6020, far: 1532 }, d9: { file: "market_Stand-Honey.mesh.gz", flex: true, min: [-1.1799999475479126, 0, -0.5009999871253967], max: [1.1799999475479126, 2.510999917984009, 0.8859999775886536], near: 9144, far: 2044 }, d10: { file: "d10.mesh.gz", flex: true, min: [-0.9700000286102295, 0, -0.5009999871253967], max: [0.9700000286102295, 2.510999917984009, 0.7243000268936157], near: 5586, far: 1284 }, d11: { file: "market_Stand-Berry.mesh.gz", flex: true, min: [-1.065000057220459, 0, -0.5009999871253967], max: [1.065000057220459, 2.510999917984009, 0.8120800256729126], near: 8330, far: 1904 }, d12: { file: "market_Stand-Florist.mesh.gz", flex: true, min: [-1.2649999856948853, 0, -0.5009999871253967], max: [1.2649999856948853, 2.510999917984009, 0.8398000001907349], near: 9538, far: 2192 }, d13: { file: "market_Stand-Orchard.mesh.gz", flex: true, min: [-1.3799999952316284, 0, -0.5009999871253967], max: [1.3799999952316284, 2.510999917984009, 0.8859999775886536], near: 7706, far: 1772 }, d14: { file: "d14.mesh.gz", flex: true, min: [-1.1299999952316284, 0, -0.5009999871253967], max: [1.1299999952316284, 2.510999917984009, 0.6327433586120605], near: 7626, far: 1724 }, d15: { file: "d15.mesh.gz", flex: true, min: [-1.1399999856948853, 0, -0.5009999871253967], max: [1.1399999856948853, 2.510999917984009, 0.7705000042915344], near: 6190, far: 1380 }, d16: { file: "d16.mesh.gz", flex: true, min: [-1.8329603672027588, 0, -1.7221097946166992], max: [1.9944981336593628, 3.9328272342681885, 1.9419307708740234], near: 28800, far: 7872 }, d17: { file: "d17.mesh.gz", flex: true, min: [-1.2790894508361816, 0, -1.2836440801620483], max: [1.3201156854629517, 3.8044135570526123, 1.2234386205673218], near: 20446, far: 6940 }, d18: { file: "d18.mesh.gz", flex: true, min: [-0.71953946352005, 0, -0.6710215210914612], max: [0.6775195598602295, 5.463265419006348, 0.7045499682426453], near: 16576, far: 3812 }, d19: { file: "d19.mesh.gz", flex: true, min: [-0.9420418739318848, 0, -0.9464743733406067], max: [0.9740213751792908, 2.9486491680145264, 0.9031656980514526], near: 20688, far: 6920 }, d20: { file: "d20.mesh.gz", flex: true, min: [-0.3775511085987091, 0, -0.360615074634552], max: [0.4493425190448761, 1.866870641708374, 0.527953565120697], near: 4690, far: 1078 }, d21: { file: "d21.mesh.gz", flex: false, min: [-0.40299999713897705, 0, -0.38199999928474426], max: [0.40299999713897705, 1.3895000219345093, 0.4675000011920929], near: 936, far: 936 }, d22: { file: "market_Fishing-basket.mesh.gz", flex: false, min: [-0.29999247193336487, 0, -0.23580937087535858], max: [0.30478435754776, 0.6755722165107727, 0.23580937087535858], near: 3048, far: 1744 }, d23: { file: "d23.mesh.gz", flex: false, min: [-0.3541859984397888, -0.001299654832109809, -0.3541859984397888], max: [0.3541859984397888, 0.9210121035575867, 0.3541859984397888], near: 1812, far: 1280 }, d24: { file: "d24.mesh.gz", flex: true, min: [-1.3029811382293701, 0, -0.41076210141181946], max: [1.2955691814422607, 3.0409998893737793, 0.4613133370876312], near: 7162, far: 1646 }, d25: { file: "d25.mesh.gz", flex: true, min: [-1.44881010055542, 0, -1.3613673448562622], max: [1.4123759269714355, 5.027495861053467, 1.2824277877807617], near: 29190, far: 8462 }, d26: { file: "market_Flower-cart.mesh.gz", flex: true, min: [-1.0863202810287476, 0, -0.550000011920929], max: [0.6449999809265137, 1.3964799642562866, 0.550000011920929], near: 7824, far: 1798 }, d27: { file: "d27.mesh.gz", flex: false, min: [-0.9112302660942078, 0, -0.6150000095367432], max: [1.1349999904632568, 1.1769999265670776, 0.6150000095367432], near: 6324, far: 1432 }, d28: { file: "d28.mesh.gz", flex: false, min: [-0.14155443012714386, 0, -0.30419713258743286], max: [0.1420000046491623, 0.4970000088214874, 0.33899998664855957], near: 1726, far: 980 }, d29: { file: "d29.mesh.gz", flex: false, min: [-0.06584027409553528, 0, -0.12094906717538834], max: [0.06684446334838867, 0.2430330067873001, 0.1657709926366806], near: 1474, far: 952 }, d30: { file: "d30.mesh.gz", flex: false, min: [-0.13840872049331665, 0, -0.3932705521583557], max: [0.13959351181983948, 0.49349310994148254, 0.34721365571022034], near: 1526, far: 810 }, d31: { file: "d31.mesh.gz", flex: false, min: [-0.13500000536441803, 0, -0.2186507135629654], max: [0.13500000536441803, 0.45814770460128784, 0.2005585879087448], near: 2584, far: 1590 }, d32: { file: "d32.mesh.gz", flex: true, min: [-2.9801700115203857, 0, -0.1605236679315567], max: [2.990000009536743, 3.6470000743865967, 0.1605236679315567], near: 992, far: 992 }, d33: { file: "d33.mesh.gz", flex: false, min: [-0.5326350927352905, 0, -0.5381556153297424], max: [0.5400000214576721, 1.36899995803833, 0.871827244758606], near: 1290, far: 946 }, d34: { file: "d34.mesh.gz", flex: false, min: [-0.8865000009536743, 0, -0.28507715463638306], max: [0.8865000009536743, 0.9505321383476257, 0.2644999921321869], near: 828, far: 828 }, d35: { file: "d35.mesh.gz", flex: false, min: [-0.9139999747276306, 0, -0.9139999747276306], max: [0.9139999747276306, 3.1670000553131104, 0.2039032131433487], near: 2132, far: 490 }, d36: { file: "lake_Dispatch-Bicycle.mesh.gz", flex: false, min: [-1.0823272466659546, 0, -0.413246214389801], max: [1.0823272466659546, 1.2599081993103027, 0.4133017063140869], near: 3544, far: 934 }, d37: { file: "lake_Letter-Cart.mesh.gz", flex: false, min: [-0.7619999647140503, 0, -0.39899998903274536], max: [0.44200000166893005, 1.0740000009536743, 0.39899998903274536], near: 2016, far: 712 }, d38: { file: "d38.mesh.gz", flex: false, min: [-0.2904999852180481, 0, -0.17550000548362732], max: [0.2904999852180481, 0.33898189663887024, 0.17550000548362732], near: 360, far: 360 }, d39: { file: "d39.mesh.gz", flex: false, min: [-0.3700000047683716, 0, -0.3700000047683716], max: [0.3700000047683716, 1.534999966621399, 0.37400001287460327], near: 1628, far: 624 }, h1: { file: "light_H01-_.mesh.gz", flex: true, min: [-3.131808042526245, 0, -3.496999979019165], max: [3.131808042526245, 8.446512222290039, 4.413000106811523], near: 5220, far: 1300 }, h2: { file: "light_H02-_.mesh.gz", flex: true, min: [-2.898949384689331, 0, -3.50600004196167], max: [2.898949384689331, 8.497018814086914, 4.629110813140869], near: 4240, far: 1030 }, h3: { file: "light_H03-_.mesh.gz", flex: true, min: [-2.78641676902771, 0, -3.1115000247955322], max: [2.78641676902771, 8.428733825683594, 4.234610557556152], near: 3336, far: 880 }, h4: { file: "light_H04-_.mesh.gz", flex: true, min: [-2.638164520263672, 0, -3.1700000762939453], max: [3.325993061065674, 5.692115306854248, 3.6600000858306885], near: 2866, far: 880 }, h5: { file: "light_H05-_.mesh.gz", flex: true, min: [-2.8147222995758057, 0, -3.2950000762939453], max: [2.8147222995758057, 5.811185359954834, 4.210999965667725], near: 3450, far: 918 }, h6: { file: "light_H06-_.mesh.gz", flex: true, min: [-2.9386274814605713, 0, -3.3299999237060547], max: [2.9386274814605713, 8.16343879699707, 3.819999933242798], near: 4204, far: 966 }, h7: { file: "light_H07-_.mesh.gz", flex: true, min: [-2.7135777473449707, 0, -2.9560000896453857], max: [2.7135777473449707, 8.057306289672852, 3.871999979019165], near: 4588, far: 1182 }, h8: { file: "light_H08-_.mesh.gz", flex: true, min: [-3.6937484741210938, 0, -3.549999952316284], max: [4.370349884033203, 8.519572257995605, 4.202000141143799], near: 5438, far: 1250 }, h9: { file: "h9.mesh.gz", flex: true, min: [-2.75571608543396, 0, -2.9124999046325684], max: [2.75571608543396, 5.438720703125, 3.8285000324249268], near: 3206, far: 884 }, h10: { file: "h10.mesh.gz", flex: true, min: [-4.232480049133301, 0, -4.260000228881836], max: [4.89621114730835, 9.040056228637695, 4.75], near: 5822, far: 1338 }, h11: { file: "h11.mesh.gz", flex: true, min: [-2.4392967224121094, 0, -2.8399999141693115], max: [2.4392967224121094, 5.413111686706543, 3.9631106853485107], near: 1710, far: 592 }, h12: { file: "h12.mesh.gz", flex: true, min: [-3.1818184852600098, 0, -3.630000114440918], max: [3.1818184852600098, 5.6684794425964355, 4.546000003814697], near: 2662, far: 828 }, h13: { file: "h13.mesh.gz", flex: true, min: [-3.029783010482788, 0, -3.0769999027252197], max: [3.7104458808898926, 8.761228561401367, 3.7290000915527344], near: 4818, far: 1108 }, h14: { file: "h14.mesh.gz", flex: true, min: [-3.5338947772979736, 0, -3.260499954223633], max: [3.5338947772979736, 9.101237297058105, 3.9124999046325684], near: 5052, far: 1160 }, h15: { file: "h15.mesh.gz", flex: true, min: [-3.4087092876434326, 0, -3.5415000915527344], max: [3.4087092876434326, 5.580138206481934, 4.457499980926514], near: 3524, far: 888 }, h16: { file: "h16.mesh.gz", flex: true, min: [-2.7730915546417236, 0, -3.2855000495910645], max: [3.466418981552124, 5.280372619628906, 3.7755000591278076], near: 2800, far: 794 }, h17: { file: "light_H17-Blue-Cutter.mesh.gz", flex: true, min: [-1.8635294437408447, -0.3625200092792511, -5.393943786621094], max: [1.8635294437408447, 14.135025978088379, 5.393943786621094], near: 1284, far: 294 }, h18: { file: "light_H18-Tall-Order.mesh.gz", flex: true, min: [-2.2950947284698486, -0.4506799876689911, -6.537960052490234], max: [2.2950947284698486, 16.97258949279785, 6.537960052490234], near: 1284, far: 294 }, h19: { file: "light_H19-Lemon-Tender.mesh.gz", flex: false, min: [-1.0471954345703125, -0.25231999158859253, -2.8300681114196777], max: [1.0471954345703125, 1.0820000171661377, 2.8300681114196777], near: 556, far: 556 }, h20: { file: "light_H20-Long-Ferry.mesh.gz", flex: true, min: [-2.6689443588256836, -0.5521399974822998, -8.367267608642578], max: [2.6689443588256836, 6.794000148773193, 8.367267608642578], near: 3198, far: 734 }, h21: { file: "light_H21-Little-Tug.mesh.gz", flex: true, min: [-2.1098411083221436, -0.4457400143146515, -4.567935943603516], max: [2.1098411083221436, 6.513999938964844, 4.567935943603516], near: 2466, far: 742 }, h22: { file: "light_H22-Red-Sail.mesh.gz", flex: true, min: [-1.5281565189361572, -0.3055199980735779, -3.995419979095459], max: [1.5281565189361572, 10.7998046875, 3.995419979095459], near: 1284, far: 294 }, h23: { file: "h23.mesh.gz", flex: true, min: [-16.638500213623047, -2.7170000076293945, 5.245999813079834], max: [16.638500213623047, 8.23799991607666, 43.97999954223633], near: 7026, far: 1614 }, h24: { file: "h24.mesh.gz", flex: true, min: [-1.1799190044403076, -0.3057279884815216, -1.1799190044403076], max: [1.1799190044403076, 5.101836204528809, 1.1799190044403076], near: 156, far: 156 }, h25: { file: "h25.mesh.gz", flex: true, min: [-1.682070016860962, -0.43584001064300537, -1.682070016860962], max: [1.682070016860962, 7.273079872131348, 1.682070016860962], near: 156, far: 156 }, h26: { file: "light_H26-Spruce-Large.mesh.gz", flex: true, min: [-2.019718885421753, -0.5233280062675476, -2.019718885421753], max: [2.019718885421753, 8.733036041259766, 2.019718885421753], near: 156, far: 156 }, h27: { file: "h27.mesh.gz", flex: true, min: [-0.7809900045394897, -0.3367784917354584, -0.7930380702018738], max: [0.7809900045394897, 4.743560791015625, 0.7452120184898376], near: 110, far: 110 }, h28: { file: "h28.mesh.gz", flex: true, min: [-1.1133644580841064, -0.4801050126552582, -1.130539894104004], max: [1.1133644580841064, 6.762330055236816, 1.0623600482940674], near: 110, far: 110 }, h29: { file: "light_H29-Cypress-Large.mesh.gz", flex: true, min: [-1.3368548154830933, -0.5764784812927246, -1.3574779033660889], max: [1.3368548154830933, 8.11976146697998, 1.2756119966506958], near: 110, far: 110 }, h30: { file: "h30.mesh.gz", flex: true, min: [-1.311479091644287, -0.2814894914627075, -1.4648683071136475], max: [1.773556113243103, 4.4059224128723145, 1.7664486169815063], near: 286, far: 286 }, h31: { file: "h31.mesh.gz", flex: true, min: [-1.869619607925415, -0.4012860655784607, -2.0882883071899414], max: [2.5283477306365967, 6.280999183654785, 2.5182154178619385], near: 286, far: 286 }, h32: { file: "light_H32-Rowan-Large.mesh.gz", flex: true, min: [-2.2449162006378174, -0.4818378984928131, -2.507479190826416], max: [3.0358736515045166, 7.541810512542725, 3.023707389831543], near: 286, far: 286 }, h33: { file: "h33.mesh.gz", flex: true, min: [-1.311479091644287, -0.2814894914627075, -1.4648683071136475], max: [1.773556113243103, 4.4059224128723145, 1.7664486169815063], near: 286, far: 286 }, h34: { file: "h34.mesh.gz", flex: true, min: [-1.869619607925415, -0.4012860655784607, -2.0882883071899414], max: [2.5283477306365967, 6.280999183654785, 2.5182154178619385], near: 286, far: 286 }, h35: { file: "h35.mesh.gz", flex: true, min: [-2.2449162006378174, -0.4818378984928131, -2.507479190826416], max: [3.0358736515045166, 7.541810512542725, 3.023707389831543], near: 286, far: 286 }, h36: { file: "h36.mesh.gz", flex: true, min: [-0.9914179444313049, -0.4180000126361847, -1.0067121982574463], max: [0.9914179444313049, 1.0230000019073486, 0.9459999799728394], near: 86, far: 86 }, h37: { file: "h37.mesh.gz", flex: true, min: [-1.0815469026565552, -0.4180000126361847, -1.0982314348220825], max: [1.0815469026565552, 1.218999981880188, 1.031999945640564], near: 86, far: 86 }, h38: { file: "h38.mesh.gz", flex: true, min: [-1.1716758012771606, -0.4180000126361847, -1.1897507905960083], max: [1.1716758012771606, 1.4149999618530273, 1.1180000305175781], near: 86, far: 86 }, h39: { file: "h39.mesh.gz", flex: false, min: [-0.9797356724739075, -0.34985825419425964, -0.7200042009353638], max: [0.9209956526756287, 0.4930920898914337, 0.5824956297874451], near: 36, far: 36 }, h40: { file: "h40.mesh.gz", flex: false, min: [-1.8586660623550415, -0.9504814147949219, -1.1414719820022583], max: [1.7999260425567627, 1.3878422975540161, 1.1414719820022583], near: 44, far: 44 }, h41: { file: "h41.mesh.gz", flex: false, min: [-2.220470666885376, -1.545756220817566, -1.6193490028381348], max: [2.2602555751800537, 2.3072612285614014, 1.458983063697815], near: 52, far: 52 }, h42: { file: "h42.mesh.gz", flex: false, min: [-2.9930272102355957, -1.0910115242004395, -2.2452890872955322], max: [2.9342870712280273, 1.537677526473999, 1.8164770603179932], near: 36, far: 36 }, h43: { file: "h43.mesh.gz", flex: false, min: [-3.2834062576293945, -1.6907602548599243, -2.030503034591675], max: [3.224666118621826, 2.4687578678131104, 2.030503034591675], near: 44, far: 44 }, h44: { file: "h44.mesh.gz", flex: false, min: [-1.5328818559646606, -1.060682773590088, -1.1111814975738525], max: [1.5509653091430664, 1.58322012424469, 1.0011398792266846], near: 52, far: 52 }, h45: { file: "light_H45-Quay-Lamp.mesh.gz", flex: false, min: [-0.35199999809265137, 0, -0.35199999809265137], max: [0.35199999809265137, 3.755000114440918, 0.35199999809265137], near: 476, far: 476 }, h46: { file: "light_H46-Lookout-Bench.mesh.gz", flex: false, min: [-0.8694999814033508, 0, -0.4153292775154114], max: [0.8694999814033508, 1.07010817527771, 0.3310000002384186], near: 384, far: 384 }, h47: { file: "h47.mesh.gz", flex: false, min: [-0.35118839144706726, 0, -0.4289017915725708], max: [0.35118839144706726, 1.6836639642715454, 0.534436047077179], near: 512, far: 512 }, h48: { file: "light_H48-Hill-Signpost.mesh.gz", flex: false, min: [-1.124394178390503, 0, -0.21699999272823334], max: [1.1449999809265137, 2.8510000705718994, 0.38782116770744324], near: 328, far: 328 }, h49: { file: "h49.mesh.gz", flex: false, min: [-0.31299999356269836, 0, -0.31299999356269836], max: [0.31299999356269836, 1.4429999589920044, 0.3555000126361847], near: 340, far: 340 }, h50: { file: "light_H50-Regatta-Flags.mesh.gz", flex: true, min: [-3.203000068664551, 0, -0.2029999941587448], max: [3.203000068664551, 4.254000186920166, 0.2029999941587448], near: 600, far: 600 }, tower1: { file: "light_001-Barber-Cape-v2.mesh.gz", flex: false, min: [-4.053999900817871, 0, -4.053999900817871], max: [4.053999900817871, 31.038389205932617, 4.65500020980835], near: 40814, far: 9386 }, tower2: { file: "tower2.mesh.gz", flex: true, min: [-10.86043930053711, 0, -3.109999895095825], max: [3.109999895095825, 16.062000274658203, 4.1731109619140625], near: 7488, far: 1720 }, tower3: { file: "tower3.mesh.gz", flex: true, min: [-3.371999979019165, 0, -3.371999979019165], max: [3.371999979019165, 28.740093231201172, 3.9189999103546143], near: 5168, far: 1170 }, tower4: { file: "tower4.mesh.gz", flex: true, min: [-3.4700000286102295, 0, -3.4700000286102295], max: [3.4700000286102295, 17.923038482666016, 5.659999847412109], near: 7468, far: 1712 }, tower5: { file: "tower5.mesh.gz", flex: true, min: [-3.4200000762939453, 0, -3.4200000762939453], max: [3.4200000762939453, 29.588590621948242, 4.755000114440918], near: 5532, far: 1272 }, tower6: { file: "tower6.mesh.gz", flex: true, min: [-3.365999937057495, 0, -3.365999937057495], max: [3.365999937057495, 27.504499435424805, 4.804999828338623], near: 6844, far: 1572 }, tower7: { file: "tower7.mesh.gz", flex: true, min: [-3.4760000705718994, 0, -3.4760000705718994], max: [3.4760000705718994, 29.146499633789062, 5.665999889373779], near: 5270, far: 1196 }, tower8: { file: "tower8.mesh.gz", flex: true, min: [-3.9560000896453857, 0, -3.9560000896453857], max: [3.9560000896453857, 30.00605010986328, 4.502999782562256], near: 6594, far: 1480 }, tower9: { file: "tower9.mesh.gz", flex: false, min: [-2.5380001068115234, 0, -2.5380001068115234], max: [2.5380001068115234, 12.742500305175781, 2.7869999408721924], near: 4854, far: 1110 }, tower10: { file: "tower10.mesh.gz", flex: true, min: [-10.724710464477539, 0, -3.049999952316284], max: [2.6489999294281006, 15.370923042297363, 3.5399999618530273], near: 7412, far: 1668 }, tower11: { file: "tower11.mesh.gz", flex: true, min: [-3.121000051498413, 0, -3.121000051498413], max: [3.121000051498413, 13.851435661315918, 3.792999267578125], near: 4404, far: 988 }, tower12: { file: "tower12.mesh.gz", flex: true, min: [-5.035648822784424, 0, -4.361000061035156], max: [5.035648822784424, 13.000447273254395, 5.0710859298706055], near: 6036, far: 1358 }, tower13: { file: "tower13.mesh.gz", flex: true, min: [-7.766824245452881, 0, -5.435029983520508], max: [1.9917545318603516, 14.554007530212402, 2.572000026702881], near: 5802, far: 1334 }, tower14: { file: "tower14.mesh.gz", flex: true, min: [-10.759610176086426, 0, -3.049999952316284], max: [3.015000104904175, 22.614587783813477, 3.562000036239624], near: 6762, far: 1520 }, tower15: { file: "tower15.mesh.gz", flex: true, min: [-5.795733451843262, 0, -5.064000129699707], max: [5.795733451843262, 23.88776969909668, 5.064000129699707], near: 5614, far: 1268 }, tower16: { file: "tower16.mesh.gz", flex: true, min: [-4.6479997634887695, 0, -4.6479997634887695], max: [4.6479997634887695, 10.862653732299805, 5.284557342529297], near: 5838, far: 1316 }, tower17: { file: "tower17.mesh.gz", flex: true, min: [-7.845862865447998, 0, -5.708740234375], max: [1.726737380027771, 16.1645565032959, 2.3010001182556152], near: 6846, far: 1570 }, tower18: { file: "tower18.mesh.gz", flex: true, min: [-4.513929843902588, 0, -4.024216651916504], max: [5.00393009185791, 11.371140480041504, 4.024216651916504], near: 6272, far: 1398 }, tower19: { file: "tower19.mesh.gz", flex: true, min: [-4.2230000495910645, 0, -4.2230000495910645], max: [4.2230000495910645, 12.425268173217773, 4.898886203765869], near: 6080, far: 1384 }, tower20: { file: "tower20.mesh.gz", flex: true, min: [-2.325000047683716, 0, -2.32450008392334], max: [2.325000047683716, 13.345904350280762, 2.32450008392334], near: 3836, far: 870 }, tower21: { file: "tower21.mesh.gz", flex: true, min: [-7.964854717254639, 0, -4.853499889373779], max: [1.930999994277954, 13.302445411682129, 2.424999952316284], near: 5930, far: 1362 }, tower22: { file: "tower22.mesh.gz", flex: true, min: [-3.940999984741211, 0, -3.940999984741211], max: [3.940999984741211, 12.554539680480957, 4.758814334869385], near: 5744, far: 1290 }, tower23: { file: "tower23.mesh.gz", flex: true, min: [-2.0360000133514404, 0, -2.0360000133514404], max: [2.0360000133514404, 11.291950225830078, 2.5829999446868896], near: 3148, far: 704 }, tower24: { file: "tower24.mesh.gz", flex: false, min: [-4.643394947052002, 0, -4.153695106506348], max: [5.766505718231201, 14.265179634094238, 4.153695106506348], near: 5638, far: 1294 }, tower25: { file: "tower25.mesh.gz", flex: true, min: [-3.303999900817871, 0, -3.303999900817871], max: [3.303999900817871, 15.457454681396484, 4.076441287994385], near: 4992, far: 1124 }, tower26: { file: "tower26.mesh.gz", flex: true, min: [-10.157570838928223, 0, -3.049999952316284], max: [2.0759999752044678, 13.087479591369629, 4.1731109619140625], near: 5654, far: 1296 }, tower27: { file: "tower27.mesh.gz", flex: true, min: [-10.878873825073242, 0, -3.865000009536743], max: [2.7950000762939453, 21.261499404907227, 4.355000019073486], near: 8680, far: 1992 }, tower28: { file: "tower28.mesh.gz", flex: true, min: [-2.4049999713897705, 0, -2.4049999713897705], max: [2.4049999713897705, 13.097197532653809, 4.59499979019165], near: 5536, far: 1266 }, tower29: { file: "tower29.mesh.gz", flex: true, min: [-4.897600173950195, 0, -4.411099910736084], max: [6.0207109451293945, 15.418416976928711, 4.411099910736084], near: 5956, far: 1360 }, tower30: { file: "tower30.mesh.gz", flex: false, min: [-3.5910000801086426, 0, -3.5910000801086426], max: [3.5910000801086426, 13.158435821533203, 4.235726833343506], near: 4898, far: 1114 }, tower31: { file: "tower31.mesh.gz", flex: true, min: [-8.922744750976562, 0, -3.049999952316284], max: [2.132999897003174, 10.94379997253418, 3.5399999618530273], near: 6242, far: 1406 }, tower32: { file: "tower32.mesh.gz", flex: true, min: [-4.179999828338623, 0, -4.179999828338623], max: [4.179999828338623, 14.426848411560059, 5.012753963470459], near: 5960, far: 1354 }, tower33: { file: "tower33.mesh.gz", flex: true, min: [-3.125, 0, -3.125], max: [3.125, 14.096421241760254, 3.671999931335449], near: 4394, far: 986 }, tower34: { file: "tower34.mesh.gz", flex: true, min: [-3.200000047683716, 0, -3.200000047683716], max: [3.200000047683716, 11.762929916381836, 3.7416250705718994], near: 3120, far: 712 }, tower35: { file: "tower35.mesh.gz", flex: true, min: [-4.690999984741211, 0, -4.690999984741211], max: [4.690999984741211, 14.047945022583008, 5.415170669555664], near: 6242, far: 1424 }, tower36: { file: "tower36.mesh.gz", flex: true, min: [-3.1710000038146973, 0, -3.1710000038146973], max: [3.1710000038146973, 22.453317642211914, 3.7179999351501465], near: 5046, far: 1138 }, tower37: { file: "tower37.mesh.gz", flex: true, min: [-10.522737503051758, 0, -3.559000015258789], max: [3.559000015258789, 25.79450035095215, 4.105999946594238], near: 7002, far: 1588 }, tower38: { file: "tower38.mesh.gz", flex: true, min: [-2.4519999027252197, 0, -2.4519999027252197], max: [2.4519999027252197, 27.31659507751465, 2.7960000038146973], near: 4982, far: 1112 }, tower39: { file: "tower39.mesh.gz", flex: true, min: [-3.2730000019073486, 0, -3.2730000019073486], max: [3.2730000019073486, 18.186683654785156, 3.819999933242798], near: 5056, far: 1132 }, tower40: { file: "tower40.mesh.gz", flex: true, min: [-1.8590924739837646, 0, -4.4733500480651855], max: [7.626674175262451, 13.510140419006348, 2.440000057220459], near: 5596, far: 1284 }, tower41: { file: "tower41.mesh.gz", flex: false, min: [-3.5498409271240234, 0, -3.11899995803833], max: [3.5498409271240234, 16.90701675415039, 3.11899995803833], near: 3776, far: 844 }, tower42: { file: "tower42.mesh.gz", flex: true, min: [-3.687000036239624, 0, -3.687000036239624], max: [3.687000036239624, 21.17839241027832, 3.687000036239624], near: 6188, far: 1360 }, tower43: { file: "tower43.mesh.gz", flex: true, min: [-3.5969998836517334, 0, -3.5969998836517334], max: [3.5969998836517334, 17.414230346679688, 4.503142833709717], near: 4804, far: 1084 }, tower44: { file: "tower44.mesh.gz", flex: true, min: [-3.3559999465942383, 0, -3.3559999465942383], max: [3.3559999465942383, 14.872249603271484, 4.084539413452148], near: 4548, far: 1022 }, tower45: { file: "tower45.mesh.gz", flex: true, min: [-11.388864517211914, 0, -3.309999942779541], max: [3.309999942779541, 20.563125610351562, 3.8570001125335693], near: 5230, far: 1202 }, tower46: { file: "tower46.mesh.gz", flex: true, min: [-3.9560000896453857, 0, -3.9560000896453857], max: [3.9560000896453857, 16.264799118041992, 5.0539727210998535], near: 6154, far: 1398 }, tower47: { file: "tower47.mesh.gz", flex: true, min: [-6.280707836151123, 0, -5.484000205993652], max: [6.280707836151123, 25.95367431640625, 5.484000205993652], near: 5418, far: 1228 }, tower48: { file: "tower48.mesh.gz", flex: true, min: [-3.0769999027252197, 0, -3.0769999027252197], max: [3.0769999027252197, 26.333812713623047, 5.267000198364258], near: 6480, far: 1466 }, tower49: { file: "tower49.mesh.gz", flex: true, min: [-2.76200008392334, 0, -2.76200008392334], max: [2.76200008392334, 22.767587661743164, 3.309000015258789], near: 5856, far: 1330 }, tower50: { file: "tower50.mesh.gz", flex: false, min: [-4.445888519287109, 0, -3.8949999809265137], max: [4.445888519287109, 19.98012351989746, 3.8949999809265137], near: 4276, far: 934 }, tower51: { file: "tower51.mesh.gz", flex: true, min: [-5.6202192306518555, 0, -4.9120001792907715], max: [5.6202192306518555, 25.008520126342773, 4.9120001792907715], near: 5594, far: 1228 }, tower52: { file: "tower52.mesh.gz", flex: false, min: [-4.352357864379883, 0, -3.813999891281128], max: [4.352357864379883, 22.205575942993164, 3.813999891281128], near: 4646, far: 1016 }, tower53: { file: "tower53.mesh.gz", flex: true, min: [-10.888737678527832, 0, -3.135999917984009], max: [3.135999917984009, 23.586999893188477, 3.683000087738037], near: 5256, far: 1198 }, tower54: { file: "tower54.mesh.gz", flex: true, min: [-11.598711013793945, 0, -3.865000009536743], max: [3.5230000019073486, 26.923358917236328, 4.355000019073486], near: 6710, far: 1524 }, tower55: { file: "tower55.mesh.gz", flex: true, min: [-4.714000225067139, 0, -4.714000225067139], max: [4.714000225067139, 13.447694778442383, 5.45059061050415], near: 6672, far: 1516 }, tower56: { file: "tower56.mesh.gz", flex: false, min: [-4.1064066886901855, 0, -3.6010000705718994], max: [4.1064066886901855, 21.89196014404297, 3.6010000705718994], near: 4440, far: 992 }, tower57: { file: "tower57.mesh.gz", flex: true, min: [-5.295748233795166, 0, -4.63100004196167], max: [5.295748233795166, 22.06612777709961, 4.63100004196167], near: 4966, far: 1124 }, tower58: { file: "tower58.mesh.gz", flex: true, min: [-9.704610824584961, 0, -3.049999952316284], max: [2.749000072479248, 19.155855178833008, 3.5399999618530273], near: 5774, far: 1322 }, tower59: { file: "tower59.mesh.gz", flex: true, min: [-2.690000057220459, 0, -2.690000057220459], max: [2.690000057220459, 14.681144714355469, 2.690000057220459], near: 3382, far: 774 }, tower60: { file: "tower60.mesh.gz", flex: true, min: [-5.3341898918151855, 0, -4.844548225402832], max: [5.824190139770508, 16.499990463256836, 4.844548225402832], near: 6722, far: 1542 }, tower61: { file: "tower61.mesh.gz", flex: true, min: [-4.302000045776367, 0, -4.302000045776367], max: [4.302000045776367, 13.553403854370117, 4.979320526123047], near: 3534, far: 802 }, tower62: { file: "tower62.mesh.gz", flex: true, min: [-1.8960000276565552, 0, -5.254859924316406], max: [8.281593322753906, 15.355262756347656, 2.3889999389648438], near: 5626, far: 1274 }, tower63: { file: "tower63.mesh.gz", flex: true, min: [-3.855264902114868, 0, -3.3736281394958496], max: [4.345264911651611, 11.057696342468262, 3.3736281394958496], near: 4578, far: 1048 }, tower64: { file: "tower64.mesh.gz", flex: true, min: [-5.528289794921875, 0, -3.90324330329895], max: [5.516080856323242, 14.795319557189941, 3.90324330329895], near: 6260, far: 1422 }, tower65: { file: "tower65.mesh.gz", flex: true, min: [-3.1480000019073486, 0, -3.1480000019073486], max: [3.1480000019073486, 15.703080177307129, 3.694999933242798], near: 3702, far: 840 }, tower66: { file: "tower66.mesh.gz", flex: true, min: [-2.6619999408721924, 0, -2.6619999408721924], max: [2.6619999408721924, 17.205923080444336, 3.2090001106262207], near: 4236, far: 970 }, tower67: { file: "tower67.mesh.gz", flex: true, min: [-4.25600004196167, 0, -4.25600004196167], max: [4.25600004196167, 16.265499114990234, 5.066622734069824], near: 3768, far: 856 }, tower68: { file: "tower68.mesh.gz", flex: true, min: [-2.051309585571289, 0, -4.286499977111816], max: [8.511728286743164, 16.02292251586914, 2.625], near: 5654, far: 1282 }, tower69: { file: "tower69.mesh.gz", flex: true, min: [-7.911820888519287, 0, -4.553530216217041], max: [2.191999912261963, 14.106856346130371, 2.7219998836517334], near: 5742, far: 1312 }, tower70: { file: "tower70.mesh.gz", flex: true, min: [-2.553999900817871, 0, -2.553999900817871], max: [2.553999900817871, 22.664440155029297, 3.1010000705718994], near: 5688, far: 1308 }, tower71: { file: "tower71.mesh.gz", flex: true, min: [-11.075864791870117, 0, -3.865000009536743], max: [2.996999979019165, 26.00444984436035, 4.355000019073486], near: 5674, far: 1304 }, tower72: { file: "tower72.mesh.gz", flex: true, min: [-3.25, 0, -3.25], max: [3.25, 17.469356536865234, 3.796999931335449], near: 4730, far: 1082 }, tower73: { file: "tower73.mesh.gz", flex: true, min: [-7.55182409286499, 0, -5.652180194854736], max: [1.7789770364761353, 12.777912139892578, 2.3570001125335693], near: 6124, far: 1396 }, tower74: { file: "tower74.mesh.gz", flex: true, min: [-4.340050220489502, 0, -3.8503172397613525], max: [4.830049991607666, 12.281829833984375, 3.8503172397613525], near: 5332, far: 1192 }, tower75: { file: "tower75.mesh.gz", flex: true, min: [-4.569684982299805, 0, -4.0831475257873535], max: [5.692795753479004, 16.716970443725586, 4.0831475257873535], near: 5440, far: 1248 }, tower76: { file: "tower76.mesh.gz", flex: true, min: [-1.8329999446868896, 0, -5.283140182495117], max: [7.553523063659668, 11.725903511047363, 2.3610000610351562], near: 5544, far: 1264 }, tower77: { file: "tower77.mesh.gz", flex: true, min: [-5.046999931335449, 0, -5.046999931335449], max: [5.046999931335449, 19.40399932861328, 6.018331050872803], near: 3870, far: 882 }, tower78: { file: "tower78.mesh.gz", flex: true, min: [-1.9812989234924316, 0, -4.350130081176758], max: [8.44872760772705, 12.747747421264648, 2.562000036239624], near: 7126, far: 1638 }, tower79: { file: "tower79.mesh.gz", flex: true, min: [-2.118000030517578, 0, -2.118000030517578], max: [2.118000030517578, 13.595820426940918, 2.118000030517578], near: 3148, far: 722 }, tower80: { file: "tower80.mesh.gz", flex: true, min: [-2.3259999752044678, 0, -2.3259999752044678], max: [2.3259999752044678, 19.557180404663086, 2.872999906539917], near: 5956, far: 1358 }, tower81: { file: "tower81.mesh.gz", flex: true, min: [-2.765000104904175, 0, -2.765000104904175], max: [2.765000104904175, 14.728775978088379, 3.312000036239624], near: 5258, far: 1206 }, tower82: { file: "tower82.mesh.gz", flex: true, min: [-3.953000068664551, 0, -3.953000068664551], max: [3.953000068664551, 16.153125762939453, 6.352019309997559], near: 3766, far: 864 }, tower83: { file: "tower83.mesh.gz", flex: true, min: [-3.1740000247955322, 0, -3.1740000247955322], max: [3.1740000247955322, 15.404365539550781, 3.1740000247955322], near: 3578, far: 808 }, tower84: { file: "tower84.mesh.gz", flex: true, min: [-2.609999895095825, 0, -2.609999895095825], max: [2.609999895095825, 12.086095809936523, 2.744999885559082], near: 4622, far: 1034 }, tower85: { file: "tower85.mesh.gz", flex: true, min: [-3.055000066757202, 0, -3.055000066757202], max: [3.055000066757202, 18.23550033569336, 3.6019999980926514], near: 4350, far: 978 }, tower86: { file: "tower86.mesh.gz", flex: true, min: [-2.436000108718872, 0, -2.436000108718872], max: [2.436000108718872, 14.744457244873047, 2.9830000400543213], near: 5882, far: 1324 }, tower87: { file: "tower87.mesh.gz", flex: true, min: [-3.1640000343322754, 0, -3.1640000343322754], max: [3.1640000343322754, 15.518719673156738, 5.563991069793701], near: 3702, far: 848 }, tower88: { file: "tower88.mesh.gz", flex: true, min: [-2.615000009536743, 0, -2.615000009536743], max: [2.615000009536743, 19.191598892211914, 3.1619999408721924], near: 4710, far: 1044 }, tower89: { file: "tower89.mesh.gz", flex: true, min: [-2.759999990463257, 0, -2.759999990463257], max: [2.759999990463257, 16.192195892333984, 3.306999921798706], near: 4018, far: 922 }, tower90: { file: "tower90.mesh.gz", flex: true, min: [-2.7060000896453857, 0, -2.7060000896453857], max: [2.7060000896453857, 21.132247924804688, 3.253000020980835], near: 6070, far: 1388 }, tower91: { file: "tower91.mesh.gz", flex: true, min: [-5.203000068664551, 0, -5.203000068664551], max: [5.203000068664551, 29.160932540893555, 5.224999904632568], near: 7170, far: 1648 }, tower92: { file: "tower92.mesh.gz", flex: true, min: [-3.6292238235473633, 0, -3.1429998874664307], max: [3.6292238235473633, 24.88507843017578, 3.690000057220459], near: 3980, far: 890 }, tower93: { file: "tower93.mesh.gz", flex: true, min: [-3.3789453506469727, 0, -2.9709999561309814], max: [3.3789453506469727, 17.604812622070312, 2.9709999561309814], near: 4672, far: 1044 }, tower94: { file: "tower94.mesh.gz", flex: true, min: [-3.2149999141693115, 0, -3.2149999141693115], max: [3.2149999141693115, 22.75749969482422, 3.76200008392334], near: 3756, far: 858 }, tower95: { file: "tower95.mesh.gz", flex: true, min: [-3.1500000953674316, 0, -3.1500000953674316], max: [3.1500000953674316, 23.350000381469727, 3.697000026702881], near: 6890, far: 1582 }, tower96: { file: "tower96.mesh.gz", flex: true, min: [-3.921999931335449, 0, -3.921999931335449], max: [3.921999931335449, 26.694499969482422, 4.468999862670898], near: 7662, far: 1760 }, tower97: { file: "tower97.mesh.gz", flex: true, min: [-10.924737930297852, 0, -3.171999931335449], max: [3.171999931335449, 25.630935668945312, 3.7190001010894775], near: 5798, far: 1316 }, tower98: { file: "tower98.mesh.gz", flex: true, min: [-4.838065147399902, 0, -4.34838342666626], max: [5.328064918518066, 15.714664459228516, 4.34838342666626], near: 6412, far: 1454 }, tower99: { file: "tower99.mesh.gz", flex: true, min: [-2.444999933242798, 0, -2.444999933242798], max: [2.444999933242798, 16.79227066040039, 2.992000102996826], near: 6790, far: 1560 }, tower100: { file: "tower100.mesh.gz", flex: true, min: [-1.9688224792480469, 0, -4.3531599044799805], max: [7.745674133300781, 13.20456600189209, 2.559000015258789], near: 6296, far: 1436 }, haven01: { file: "haven01.mw", native: true, min: [-4.381201656132406, -0.7709811338354746, -5.253999710083008], max: [4.381201656132406, 6.796981037514369, 6.280999660491943] }, haven06: { file: "haven06.mw", native: true, min: [-5.641075131425081, -0.7712163638034664, -5.298999786376953], max: [5.641075131425081, 8.995216221705993, 6.86199951171875] }, haven17: { file: "haven17.mw", native: true, min: [-4.8007340152317415, -0.7709552471164116, -5.147500038146973], max: [4.8007340152317415, 8.006955188942278, 6.021999835968018] } }, people: ["qb/Jules", "qb/Nell", "market/Viola-Florist", "lake/Bo-Balloons", "rail/Ada", "bell/Inez", "lake/Iris-Delivery", "people/011-Baker", "people/037-Bicycle-Mechanic"] };

// <stdin>
var import_meta = {};
var pending = /* @__PURE__ */ new Map();
var decoder;
var serial = 0;
var local = false;
function decode(meta, bytes) {
  if (!decoder && !local) {
    try {
      decoder = new Worker(new URL("./decode-worker.js", import_meta.url), { type: "module" });
      decoder.onmessage = ({ data: { id, result, error } }) => {
        const job = pending.get(id);
        pending.delete(id);
        if (error) job.reject(new Error(error));
        else job.resolve(result);
      };
      decoder.onerror = () => {
        decoder.terminate();
        decoder = null;
        local = true;
        for (const job of pending.values()) job.reject(new Error("Retrying on main thread"));
        pending.clear();
      };
    } catch {
      local = true;
    }
  }
  if (local) return meta.type ? treeBuffers(meta) : unpack(meta, bytes);
  return new Promise((resolve, reject) => {
    const id = ++serial;
    pending.set(id, { resolve, reject });
    decoder.postMessage({ id, meta, bytes }, bytes ? [bytes] : []);
  });
}
var lit = new T5.MeshStandardMaterial({ vertexColors: true, roughness: 1, side: T5.DoubleSide });
lit.onBeforeCompile = (s) => {
  reveal(s);
  s.uniforms.night = night;
  s.fragmentShader = "uniform float night;\n" + s.fragmentShader;
  const varying = "varying vec3 localPos; varying vec4 surface;\n";
  s.vertexShader = varying + "attribute vec4 finish;\n" + s.vertexShader.replace(
    "#include <begin_vertex>",
    "#include <begin_vertex>\nlocalPos=position;surface=finish;"
  );
  s.fragmentShader = varying + `
    float speck(vec3 p){
      p=fract(p*.1031);
      p+=dot(p,p.yzx+33.33);
      return fract((p.x+p.y)*p.z);
    }
    float pigment(vec3 p){
      vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
      return mix(mix(mix(speck(i),speck(i+vec3(1,0,0)),f.x),
                     mix(speck(i+vec3(0,1,0)),speck(i+vec3(1,1,0)),f.x),f.y),
                 mix(mix(speck(i+vec3(0,0,1)),speck(i+vec3(1,0,1)),f.x),
                     mix(speck(i+vec3(0,1,1)),speck(i+1.),f.x),f.y),f.z);
    }
  ` + s.fragmentShader.replace(
    "#include <color_fragment>",
    `
    #include <color_fragment>
    vec3 pigmentColor=diffuseColor.rgb;
    float fleck=0.15*(pigment(localPos*6.5)-.5)+0.19*(pigment(localPos*41.)-.5);
    float ao=0.42+0.58*surface.x;
    diffuseColor.rgb*=vec3(ao+.025,ao,ao-.024)*(1.+fleck);
    vec3 warm=mix(pigmentColor,vec3(1.,.41,.105),.68*night);
    totalEmissiveRadiance+=warm*((1.1+1.8*night)*surface.z+night*(.82*smoothstep(.01,.145,surface.z)+1.5*surface.z));
  `
  ).replace("#include <roughnessmap_fragment>", "float roughnessFactor = max(.31,surface.y+fleck*.22);").replace("#include <metalnessmap_fragment>", "float metalnessFactor = .46*surface.w;").replace("#include <aomap_fragment>", "reflectedLight.indirectDiffuse*=mix(.56,1.,surface.x);");
};
var foliage = new T5.MeshStandardMaterial({ vertexColors: true, roughness: 0.84, side: T5.DoubleSide });
foliage.onBeforeCompile = treeShader;
var flexible = lit.clone();
flexible.onBeforeCompile = (s, r) => {
  lit.onBeforeCompile(s, r);
  breeze(s);
};
var loader = new import_GLTFLoader.GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
var prototypes = /* @__PURE__ */ new Map();
async function geometry(meta) {
  if (meta.type) return assembleTree(await decode(meta));
  const r = await fetch("/scene/" + meta.file);
  if (!r.ok) throw Error("Missing " + meta.file);
  const bytes = await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  if (meta.native) return { native: await loader.parseAsync(bytes, "") };
  const { pos, normal, color, finish, weights, near: triangles2, far: distant } = await decode(meta, bytes);
  const near = new T5.BufferGeometry();
  near.setAttribute("position", new T5.BufferAttribute(pos, 3));
  near.setAttribute("normal", new T5.BufferAttribute(normal, 3, true));
  near.setAttribute("color", new T5.BufferAttribute(color, 3));
  near.setAttribute("finish", new T5.BufferAttribute(finish, 4, true));
  if (meta.flex) near.setAttribute("flex", new T5.BufferAttribute(weights, 2));
  near.setIndex(new T5.BufferAttribute(triangles2, 1));
  near.computeBoundingSphere();
  if (!distant) return { near, far: near };
  const far = new T5.BufferGeometry();
  for (const [name, value] of Object.entries(near.attributes)) far.setAttribute(name, value);
  far.setIndex(new T5.BufferAttribute(distant, 1));
  far.boundingSphere = near.boundingSphere;
  return { near, far };
}
function free(info) {
  if (info.native) {
    info.native.scene.traverse((o) => {
      if (o.isMesh) {
        o.geometry.dispose();
        for (const v of Object.values(o.material)) if (v?.isTexture) v.dispose();
        o.material.dispose();
      }
    });
  }
  info.near?.dispose();
  info.mid?.dispose();
  if (info.far !== info.near) info.far?.dispose();
}
function ref(meta) {
  const k = meta.file;
  if (!prototypes.has(k)) {
    const promise = geometry(meta);
    prototypes.set(k, { promise, refs: 0 });
    promise.catch(() => prototypes.delete(k));
  }
  const entry = prototypes.get(k);
  entry.refs++;
  return {
    promise: entry.promise,
    release: () => {
      if (--entry.refs === 0 && prototypes.get(k) === entry) {
        prototypes.delete(k);
        entry.promise.then(free).catch(() => {
        });
      }
    }
  };
}
function district(parent) {
  const batches = /* @__PURE__ */ new Map(), owned = [], jobs = [], releases = [], clips = [], animated = [];
  let alive = true, leafFall;
  const roots = [];
  function place(name, x, z, scale = 1, turn = 0, y = 0) {
    const meta = cultivar(name, x + parent.position.x, z + parent.position.z) || library_default.registry[name];
    if (!meta) throw Error("No model " + name);
    if (meta.type && ["blossom", "autumn", "fruit", "weeping"].includes(meta.type))
      roots.push([x, z, y + 0.78 * scale * meta.max[1], meta.petal]);
    const floating = /^light\/H(17|18|19|20|21|22)|Mute-Swan|Mooring-buoy|Dinghy/.test(name);
    const k = meta.file + "@" + (floating || meta.type ? x + "," + z : Math.floor(x / 10) + "," + Math.floor(z / 10));
    if (!batches.has(k)) batches.set(k, { meta, matrices: [], x, z, name, floating });
    const mat = new T5.Matrix4().makeRotationY(turn).scale(new T5.Vector3(scale, scale, scale)).setPosition(x, y, z);
    for (const offset of lampOffsets[name] || []) {
      const site = new T5.Vector3(...offset).applyMatrix4(mat).add(parent.position);
      lamps.add(site);
      owned.push(() => lamps.delete(site));
    }
    batches.get(k).matrices.push(mat);
  }
  function fit(name, x, z, width, turn = 0, maxHeight = 10, y = 0) {
    const { min, max } = cultivar(name, x + parent.position.x, z + parent.position.z) || library_default.registry[name];
    const k = Math.min(width / Math.max(max[0] - min[0], max[2] - min[2]), maxHeight / (max[1] - min[1]));
    const a = (max[0] + min[0]) * k * 0.5, b = (max[2] + min[2]) * k * 0.5;
    place(
      name,
      x - a * Math.cos(turn) - b * Math.sin(turn),
      z + a * Math.sin(turn) - b * Math.cos(turn),
      k,
      turn,
      y - min[1] * k
    );
    return (max[1] - min[1]) * k;
  }
  function boxes(list) {
    const pieces = [];
    for (const [x, z, y, w, d, h, c, bevel = 0.012] of list) {
      const g = new import_RoundedBoxGeometry.RoundedBoxGeometry(w, h, d, 1, bevel);
      g.translate(x, y, z);
      const col = new T5.Color("#" + c);
      const rgb2 = new Float32Array(g.attributes.position.count * 3);
      for (let i = 0; i < rgb2.length; i += 3) col.toArray(rgb2, i);
      g.setAttribute("color", new T5.BufferAttribute(rgb2, 3));
      pieces.push(g);
    }
    const mesh = new T5.Mesh(
      (0, import_BufferGeometryUtils.mergeGeometries)(pieces),
      new T5.MeshStandardMaterial({ vertexColors: true, roughness: 0.76 })
    );
    mesh.castShadow = mesh.receiveShadow = true;
    parent.add(mesh);
    owned.push(() => {
      mesh.geometry.dispose();
      mesh.material.dispose();
    });
  }
  function load(batch) {
    const { meta, matrices } = batch;
    const lease = ref(meta);
    releases.push(lease.release);
    batch.loading = true;
    lease.promise.then((info) => {
      if (!alive) return;
      if (info.native) {
        for (const m of matrices) {
          const actor = (0, import_SkeletonUtils.clone)(info.native.scene);
          const pivot = new T5.Group();
          pivot.applyMatrix4(m);
          actor.traverse((o) => {
            if (o.isMesh) o.castShadow = o.receiveShadow = true;
          });
          pivot.add(actor);
          parent.add(pivot);
          if (info.native.animations.length) {
            const mixer = new T5.AnimationMixer(actor);
            mixer.clipAction(info.native.animations[0]).play();
            clips.push(mixer);
            owned.push(() => {
              mixer.stopAllAction();
              actor.traverse((o) => o.skeleton?.dispose());
            });
          }
        }
      } else {
        const material = meta.type ? foliage : meta.flex ? flexible : lit;
        const obj = matrices.length === 1 ? new T5.Mesh(info.near, material) : new T5.InstancedMesh(info.near, material, matrices.length);
        if (meta.flex) obj.customDepthMaterial = meta.type ? treeDepth : leafyDepth;
        if (obj.isInstancedMesh) {
          matrices.forEach((m, i) => obj.setMatrixAt(i, m));
          owned.push(() => obj.dispose());
        } else obj.applyMatrix4(matrices[0]);
        obj.castShadow = !batch.name.includes("Pavement");
        obj.receiveShadow = true;
        parent.add(obj);
        if (!batch.floating) {
          obj.updateMatrix();
          obj.matrixAutoUpdate = false;
        }
        batch.mesh = obj;
        batch.info = info;
        if (meta.type) {
          const height = meta.max[1] * obj.scale.y;
          batch.crown = obj.position.clone().add(parent.position);
          batch.crown.y += height * 0.74;
          batch.radius = meta.max[0] * obj.scale.x;
        }
        if (batch.floating)
          animated.push([
            obj,
            obj.position.clone(),
            2 * Math.atan2(obj.quaternion.y, obj.quaternion.w),
            batch.name.endsWith("Swan")
          ]);
      }
    }).catch((err) => {
      console.error(err);
      batch.loading = false;
      batch.retry = performance.now() + 2500;
    });
  }
  function start() {
    const box = new T5.Box3();
    for (const b of batches.values()) {
      const base = new T5.Box3(new T5.Vector3(...b.meta.min), new T5.Vector3(...b.meta.max));
      b.bounds = new T5.Box3();
      for (const m of b.matrices) b.bounds.union(box.copy(base).applyMatrix4(m));
      b.bounds.translate(parent.position).expandByScalar(b.floating ? 1.1 : 0.3);
      b.margin = b.bounds.clone().expandByScalar(b.meta.native ? 0.78 : 1.85);
      jobs.push(b);
    }
    leafFall = petals(parent, roots);
  }
  function clearSight(b, sight) {
    const gap = sight.distanceToPoint(b.crown) - b.radius;
    if (gap > 0.94) {
      b.mesh.material = foliage;
      return;
    }
    if (!b.veil) {
      b.veil = foliage.clone();
      b.veil.onBeforeCompile = foliage.onBeforeCompile;
      b.veil.transparent = true;
      owned.push(() => b.veil.dispose());
    }
    b.veil.opacity = T5.MathUtils.smoothstep(gap, -0.1, 0.94) ** 2.6;
    b.veil.depthWrite = b.veil.opacity > 0.1;
    b.mesh.material = b.veil;
  }
  const axis = new T5.Vector3(0, 1, 0), roll = new T5.Quaternion();
  const keel = new T5.Vector3(0, 0, 1);
  function update(x, z, t, span, sight, frustum) {
    leafFall?.update(x, z, t);
    const k = treeRange(x + parent.position.x, z + parent.position.z, span);
    const queue = [];
    for (const b of jobs) {
      const dist = Math.hypot(b.x - x, b.z - z);
      if (!b.loading && dist < span + 16 && (!b.retry || performance.now() > b.retry) && (b.meta.type && dist < span + 8 || frustum.intersectsBox(b.margin))) {
        const priority = frustum.intersectsBox(b.bounds) ? 0 : 32;
        queue.push([priority + dist - (b.name.includes("Pavement") ? 14 : 0), b]);
      }
      if (b.mesh) {
        b.mesh.visible = dist < span + 14 || frustum.intersectsBox(b.margin);
        if (!b.mesh.visible) continue;
        if (b.crown) {
          clearSight(b, sight);
          const range = dist * k;
          b.mesh.geometry = range < 13.02 ? b.info.near : range < 25.02 ? b.info.mid : b.info.far;
          continue;
        }
        const high = dist < 15 || dist < 18 && b.mesh.geometry === b.info.near;
        b.mesh.geometry = high ? b.info.near : b.info.far;
      }
    }
    queue.sort((a, b) => a[0] - b[0]);
    for (const [, b] of queue.slice(0, 14)) load(b);
    for (const m of clips) m.setTime(t);
    for (const [o, anchor, turn, swan] of animated) {
      const k2 = anchor.x + parent.position.x;
      const swell = 0.61 + 0.31 * Math.sin(0.61 * t - 0.186 * (k2 * 0.83 + anchor.z * 0.56));
      o.position.y = anchor.y + 0.077 * swell * Math.sin(t * 1.83 + k2);
      let yaw = turn;
      if (swan) {
        const q = t * 0.29 + k2;
        o.position.x = anchor.x + 0.78 * Math.sin(q);
        o.position.z = anchor.z + 0.41 * Math.cos(q);
        yaw += 0.4 * Math.sin(q);
      }
      o.quaternion.setFromAxisAngle(axis, yaw).multiply(roll.setFromAxisAngle(keel, 0.029 * swell * Math.sin(t * 1.14 + k2)));
    }
  }
  function dispose() {
    alive = false;
    leafFall?.close();
    owned.forEach((f) => f());
    releases.forEach((f) => f());
  }
  return { place, fit, boxes, start, update, dispose };
}
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  cultivar,
  district,
  geometry,
  library
});
