// SPDX-License-Identifier: GPL-3.0-or-later
// Local navigation and multi-select for Room to Talk.
'use strict';
(()=>{
 const $=id=>document.getElementById(id),grid=$('grid'),cards=Array.from(grid.children);
 const order=cards.map(c=>c.dataset.code),selection=new Set();
 const content=new Map(cards.map(c=>[c,(c.textContent+' '+c.dataset.code).toLowerCase()]));
 const pageSize=30;
 let found=[],page=0;
 function tray(){
   for(const c of grid.children){
     const chosen=selection.has(c.dataset.code),btn=c.querySelector('.miniature');
     btn.setAttribute('aria-pressed',String(chosen));btn.querySelector('span').textContent=chosen?'✓':'+';
     btn.setAttribute('aria-label',(chosen?'Remove ':'Add ')+c.dataset.code.replaceAll('-',' ')+(chosen?' from tray':' to tray'));
   }
   $('clear').disabled=!selection.size;$('select').disabled=found.every(c=>selection.has(c.dataset.code));
   const link=$('open');link.hidden=!selection.size;link.textContent='Open tray · '+selection.size+' ↗';
   const encoded=[...selection].map(k=>order.indexOf(k).toString(36).padStart(2,'0')).join('');
   link.href='Builder/index.html#tray='+encoded;
 }
 function show(){
   const size=found.length,pages=Math.ceil(size/pageSize);
   page=Math.max(0,Math.min(page,pages-1));
   grid.replaceChildren(...found.slice(page*pageSize,page*pageSize+pageSize));
   $('matches').textContent=size+' of '+cards.length+' models';$('none').hidden=!!size;
   $('prev').disabled=page<=0;$('next').disabled=page+1>=pages;
   $('page').textContent=size?'Page '+(page+1)+' of '+pages:'No matches';
   tray();
 }
 function refresh(){
   const q=$('query').value.toLowerCase().split(/\s+/).filter(Boolean),group=$('set').value,cat=$('category').value;
   found=cards.filter(c=>(!group||c.dataset.family===group)&&(!cat||c.dataset.kind===cat)&&q.every(v=>content.get(c).includes(v)));
   const v=$('sort').value;
   if(v==='abc')found.sort((a,b)=>a.dataset.code.localeCompare(b.dataset.code,'en'));
   if(v==='low'||v==='high')found.sort((a,b)=>(v==='low'?1:-1)*(a.dataset.tri-b.dataset.tri));
   page=0;show();
 }
 $('prev').onclick=()=>{page--;show();$('tools').scrollIntoView()};
 $('next').onclick=()=>{page++;show();$('tools').scrollIntoView()};
 $('query').oninput=refresh;
 for(const key of ['set','category','sort'])$(key).onchange=refresh;
 $('resetFilters').onclick=()=>{$('set').value=$('category').value=$('query').value='';$('sort').value='natural';refresh()};
 $('select').onclick=()=>{for(const c of found)selection.add(c.dataset.code);tray()};
 $('clear').onclick=()=>{selection.clear();tray()};
 for(const b of document.querySelectorAll('[data-bundle]'))b.onclick=()=>{
   for(const code of b.dataset.bundle.split(','))if(order.includes(code))selection.add(code);
   tray();$('open').focus();
 };
 for(const c of cards)c.querySelector('.miniature').onclick=()=>{
   const k=c.dataset.code;
   if(selection.has(k))selection.delete(k);else selection.add(k);
   tray();
 };
 document.documentElement.classList.add('enhanced');
 refresh();
})();
