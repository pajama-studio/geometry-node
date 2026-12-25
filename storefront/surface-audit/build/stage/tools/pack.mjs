// Version the URLs independently of the JavaScript bundle. Older sessions
// can finish loading the original GLBs during a rolling static deployment.
import { NodeIO, Logger } from '@gltf-transform/core'
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions'
import { reorder } from '@gltf-transform/functions'
import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer'
import { gzipSync } from 'node:zlib'
import { mkdirSync, writeFileSync } from 'node:fs'
import assert from 'node:assert/strict'
await Promise.all([MeshoptEncoder.ready, MeshoptDecoder.ready])
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .setLogger(new Logger(Logger.Verbosity.ERROR))
  .registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder })
export async function pack(folder, id, raw) {
  const doc = await io.readBinary(raw)
  const root = doc.getRoot()
  if (root.listMeshes().length) await doc.transform(reorder({ encoder: MeshoptEncoder, target: 'size' }))
  doc
    .createExtension(EXTMeshoptCompression)
    .setRequired(true)
    .setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER })
  const out = await io.writeBinary(doc)
  const check = (await io.readBinary(out)).getRoot()
  assert.deepEqual(
    check.listAnimations().map((a) => [a.getName(), a.listChannels().length]),
    root.listAnimations().map((a) => [a.getName(), a.listChannels().length]),
  )
  assert.equal(check.listSkins().length, root.listSkins().length)
  const bytes = gzipSync(out, { level: 9 })
  mkdirSync(folder, { recursive: true })
  writeFileSync(folder + '/' + id + '.mw', bytes)
  return bytes.length
}
