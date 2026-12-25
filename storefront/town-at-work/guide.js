// SPDX-License-Identifier: GPL-3.0-or-later
'use strict';
(()=>{
 const by=id=>document.getElementById(id),roles=Array.from(document.querySelectorAll('.person'));
 const simple=s=>s.trim().normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g,'');
 const words=roles.map(x=>simple(x.dataset.keys));
 function filter(){
   const query=simple(by('search').value).split(/\s+/),grip=by('grip').value,team=by('team').value;
   let matches=0;
   roles.forEach((role,i)=>{
     const d=role.dataset;
     role.hidden=!!((grip&&grip!==d.grip)||(team&&team!==d.team)||query.some(s=>!words[i].includes(s)));
     if(!role.hidden)matches++;
   });
   by('count').textContent=matches+' role'+(matches===1?'':'s');by('empty').hidden=matches>0;
 }
 for(const id of ['search','grip','team'])by(id).addEventListener('input',filter);
 by('clear').onclick=()=>{for(const id of ['search','grip','team'])by(id).value='';filter();by('search').focus()};
 filter();
})();
