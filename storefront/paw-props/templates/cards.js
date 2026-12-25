"use strict"
const all = JSON.parse(document.querySelector("#data").textContent)
const $ = id => document.getElementById(id)
const code = id => String(id).padStart(3,"0")
const number = n => Number(n.toFixed(4)).toString()
const size = n => n.toLocaleString("en-US")
const sec = t => Number(t.toFixed(2)).toString()+" s"
const text = str => String(str).replace(/[<>&"']/g,c=>({"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;","'":"&#39;"}[c]))
const button = (where,label) => '<button type="button" id="'+where+'">'+label+'</button>'
let showBack=false, lineOnly=false, list=all, active=0, cardBack=false, lastOwner=null
const dialog=$("inspector")
const words=r=>[r.id,code(r.id),r.key,r.title,r.action,r.group,r.clip,...r.targets,...Object.keys(r.controls),...r.lines.map(x=>x.node)].join(" ").toLowerCase()
all.forEach(r=>r.words=words(r))
Array.from(new Set(all.map(r=>r.group))).forEach((title,index)=>{
 const opt=document.createElement("option")
 opt.value=String(index+1)
 opt.textContent=String(index+1).padStart(2,"0")+" · "+title
 $("group").append(opt)
})
function pressed(k,val){$(k).setAttribute("aria-pressed",String(val))}
function listCards(){
 const q=$("query").value.trim().toLowerCase(), group=$("group").value
 const terms=q.split(/\s+/)
 list=all.filter(r=>(!lineOnly||r.ropeSpans)&&(!group||Number(group)===r.series)&&terms.every(w=>/^\d{1,3}$/.test(w)?Number(w)===r.id:r.words.includes(w)))
 $("amount").textContent=list.length+" / 100 props"
 $("reset").hidden=!q&&!group&&!lineOnly
 pressed("rope",lineOnly)
 pressed("face",!showBack)
 pressed("rear",showBack)
 $("empty").hidden=!!list.length
 $("models").innerHTML=list.map(r=>
  '<button type="button" class="card" id="p'+r.id+'" aria-label="'+text("Open "+code(r.id)+" "+r.title)+'">'+
  '<img src="'+(showBack?r.reverse:"Guide/Thumbnails/"+code(r.id)+".jpg")+'" loading="lazy" width="400" alt="">'+
  '<span class="cardId">'+code(r.id)+'</span>'+
  '<span class="caption"><span class="productName">'+text(r.title)+'</span><span class="code">'+sec(r.duration)+'</span></span>'+
  '<span class="hint">'+text(r.group)+(r.ropeSpans?'<span class="lineBadge"> · Rope</span>':'')+'</span></button>').join("")
 for(const r of list)$("p"+r.id).onclick=()=>{lastOwner=$("p"+r.id);location.hash=code(r.id)}
}
function reset(){
 $("query").value=""; $("group").value=""; lineOnly=false
 listCards();$("query").focus()
}
$("query").oninput=$("group").onchange=listCards
$("rope").onclick=()=>{lineOnly=!lineOnly;listCards()}
$("rear").onclick=()=>{showBack=true;listCards()}
$("face").onclick=()=>{showBack=false;listCards()}
$("reset").onclick=document.querySelector("#empty button").onclick=reset
function hide(){
 if(dialog.open)dialog.close()
 if(/^\d{3}$/.test(location.hash.slice(1)))history.replaceState(null,"",location.href.split("#")[0])
 if(lastOwner&&lastOwner.isConnected)lastOwner.focus({preventScroll:true})
 lastOwner=null
}
function updatePhoto(){
 const r=all[active-1]
 $("photo").src=r[cardBack?"reverse":"preview"]
 $("photo").alt=r.title+(cardBack?" viewed from behind, reduced detail":" in full detail")
 $("photoLink").href=$("photo").src
 $("largeView").href=$("photo").src
 pressed("fullView",!cardBack);pressed("backView",cardBack)
}
function collection(){return list.some(r=>r.id===active)?list:all}
function turn(direction){
 const pool=collection()
 const n=pool.findIndex(x=>x.id===active)
 const id=pool[(n+direction+pool.length)%pool.length].id
 history.replaceState(null,"","#"+code(id))
 openCard(id)
}
function openCard(id){
 const r=all[id-1]
 if(!r)return hide()
 if(!dialog.open)cardBack=showBack
 active=id
 const row=(a,b)=>"<div><dt>"+a+"</dt><dd>"+b+"</dd></div>"
 const node=k=>"<code>"+text(k)+"</code>"
 const anchor=a=>'<div class="control">'+node(a.key)+'<b>'+a.location.map(number).join(", ")+' m</b><p>'+text(a.use)+'</p></div>'
 const link=(file,label,highlight="")=>'<a class="'+highlight+'" href="'+r[file]+'" download>'+label+'</a>'
 $("clipNo").textContent=code(id)+" / 100"
 $("next").disabled=$("prev").disabled=collection().length===1
 $("detail").innerHTML='<div class="productPhoto"><a id="photoLink" href="'+r.preview+'" target="_blank" rel="noopener"><img id="photo" width="560"></a>'+
  '<div class="imageCaption"><div class="switch">'+button('fullView','Front')+button('backView','Lite back')+'</div>'+
  '<a id="largeView" href="'+r.preview+'" target="_blank" rel="noopener">Open picture ↗</a></div></div>'+
  '<div class="info"><p class="eyebrow">'+text(r.group.toUpperCase())+'</p><h2 id="title">'+text(r.title)+'</h2><p class="story">'+text(r.action)+'</p>'+
  '<div class="files">'+link("file","Full GLB ↓","primary")+link("lite","Lite GLB ↓")+link("source","Blender ↓")+link("interface","Rig JSON ↓")+'</div>'+
  '<dl class="spec">'+row("Root",node(r.key))+row("Animation",node(r.clip)+" · "+sec(r.duration))+
  row("Rest W × D × H",[r.dimensions[0],r.dimensions[2],r.dimensions[1]].map(number).join(" × ")+" m")+
  row("Clip W × D × H",[r.occupied[0],r.occupied[2],r.occupied[1]].map(number).join(" × ")+" m")+
  row("Triangles",size(r.triangles)+" full / "+size(r.liteTriangles)+" lite")+
  row("GLB size",r.bytes.map(v=>size(Math.round(v/1024))+" KiB").join(" / "))+'</dl>'+
  '<h3>Controls</h3>'+Object.entries(r.controls).map(([k,v])=>'<div class="control">'+node(k)+'<b>'+number(v.min)+' to '+number(v.max)+'</b><p>'+text(v.help)+'</p></div>').join("")+
  '<details><summary>Moving parts and anchor points</summary><div class="control"><p>Driven nodes</p>'+r.targets.map(node).join(" · ")+
  '<p>Other nodes at rest in root space, X / Y / Z. A point may follow its parent.</p></div>'+r.anchors.map(anchor).join("")+'</details>'+
  (r.lines.length?'<details open><summary>Rope spans · '+r.lines.length+'</summary>'+r.lines.map(a=>'<div class="control">'+node(a.node)+'<b>'+number(a.restLength)+' m</b><p>'+node(a.fromNode)+' → '+node(a.toNode)+'<br>Load '+node(a.loadNode)+' · '+text(a.mode)+'</p></div>').join("")+
  (id===1?'<p><a href="Guide/Lift-lines.json">Lift sockets ↗</a></p>':'')+'<a href="GUIDE.html#lines">Replacing the rope ↗</a></details>':'')+'</div>'
 $("fullView").onclick=()=>{cardBack=false;updatePhoto()}
 $("backView").onclick=()=>{cardBack=true;updatePhoto()}
 updatePhoto()
 if(!dialog.open)dialog.showModal()
 dialog.scrollTop=0
}
$("close").onclick=hide
$("next").onclick=()=>turn(1)
$("prev").onclick=()=>turn(-1)
dialog.addEventListener("cancel",e=>{e.preventDefault();hide()})
dialog.addEventListener("click",e=>{
 if(e.target!==dialog)return
 const a=dialog.getBoundingClientRect()
 if(e.clientX<a.left||e.clientX>a.right||e.clientY<a.top||e.clientY>a.bottom)hide()
})
dialog.addEventListener("keydown",e=>{
 if(e.key==="ArrowLeft"||e.key==="ArrowRight"){e.preventDefault();turn(e.key==="ArrowLeft"?-1:1)}
})
function follow(){openCard(Number(location.hash.slice(1)))}
window.addEventListener("hashchange",follow)
listCards()
if(location.hash)follow()
