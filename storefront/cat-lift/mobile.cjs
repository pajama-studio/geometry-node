// Keep every named, metre-based pivot above the per-mesh local quantizer.
'use strict'
const {W,H}=process.env,fs=require('node:fs'),path=require('node:path')
const {NodeIO}=require('@gltf-transform/core')
const {EXTMeshoptCompression:Ext,KHRMeshQuantization:Quant}=require('@gltf-transform/extensions')
const {MeshoptEncoder,MeshoptDecoder}=require('meshoptimizer')
const {dedup,weld,quantize}=require('@gltf-transform/functions')
const assert=require('node:assert/strict')
const p=path.join
const dst=p(W,'mobile')
async function compact(){
 await MeshoptDecoder.ready; await MeshoptEncoder.ready
 fs.mkdirSync(dst,{recursive:true})
 const io=new NodeIO().registerExtensions([Ext,Quant]).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder})
 for(const item of JSON.parse(fs.readFileSync(p(H,'Model','anchors.json'))).files){
  const doc=await io.readBinary(fs.readFileSync(p(H,'Model',item.file)))
  const names=doc.getRoot().listNodes().map(n=>n.getName())
  for(const n of doc.getRoot().listNodes()){
   const m=n.getMesh()
   if(!m)continue
   const child=doc.createNode(n.getName()+'Surface').setMesh(m)
   n.setMesh(null).addChild(child)
  }
  await doc.transform(dedup(),weld({overwrite:false}),quantize({quantizePosition:16,quantizeNormal:12,pattern:/^(POSITION|NORMAL)$/,cleanup:true}))
  doc.createExtension(Ext).setRequired(true).setEncoderOptions({method:Ext.EncoderMethod.QUANTIZE})
  const buf=await io.writeBinary(doc)
  const proof=await io.readBinary(buf)
  const actual=proof.getRoot().listNodes().map(n=>n.getName())
  for(const key of names)assert.ok(actual.includes(key),'Lost pivot '+key)
  fs.writeFileSync(p(dst,item.file),buf)
  console.log(item.file,buf.length,require('node:zlib').gzipSync(buf,{level:9}).length)
 }
}
compact().catch(e=>{console.error(e);process.exit(1)})
