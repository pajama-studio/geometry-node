const fs=require('fs'),{W,QA}=process.env,validate=require('gltf-validator').validateBytes
async function run(){
 let all=[]
 for(const t of ['gallery','sign','static']){
  let rows=fs.readFileSync(W+'/'+t+'.jsonl','utf8').trim().split('\n').map(x=>JSON.parse(x))
  for(let e of rows){
   const r=await validate(new Uint8Array(fs.readFileSync(QA+'/'+e.source)),{maxIssues:500})
   let {numErrors,numWarnings,numInfos}=r.issues
   all.push({file:e.source,numErrors,numWarnings,numInfos,codes:[...new Set(r.issues.messages.map(m=>m.code))]})
   if(numErrors||numWarnings)console.log(e.source,numErrors,numWarnings,all.at(-1).codes)
  }
 }
 fs.writeFileSync(W+'/static-validate.json',JSON.stringify(all,null,1))
 console.log(all.length,'models validated')
}
run().catch(e=>{console.error(e);process.exitCode=1})
