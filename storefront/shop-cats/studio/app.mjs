import {mount} from './player.mjs'
import {parseGLB,shapeLimits,plainShape,recolour,buildGLB} from './parts.mjs'
const $=x=>document.getElementById(x)
const icon=x=>'<svg aria-hidden="true"><use href="#icon-'+x+'"/></svg>'
const data=window.studio
const {cats,moves,mode}=data
const full=mode==='full',online=mode==='online'
const dialog=$('dialog')
const mono=(v,n=1)=>v.toFixed(n)
const state={motion:0,time:0,playing:!matchMedia('(prefers-reduced-motion:reduce)').matches,rate:1}
const looks=new Map()
const copyLook=()=>({colors:look.colors.slice(),shape:{...look.shape}})
function remember(){
  look.past.push(copyLook());if(look.past.length>50)look.past.shift()
  look.future.length=0
}
function restore(from,to){
  if(!look||busy||!look[from].length)return
  look[to].push(copyLook());Object.assign(look,look[from].pop())
  sync();paintLater=true;viewer?.change(look.shape)
}
$('undo').onclick=()=>restore('past','future')
$('redo').onclick=()=>restore('future','past')
function editField(input,apply){
 let captured=false
 input.oninput=()=>{if(!captured){remember();captured=true}apply()}
 input.onchange=input.onblur=()=>{captured=false}
}
const shapeNames={face:'Face width',ears:'Ear height',plume:'Tail volume',whiskers:'Whisker length'}
const colourNames=['Coat','Markings','Bib & paws','Accents','Eyes','Collar','Nose & pads']
const palettes=[
 ['Tea & toast','#d69e71','#89523a','#fff0d2','#eeb477','#75afa9','#3c7161','#bb6e65'],
 ['Blue smoke','#78899a','#3b4357','#f8f0e5','#a7bace','#dca843','#ad4d32','#91595e'],
 ['Hearth','#373640','#282432','#ffebcb','#b46c39','#c4a357','#a93539','#ae625f'],
 ['Peach milk','#fff0d6','#d48a64','#fff9e9','#b38677','#79987e','#7772ac','#c7675e'],
 ['Licorice','#433b46','#201e2b','#a99180','#596574','#afc052','#ba7441','#955365'],
 ['Lavender','#b5a3c2','#615873','#fffbee','#dfb58f','#70aeb7','#473668','#a55e68'],
 ['Hazelnut','#d1a87b','#694532','#ffebcb','#bd6135','#9eba75','#bc4442','#8d4e47'],
 ['Oat milk','#f1e5cf','#706560','#fffbef','#bf8150','#65aba1','#3d5666','#c8736c']
]
let cat,base,info,weights,look,original,px,viewer,tea,busy=true,paintLater=false,scrubbing=false,dirty=true
let sequence=0,page=0,toastTimer=0,thumbCount=6,clock=performance.now()
const sheet=document.createElement('canvas');sheet.width=sheet.height=1024
const context=sheet.getContext('2d',{willReadFrequently:true})
const b64=text=>{const s=atob(text),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b}
async function expand(str){
 const stream=new Blob([b64(str)]).stream().pipeThrough(new DecompressionStream('deflate'))
 return new Uint8Array(await new Response(stream).arrayBuffer())
}
function loadCache(id){
 return new Promise((resolve,reject)=>{
  const script=document.createElement('script')
  script.src='Studio/Cats/'+id+'.js'
  script.onload=()=>{const hit=window.fur[id];delete window.fur[id];script.remove();if(hit)resolve(hit);else reject(Error('Missing model.'))}
  script.onerror=()=>{script.remove();reject(Error('The cat file was not found. Keep the Studio folder next to this page.'))}
  document.head.append(script)
 })
}
function message(s){clearTimeout(toastTimer);$('toast').textContent=s;$('toast').hidden=false;toastTimer=setTimeout(()=>{$('toast').hidden=true},2700)}
function modal(title,content,wide=false){
 $('modalTitle').textContent=title;$('modalBody').innerHTML=content
 dialog.setAttribute('aria-labelledby','modalTitle');dialog.classList.toggle('wide',wide)
 if(!dialog.open)dialog.showModal()
 dialog.scrollTop=0
}
$('dismiss').onclick=()=>dialog.close()
dialog.onclick=e=>{if(e.target===dialog){const b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientY<b.top||e.clientX>b.right||e.clientY>b.bottom)dialog.close()}}
const help=()=>modal('Studio guide','<p><b>Explore the model.</b> Drag to turn it and scroll or pinch to zoom. Use the target button to reset the view. The camera saves a transparent PNG of the current frame.</p><p><b>Direct a take.</b> Pick any action below the model. Drag the timeline to pose the cat. Space pauses playback. The speed button changes the preview only.</p><p><b>Edit.</b> Try a palette, select a colour or shape the silhouette. Each pattern uses colours differently. Some coats have no patches. Undo and redo step through edits on this cat. Use Ctrl or Cmd with Z, and add Shift to redo. Reset restores the original. Edits stay in this tab until you close or reload it.</p><p><b>Take it with you.</b> Export a rigged cat with all 12 actions, or the 5.5-second mug scene. Saving the latter includes the moving mug and one action. Your original files stay untouched.</p><p>'+(online?'Download the free Pip files for the original Blender, FBX and GLB versions.':'See the <a href="START.html">illustrated guide</a> for the file list and timing.')+'</p>')
$('help').onclick=help
$('footerHelp').onclick=help
$('terms').onclick=()=>modal('A simple licence','<p>Use and edit '+(full?'these models':'Pip and the mug')+' in personal and commercial finished work, including games, films and illustrations. Credit is welcome and optional.</p><p>Do not resell or share the source files, standalone models, textures, animations or exported variants as reusable assets.</p><p><a href="ART-LICENCE.txt" target="_blank" rel="noopener">Art licence</a> · <a href="SOFTWARE-LICENCE.txt" target="_blank" rel="noopener">Software notices</a> · <a href="Studio/FONT-LICENCES.txt" target="_blank" rel="noopener">Font licences</a></p>')
if($('purchase'))$('purchase').onclick=()=>modal('All 100 Shop Cats','<p>Get 100 rigged miniature cats in Blender, GLB and FBX. Each has the same 12 moves fitted to its build. Mix colours and adjust the ears, tail, face and whiskers in the offline studio.</p><p>The full set includes five short animated scenes, including Pip in the bakery, and 32 separate props. One download. US$5 before any local tax.</p><div class="buyRow"><a class="shopbutton" href="'+data.itch+'" target="_blank" rel="noopener noreferrer">Buy on itch.io</a><a class="shopbutton" href="'+data.gum+'" target="_blank" rel="noopener noreferrer">Buy on Gumroad</a></div><p class="note">Choose either store. Both carry the same files.</p>')
function showLibrary(){
 const coats=[...new Set(cats.map(c=>c.coat))]
 modal('Choose a cat','<div class="filters"><input aria-label="Find a cat" type="search" id="finder" placeholder="Name, shop or number"><select id="filter" aria-label="Filter coats"><option value="">All coats</option>'+coats.map(c=>'<option>'+c+'</option>').join('')+'</select></div><div class="catsGrid" id="results"></div>',true)
 function filter(){
  const query=$('finder').value.toLocaleLowerCase().trim(),coat=$('filter').value
  const matches=cats.filter(c=>(!coat||coat===c.coat)&&[c.id,c.name,c.shop,c.coat,c.build,c.tag].join(' ').toLocaleLowerCase().includes(query))
  $('results').replaceChildren()
  if(!matches.length){$('results').innerHTML='<p style="grid-column:1/-1">No matches. Try a name like Pip, or clear the coat filter.</p>';return}
  for(const c of matches){
    const button=document.createElement('button');button.className='catItem'
    button.setAttribute('aria-pressed',cat?.id===c.id)
    button.innerHTML='<img loading="lazy" src="Studio/Faces/'+c.id+'.webp" alt=""><span>'+c.name+'</span><small>'+c.id+' · '+c.build+'</small>'
    button.onclick=()=>{dialog.close();if(cat?.id!==c.id)choose(c)}
    $('results').appendChild(button)
  }
 }
 $('finder').oninput=filter;$('filter').onchange=filter;filter()
 if(innerWidth>680)$('finder').focus()
}
if(full)$('browse').onclick=showLibrary
function invalidate(){dirty=true}
function makePalette(){
 $('recipes').replaceChildren()
 for(const [j,p] of [ ['Original',...cat.colors],...palettes.slice(1,5) ].entries()){
  const b=document.createElement('button');b.title=p[0];b.className='recipe'
  b.setAttribute('aria-label',p[0]+' palette')
  b.dataset.recipe=p.slice(1).join('|')
  b.innerHTML=[1,2,3,6].map(n=>'<i style="background:'+p[n]+'"></i>').join('')
  b.onclick=()=>{if(p.slice(1).join('|')===look.colors.join('|'))return;remember();look.colors=p.slice(1);sync();paintLater=true}
  $('recipes').appendChild(b)
 }
 $('swatches').replaceChildren()
 for(const [j,key] of colourNames.entries()){
  const l=document.createElement('label');l.className='swatch'
  l.innerHTML='<b></b><span>'+key+'</span><input aria-label="'+key+' colour" type="color">'+icon('edit')
  const input=l.querySelector('input')
  editField(input,()=>{look.colors[j]=input.value;sync();paintLater=true})
  $('swatches').append(l)
 }
 $('sliders').replaceChildren()
 for(const [key,title] of Object.entries(shapeNames)){
  const label=document.createElement('label'),bound=shapeLimits[key]
  label.innerHTML='<span>'+title+'</span><output></output><input type="range" aria-label="'+title+'" min="'+(-bound)+'" max="'+bound+'" value="0" step="1" data-key="'+key+'">'
  const r=label.querySelector('input')
  editField(r,()=>{look.shape[key]=Number(r.value);sync();viewer?.change(look.shape)})
  $('sliders').append(label)
 }
}
function progress(range){range.style.setProperty('--progress',100*(+range.value-+range.min)/(+range.max-+range.min)+'%')}
function sync(){
 const changed=look.colors.some((k,i)=>k!==cat.colors[i])||Object.values(look.shape).some(v=>v!==0)
 $('clear').disabled=!changed
 $('undo').disabled=!look.past.length;$('redo').disabled=!look.future.length
 for(const [i,b] of [...$('swatches').children].entries()){
   const color=look.colors[i];b.firstElementChild.style.backgroundColor=color;b.querySelector('input').value=color;b.title=colourNames[i]+' '+color
 }
 for(const r of $('sliders').querySelectorAll('input')){
   const v=look.shape[r.dataset.key];r.value=v;progress(r);r.previousElementSibling.textContent=(v>0?'+':'')+v+'%'
 }
 for(const b of $('recipes').children)b.setAttribute('aria-pressed',b.dataset.recipe===look.colors.join('|'))
}
$('surprise').onclick=()=>{
 if(!look)return
 remember();const alternatives=palettes.filter(p=>p[1]!==look.colors[0]);const choose=ary=>ary[Math.floor(Math.random()*ary.length)]
 look.colors=choose(alternatives).slice(1);look.colors[4]=choose(palettes)[5];look.colors[5]=choose(palettes)[6]
 sync();paintLater=true
}
$('clear').onclick=()=>{if(!look)return;remember();look.colors=cat.colors.slice();look.shape=plainShape();sync();paintLater=true;viewer?.change(look.shape)}
for(const [k,id] of ['palette','shape'].entries()){
 $(id+'Tab').onclick=()=>{$('paletteTab').setAttribute('aria-pressed',k===0);$('shapeTab').setAttribute('aria-pressed',k===1);$('palette').hidden=!!k;$('form').hidden=!k}
}
function paint(){
 if(!original)return
 paintLater=false;recolour(px.data,original,weights,info,cat.colors,look.colors)
 context.putImageData(px,0,0);viewer?.repaint()
}
function transport(){
 const t=state.time,d=moves[state.motion][1]/24
 $('time').textContent=mono(t)+' / '+mono(d)+'s';$('position').value=t*24;progress($('position'))
 $('position').setAttribute('aria-valuetext',mono(t,2)+' seconds of '+mono(d,2))
}
function jumping(i,t=0){
 state.motion=i;state.time=t;clock=performance.now()
 if(i!==0&&$('exportChoice').value==='mug'){$('exportChoice').value='cat';$('exportChoice').onchange()}
 $('moveName').textContent=moves[i][0];$('position').max=moves[i][1]
 page=Math.floor(i/thumbCount);strip();transport()
 if(viewer&&!busy)viewer.setMotion(i,t)
 invalidate()
}
function togglePlay(set=!state.playing){
 state.playing=set
 $('play').innerHTML=icon(set?'pause':'play')
 $('play').setAttribute('aria-label',set?'Pause':'Play');$('play').title=set?'Pause':'Play'
 clock=performance.now()
}
function motionButton(i){
 const b=document.createElement('button')
 b.className='take';b.setAttribute('aria-pressed',state.motion===i);b.title=moves[i][0]
 b.innerHTML='<img class="thumb" src="Studio/Actions/'+cat.id+'/'+i+'.webp" alt=""><span>'+moves[i][0]+'</span>'
 b.onclick=()=>{if(dialog.open)dialog.close();jumping(i);togglePlay(true)}
 return b
}
function strip(){
 if(!cat)return
 const n=$('takes').clientWidth
 const count=n<410?3:n<603?4:6
 if(count!==thumbCount){thumbCount=count;page=Math.floor(state.motion/count)}
 const target=$('takes');target.style.setProperty('--count',count);target.replaceChildren(...Array.from({length:count},(_,i)=>motionButton(i+count*page)))
}
$('earlier').onclick=()=>{page=(page+12/thumbCount-1)%(12/thumbCount);strip()}
$('later').onclick=()=>{page=(page+1)%(12/thumbCount);strip()}
let finger=0
$('takes').addEventListener('touchstart',e=>{finger=e.touches[0].clientX},{passive:true})
$('takes').addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-finger;if(Math.abs(d)>57)$(d<0?'later':'earlier').click()},{passive:true})
$('allMoves').onclick=$('moveName').onclick=()=>{
 if(!cat)return
 modal('12 actions','<div id="movesGrid" class="movesGrid"></div><p class="note">The thumbnails show the original coat. The stage keeps your edits.</p>',true)
 $('movesGrid').append(...moves.map((_,i)=>motionButton(i)))
}
window.addEventListener('resize',strip)
$('speed').onclick=()=>{
 const values=[.5,1,1.5,2]
 state.rate=values[(values.indexOf(state.rate)+1)%values.length];$('speed').textContent=state.rate+'×'
}
$('play').onclick=()=>togglePlay()
$('position').onpointerdown=()=>{scrubbing=true;togglePlay(false)}
window.addEventListener('pointerup',()=>scrubbing=false)
$('position').oninput=()=>{togglePlay(false);state.time=+$('position').value/24;viewer?.time(state.time);transport();invalidate()}
$('recenter').onclick=()=>viewer?.rest()
$('full').onclick=()=>{
 const isMax=document.querySelector('.stage').classList.toggle('maxStage')
 $('full').innerHTML=icon(isMax?'close':'expand')
 $('full').title=isMax?'Exit enlarged view':'Enlarge viewer'
 $('full').setAttribute('aria-label',$('full').title)
}
window.addEventListener('keydown',e=>{
 if(dialog.open||e.target.closest('input[type=search],select,textarea'))return
 if((e.ctrlKey||e.metaKey)&&!e.altKey&&e.key.toLowerCase()==='z'){
   e.preventDefault();$(e.shiftKey?'redo':'undo').click();return
 }
 if(e.target.closest('input'))return
 if(e.key==='Escape'&&document.querySelector('.maxStage'))$('full').click()
 else if((e.code==='Space'||e.key===' ')&&!e.target.closest('button,a')){e.preventDefault();togglePlay()}
})
function disable(value){
 busy=value;$('save').disabled=busy;$('snap').disabled=busy||!viewer
 $('look').inert=busy;document.querySelector('.stage').inert=busy
}
async function choose(meta){
 const seq=++sequence
 disable(true);$('loading').textContent='Opening '+meta.name+'…';$('loading').hidden=false
 $('problem').hidden=true
 try{
  const raw=await loadCache(meta.id)
  const [file,channels]=await Promise.all([expand(raw.glb),expand(raw.paint)])
  if(seq!==sequence)return
  const {gltf,body}=parseGLB(file),v=gltf.bufferViews[gltf.images[0].bufferView],pos=v.byteOffset||0
  const blob=new Blob([body.subarray(pos,pos+v.byteLength)],{type:'image/png'})
  const bitmap=await createImageBitmap(blob)
  if(seq!==sequence){bitmap.close();return}
  context.drawImage(bitmap,0,0);bitmap.close()
  px=context.getImageData(0,0,1024,1024);original=px.data.slice()
  cat=meta;info=raw.meta;weights=channels;base=file
  if(!looks.has(cat.id))looks.set(cat.id,{colors:cat.colors.slice(),shape:plainShape(),past:[],future:[]})
  look=looks.get(cat.id)
  $('catName').textContent=cat.name;$('catName').classList.toggle('long',cat.name.length>7)
  $('shopName').textContent=cat.shop+(full?'  /  '+cat.id:'  /  Free cat')
  $('details').textContent=cat.coat+' · '+cat.build
  if(!viewer){
    try{viewer=mount($('ray'),tea,invalidate)}
    catch(e){console.error(e);viewer=null}
  }
  makePalette();sync();paint()
  if(viewer){
   await viewer.install(file,meta,info,sheet,state.motion,0)
   if(seq!==sequence)return
   viewer.change(look.shape);$('still').hidden=true
  }else{
    $('still').src='Studio/Actions/'+cat.id+'/0.webp'
    $('problem').textContent='Enable WebGL 2 for a live preview. GLB export still works.';$('problem').hidden=false
    $('play').disabled=$('speed').disabled=$('position').disabled=$('recenter').disabled=true
  }
  disable(false);jumping(state.motion);togglePlay(state.playing)
 }catch(e){
  if(seq!==sequence)return
  console.error(e);$('problem').textContent=e.message||'Could not open the cat. Reload to try again.';$('problem').hidden=false
  $('save').disabled=true
 }finally{if(seq===sequence)$('loading').hidden=true}
}
function download(blob,name){
 if(!blob)throw Error('Download could not be prepared.')
 const url=URL.createObjectURL(blob),a=document.createElement('a')
 a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000)
}
$('snap').onclick=async()=>{
 if(!viewer||busy)return
 try{download(await viewer.picture(),cat.label+'-'+moves[state.motion][0].replaceAll(' ','-')+'.png')}
 catch(e){message('Could not capture the frame. Try a smaller view.')}
}
$('exportChoice').onchange=()=>{
 if($('exportChoice').value==='mug'&&state.motion!==0){jumping(0);togglePlay(true)}
 $('savedNote').textContent=$('exportChoice').value==='mug'?'One 5.5-second take with the moving mug.':'Includes your edits, the rig and textures.'
}
$('save').onclick=async()=>{
 if(!base||busy)return
 const b=$('save'),old=b.innerHTML;disable(true);b.textContent='Packing…'
 try{
   const scene=$('exportChoice').value==='mug'
   if(paintLater)paint()
   const changed=look.colors.some((c,i)=>c!==cat.colors[i])
   const png=changed?new Uint8Array(await (await new Promise(resolve=>sheet.toBlob(resolve,'image/png'))).arrayBuffer()):null
   const bytes=!scene&&!png&&!Object.values(look.shape).some(Boolean)?base:buildGLB(base,info,look.shape,png,scene?tea:null)
   const file=cat.label+(scene?'-Double-Take':'-Studio')+'.glb'
   download(new Blob([bytes],{type:'model/gltf-binary'}),file)
   message('Prepared '+file)
 }catch(e){console.error(e);message('Could not save. Try exporting again.')}
 finally{b.innerHTML=old;disable(false)}
}
function animate(now){
 requestAnimationFrame(animate)
 const dt=Math.min(.095,Math.max(0,(now-clock)/1000))
 clock=now
 if(busy||document.hidden||dialog.open)return
 if(paintLater)paint()
 if(viewer&&state.playing&&!scrubbing){
   const d=moves[state.motion][1]/24
   state.time=(state.time+dt*state.rate) % d
   viewer.time(state.time);transport();dirty=true
 }
 if(viewer&&dirty){dirty=false;viewer.render()}
}
async function init(){
 window.fur={};tea=await expand(data.tea);requestAnimationFrame(animate)
 const requested=new URLSearchParams(location.search).get('cat')
 await choose(cats.find(c=>c.id===requested)||cats[0])
}
init().catch(e=>{$('loading').textContent='Use a current desktop browser and keep the Studio folder with this page.';console.error(e)})
