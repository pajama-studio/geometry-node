"use strict";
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

// ../../../../../../Documents/pajama-studio/mini-world/web/trees.js
var trees_exports = {};
__export(trees_exports, {
  assembleTree: () => assembleTree,
  atlas: () => atlas,
  cultivar: () => cultivar,
  groveTree: () => groveTree,
  grow: () => grow,
  treeDepth: () => treeDepth,
  treeRange: () => treeRange,
  treeShader: () => treeShader
});
module.exports = __toCommonJS(trees_exports);

// ../../../../../../Documents/pajama-studio/mini-world/web/grow.js
var T = __toESM(require("three"), 1);
var V = T.Vector3;
var up = new V(0, 1, 0);
var tau = Math.PI * 2;
var radial = (a, d, y) => new V(Math.cos(a) * d, y, Math.sin(a) * d);
var tint = (color, k) => color.clone().multiplyScalar(k);
var ivory = new T.Color(16770988);
var hull = new T.IcosahedronGeometry(1, 0).attributes.position.array;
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
  const bark = new T.Color(birch ? 15190170 : palm ? 12024143 : pine ? 8735795 : 9459256);
  const leaf = new T.Color(meta.color), dark = tint(leaf, 0.56), sun = leaf.clone().lerp(ivory, 0.25);
  const accent = new T.Color(meta.petal), gold = new T.Color(16761923);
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
      lump(q, 0.064, 0.018, 0.055, new T.Color(8870981), 0.18);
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
var T3 = __toESM(require("three"), 1);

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
var habitat = [
  [0, 6, 1, 2, 9, 3, 7, 4, 8, 5, 61, 62, 63, 64, 65, 66, 67, 68, 69, 60, 92, 90, 95, 97, 98],
  [30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 45, 46, 49, 51, 53, 54, 56, 57, 73, 74, 75, 76, 77],
  [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 91, 93, 94, 96, 99],
  [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 41, 43, 44, 47, 48, 50, 52, 55, 58, 59, 70, 71, 72, 78, 79]
];
function groveTree(biome, tower, lot) {
  const pool = habitat[biome];
  return "grove/" + pool[(tower * 11 + lot * 7) % pool.length];
}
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
var eye = { value: new T3.Vector3() };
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
var treeDepth = new T3.MeshDepthMaterial({ depthPacking: T3.RGBADepthPacking, side: T3.DoubleSide });
treeDepth.onBeforeCompile = treeShader;
function treeRange(x, z, span) {
  const k = T3.MathUtils.clamp(span / 17, 0.64, 1.65);
  eye.value.set(x, z, k);
  return k;
}
function grow(meta) {
  return assembleTree(treeBuffers(meta));
}
function assembleTree({ pos, normal, color, flex, bud, index, ranges }) {
  const mesh = new T3.BufferGeometry();
  for (const [k, data, width] of [
    ["position", pos, 3],
    ["normal", normal, 3],
    ["color", color, 3],
    ["flex", flex, 2],
    ["bud", bud, 4]
  ])
    mesh.setAttribute(k, new T3.BufferAttribute(data, width));
  mesh.setIndex(new T3.BufferAttribute(index, 1));
  mesh.computeBoundingSphere();
  function level(count) {
    const g = new T3.BufferGeometry();
    for (const [key, attr] of Object.entries(mesh.attributes)) g.setAttribute(key, attr);
    g.setIndex(mesh.index);
    g.setDrawRange(0, count);
    g.boundingSphere = mesh.boundingSphere;
    return g;
  }
  return { near: mesh, mid: level(ranges[1]), far: level(ranges[0]) };
}
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  assembleTree,
  atlas,
  cultivar,
  groveTree,
  grow,
  treeDepth,
  treeRange,
  treeShader
});
