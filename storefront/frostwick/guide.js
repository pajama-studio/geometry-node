"use strict";
const byId = (id) => document.getElementById(id)
const parts = Array.from(document.querySelectorAll('#parts article'))
function search(){
 const q=byId('query').value.toLowerCase().trim()
 const family=byId('type').value
 let count=0
 for(const card of parts){
   card.hidden=!!(family && family!==card.dataset.group)||!card.textContent.toLowerCase().includes(q)
   if(!card.hidden)count++
 }
 byId('matches').textContent=count ? count+' part'+(count===1?'':'s'):'No parts match. Clear the filters.'
}
function fit(){
 const r=Number(byId('radius').value), f=Number(byId('frames').value)
 byId('metres').value=r.toFixed(2)+' m'
 byId('count').value=f
 byId('fit').value='Allow '+(2*(r+.72)).toFixed(2)+' m across. One turn takes '+(f/24).toFixed(2)+' seconds.'
}
for(const key of ['a','b']){
 const el=byId(key)
 el.onclick=()=>{
   for(const k of ['a','b']){
     byId(k).classList.toggle('on',k===key)
     byId('view'+k).hidden=k!==key
     byId(k).setAttribute('aria-pressed',k===key?'true':'false')
   }
   byId('csv').href='Plans/'+(key==='a'?'Carol-Square':'Lantern-Lane')+'.csv'
 }
}
byId('a').click()
byId('query').oninput=search
byId('type').onchange=search
byId('radius').oninput=fit
byId('frames').oninput=fit
search()
fit()
