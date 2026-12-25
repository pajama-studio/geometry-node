/**
 * Bellwater Grove | one asset in three mutually exclusive scenes.
 * Call after GLTFLoader.parseAsync or loadAsync. No global state.
 * The supplied model remains immutable and may be reused for both variants.
 */
export function groveKey(meta) {
  if (!Number.isInteger(meta?.id) || meta.id < 0 || meta.id > 99) throw RangeError('Unknown tree ID')
  return String(meta.id + 1).padStart(3, '0')
}

export function loadGroveScenes(gltf, meta) {
  const id = groveKey(meta)
  const scenes = gltf.scenes
  if (scenes.length !== 3) throw Error('Select a three-scene Grove field model')
  const [first] = scenes[0].children
  if (first?.userData?.id !== id) throw Error('Tree identity differs from its manifest')
  const height = meta.max?.[1] ?? first.userData.height
  const y = height / first.userData.height
  if (!Number.isFinite(y) || y <= 0) throw Error('Expected a positive tree height')
  const source = first.geometry.attributes
  const position = source.position.clone()
  const normal = source.normal.clone()
  if (source._flex?.itemSize !== 3 || source._bud?.itemSize !== 3) throw Error('Check Grove file version')
  const Attr = source._bud.constructor
  const bud = new Attr(new Float32Array(position.count * 4), 4)
  const flex = new Attr(new Float32Array(position.count * 2), 2)
  const color = source.color
  // The world already applies its own scale at placement time. Stretch only the
  // variant in local space. The normal changes by the inverse transpose.
  for (let i = 0; i < position.count; ++i) {
    position.setY(i, position.getY(i) * y)
    const a0 = source._bud
    flex.setXY(i, source._flex.getX(i), source._flex.getY(i))
    bud.setXYZW(i, a0.getX(i), a0.getY(i) * y, a0.getZ(i), source._flex.getZ(i))
    const a = normal.getX(i), b = normal.getY(i) / y, c = normal.getZ(i)
    const n = 1 / Math.hypot(a, b, c)
    normal.setXYZ(i, a * n, b * n, c * n)
  }
  const result = {}
  for (const [slot, key] of ['near', 'mid', 'far'].entries()) {
    const node = scenes[slot].children[0]
    if (scenes[slot].children.length !== 1 || node?.userData.level.toLowerCase() !== key ||
        node.userData.id !== id || !node.geometry.index) throw Error('Unexpected scene order or index data')
    const g = new node.geometry.constructor()
    for (const [name, attr] of Object.entries({position, normal, color, flex, bud})) g.setAttribute(name, attr)
    g.name = node.name
    g.setIndex(node.geometry.index)
    g.computeBoundingBox()
    g.computeBoundingSphere()
    result[key] = g
  }
  return result
}

// 'base' is a directory URL ending in '/', with the 100 GLBs immediately below it.
export async function groveGeometry(meta, loader, base) {
  const gltf = await loader.loadAsync(new URL(groveKey(meta) + '.glb', base).href)
  return loadGroveScenes(gltf, meta)
}
