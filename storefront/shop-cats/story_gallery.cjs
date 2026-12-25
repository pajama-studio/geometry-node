// Write an offline-only photo catalogue. Keep production material outside the public tree.
const {rows,join,shot,paper}=require('./story_design.cjs'),{shots}=require('./story_exports.cjs')
const fs=require('fs'),p=require('path'),sharp=require('sharp'),{SG,K}=process.env
const target=join(SG,'Gallery')
const alts=[
 ['Pip looks up as Soot sniffs the empty bowl.','Close view of the brass bell beneath Pip’s paw.'],
 ['Freckle looks down at a fabric mouse tucked into a slipper.','Freckle stands with tail upright beside the morning slippers.'],
 ['Miso and a robin face each other through the wet glass.','Otis and Miso look out through raindrops before the robin catches their eye.'],
 ['Bramble and Maple stop with just a little air between their noses.','A view down into the carton, with Maple sitting between the flaps.'],
 ['Ink raises one front paw over the ball of paper.','Ink’s other paw catches the draft as it rolls.'],
 ['From above, the chart reveals the outline of a cat made of stars.','Waffle stands with a raised tail on the open book before sitting down.'],
 ['Sprout places one paw on the soft blue cotton next to a pocket with a star.','Sprout and Sugar lower their heads and take turns kneading the shirts.']
]
const captions=[
 ['Empty bowl.','One ring, please.'],['Found the mouse.','Up with the sun.'],
 ['Just a pane apart.','All quiet for now.'],['A whisker away.','No room for two.'],
 ['One good swipe.','Return serve.'],['A cat in the stars.','Claiming the page.'],
 ['Press and release.','Four paws on duty.']
]
const {targets}=require('./story_detail.cjs')
const order=[[1,2],[2,1],[2,1],[2,1],[1,2],[2,1],[1,2]]
const copy=(x,y)=>fs.copyFileSync(x,y)
async function generate(){
 fs.mkdirSync(join(target,'Thumbs'),{recursive:true})
 for(const name of ['Pajama.css','mark.svg','FONT-LICENCES.txt'])copy(join(K,'Studio',name),join(target,name))
 for(const ext of ['css','js'])copy('story_gallery.'+ext,join(target,'gallery.'+ext))
 const films=[]
 for(const [i,q] of rows.entries()){
   const item={...q,k:q.id+'-'+q.scene,images:[],order:order[i],close:targets[q.scene]||null}
   const names=shots.map(([src,stem])=>stem).filter(s=>s.startsWith(q.id))
   for(const [j,name]of names.entries()){
      const filepath='Media/Stills/'+name+'.jpg'
      const {width,height}=await sharp(join(SG,filepath)).metadata()
      const thumb='Gallery/Thumbs/'+name+'.jpg'
      await sharp(join(SG,filepath)).resize({width:j===0?1536:540,withoutEnlargement:true}).jpeg({quality:j===0?93:89,mozjpeg:true}).toFile(join(SG,thumb))
      item.images.push({filepath,thumb,width,height,alt:j===0?q.alt:alts[i][j-1],caption:j===0?q.title:captions[i][j-1]})
   }
   films.push(item)
 }
 const raw=JSON.stringify(films,null,1)
 fs.writeFileSync(join(target,'stills.js'),'window.shopCatsDay = '+raw+'\n')
 let page=fs.readFileSync('story_gallery.html','utf8').replaceAll('<!-- FIRST -->',films[0].images[0].thumb)
 fs.writeFileSync(join(SG,'START.html'),page)
 const info=films.map((q,i)=>[q.time+'    '+q.title,q.phrase,'Cast    '+q.model,'Motion  '+q.motion,'Look for the detail    '+q.detail,...q.images.map(m=>p.basename(m.filepath)+'  |  '+m.alt),''].join('\n'))
 fs.writeFileSync(join(target,'Captions.txt'),['A DAY WITH SHOP CATS','Pajama Miniatures','',
 'Seven short scenes staged with models and actions from Shop Cats.',
 'The retail pack includes its five original scenes. These extra sets and prop animations were made for the pictures.',
 '','The full film runs for 26.58 seconds without sound. Individual clips play at 24 frames per second. The wide GIFs play at normal speed. Three extra close-up GIFs show paw contact at half speed. Each GIF has a brief hold before it starts again.','',...info].join('\n'))
 console.log('Made seven entries and '+films.map(q=>q.images.length).reduce((a,b)=>a+b,0)+' thumbnails')
}
generate().catch(e=>{console.error(e);process.exitCode=1})
