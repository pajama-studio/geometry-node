// SPDX-License-Identifier: GPL-3.0-or-later
// The embedded viewer controls are free software. The models retain their art licence.
'use strict';
(()=>{
const $=id=>document.getElementById(id);
const all=(q,p=document)=>Array.from(p.querySelectorAll(q));
const cards=all('.object');
const entries=new Map(cards.map(card=>[card.dataset.id,card]));
const names=new Map(cards.map(card=>[card.dataset.id,card.dataset.name.replaceAll('-',' ')]));
const norm=t=>t.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const texts=new Map(cards.map(card=>[card,norm(card.dataset.name+' '+card.dataset.theme+' '+card.querySelector('.copy').textContent)]));
const picks=new Set();
let matched=[],only=false,page=0,showAll=false;
const PAGE=20;
function showControls(){
  const n=picks.size;
  const btn=$('openTray');
  btn.textContent='Open tray · '+n+' ↗';
  btn.setAttribute('aria-disabled',String(!n));
  if(n)btn.href='Builder/index.html#tray/'+[...picks].join('');
  else btn.removeAttribute('href');
  $('empty').disabled=$('pickedOnly').disabled=!n;
  $('pickedOnly').setAttribute('aria-pressed',String(only));
  $('pickedOnly').textContent=only?'All models':'Selected only';
  $('pickAll').disabled=matched.length===0||matched.every(x=>picks.has(x.dataset.id));
  $('pickAll').textContent='Add all results';
}
function refresh(){
  if(!picks.size)only=false;
  const query=norm($('q').value).split(' ').filter(Boolean);
  const type=$('kind').value,theme=$('family').value;
  matched=cards.filter(c=>(!only||picks.has(c.dataset.id))&&(!type||c.dataset.category===type)&&(!theme||c.dataset.theme===theme)&&query.every(q=>texts.get(c).includes(q)));
  const n=matched.length, pages=Math.ceil(n/PAGE)||1;
  page=Math.max(0,Math.min(page,pages-1));
  const begin=showAll?0:page*PAGE,end=showAll?n:Math.min(n,begin+PAGE);
  const visible=new Set(matched.slice(begin,end));
  for(const card of cards){
    const id=card.dataset.id,pressed=picks.has(id);
    card.hidden=!visible.has(card);
    if(card.classList.contains('intray')===pressed)continue;
    const toggle=card.querySelector('.pick');
    card.classList.toggle('intray',pressed);
    toggle.setAttribute('aria-pressed',String(pressed));
    toggle.setAttribute('aria-label',(pressed?'Remove ':'Add ')+names.get(id)+(pressed?' from tray':' to tray'));
    toggle.textContent=pressed?'✓ Added':'+ Add';
  }
  $('result').textContent=n+' '+(n===1?'model':'models')+(n>PAGE&&!showAll?' · '+(begin+1)+'–'+end:'');
  $('page').textContent=showAll?'Showing '+n:'Page '+(page+1)+' of '+pages;
  $('previous').disabled=page===0;$('next').disabled=page+1===pages;
  $('emptyResults').hidden=n>0;
  for(const item of ['previous','next','page'])$(item).hidden=showAll||n<=PAGE;
  $('showAll').hidden=n<=PAGE;
  $('showAll').textContent=showAll?'Use pages':'Show all '+n;
  showControls();
}
function reset(t='',k='',picked=false){
  $('family').value=t;$('kind').value=k;$('q').value='';
  only=picked;page=0;showAll=false;refresh();
}
function jump(){document.querySelector('.traybar').scrollIntoView({block:'start'})}
for(const card of cards){
  card.querySelector('.pick').addEventListener('click',()=>{
    const id=card.dataset.id;
    if(!picks.delete(id))picks.add(id);
    refresh();
  });
}
$('pickAll').onclick=()=>{for(const c of matched)picks.add(c.dataset.id);refresh()};
$('pickedOnly').onclick=()=>{reset('','',!only);jump()};
$('empty').onclick=()=>{picks.clear();only=false;refresh()};
$('reset').onclick=()=>reset();
$('previous').onclick=()=>{page--;refresh();jump()};
$('next').onclick=()=>{page++;refresh();jump()};
$('showAll').onclick=()=>{showAll=!showAll;page=0;refresh();jump()};
for(const id of ['q','family','kind'])$(id).oninput=()=>{page=0;refresh()};
for(const a of all('[data-find]'))a.onclick=()=>reset(a.dataset.find);
for(const a of all('[data-kind]'))a.onclick=()=>reset('',a.dataset.kind);
for(const el of all('.stop'))el.addEventListener('toggle',()=>{
  if(el.open)requestAnimationFrame(()=>el.scrollIntoView({block:'start'}));
});
function initial(){
  if(location.hash.startsWith('#picks-')){
    const s=location.hash.slice(7);
    if(!/^(?:[0-9a-z]{2}){1,400}$/.test(s))return;
    const ids=s.match(/../g);
    if(ids.some(id=>!entries.has(id)))return;
    picks.clear();for(const id of ids)picks.add(id);
    reset('','',true);
    requestAnimationFrame(()=>$('catalogue').scrollIntoView());
  }
}
const lightbox=$('zoom');
let group=[],index=0,origin;
function change(step){
  index=(index+step+group.length)%group.length;
  const link=group[index],cap=link.dataset.caption||link.querySelector('img')?.alt||'Lakeside Life';
  $('large').alt=cap;$('large').src=link.href;
  $('caption').textContent=cap;
  $('imageCount').textContent=group.length>1?(index+1)+' of '+group.length:'';
  $('forward').hidden=$('back').hidden=group.length<2;
}
document.addEventListener('click',e=>{
  const link=e.target.closest('a.light');
  if(!link||!lightbox.showModal||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  e.preventDefault();origin=link;
  const scope=link.closest('.route,.destination,.rooms,.handshots,.cast,.panel,.cards,.slice')||link.parentNode;
  group=all('a.light',scope).filter(a=>!a.closest('[hidden]'));
  if(!group.includes(link))group=[link];
  index=group.indexOf(link);
  change(0);
  lightbox.showModal();document.body.classList.add('framed');
});
$('close').onclick=()=>lightbox.close();
$('forward').onclick=()=>change(1);
$('back').onclick=()=>change(-1);
lightbox.onkeydown=e=>{
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){change(e.key==='ArrowLeft'?-1:1);e.preventDefault()}
};
lightbox.addEventListener('close',()=>{document.body.classList.remove('framed');$('large').removeAttribute('src');origin?.focus({preventScroll:true})});
lightbox.onclick=e=>{if(e.target===lightbox)lightbox.close()};
window.addEventListener('hashchange',initial);
document.documentElement.classList.add('on');
refresh();initial();
})();
