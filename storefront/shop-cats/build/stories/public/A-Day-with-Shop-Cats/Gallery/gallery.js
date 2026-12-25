'use strict'
;(()=>{
const stories=window.shopCatsDay
const by=id=>document.getElementById(id)
const text=(id,v)=>by(id).textContent=v
const display=by('focus'),film=by('film'),moment=by('moment'),list=by('list')
const url=i=>'#'+stories[i].scene.toLowerCase()
const fromHash=()=>Math.max(0,stories.findIndex(row=>row.scene.toLowerCase()===location.hash.toLowerCase().slice(1)))
let i=0,photoIndex=0,showingFilm=false
function label(){
 const active=!moment.hidden&&!moment.paused
 text('goLabel',active?'Pause moment':moment.hidden?'Play moment':'Resume moment')
 by('goIcon').setAttribute('href',active?'#pause':'#play')
}
function end(){
 moment.pause()
 by('hold').hidden=moment.hidden=true
 by('full').hidden=false
 label()
}
function toggle(){
 if(moment.hidden){
    by('hold').hidden=moment.hidden=false
    by('full').hidden=true
    moment.currentTime=0
 }
 if(moment.paused)moment.play().catch(err=>{if(err.name!=='AbortError'&&!moment.hidden){end();window.location.href=by('gif').href}})
 else moment.pause()
}
function viewPhoto(n){
 end()
 showingFilm=false
 by('movingPhoto').hidden=true
 const row=stories[i],order=[0,...row.order]
 photoIndex=(n+order.length)%order.length
 const m=row.images[order[photoIndex]]
 text('focusTitle',row.time+'  ·  '+m.caption)
 by('earlier').hidden=by('later').hidden=by('photoBig').hidden=false
 film.hidden=true
 const link=by('direct')
 link.href=by('photoBig').src=m.filepath
 by('photoBig').alt=m.alt
 link.textContent=m.width+' × '+m.height+'  ↗'
 if(!display.open)display.showModal()
}
function upClose(){
 const q=stories[i].close
 if(!q)return
 end()
 showingFilm=true
 text('focusTitle',q.who+'  ·  Half speed')
 const path='Media/Close-ups/'+q.name
 by('earlier').hidden=by('later').hidden=film.hidden=true
 by('movingPhoto').hidden=by('photoBig').hidden=false
 by('movingPhoto').href=by('photoBig').src=path+'.gif'
 by('direct').href=path+'.mp4'
 text('direct','Full speed ↗')
 by('photoBig').alt=q.alt
 if(!display.open)display.showModal()
}
function showFilm(){
 by('movingPhoto').hidden=true
 end()
 showingFilm=true
 text('focusTitle','A day with Shop Cats')
 by('direct').href='Media/A-Day-with-Shop-Cats.mp4'
 text('direct','Open the film ↗')
 by('earlier').hidden=by('later').hidden=by('photoBig').hidden=true
 film.hidden=false
 if(!film.getAttribute('src'))film.src='Media/A-Day-with-Shop-Cats.mp4'
 if(!display.open)display.showModal()
 film.currentTime=0
 film.play().catch(()=>{})
}
function select(n,source='UI'){
 i=(n+stories.length)%stories.length
 const row=stories[i],main=row.images[0]
 end()
 text('clock',row.time)
 text('step',row.id+' / 07')
 text('title',row.title)
 text('phrase',row.phrase)
 text('actors',row.model)
 text('moves',row.motion)
 text('notice',row.detail)
 by('closer').hidden=!row.close
 by('heroImg').src=main.thumb
 by('heroImg').width=main.width
 by('heroImg').height=main.height
 by('heroImg').alt=main.alt
 by('photo').href=main.filepath
 by('storyCard').href='Media/Boards/'+row.k+'.jpg'
 by('gif').href='Media/GIF/'+row.k+'.gif'
 by('clip').href=moment.src='Media/Clips/'+row.k+'.mp4'
 moment.poster=main.thumb
 moment.setAttribute('aria-label',row.phrase)
 by('insets').replaceChildren(...row.order.map((j,k)=>{
   const m=row.images[j],bt=document.createElement('button')
   const im=new Image()
   im.src=m.thumb
   im.alt=m.alt
   const str=document.createElement('span')
   str.textContent=m.caption
   bt.style.flex=(m.width/m.height)+' 1 0%'
   im.style.aspectRatio=m.width+' / '+m.height
   bt.append(im,str)
   bt.setAttribute('aria-label','Enlarge photo. '+m.caption)
   bt.onclick=()=>viewPhoto(k+1)
   return bt
 }))
 Array.from(list.children).forEach((b,k)=>b.setAttribute('aria-current',i===k?'true':'false'))
 centerCurrent()
 if(source!=='hash'&&location.hash!==url(i)){
    try{history.replaceState(null,'',url(i))}catch(e){location.hash=url(i)}
 }
}
function centerCurrent(){
 const b=list.children[i]
 if(list.scrollWidth>list.clientWidth+3){
    const center=b.getBoundingClientRect().left-list.getBoundingClientRect().left+(b.clientWidth-list.clientWidth)*.5
    list.scrollLeft+=center
 }
}
window.addEventListener('resize',centerCurrent)
const preload=[]
for(const [n,row]of stories.entries()){
 const button=document.createElement('button'),thumb=new Image(),time=document.createElement('time'),t=document.createElement('strong')
 button.className='thumb'
 for(const m of row.images.slice(1)){
   const im=new Image();im.src=m.thumb;preload.push(im)
 }
 thumb.src=row.images[0].thumb
 thumb.alt=''
 time.textContent=row.time
 t.textContent=row.title
 button.append(thumb,time,t)
 button.onclick=()=>{
   select(n)
   if(by('hero').getBoundingClientRect().top < -36)by('hero').scrollIntoView({block:'start'})
 }
 list.append(button)
}
by('go').onclick=toggle
moment.onclick=toggle
moment.onplay=moment.onpause=label
by('hold').onclick=()=>{end();by('go').focus({preventScroll:true})}
by('prev').onclick=()=>select(i-1)
by('next').onclick=()=>select(i+1)
by('earlier').onclick=()=>viewPhoto(photoIndex-1)
by('later').onclick=()=>viewPhoto(photoIndex+1)
by('full').onclick=()=>viewPhoto(0)
by('closer').onclick=upClose
by('whole').onclick=showFilm
by('done').onclick=()=>display.close()
display.addEventListener('click',e=>{
 const b=display.getBoundingClientRect()
 if(e.target===display&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))display.close()
})
display.addEventListener('close',()=>{film.pause();showingFilm=false})
window.addEventListener('keydown',ev=>{
 if(ev.altKey||ev.ctrlKey||ev.metaKey||ev.shiftKey)return
 if(ev.key==='Escape'&&!display.open&&!moment.hidden){end();return}
 if(!['ArrowLeft','ArrowRight'].includes(ev.key))return
 if(display.open&&showingFilm)return
 ev.preventDefault()
 const n=ev.key==='ArrowRight'?1:-1
 if(display.open)viewPhoto(photoIndex+n)
 else{
   select(i+n)
   if(list.contains(document.activeElement))list.children[i].focus({preventScroll:true})
 }
})
window.addEventListener('hashchange',()=>{if(i!==fromHash())select(fromHash(),'hash')})
document.addEventListener('visibilitychange',()=>{if(document.hidden){film.pause();moment.pause()}})
select(fromHash(),'hash')
})()
