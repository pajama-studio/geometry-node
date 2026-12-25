var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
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
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// glb.js
var glb_exports = {};
__export(glb_exports, {
  asLinear: () => asLinear,
  buildGLB: () => buildGLB,
  loadBoard: () => loadBoard,
  localPrint: () => localPrint,
  printBytes: () => printBytes
});
module.exports = __toCommonJS(glb_exports);
var pending = /* @__PURE__ */ new Map();
var pool = /* @__PURE__ */ new Map();
window.BoardwalkCache = (id, s) => {
  const job = pending.get(id);
  if (!job) return;
  (async () => {
    const a = Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
    const bytes = await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
    const d = read(bytes);
    if (d.g.asset.version !== "2.0" || d.g.nodes.find((n) => n.extras?.Number)?.extras.Number !== id) throw Error("Model mismatch");
    pool.set(id, bytes);
    if (pool.size > 5) pool.delete(pool.keys().next().value);
    return bytes;
  })().then(job.resolve, job.reject).finally(() => pending.delete(id));
};
function loadBoard(id) {
  if (pool.has(id)) return Promise.resolve(pool.get(id));
  if (pending.has(id)) return pending.get(id).promise;
  if (!/^\d{3}$/.test(id)) throw Error("Unknown item");
  let resolve, reject;
  const promise = new Promise((r, j) => {
    resolve = r;
    reject = j;
  });
  pending.set(id, { resolve, reject, promise });
  const el = document.createElement("script");
  el.src = "Guide/Cache/" + id + ".js";
  el.onload = () => el.remove();
  el.onerror = () => {
    pending.delete(id);
    el.remove();
    reject(Error("Extract the entire Boardwalk folder first."));
  };
  document.head.append(el);
  return promise;
}
var decode = new TextDecoder();
var encode = new TextEncoder();
var align = (n) => n + 3 & ~3;
function read(b) {
  const a = new DataView(b), u = (i) => a.getUint32(i, true);
  if (u(0) !== 1179937895 || u(4) !== 2 || u(8) !== b.byteLength || u(16) !== 1313821514 || u(24 + u(12)) !== 5130562) throw Error("Invalid model data");
  const g = JSON.parse(decode.decode(new Uint8Array(b, 20, u(12))));
  const views = g.bufferViews.map((v) => new Uint8Array(b, 28 + u(12) + (v.byteOffset || 0), v.byteLength));
  return { g, views };
}
function write(g, data) {
  let size = 0;
  g.bufferViews.forEach((d, i) => {
    d.byteLength = data[i].byteLength;
    d.byteOffset = size;
    size += align(d.byteLength);
  });
  g.buffers = [{ byteLength: size }];
  const json = encode.encode(JSON.stringify(g)), j = align(json.byteLength), b = new ArrayBuffer(28 + j + size), v = new DataView(b), a = new Uint8Array(b);
  [1179937895, 2, b.byteLength, j, 1313821514].forEach((q, k) => v.setUint32(4 * k, q, true));
  a.fill(32, 20, 20 + j);
  a.set(json, 20);
  v.setUint32(20 + j, size, true);
  v.setUint32(24 + j, 5130562, true);
  g.bufferViews.forEach((d, i) => a.set(data[i], 28 + j + d.byteOffset));
  return b;
}
function printBytes(src) {
  const { g, views } = read(src), img = g.images.find((x) => x.name.startsWith("Print-"));
  if (!img) throw Error("No print found");
  return views[img.bufferView].slice();
}
function asLinear(c) {
  return [0, 2, 4].map((i) => {
    let v = parseInt(c.slice(i, i + 2), 16) / 255;
    return +(v < 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4)).toFixed(7);
  });
}
function oneMetre(g, views, info) {
  const clip = { name: "Roll one metre", channels: [], samplers: [] }, t = Array.from({ length: 49 }, (_, i) => i / 48);
  const array = (vals, type, extra = {}) => {
    g.bufferViews.push({ buffer: 0 });
    views.push(new Uint8Array(new Float32Array(vals).buffer));
    g.accessors.push({ bufferView: g.bufferViews.length - 1, componentType: 5126, type, count: t.length, ...extra });
    return g.accessors.length - 1;
  };
  const input = array(t.map((v) => 2 * v), "SCALAR", { min: [0], max: [2] });
  function animate(i, path, output) {
    clip.channels.push({ target: { node: i, path }, sampler: clip.samplers.length });
    clip.samplers.push({ input, output, interpolation: "LINEAR" });
  }
  for (const [i, n] of g.nodes.entries()) {
    if (n.extras?.Number) animate(i, "translation", array(t.flatMap((f) => [0, 0, -f]), "VEC3"));
    if (!n.extras?.Spin) continue;
    const [x, y, z, w] = n.rotation || [0, 0, 0, 1];
    animate(i, "rotation", array(t.flatMap((f) => {
      let a = -f * 1e3 / info.dia, b = Math.sin(a), c = Math.cos(a);
      return [b * w + c * x, c * y - b * z, c * z + b * y, c * w - b * x];
    }), "VEC4"));
  }
  if (clip.channels.length !== 5) throw Error("Select the complete board to export motion.");
  g.animations = [clip];
}
function isolate(g, views, part) {
  const root = g.nodes[g.scenes[g.scene].nodes[0]], keep = g.nodes.filter((n) => {
    const k = n.extras?.Part;
    return k && { deck: k === "Deck", wheel: k === "Front wheel R", front: k.startsWith("Front"), rear: k.startsWith("Rear"), equipment: ["Guards", "Drive housings", "Bindings"].includes(k) }[part];
  });
  if (!keep.length) throw Error("Part is unavailable");
  if (part === "wheel") delete keep[0].translation;
  for (const n of keep) delete n.children;
  const list = {}, translated = {};
  for (const name of ["meshes", "materials", "textures", "images", "samplers", "accessors", "bufferViews"]) {
    list[name] = [];
    translated[name] = /* @__PURE__ */ new Map();
  }
  const out = [];
  function remap(key, idx) {
    const map = translated[key];
    if (map.has(idx)) return map.get(idx);
    const item = g[key][idx];
    map.set(idx, list[key].length);
    list[key].push(item);
    if (key === "meshes") for (const p of item.primitives) {
      for (const k in p.attributes) p.attributes[k] = remap("accessors", p.attributes[k]);
      p.indices = remap("accessors", p.indices);
      p.material = remap("materials", p.material);
    }
    if (key === "materials") {
      const tx = item.pbrMetallicRoughness.baseColorTexture;
      if (tx) tx.index = remap("textures", tx.index);
    }
    if (key === "textures") {
      item.source = remap("images", item.source);
      if (item.sampler !== void 0) item.sampler = remap("samplers", item.sampler);
    }
    if (key === "accessors" || key === "images") item.bufferView = remap("bufferViews", item.bufferView);
    if (key === "bufferViews") out.push(views[idx]);
    return map.get(idx);
  }
  keep.forEach((n) => {
    n.mesh = remap("meshes", n.mesh);
  });
  for (const key in list) {
    if (list[key].length) g[key] = list[key];
    else delete g[key];
  }
  g.nodes = [root, ...keep];
  root.children = keep.map((_, i) => i + 1);
  root.extras.Selection = part;
  root.name += " | " + part;
  g.scene = 0;
  g.scenes = [{ nodes: [0] }];
  return out;
}
function buildGLB(bytes, info, change = {}, part = "all", motion = false) {
  const colours = change.colours || {};
  if (!Object.keys(colours).length && !change.print && part === "all" && !motion) return bytes;
  let { g, views } = read(bytes);
  for (const m of g.materials) {
    const val = colours[m.name.replace("BW | ", "")];
    if (val) m.pbrMetallicRoughness.baseColorFactor = [...asLinear(val), 1];
  }
  if (change.print) {
    const im = g.images.find((im2) => im2.name.startsWith("Print-"));
    views[im.bufferView] = change.print;
    im.mimeType = "image/png";
    im.name = "Print-" + info.id + "-custom";
  }
  if (part !== "all") views = isolate(g, views, part);
  if (motion && part === "all") oneMetre(g, views, info);
  return write(g, views);
}
async function localPrint(file, record, base) {
  if (!["image/png", "image/jpeg", "image/webp"].includes(file.type)) throw Error("Choose a PNG, JPEG or WebP file.");
  if (file.size > 24 * 1024 * 1024) throw Error("Choose an image under 24 MB.");
  const img = await createImageBitmap(file);
  try {
    if (!img.width || !img.height || img.width * img.height > 4e7) throw Error("Choose a smaller image.");
    const canvas = document.createElement("canvas");
    canvas.height = 2048;
    canvas.width = Math.round(2048 * record.W / record.L);
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#" + base;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    const factor = Math.min(canvas.width / img.width, canvas.height / img.height), w = img.width * factor, h = img.height * factor;
    ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
    const blob = await new Promise((resolve) => canvas.toBlob(resolve, "image/png"));
    return new Uint8Array(await blob.arrayBuffer());
  } finally {
    img.close();
  }
}
