const {join,dirname,resolve}=require('path'),fs=require('fs'),sharp=require('sharp'),esbuild=require('esbuild')
const {readFileSync:read,writeFileSync:save}=fs
const {W,H}=process.env,K=join(H,'Grove'),G=join(K,'Guide')
const shared=resolve(process.env.SHARED||'../pajama-ui')
const fonts=resolve(process.env.FONTS||'../boardwalk/build/type')
const threePath=dirname(dirname(require.resolve('three')))
async function go(){
 fs.mkdirSync(G+'/Portraits',{recursive:true})
 require(join(shared,'bundle.cjs')).buildTokens(G,fonts)
 fs.copyFileSync('web/README.txt',K+'/README.txt')
 for(const f of fs.readdirSync('listing'))if(f.endsWith('.md'))fs.copyFileSync('listing/'+f,join(H,'Listing',f))
 const art=read('web/ART-LICENCE.txt','utf8')
 fs.copyFileSync('web/ART-LICENCE.txt',K+'/ART-LICENCE.txt')
 save(K+'/SOFTWARE-LICENCE.txt',read('web/SOFTWARE-LICENCE.txt','utf8')+'\n\nThree.js r180 and OrbitControls\n\n'+read(join(threePath,'LICENSE'),'utf8'))
 for(let f of ['START.html','seed.svg','styles.css','Guide.html','guide.css']){
  if(fs.existsSync('web/'+f))fs.copyFileSync('web/'+f,(f==='START.html'?K:G)+'/'+f)
 }
 const entries=JSON.parse(read(W+'/web.json'))
 const fields=entries.filter((x,i)=>i%10===0).map(x=>'<a href="../START.html#'+x.id+'">'+x.id+' '+x.family+'</a>').join('')
 save(G+'/Guide.html',read('web/Guide.html','utf8').replace('FAMILY_LINKS',fields).replace('MID_COUNT',entries[12].counts[1].toLocaleString('en-US')).replace('FAR_COUNT',entries[12].counts[0].toLocaleString('en-US')))
 save(G+'/catalog.js' ,'window.groveEntries='+JSON.stringify(entries)+';window.groveTerms='+JSON.stringify(art)+';\n')
 if(!process.argv.includes('fast'))for(let e of entries){
  await sharp(W+'/portraits/'+e.id+'-2.png').resize(402,402).webp({quality:89,alphaQuality:94}).toFile(G+'/Portraits/'+e.id+'.webp')
 }
 await esbuild.build({entryPoints:['web/editor.mjs'],target:'es2022',nodePaths:[dirname(threePath)],bundle:true,format:'iife',minify:true,legalComments:'inline',outfile:G+'/editor.js'})
 const lines=['ID,Tree,Family,Height_m,Crown_width_m,Near_blades,Near_triangles,Mid_triangles,Far_triangles,Near_file,Mid_file,Far_file']
 for(let e of entries)lines.push([e.id,e.title,e.family,e.h,e.d,e.blades,...[...e.counts].reverse(),...['Near','Mid','Far'].map(k=>'GLB/'+k+'/'+e.id+'.glb')].join(','))
 save(K+'/Tree-list.csv',lines.join('\r\n')+'\r\n')
 console.log('Built',entries.length,'library entries.')
}
go().catch(e=>{console.error(e);process.exitCode=1})
