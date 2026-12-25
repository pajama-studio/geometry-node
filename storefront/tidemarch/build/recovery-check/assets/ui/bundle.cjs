// Optional offline font embedding. Fetch the two open-font packages at build time only.
const fs=require('fs'),path=require('path');
function buildTokens(target,fontDir){
 let faces='',licenses=[];
 for(const [pkg,family,weights] of [['nunito','Nunito Variable','200 1000'],['jetbrains-mono','JetBrains Mono Variable','100 800']]){
  let dir=path.join(fontDir,'node_modules','@fontsource-variable',pkg);
  let data=fs.readFileSync(path.join(dir,'files',pkg+'-latin-wght-normal.woff2'));
  faces+='@font-face{font-family:"'+family+'";font-weight:'+weights+';font-style:normal;font-display:swap;src:url(data:font/woff2;base64,'+data.toString('base64')+') format("woff2")}\n';
  licenses.push(family.toUpperCase()+' • LATIN\n'+fs.readFileSync(path.join(dir,'LICENSE'),'utf8'));
 }
 fs.writeFileSync(path.join(target,'Pajama.css'),fs.readFileSync(path.join(__dirname,'pajama.css'),'utf8')+faces);
 fs.writeFileSync(path.join(target,'FONT-LICENCES.txt'),licenses.join('\n\n'));
}
module.exports={buildTokens};

