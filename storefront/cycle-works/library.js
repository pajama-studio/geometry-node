// SPDX-License-Identifier: MIT
'use strict';
const byId=id=>document.getElementById(id);
const items=[...document.querySelectorAll('#items article')];
const aliases={Cycles:'bicycle bike vehicle frame',People:'person character human figure',Buildings:'architecture shop building',Workshop:'repair equipment tool',Ground:'tile street',Outside:'outdoor furniture',Accessories:'accessory',Track:'course lane road',Furnishings:'interior furniture'};
const also={'Deckhand':'long john cargo freight delivery','Porter':'longtail cargo freight delivery','Last-Light':'race sport road sprint','Day-Bell':'town city step through','Pocket-Ferry':'fold compact commuter','Ridgeline':'touring trek','Mae':'customer visitor','Otis':'mechanic technician','Cycle-Works':'repair garage workshop','Colour-Lab':'paint color','Ferry-Hire':'rental','Route-Club':'cafe café','Keeper':'cat kitten'};
const tokens=items.map(m=>[m.id,m.dataset.family,m.innerText,aliases[m.dataset.family],also[m.id]||''].join(' ').toLowerCase().replaceAll('-',' '));
function filter(){
 const terms=byId('query').value.toLowerCase().replaceAll('-',' ').trim().split(/\s+/);
 const family=byId('family').value;
 let sum=0;
 items.forEach((m,i)=>{
   m.hidden=Boolean(family&&m.dataset.family!==family)||!terms.every(term=>tokens[i].includes(term));
   if(!m.hidden)sum++;
 });
 byId('count').textContent=sum+' / '+items.length;byId('noResults').hidden=Boolean(sum);
}
function clearAll(){byId('query').value='';byId('family').value='';filter();}
byId('query').oninput=filter;byId('family').onchange=filter;byId('clear').onclick=clearAll;
function jump(){
 const requested=location.hash.slice(1);
 if(byId(requested)&&items.includes(byId(requested))){
   clearAll();byId(requested).scrollIntoView({block:'start'});
 }else filter();
}
window.addEventListener('hashchange',jump);
jump();

