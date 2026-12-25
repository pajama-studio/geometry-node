// SPDX-License-Identifier: MIT
'use strict';
const byId=id=>document.getElementById(id);
const items=[...document.querySelectorAll('#items article')];
const aliases={Fleet:'vehicle truck fire engine transport',Crew:'firefighter person character figure human',Buildings:'architecture house station building',Apparatus:'rescue device tool equipment',Kit:'equipment prop gear',Interiors:'furniture room indoor',Yard:'street outdoor garden furniture',Ground:'street road sidewalk tile kerb grid ground'};
const also={'Day-Watch':'pumper hose pump','South-Sound':'rescue boat dinghy skiff carrier','Ridge-Runner':'ladder van','Mill-Brook':'water tank tender tanker','Footpath':'utility supply wooden tray','Quay-Truck':'flatbed cargo','Inez':'signal helmet crank handle','Robin':'seated sitting hose','Engine-Hall':'repair garage twin fire truck','Lake-Bay':'single garage fire truck','Watch-Tower':'bell clock dispatch','Dry-Store':'shed boat storage','Mess-House':'kitchen meal staff break','Line-out':'water hose nozzle branch','Skiff':'rescue boat dinghy','Slip-trolley':'cradle trailer','Field-chest':'seat box bench'};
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

