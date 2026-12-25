import {Garden} from './view.mjs'
import {levels,paints,unpack,rest,entryName,saveGLB,groupZip,download} from './pack.mjs'
const $=id=>document.getElementById(id)
const entries=window.groveEntries
const indexed=new Map(entries.map(e=>[e.id,e]))
const title=e=>e.id+' '+e.title
const fmt=n=>n.toLocaleString('en-US')
let model=null,stage=null,active=null,dye=null,which=0,filtered=entries,drawer=false
const narrow=matchMedia('(max-width:899px)')
const isMotion=matchMedia('(prefers-reduced-motion:reduce)')
const settings=new Map(),state={height:100,spread:100,paint:0,wind:!isMotion.matches,level:2,compare:false}
const defaults={height:100,spread:100,paint:0}
function open(from){
 drawer=Boolean(from&&narrow.matches)
 $('library').classList.toggle('open',drawer)
 $('shade').hidden=!drawer
 document.body.style.overflow=drawer?'hidden':''
 $('studio').inert=drawer;$('edit').inert=drawer
 document.querySelector('header').inert=drawer
 if(drawer){scrollCurrent();$('search').focus({preventScroll:true})}
}
narrow.addEventListener('change',()=>open(false))
function portrait(e){return 'Guide/Portraits/'+e.id+'.webp'}
const buttons=entries.map((e,k)=>{
 const btn=document.createElement('button')
 btn.type='button';btn.className='tile';btn.dataset.id=e.id
 const image=document.createElement('img')
 image.loading='lazy';image.alt='';image.src=portrait(e)
 const name=document.createElement('span');name.textContent=e.title
 const ref=document.createElement('code');ref.textContent=e.id
 btn.setAttribute('aria-pressed','false');btn.setAttribute('aria-label',title(e))
 btn.append(image,ref,name);$('tiles').append(btn)
 btn.onclick=()=>{open(false);choose(e);if(narrow.matches)$('browse').focus({preventScroll:true})}
 return btn
})
for(const name of new Set(entries.map(e=>e.family))){
 const e=document.createElement('option');e.value=e.textContent=name;$('family').append(e)
}
function filter(){
 const words=$('search').value.trim().toLowerCase().split(/\s+/),group=$('family').value
 filtered=[]
 for(let i=0;i<entries.length;i++){
  const e=entries[i],s=title(e).toLowerCase()+' '+e.family.toLowerCase()
  const ok=(!group||group===e.family)&&words.every(word=>s.includes(word))
  buttons[i].hidden=!ok
  if(ok)filtered.push(e)
 }
 $('total').textContent=filtered.length
 $('empty').hidden=filtered.length>0;$('tiles').hidden=!filtered.length
 $('tiles').scrollTop=0
 if(filtered.length&&!filtered.includes(active))choose(filtered[0])
 $('prev').disabled=$('next').disabled=filtered.length<=1
}
function scrollCurrent(){
 const t=buttons[entries.indexOf(active)],list=$('tiles')
 if(!t||t.hidden)return
 const box=t.getBoundingClientRect(),view=list.getBoundingClientRect()
 if(box.top<view.top||box.bottom>view.bottom){
  const step=box.height+9
  const rows=Math.max(1,Math.floor((view.height-15)/step))
  list.scrollTop+=box.top-view.top-15-Math.floor(rows/2)*step
 }
}
function move(i){
 if(!filtered.length)return
 choose(filtered[(filtered.indexOf(active)+i+filtered.length)%filtered.length])
}
function notice(s=''){$('notice').textContent=s}
function caption(){
 $('ref').textContent=active.id+'  /  '+active.family
 $('title').textContent=active.title
 const dot=document.createElement('span');dot.textContent='.';$('title').append(dot)
 for(let b of buttons)b.setAttribute('aria-pressed',String(b.dataset.id===active.id))
 for(const key of ['height','spread']){
  $(key).value=state[key]
  $(key).style.setProperty('--fill',String(state[key]-50)+'%')
  const value=((key==='height'?active.h:active.d)*state[key]/100).toFixed(2)+' m'
  $(key+'Val').value=value
  $(key).setAttribute('aria-valuetext',value)
 }
 for(let [group,key]of [['palette','paint'],['level','level']])for(const b of $(group).children)b.setAttribute('aria-pressed',String(+b.dataset.v===state[key]))
 $('gust').setAttribute('aria-checked',String(state.wind))
 $('compare').setAttribute('aria-pressed',String(state.compare))
 $('levels').hidden=!state.compare
 $('levels').replaceChildren(...[2,1,0].map(i=>{
  const el=document.createElement('div');el.textContent=levels[i]
  if(i===state.level)el.className='live'
  const s=document.createElement('span');s.textContent=fmt(active.counts[i])+' tris';el.append(s)
  return el
 }))
 $('triangles').textContent=fmt(active.counts[state.level])
 $('blades').textContent=fmt(active.blades)
 $('blades').nextElementSibling.textContent='Leaves · near'
 $('save').firstElementChild.textContent='Save '+levels[state.level]+' GLB'
}
function paint(reset=false){
 caption();notice()
 if(!model)return
 dye=rest(model,state)
 stage?.set(dye,active,state,reset)
 settings.set(active.id,{height:state.height,spread:state.spread,paint:state.paint})
}
function display(reset=false){
 caption();notice()
 if(stage&&model)stage.show(state.level,state.compare,state.wind,reset)
}
function error(s){
 $('load').textContent=s;$('load').hidden=false
 $('viewer').hidden=true;$('still').hidden=false
}
async function choose(rec){
 if(!rec)return
 const token=++which
 active=rec
 model=dye=null;stage?.clear();stage?.renderer.clear()
 if(location.hash!=='#'+rec.id)history.replaceState(null,'','#'+rec.id)
 Object.assign(state,settings.get(rec.id)||defaults)
 $('load').textContent='Opening the tree…';$('load').hidden=false
 $('still').src=portrait(rec);$('still').alt=title(rec)+', native render';$('still').hidden=false
 $('save').disabled=$('set').disabled=true
 caption();notice()
 requestAnimationFrame(scrollCurrent)
 try{
  const tree=await unpack(rec)
  if(token!==which)return
  model=tree
  paint(true)
  if(stage){$('load').hidden=$('still').hidden=true;$('viewer').hidden=false}
  else error('Showing a still. Enable WebGL 2 to rotate or compare trees.')
  $('save').disabled=$('set').disabled=false
 }catch(e){
  if(token!==which)return
  error('Could not load this tree. Check the extracted Guide folder or open the original GLBs.')
  if(!model)notice('Open GLB / Near / '+rec.id+'.glb directly.')
 }
}
function saveSet(all){
 if(!model||!dye)return
 const name=entryName(active,state)
 try{
  if(!all)download(saveGLB(active,dye,state,state.level),name+'-'+levels[state.level]+'.glb','model/gltf-binary')
  else{
   const files=[2,1,0].map(i=>[name+'-'+levels[i]+'.glb',saveGLB(active,dye,state,i)])
   files.push(['ART-LICENCE.txt',window.groveTerms],['Planting.json',JSON.stringify({title:active.title,id:active.id,finish:paints[state.paint],heightMetres:+(active.h*state.height/100).toFixed(5),widthMetres:+(active.d*state.spread/100).toFixed(5),heightPercent:state.height,widthPercent:state.spread,levelOrder:['Near','Mid','Far'],axis:'Y up',units:'metres',placement:'Use one level at a time, root at origin.'},null,2)+'\n'])
   download(groupZip(files),name+'-Set.zip')
  }
  notice('Requested '+active.id+' · '+(all?'three levels':levels[state.level])+' · '+paints[state.paint])
 }catch(e){notice('No file created. Reopen the extracted folder and try again.')}
}
$('search').oninput=filter;$('family').onchange=filter
$('clear').onclick=()=>{$('search').value=$('family').value='';filter();scrollCurrent()}
$('next').onclick=()=>move(1);$('prev').onclick=()=>move(-1)
$('browse').onclick=()=>open(true)
$('close').onclick=$('shade').onclick=()=>{open(false);$('browse').focus({preventScroll:true})}
window.addEventListener('keydown',e=>{if(e.key==='Escape'&&drawer)$('close').click()})
$('height').oninput=$('spread').oninput=e=>{state[e.target.id]=+e.target.value;paint()}
$('palette').onclick=e=>{let el=e.target.closest('button');if(el){state.paint=+el.dataset.v;paint()}}
$('level').onclick=e=>{let el=e.target.closest('button');if(el){state.level=+el.dataset.v;display()}}
$('gust').onclick=()=>{state.wind=!state.wind;display()}
$('fit').onclick=()=>stage?.fit()
$('compare').onclick=()=>{state.compare=!state.compare;display(true)}
$('reset').onclick=()=>{Object.assign(state,defaults,{wind:!isMotion.matches,level:2,compare:false});paint(true)}
$('set').onclick=()=>saveSet(true);$('save').onclick=()=>saveSet(false)
try{stage=new Garden($('viewer'))}catch(e){$('gust').disabled=$('fit').disabled=$('compare').disabled=true}
window.addEventListener('hashchange',()=>{let e=indexed.get(location.hash.slice(1));if(e&&e!==active){$('search').value=$('family').value='';filter();choose(e)}})
choose(indexed.get(location.hash.slice(1))||indexed.get('013'))
