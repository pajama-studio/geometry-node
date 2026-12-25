/* Six well positions, measured in metres in the delivered glTF frame. */
'use strict';
const rows=[[-1.027,-.511],[0,-.511],[1.027,-.511],[-1.027,.511],[0,.511],[1.027,.511]];
const presets=[
 {title:'Finders keepers',ids:[53,23,51,1,61,32],turn:[13,-14,-31,18,33,-14]},
 {title:'After the swell',ids:[67,91,94,15,93,73],turn:[0,0,-21,19,-14,8]},
 {title:'First swim',ids:[97,84,76,87,81,88],turn:[4,11,22,68,18,-7]},
 {title:'Slow road',ids:[21,24,27,44,48,46],turn:[9,-13,-27,13,-4,-9]}
];
function initial(i=0){
 const {ids,turn}=presets[i];
 return {ids:ids.slice(),beds:turn.map((a,j)=>({turn:a,phase:[0,16,28,10,3,21][j],percent:100,reverse:false,hidden:false}))}
}
function check(s){
 if(!Array.isArray(s.beds)||s.beds.length!==rows.length||s.ids?.length!==rows.length||s.beds.every(v=>v?.hidden))throw Error('Choose a six-place pool recipe. Your current selection is unchanged.');
 return s.beds.map(t=>{
  for(let [k,a,b]of [['turn',-180,180],['phase',0,47],['percent',40,100]])if(!Number.isInteger(t?.[k])||t[k]<a||t[k]>b)throw Error('Invalid pool position. Your selection is unchanged.');
  if(typeof t.hidden!=='boolean'||typeof t.reverse!=='boolean')throw Error('Invalid action. Your selection is unchanged.');
  const {turn,phase,percent,hidden,reverse}=t;return{turn,phase,percent,hidden,reverse}
 })
}
function prepare(s,ref){
 return s.ids.map((id,j)=>{
  const {turn,percent,hidden,phase,reverse}=s.beds[j],radius=ref.get(id).radius;
  return {id,hidden,phase,reverse,offset:[rows[j][0],.16,rows[j][1]],rotate:turn*Math.PI/180,size:Math.floor((.398/radius)*percent*100)/10000}
 })
}
module.exports={presets,initial,prepare,check,rows}

