/* Bundle only the common viewer and Windward's own controls for the buyer. */
const path=require('path'),zlib=require('zlib'),fs=require('fs');
const {decode}=require('./merge.cjs');
function cut(s,first,end,replacement=''){
 let l=s.indexOf(first),r=s.indexOf(end,l+first.length);
 if(l<0||r<0)throw Error('Template changed at '+first);return s.slice(0,l)+replacement+s.slice(r)
}
function build(html,js,read,d,write){
 let shell=cut(html,'  <div class="tools" id="slots"', '  <div class="tools" id="extra"',read('studio10.html')+'\n');
 shell=cut(shell,'  <div class="field" id="examplesSection"','  <div class="field" id="lodSection"');
 shell=cut(shell,'    <div id="modes"','    <div class="row"><button id="cutaway"', '    <div id="modes" class="segment"><button id="single">Single</button><button id="wall">Wind row</button><button id="scenes">Scenes</button></div>\n')
  .replace(/<button id="cutaway".*?<\/button>/,'').replace('Light &amp; motion','Wind settings').replace('Save layout','Save recipe').replace('Load layout','Load recipe')
  .replace('Placement &amp; lighting notes','Placement &amp; reuse')
  .replace('Cutaway affects the preview only.','Click a model to select its place in a row.')
  .replace('These settings change the exported animation. The speed below the viewer affects playback only.','These settings change the export. The speed below the model affects playback only.')
  .replace('Open the example scenes','How the four scenes fit together').replace('Find a story or number','Name, number or action');
 write(path.join(d,'Studio.css'),read('studio.css')+'\n'+read('studio10.css'));
 js=cut(js,"import {combine,decode,plan,lightPlan,recut}",'const book=',"import * as wind from './windrow.cjs';\n");
 js=cut(js,'const defaults=', 'let state=',"const defaults=()=>wind.fresh(start);\n");
 js=cut(js,'let lastLayout=', 'function toast');
 js=js.replace("id==='Pool'?book.pool.bytes","typeof id==='string'?book.supports[id].bytes");
 js=cut(js,'  card.onclick=','  shown++;','  card.onclick=()=>chooseItem(info.id);\n');
 js=cut(js,'function sync(){','let rigging=false');
 js=cut(js,'function cut(){','function sky(){');
 js=cut(js,'function focus(){','function tick(t)');
 js=cut(js,' if(book.pool){',' lights.key.position.set('," setupLight();\n");
 js=cut(js,'  if(state.beds)bytes=','  const data=bytes.buffer','  bytes=await wind.bake(state,book,media);\n  if(token!==renderToken)return;\n');
 js=cut(js,'  if(book.pool){renderer.shadowMap.enabled','  group.traverse(o=>{','  placeLights();\n');
 js=js.replace('if(state.beds){o.castShadow=true;o.receiveShadow=true}',"o.castShadow=true;o.receiveShadow=true;")
  .replace('sky();if(win)cut();','sky();scene.background.set(0xf4f3ed);')
  .replace("if(book.id==='LW06')swing();","swing();").replace('state.beds?5.2:8.6',"state.mode==='single'?8.6:5.2");
 js=js.slice(0,js.indexOf('function updateSlider(key)'))+read('studio10.js');
 return {shell,sourceText:js}
}
function extras(light,root,d,read,write){
 const limits=JSON.parse(read(path.join(root,'Verification/Wind-limits.json')));
 for(let item of light.items)for(let [level,file] of Object.entries(item.files)){
  const v=limits[String(item.id).padStart(3,'0')+'-'+level];
  file.windBox=v.bounds;file.response=v.channels;
 }
 light.supports={};
 for(let e of light.examples){
  const code=e.base+'-0',data=fs.readFileSync('build/temp/10bases/'+e.base+'.glb');
  let desc=decode(data).doc,triangles=0;
  for(let m of desc.meshes)for(let p of m.primitives)triangles+=desc.accessors[p.indices].count/3;
  light.supports[e.base]={bytes:data.length,triangles};
  write(path.join(d,'Data/'+code+'.js'),'window.storyFiles["'+code+'"]="'+zlib.gzipSync(data,{level:8}).toString('base64')+'";\n')
 }
}
module.exports={build,extras}

