import { prune, dedup, quantize, weld } from '@gltf-transform/functions'
import { getBounds } from '@gltf-transform/core'
import { pack } from './pack.mjs'
export async function native(doc, id) {
  await doc.transform(
    prune(),
    dedup(),
    weld(),
    quantize({ quantizePosition: 15, quantizeNormal: 10 }),
    prune(),
  )
  const name = id + '-v2'
  const { NodeIO, Logger } = await import('@gltf-transform/core')
  const { ALL_EXTENSIONS } = await import('@gltf-transform/extensions')
  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).setLogger(new Logger(Logger.Verbosity.ERROR))
  await pack('web/public/scene', name, await io.writeBinary(doc))
  return { file: name + '.mw', native: true, ...getBounds(doc.getRoot().listScenes()[0]) }
}
