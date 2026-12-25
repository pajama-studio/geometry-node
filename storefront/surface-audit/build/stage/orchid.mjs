import fs from 'node:fs'
import {NodeIO,Logger} from '@gltf-transform/core'
import {ALL_EXTENSIONS} from '@gltf-transform/extensions'
import {dedup,weld,quantize,prune} from '@gltf-transform/functions'
import {gzipSync} from 'node:zlib'
const dir=process.env.QA+'/Candidates/',io=new NodeIO().registerExtensions(ALL_EXTENSIONS).setLogger(new Logger(Logger.Verbosity.ERROR))
const d=await io.read(dir+'Static/Orchids.glb')
await d.transform(dedup(),weld(),quantize(),prune())
fs.mkdirSync(dir+'Harbour/art',{recursive:true})
fs.writeFileSync(dir+'Harbour/art/prop3.mw',gzipSync(await io.writeBinary(d)))
