const {K,F,W,LIB,OUT}=process.env
const fs=require('fs'),p=require('path'),z=require('zlib'),esbuild=require('esbuild'),sharp=require('sharp')
const {buildTokens}=require('../pajama-ui/bundle.cjs')
const join=p.join,read=f=>fs.readFileSync(f),json=f=>JSON.parse(read(f)),write=(file,data)=>fs.writeFileSync(file,data)
const mkdir=f=>fs.mkdirSync(f,{recursive:true})
const links=json('links.json')
const moves=[['Double take',132],['Window watch',96],['Counter walk',24],['Arrive',24],['Take a seat',42],['Sitting',84],['Back to work',36],['Make biscuits',68],['Ear to the door',72],['Morning bow',84],['Box inspection',88],['Paper chase',80]]
const icon=name=>'<svg aria-hidden="true"><use href="#icon-'+name+'"/></svg>'
const zipped=path=>z.deflateSync(read(path),{level:7}).toString('base64')
async function web(mode,update=false){
 const online=mode==='online',full=mode==='full'
 const root=online?join(W,'pip-site','dist'):full?K:F
 const s=join(root,'Studio')
 for(const d of ['Cats','Actions',...(full?['Faces']:[])])mkdir(join(s,d))
 const cats=Array.from({length:full?100:1},(_,i)=>{
  const {id,name,shop,coat,build,tag,colors,label,length,stature}=json(join(W,'meta',String(i+1).padStart(3,'0')+'.json'))
  return {id,name,shop,coat,build,tag,colors,label,length,stature}
 })
 buildTokens(s,join(LIB,'type'))
 for(const file of ['mark.svg','style.css'])fs.copyFileSync(join('studio',file),join(s,file))
 const markup=read('studio/index.html').toString()
 const title=online?'Meet Pip · Free animated 3D cat | Shop Cats':full?'Shop Cats · 100 miniature cats | Offline studio':'Pip · Free offline cat studio'
 const summary=full?'Choose a shop cat, style it and export a rigged model with 12 actions.':'Try Pip, a free rigged 3D cat. Play 12 actions, change its coat and save your own animated GLB.'
 const site=online?'<a href="Free-Pip-v1.0.0.zip" download title="Download the free Pip pack" aria-label="Download the free Pip pack">'+icon('save')+'<span>Pip files</span></a>':'<a href="START.html" aria-label="Open the illustrated guide">'+icon('book')+'<span>Guide</span></a>'
 const nav=site+(full?'<button id="browse" class="choose">'+icon('grid')+'Browse 100 cats</button>':'<button id="purchase" class="choose">'+icon('bag')+'All 100 cats · $5</button>')
 const foot='<button class="text" id="footerHelp">Studio help</button>'+(online?'<a href="Free-Pip-v1.0.0.zip" download>Free Pip ZIP</a>':'<a href="START.html">Open guide</a>')
 write(join(root,online?'index.html':'Studio.html'),markup.replace('__TITLE__',title).replace('__SUMMARY__',summary).replace('__EDITION__',mode).replace('__NAV__',nav).replace('__FOOT__',foot))
 fs.copyFileSync('ART-LICENCE.txt',join(root,'ART-LICENCE.txt'))
 const licence=read(join(LIB,'webdev/node_modules/three/LICENSE')).toString()
 write(join(root,'SOFTWARE-LICENCE.txt'),'SHOP CATS | STUDIO SOFTWARE\nCopyright © Pajama Miniatures\n\nYou may run the bundled studio locally to view, edit and export the included artwork. Keep it for your own use. Do not repackage or redistribute the studio or its asset data. The companion art licence covers the assets you export. Independent third-party software and fonts retain their original licences.\n\nSee Studio/FONT-LICENCES.txt for the bundled typefaces.\n\nThree.js r180 and the bundled controls and loader\n\n'+licence)
 const data={cats,mode,moves,tea:zipped(join(K,'Props/GLB/Tea-mug.glb'))}
 if(!full)Object.assign(data,{itch:links.itch,gum:links.gum})
 write(join(s,'catalogue.js'),'window.studio='+JSON.stringify(data)+';\n')
 await esbuild.build({entryPoints:['studio/app.mjs'],minify:true,legalComments:'inline',bundle:true,format:'iife',target:'es2022',outfile:join(s,'player.js'),nodePaths:[join(LIB,'webdev/node_modules')],define:{'process.env.NODE_ENV':'"production"'}})
 await sharp(join(W,'moves/00.png')).resize({width:540}).webp({quality:92}).toFile(join(s,'Pip.webp'))
 for(const c of cats){
  const out=join(s,'Cats',c.id+'.js')
  if(update&&fs.existsSync(out))continue
  const meta=json(join(W,'edit',c.id,'details.json'))
  meta.guard=c.build==='Cobby'
  const ob={glb:zipped(join(K,'GLB',c.label+'.glb')),paint:read(join(W,'edit',c.id,'channels.z')).toString('base64'),meta}
  write(out,'window.fur["'+c.id+'"]='+JSON.stringify(ob)+';\n')
  if(full)await sharp(join(W,'thumbs',c.id+'.png')).resize(258).webp({quality:86}).toFile(join(s,'Faces',c.id+'.webp'))
  const shelf=join(s,'Actions',c.id);mkdir(shelf)
  for(let i=0;i<12;i++)await sharp(join(W,'strips',c.id,i+'.png')).resize(200,166).webp({quality:81,alphaQuality:90}).toFile(join(shelf,i+'.webp'))
 }
 console.log(mode,cats.length,fs.statSync(join(s,'player.js')).size,'bytes JS')
}
;(async()=>{for(const mode of process.argv.slice(2).filter(x=>x!=='fast'))await web(mode,process.argv.includes('fast'))})().catch(e=>{console.error(e);process.exitCode=1})
