const {H,W}=process.env,fs=require('fs'),path=require('path'),zlib=require('zlib')
const {NodeIO}=require('@gltf-transform/core')
const {EXTMeshoptCompression:x,KHRMeshQuantization:k}=require('@gltf-transform/extensions')
const {MeshoptEncoder:e,MeshoptDecoder:d}=require('meshoptimizer')
const {dedup,weld,quantize}=require('@gltf-transform/functions')
async function test(){
 await e.ready;await d.ready
 const io=new NodeIO().registerExtensions([x,k]).registerDependencies({'meshopt.encoder':e,'meshopt.decoder':d})
 for(let name of ['Bellwater-Cat-Lift','Ladder-Down']){
  const f=fs.readFileSync(path.join(H,'Model',name+'.glb'))
  for(let mode of [2,3]){
   const doc=await io.readBinary(f)
   if(mode>0)await doc.transform(dedup(),weld({overwrite:false}))
   if(mode==2)await doc.transform(quantize({pattern:/^(NORMAL|COLOR_0)$/,quantizeNormal:8,quantizeColor:8,cleanup:true}))
   if(mode==3)await doc.transform(quantize({quantizePosition:16,quantizeNormal:8,quantizeColor:8,cleanup:true}))
   doc.createExtension(x).setRequired(true).setEncoderOptions({method:x.EncoderMethod.QUANTIZE})
   const buf=await io.writeBinary(doc),zip=zlib.gzipSync(buf,{level:9})
   const re=await io.readBinary(buf)
   console.log(name,mode,buf.length,zip.length,re.getRoot().listNodes().length,re.getRoot().listNodes().find(t=>t.getName()==='LoadLine')?.getScale())
   fs.writeFileSync(path.join(W,name+'-'+mode+'.glb'),buf)
  }
 }
}
test().catch(e=>{console.error(e);process.exit(1)})
