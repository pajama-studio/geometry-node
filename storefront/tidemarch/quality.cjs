const fs=require('node:fs'),validator=require('gltf-validator');
(async()=>{const results=[];for(const f of process.argv.slice(2)){
 const a=await validator.validateBytes(new Uint8Array(fs.readFileSync(f)),{maxIssues:100});
 const r={name:f.split('/').pop(),errors:a.issues.numErrors,warnings:a.issues.numWarnings,info:a.info,messages:a.issues.messages.slice(0,8)};
 results.push(r);if(r.errors||r.warnings){console.log(r.name,r.errors,r.warnings,r.messages.slice(0,3));process.exitCode=1}
}
fs.writeFileSync((process.env.REPORT||'build/gltf-report.json'),JSON.stringify(results,null,2));console.log('Total',results.length,'Checks',results.map(q=>q.info.totalTriangleCount).reduce((a,b)=>a+b,0))
})()
