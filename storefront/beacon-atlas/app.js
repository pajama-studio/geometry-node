/* Beacon Atlas offline catalogue. No network requests or storage. */
"use strict";
(() => {
 const $=id=>document.getElementById(id), all=s=>[...document.querySelectorAll(s)];
 const cfg=window.BEACON_INDEX, pieces=cfg.catalog, stage=document.querySelector(".stage");
 const state={group:"towers",q:"",kind:"",district:"",id:0,solo:false,zone:"explore",map:false,dusk:false,filtered:[],ready:false,started:false,fallback:false};
 const fmt=n=>n.toLocaleString("en-US");
 const str=x=>String(x).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"','&quot;');
 const svg=id=>'<svg aria-hidden="true" class="icon"><use href="#'+id+'"/></svg>';
 const image=m=>"Guide/Cards/"+m.code+".jpg";
 const size=m=>(m.high[2]-m.low[2]).toFixed(1)+" m";
 const category=m=>m.id<=100?"towers":"extras";
 const normalize=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim();
 const byLetter=(a,b)=>a.localeCompare(b,"en");
 const variants=arr=>[...new Set(arr)].sort(byLetter);
 const pairs=[["quick","family","district"],["searchAll","kinds","hoods"]];
 const report=s=>{$("notice").textContent=s;$("notice").hidden=!s};
 const world=new Island($("model"),cfg,choose,reason=>fallback(reason));
 const markers=pieces.slice(0,100).map(m=>{
   const el=document.createElement('button');el.className='mapPin';el.textContent=m.code;
   el.title=m.code+' · '+m.name;el.setAttribute('aria-label','Visit '+m.name);
   el.onclick=()=>choose(m.id,false);$('mapPins').append(el);return el;
 });
 function north(){
   const chart=$('mapPins');
   chart.hidden=!state.map||state.fallback||!state.ready;
   if(chart.hidden)return;
   const px=stage.clientWidth/world.width(),w=stage.clientWidth,h=stage.clientHeight;
   let font=Math.min(12,Math.max(8,3.13*px+3.74));
   const hits=[];
   for(let i=0;i<100;i++){
     const el=markers[i],m=pieces[i];
     const [x,y]=world.project(m.at);
     const off=x<13||y<9||x>w-13||y>h-9;
     let tiny=px<1.2 || hits.some(p=>Math.abs(p[0]-x)<font*2.47&&Math.abs(p[1]-y)<font*1.57);
     if(!tiny)hits.push([x,y]);
     el.hidden=off;el.classList.toggle('mini',tiny);
     el.style.cssText='font-size:'+font+'px;left:'+x+'px;top:'+y+'px';
   }
 }
 world.onrender=pin;
 function pin(){
   north();
   const x=pieces[state.id-1],n=document.querySelector(".waypoint");
   n.hidden=!state.ready||state.solo||!x||state.fallback;
   if(n.hidden)return;
   const pos=world.project([x.at[0],x.at[1],x.at[2]+x.high[2]+.14]);
   const inside=pos[0]>22&&pos[0]<stage.clientWidth-22&&pos[1]>34&&pos[1]<stage.clientHeight;
   n.hidden=!inside;
   n.style.left=pos[0]+"px";n.style.top=pos[1]+"px";n.firstElementChild.textContent=x.code;
 }
 function activate(){
   if(state.started)return;
   state.started=true;
   const scr=document.createElement("script");scr.src="Guide/geometry.js";scr.async=true;
   scr.onload=async()=>{
     try{
       await world.start();state.ready=true;report("");stage.classList.add("ready");drawView();
     }catch(e){fallback(e.message)}
   };
   scr.onerror=()=>fallback("The preview files were not found.");
   document.body.append(scr);
 }
 function fallback(reason){
   state.fallback=true;stage.classList.add("no3d");stage.classList.remove("ready");
   document.querySelector(".waypoint").hidden=true;
   report("Still images · "+reason+" The catalogue and models remain available.");
   drawView();
 }
 function drawView(){
  const m=pieces[state.id-1],solo=state.solo;
  $("mapPins").hidden=!state.map||!state.ready||state.fallback;
  stage.classList.toggle("localview",!!m&&!solo&&!state.fallback);
  stage.classList.toggle("chart",state.map);
  $("place").textContent=m?m.name:state.map?"Island map":"Beacon Hill";
  $("caption").textContent=m?m.code+"  /  "+m.family:state.map?"North at the top":"A town of 100 lighthouses";
  $("where").textContent=m?(m.id<=100?m.street+" · "+m.at[2].toFixed(1)+" m above the water":m.family+" · Harbour collection"):(state.map?"Zoom for numbers · Click to visit":"10 districts · 15 boats · Two ridgelines");
  $("hint").textContent=state.map?"Drag to pan · Scroll to zoom":"Drag to turn · Scroll to zoom · Click a light";
  $("hint").hidden=!!m;$("choice").hidden=!m;$("solo").hidden=!m;
  $("overview").textContent=m&&m.id<=100?"In town":"Island";
  $("mapmode").hidden=!!m;$("exit").title="Return to the island";
  for(const [k,y] of [["overview",!solo&&!state.map],["mapmode",state.map],["solo",solo],["day",!state.dusk],["night",state.dusk]])$(k).setAttribute("aria-pressed",String(y));
  $("details").hidden=!m;
  if(m){
   const code=m.code,orig=m.id<=100;
   let note=orig?m.cue:(m.id<=116?"Exterior model. Place the root on a level surface.":m.id<=123?"Set the origin at the waterline.":m.id<=144?"The lower end sits below grade. Place the root on the terrain.":"Set the origin at pavement height.");
   let content='<span class="micro">'+str(m.code+"  /  "+m.family)+'</span><h2>'+str(m.name)+'</h2><p>'+str(note)+'</p>';
   content+='<p class="spec">'+size(m)+' high · '+fmt(m.tri)+' triangles · '+(m.size/1024).toFixed(0)+' KiB</p>';
   if(orig)content+='<p class="spec">Photo reference · <a class="source" target="_blank" rel="noopener noreferrer" href="'+str(m.photo)+'">'+str(m.source)+' ↗</a></p>';
   content+='<div class="actions"><a class="button" download href="'+str(m.file)+'">'+svg('down')+'Save '+code+' GLB</a>';
   if(orig)content+='<button id="detailMode">'+(solo?"Find in town":"Inspect alone")+'</button>';
   content+='</div>';$("details").innerHTML=content;
   if(orig)$("detailMode").onclick=()=>choose(m.id,!solo);
  }
  $("previous").disabled=state.filtered.length<2;
  $("next").disabled=state.filtered.length<2;
  if(state.fallback){
   let src=m?image(m):state.map?"Guide/Beacon-Hill-map.jpg":"Guide/Whole-island.jpg";
   document.querySelector(".backdrop").style.backgroundImage="url('"+src+"')";
   $("hint").textContent="Static preview";
   if(state.map)$("where").textContent="See the numbered map in the guide.";
   return;
  }
  if(state.ready){
   world.night=state.dusk;world.see(state.id,state.solo,state.map);
  }
 }
 function optionList(select,items,current,any){
  select.replaceChildren(new Option(any,""),...items.map(name=>new Option(name,name)));
  select.value=current;
 }
 function refresh(){
  const a=pieces.filter(m=>category(m)===state.group),lights=state.group==="towers";
  const q=normalize(state.q),tokens=q.split(/\s+/);
  const choices=a.filter(m=>{
    if(state.kind&&m.family!==state.kind)return false;
    if(state.district&&m.street!==state.district)return false;
    const s=normalize([m.code,m.id,m.name,m.family,m.cue,m.source,m.street,m.group].join(" "));
    return tokens.every(part=>!part||s.includes(part));
  });
  state.filtered=choices;
  for(const [key,f,d] of pairs){
    if($(key).value!==state.q)$(key).value=state.q;
    $(key).placeholder=lights?"Name, place or number":"Name or H number";
    optionList($(f),variants(a.map(v=>v.family)),state.kind,"All families");
    optionList($(d),lights?variants(a.map(v=>v.street)):[],state.district,"All streets");
    $(d).hidden=!lights;
  }
  for(const btn of all('button.group'))btn.setAttribute("aria-pressed",String(btn.dataset.group===state.group));
  const desc=choices.length+" of "+a.length+" "+(lights?"lighthouses":"harbour pieces");
  $("tally").textContent=desc;$("found").textContent=desc;
  const none='<p class="empty">No matches. Try a different name or reset the filters.</p>';
  if(state.zone==="explore"){
   const saved=$("results").scrollTop;
   $("results").innerHTML=choices.map(m=>'<button type="button" class="result" data-id="'+m.id+'" aria-current="'+(state.id===m.id)+'"><img loading="lazy" width="55" height="61" alt="" src="'+image(m)+'"><div><b>'+str(m.name)+'</b><small>'+str(m.street||m.family)+' · '+size(m)+'</small></div><em>'+m.code+'</em>'+svg('arrow')+'</button>').join("")||none;
   $("results").scrollTop=saved;
   $("previous").disabled=choices.length<2;$("next").disabled=choices.length<2;
  }
  if(state.zone==="catalogue"){
   $("cards").innerHTML=choices.map(m=>'<article class="entry"><button class="photo" data-view="'+m.id+'" aria-label="Inspect '+str(m.name)+'"><img loading="lazy" width="530" height="630" alt="'+str(m.name)+'" src="'+image(m)+'"><span class="number">'+m.code+'</span></button><h3>'+str(m.name)+'</h3><p>'+size(m)+' · '+str(m.family)+'</p><div class="links"><button data-view="'+m.id+'">Inspect</button>'+(m.id<=100?'<button data-visit="'+m.id+'">Visit</button>':'')+'<a download href="'+str(m.file)+'">GLB ↓</a></div></article>').join('')||none;
  }
 }
 function filteredReset(){
  state.kind="";state.district="";state.q="";$("results").scrollTop=0;
 }
 function choose(id,alone=false){
  const m=pieces[id-1];if(!m)return;
  if(category(m)!==state.group){state.group=category(m);filteredReset()}
  if(!state.filtered.some(x=>x.id===id))filteredReset();
  navigate((alone||id>100?"solo/":"town/")+m.code);
 }
 function shift(which){
   const li=state.filtered;if(li.length<2)return;
   let k=li.findIndex(x=>x.id===state.id);
   if(k<0)k=which>0?-1:0;
   choose(li[(k+which+li.length)%li.length].id,state.solo);
 }
 function navigate(path){
  if(location.hash!=="#"+path) location.hash=path;
  route();
 }
 function route(){
   state.url=location.hash;
   const [page,code]=(location.hash.slice(1)||"explore").split("/");
   state.zone=page==="catalogue"||page==="guide"?page:"explore";
   for(const sec of ["explore","catalogue","guide"]){
    $(sec).hidden=sec!==state.zone;
    if(state.zone===sec)$("nav-"+sec).setAttribute("aria-current","page");
    else $("nav-"+sec).removeAttribute("aria-current");
   }
   const m=page==="town"||page==="solo"?pieces.find(v=>v.code===code):null;
   state.id=m?m.id:0;state.solo=!!m&&(page==="solo"||m.id>100);state.map=page==="map";
   if(m&&(category(m)!==state.group||!state.filtered.some(x=>x.id===m.id))){state.group=category(m);filteredReset()}
   refresh();
   if(state.zone==="explore"){
    activate();drawView();
    const visible=document.querySelector('.result[aria-current="true"]');
    if(visible&&innerWidth>720)visible.scrollIntoView({block:"nearest"});
   }
   scrollTo({top:0,behavior:"instant"});
 }
 for(const [key,f,d] of pairs){
  $(key).oninput=e=>{state.q=e.target.value;$("results").scrollTop=0;refresh()};
  $(key).onkeydown=e=>{if(e.key==='Enter'&&state.filtered.length)choose(state.filtered[0].id,state.zone==="catalogue")};
  $(f).onchange=e=>{state.kind=e.target.value;$("results").scrollTop=0;refresh()};
  $(d).onchange=e=>{state.district=e.target.value;$("results").scrollTop=0;refresh()};
 }
 for(const btn of all('button.group')){
  btn.onclick=()=>{if(state.group===btn.dataset.group)return;state.group=btn.dataset.group;filteredReset();refresh()};
 }
 for(const k of ["clear","clearAll"])$(k).onclick=()=>{filteredReset();refresh()};
 $("results").onclick=e=>{let item=e.target.closest('[data-id]');if(item)choose(+item.dataset.id,state.solo&&state.id<=100)};
 $("cards").onclick=e=>{
  let item=e.target.closest('[data-view],[data-visit]');
  if(item)choose(+(item.dataset.view||item.dataset.visit),!!item.dataset.view);
 };
 $("fit").onclick=()=>drawView();
 $("zoomIn").onclick=()=>world.scale(.752);$("zoomOut").onclick=()=>world.scale(1/.752);
 $("solo").onclick=()=>choose(state.id,true);
 $("overview").onclick=()=>state.id&&state.id<=100?choose(state.id,false):navigate("explore");
 $("mapmode").onclick=()=>navigate(state.map?"explore":"map");
 $("previous").onclick=()=>shift(-1);$("next").onclick=()=>shift(1);
 $("exit").onclick=()=>navigate("explore");
 function lighting(dusk){
  stage.classList.toggle("night",dusk);state.dusk=dusk;world.night=dusk;world.refresh();
  $("day").setAttribute("aria-pressed",String(!dusk));$("night").setAttribute("aria-pressed",String(dusk));
 }
 $("night").onclick=()=>lighting(true);$("day").onclick=()=>lighting(false);
 window.addEventListener("keydown",e=>{
  if(state.zone!=="explore"||e.altKey||e.metaKey||e.ctrlKey||['SELECT','INPUT','TEXTAREA'].includes(e.target.tagName))return;
  if(e.key==="ArrowLeft")shift(-1);
  else if(e.key==="ArrowRight")shift(1);
  else if(e.key==="Escape")navigate("explore");
  else if(e.key==="-"||e.key==="_")world.scale(1.22);
  else if(e.key==="+"||e.key==="=")world.scale(1/1.22);
  else if(e.key==="0")drawView();
  else if(e.key==="d"||e.key==="D")lighting(!state.dusk);
  else if(e.key==="s"&&state.id&&state.id<=100)choose(state.id,!state.solo);
  else return;
  e.preventDefault();
 });
 window.addEventListener("hashchange",()=>{if(state.url!==location.hash)route()});route();
})();
