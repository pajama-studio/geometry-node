const fs=require('fs'),path=require('path'),validator=require('gltf-validator'),crypto=require('crypto')
const {W}=process.env,source=W+'/editor-extracted/models',result=[]
const walk=folder=>fs.readdirSync(folder,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(folder+'/'+e.name):e.name.endsWith('.glb')?[folder+'/'+e.name]:[])
async function main(){
 for(const p of walk(source)){
  const b=fs.readFileSync(p)
  const v=(await validator.validateBytes(new Uint8Array(b),{maxIssues:30})).issues
  const row={file:path.relative(source,p),sha256:crypto.createHash('sha256').update(b).digest('hex'),errors:v.numErrors,warnings:v.numWarnings,info:v.numInfos}
  if(row.errors+row.warnings>0)throw Error(JSON.stringify([row,v.messages.slice(0,4)]))
  result.push(row)
 }
 if(result.length!==306)throw Error('Incomplete set of editor samples')
 fs.writeFileSync(W+'/reopened/editor-validator.json',JSON.stringify(result,null,1))
 console.log('Edited files passed',result.length)
}
main().catch(e=>{console.error(e);process.exitCode=1})
