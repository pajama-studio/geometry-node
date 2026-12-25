'use strict';
// One cell is [water, far bank, near bank]. A negative water ID turns that module around.
const presets=[
 {title:'Bread at the lock',name:'Bread-at-the-lock',cells:[[6,19,22],[1],[12,20,23]]},
 {title:'The mill crossing',name:'The-mill-crossing',cells:[[-14,17,25],[2],[11,16,21],[7,18,24]]},
 {title:'Through the basin',name:'Through-the-basin',cells:[[-1],[10,20,21],[4],[13,18,23],[1]]},
 {title:'The long way home',name:'The-long-way-home',cells:[[9,19,22],[3],[-8,16,24],[-15,17,25],[5],[0,20,23]]}
];
function initial(i=0){
 const ids=[],beds=[];
 for(const cell of presets[i].cells)append(ids,beds,cell);
 return {ids,beds}
}
function append(ids,beds,cell=[15,0,0]){
 let j=ids.length/3;
 for(let l=0;l<3;l++){
  const signed=cell[l]||0,id=Math.abs(signed)||[15,16,23][l];
  ids.push(id);beds.push({phase:(j*7+l*13)%48,reverse:false,flip:l===0&&signed<0,hidden:signed===0});
 }
}
const reserved=(s,i)=>!s.beds[i].hidden&&s.ids[i]<=5;
function check(s){
 if(!Array.isArray(s.beds)||s.beds.length!==s.ids?.length||!s.beds.length||s.beds.length%3||s.beds.length>18||s.columns!==1)throw Error('Choose a one to six section canal.');
 const clean=s.beds.map((t,k)=>{
  const id=s.ids[k];
  if(!t||!Number.isInteger(id)||!(k%3?id>=16&&id<=25:id>=1&&id<=15)||!Number.isInteger(t.phase)||t.phase<0||t.phase>47||['flip','reverse','hidden'].some(key=>typeof t[key]!=='boolean')||k%3&&t.flip)throw Error('Check the water and bank positions in the canal recipe.');
  return {phase:t.phase,reverse:t.reverse,flip:t.flip,hidden:t.hidden}
 });
 if(!s.beds.some(t=>!t.hidden))throw Error('A canal needs at least one model.');
 return clean
}
function profile(s){
 const ids=s.ids,beds=s.beds;let column=0,delta=0,lo=0,result=[];
 while(column<ids.length){
  const n=column/3,p=beds[column],x=(n-(ids.length/3-1)/2)*6;
  const water=p.hidden?0:ids[column];
  const from=delta;
  if(water===1)delta+=p.flip?-1:1;
  lo=Math.min(lo,delta);
  result.push({column,n,x,water,from,to:delta,blocked:reserved(s,column)});
  column+=3
 }
 for(let t of result){t.from-=lo;t.to-=lo;t.tier=Math.min(t.from,t.to)}
 return result
}
function prepare(s){
 const pieces=[];
 for(let {column,x,water,blocked,tier}of profile(s)){
  const e=tier*.42;
  const support=(id,h)=>pieces.push({id,level:s.level,offset:[x,h,0],rotate:0,phase:0,active:false,index:column});
  for(let j=0;j<tier;j++)support('Plinth',j*.42);
  if(water!==1)support('Basin',e);
  for(let r=0;r<(blocked?1:3);r++){
   const index=column+r,id=s.ids[index],{phase,reverse,flip,hidden}=s.beds[index];
   if(hidden)continue;
   pieces.push({id,level:s.level,offset:[x,e+(id===1?0:id<=5||r?1.36:.497),[0,-3.19,3.19][r]],rotate:r===2||flip?Math.PI:0,phase,reverse,index})
  }
 }
 return pieces
}
module.exports={presets,initial,append,reserved,profile,prepare,check}
