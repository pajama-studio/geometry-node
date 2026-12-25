'use strict';
/* Shared placements for counters, tables and other bench assemblies. */
module.exports = function kit(config){
const {rows,presets,radius,word}=config;
function initial(i=0){
 const {ids,turn}=presets[i];
 return {ids:ids.slice(),beds:turn.map((a,j)=>({turn:a,phase:[0,16,28,10,3,21][j],percent:100,repeat:config.repeat?(presets[i].laps?.[j]||1):1,reverse:false,hidden:false}))}
}
function check(s){
 if(!Array.isArray(s.beds)||s.beds.length!==rows.length||s.ids?.length!==rows.length||s.beds.every(v=>v?.hidden))throw Error('Choose a six-place assembly recipe. Your current selection is unchanged.');
 return s.beds.map(t=>{
  for(let [k,a,b]of [['turn',-180,180],['phase',0,47],['percent',40,100]])if(!Number.isInteger(t?.[k])||t[k]<a||t[k]>b)throw Error('Invalid assembly position. Your selection is unchanged.');
  if(typeof t.hidden!=='boolean'||typeof t.reverse!=='boolean')throw Error('Invalid action. Your selection is unchanged.');
  const {turn,phase,percent,hidden,reverse,repeat=1}=t;
  if(!Number.isInteger(repeat)||repeat<1||repeat>(config.repeat?3:1))throw Error('Invalid repeat count. Your selection is unchanged.');
  return{turn,phase,percent,hidden,reverse,repeat}
 })
}
function prepare(s,ref){
 return s.ids.map((id,j)=>{
  const {turn,percent,hidden,phase,reverse}=s.beds[j],radius=ref.get(id).radius;
  return {id,hidden,phase,reverse,repeat:s.beds[j].repeat||1,offset:[rows[j][0],rows[j][2],rows[j][1]],rotate:turn*Math.PI/180,size:Math.floor((Math.min(1.4,config.radius/radius))*percent*100)/10000}
 })
}
return {presets,initial,prepare,check,rows,...config}}
