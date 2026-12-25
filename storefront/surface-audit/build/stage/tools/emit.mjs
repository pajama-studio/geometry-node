import { MeshoptEncoder as encoder, MeshoptSimplifier as simplify } from 'meshoptimizer'
import { Matrix3, Matrix4, Vector3 } from 'three'
import { execFileSync } from 'node:child_process'
import { writeFileSync, mkdirSync } from 'node:fs'
import { gzipSync } from 'node:zlib'
import { attachment } from './flex.mjs'
import assert from 'node:assert/strict'
const dir = 'web/public/scene/'
mkdirSync(dir, { recursive: true })
mkdirSync('target', { recursive: true })
execFileSync(process.env.CXX || 'c++', [
  '-std=c++17',
  '-O3',
  '-ffast-math',
  'tools/visibility.cpp',
  '-o',
  'target/visibility',
])
await Promise.all([encoder.ready, simplify.ready])
const buf = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength)
const byte = (x) => Math.round(Math.max(0, Math.min(1, x)) * 255)
export const write = (file, data) => writeFileSync(dir + file, gzipSync(data, { level: 7 }))
// The opaque district batch has no blending pass. Keep overhead glass as
// frosted blue enamel, preserving the actual panes, pitch and mullions.
export const skylight = (mesh, m) =>
  m?.getAlphaMode() === 'BLEND' && /roof|skylight|canopy|north light/i.test(mesh.getName())
export function build(doc, file, key) {
  const mesh = doc.getRoot().listScenes()[0]
  const masks = []
  const v = new Vector3(),
    rgb = [],
    nrm = [],
    pos = [],
    idx = [],
    lo = [Infinity, Infinity, Infinity],
    hi = [-Infinity, -Infinity, -Infinity]
  mesh.traverse((node) => {
    if (!node.getMesh()) return
    const mat = new Matrix4().fromArray(node.getWorldMatrix()),
      normal = new Matrix3().getNormalMatrix(mat)
    for (const p of node.getMesh().listPrimitives()) {
      const m = p.getMaterial()
      const flex = attachment(key, node.getMesh().getName(), m.getName())
      const [r, g, b, a] = m.getBaseColorFactor()
      const pane = skylight(node.getMesh(), m)
      if (m.getAlphaMode() === 'BLEND' && a < 0.84 && !pane) continue
      const em = m.getEmissiveFactor(),
        e = m.getExtension('KHR_materials_emissive_strength')?.getEmissiveStrength() ?? 1
      const color = pane ? [116, 164, 173] : [r, g, b].map((x, j) => byte(Math.sqrt(x + em[j] * e * 0.15)))
      const glow = byte((Math.max(...em) * e) / 3)
      const rough = pane ? 58 : byte(m.getRoughnessFactor()),
        metal = byte(m.getMetallicFactor())
      const paint = p.getAttribute('COLOR_0')
      const P = p.getAttribute('POSITION'),
        N = p.getAttribute('NORMAL'),
        F = p.getIndices(),
        offset = pos.length / 3
      assert.ok(P && N && F, file)
      for (let i = 0; i < P.getCount(); i++) {
        v.fromArray(P.getElement(i, [])).applyMatrix4(mat)
        masks.push(flex(v.x, v.y, v.z))
        pos.push(v.x, v.y, v.z)
        for (let j = 0; j < 3; j++) {
          const q = v.getComponent(j)
          lo[j] = Math.min(lo[j], q)
          hi[j] = Math.max(hi[j], q)
        }
        v.fromArray(N.getElement(i, [])).applyNormalMatrix(normal)
        nrm.push(v.x, v.y, v.z)
        if (paint) {
          const c = paint.getElement(i, [])
          rgb.push(
            ...color.map((v, j) => Math.round(v * Math.sqrt(Math.max(0, Math.min(1, c[j]))))),
            glow,
            rough,
            metal,
          )
        } else rgb.push(...color, glow, rough, metal)
      }
      for (let i = 0; i < F.getCount(); i++) idx.push(offset + F.getScalar(i))
    }
  })
  const pts = Float32Array.from(pos),
    normals = Float32Array.from(nrm)
  const raw = Uint32Array.from(idx)
  const ratio = idx.length > 240000 ? 0.45 : idx.length > 27000 ? 0.57 : 0.84
  const near =
    idx.length < 4000 || key === 'light/001-Barber-Cape'
      ? raw
      : simplify.simplifyWithAttributes(
          raw,
          pts,
          3,
          normals,
          3,
          [0.002, 0.002, 0.002],
          null,
          3 * Math.floor((ratio * idx.length) / 3),
          0.0018,
          ['Permissive'],
        )[0]
  const [remap, n] = encoder.reorderMesh(near, true, false)
  const vertices = new Float32Array(n * 3),
    normal = new Float32Array(n * 3)
  const packed = Buffer.alloc(n * 16)
  for (let i = 0; i < remap.length; i++) {
    const k = remap[i]
    if (k >= n) continue
    for (let j = 0; j < 3; j++) {
      const x = pts[i * 3 + j]
      vertices[3 * k + j] = x
      normal[3 * k + j] = normals[i * 3 + j]
      packed.writeUInt16LE(Math.round(((x - lo[j]) * 65535) / (hi[j] - lo[j] || 1)), k * 16 + j * 2)
      packed[k * 16 + 8 + j] = rgb[i * 6 + j]
      packed[k * 16 + 12 + j] = byte(0.5 + 0.5 * normals[i * 3 + j])
    }
    packed[k * 16 + 7] = rgb[i * 6 + 4]
    packed[k * 16 + 11] = rgb[i * 6 + 3]
    packed[k * 16 + 15] = masks[i] + (rgb[i * 6 + 5] > 110 ? 128 : 0)
  }
  const visibility = execFileSync('target/visibility', {
    input: Buffer.concat([buf(new Uint32Array([n, near.length])), buf(vertices), buf(normal), buf(near)]),
  })
  assert.equal(visibility.length, n)
  for (let i = 0; i < n; i++) packed[i * 16 + 6] = visibility[i]
  const far =
    near.length < 3600
      ? new Uint32Array()
      : simplify.simplify(near, vertices, 3, 3 * Math.floor((0.23 * near.length) / 3), 0.009, [
          'Permissive',
          'Prune',
        ])[0]
  const chunks = [
    encoder.encodeVertexBuffer(packed, n, 16),
    encoder.encodeIndexBuffer(buf(near), near.length, 4),
    far.length ? encoder.encodeIndexBuffer(buf(far), far.length, 4) : Buffer.alloc(0),
  ]
  const head = new Uint32Array([0x32574d, n, near.length, far.length, chunks[0].length, chunks[1].length])
  write(file, Buffer.concat([buf(head), ...chunks]))
  return {
    file,
    flex: masks.some(Boolean),
    min: lo,
    max: hi,
    near: near.length / 3,
    far: (far.length || near.length) / 3,
  }
}
