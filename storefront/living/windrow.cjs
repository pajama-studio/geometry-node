/* Original baked clips only. Retain the exact inverse binds and the full rotation of every axle. */
const {decode,encode,combine,recut}=require('./merge.cjs');
const rows=[
 {label:'Harbour signals',ids:[6,8,7],turns:[7,0,-7],delay:4,gap:28},
 {label:'Peg to pocket',ids:[11,13,15,12],turns:[7,0,-4,-9],delay:3,gap:22},
 {label:'Chime shop',ids:[16,17,18,19,20],turns:[7,-8,0,3,-8],delay:5,gap:21},
 {label:'Post and paper',ids:[21,23,24],turns:[11,-3,-17],delay:3,gap:25},
 {label:'One flag, six times',ids:[6,6,6,6,6,6],turns:[0,0,0,0,0,0],delay:4,gap:12}];
const breezes=[
 {label:'Light',gain:30,cycle:12},
 {label:'Brisk',gain:70,cycle:8},
 {label:'Gust',gain:100,cycle:6}];
function fresh(id=6){return {version:1,pack:'LW10',mode:'single',ids:[id],turns:[0],level:0,delay:4,gap:25,cycle:6,phase:0,reverse:false,gain:100,scene:-1}}
function rowState(i=0){
 let {ids,turns,delay,gap}=rows[i];
 return {...fresh(),mode:'row',ids:[...ids],turns:[...turns],delay,gap}
}
function sceneState(i,book){
 let e=book.examples[i];
 return {...fresh(),mode:'scene',ids:e.ids.slice(),turns:e.places.map(p=>p[3]),level:e.level,scene:i}
}
function check(r,book){
 const bad=()=>{throw Error('Choose a saved Windward recipe. Your current view is unchanged.')};
 const whole=(a,lo,hi)=>Number.isInteger(a)&&a>=lo&&a<=hi;
 if(!r||r.version!==1||r.pack!==book.id||!['single','row','scene'].includes(r.mode))bad();
 if(!Array.isArray(r.ids)||!r.ids.every(k=>whole(k,1,book.items.length))||!Array.isArray(r.turns)||r.turns.length!==r.ids.length||!r.turns.every(k=>whole(k,-180,180)))bad();
 if(!whole(r.level,0,1)||!whole(r.delay,-12,12)||!whole(r.gap,10,140)||!whole(r.phase,0,47)||typeof r.cycle!=='number'||!whole(r.cycle*2,4,36)||!whole(r.gain,10,100)||r.gain%10||typeof r.reverse!=='boolean')bad();
 if(r.mode==='single'&&r.ids.length!==1||r.mode==='row'&&!whole(r.ids.length,2,6))bad();
 if(r.mode==='scene'){
  if(!whole(r.scene,0,book.examples.length-1))bad();
  const e=sceneState(r.scene,book);
  if(e.level!==r.level||!['ids','turns'].every(k=>r[k].join(',')===e[k].join(',')))bad()
 }else if(r.scene!==-1)bad();
 const clean=fresh();for(let k of Object.keys(clean))clean[k]=r[k];
 return clean
}
function response(data,gain){
 if(gain===100)return data;
 const {doc,bin:raw}=decode(data),bin=new Uint8Array(raw);
 let modified=0;
 for(let a of doc.animations||[])for(let c of a.channels){
  const n=doc.nodes[c.target.node];
  if(n.extras?.wind!=='flutter')continue;
  const v=doc.accessors[a.samplers[c.sampler].output],view=doc.bufferViews[v.bufferView];
  if(c.target.path!=='rotation'||v.componentType!==5126||v.type!=='VEC4'||view.byteStride)throw Error('Expected a Windward joint.');
  const q=new Float32Array(bin.buffer,(view.byteOffset||0)+(v.byteOffset||0),v.count*4);
  for(let j=0;j<q.length;j+=4){
   const len=Math.hypot(q[j],q[j+1],q[j+2]);
   const sign=q[j+3]<0?-1:1,theta=Math.atan2(len,Math.abs(q[j+3]))*gain/100;
   let factor=len>1e-8?sign*Math.sin(theta)/len:sign*gain/100;
   q[j]*=factor;q[j+1]*=factor;q[j+2]*=factor;q[j+3]=Math.cos(theta);
  }
  n.rotation=Array.from(q.slice(0,4));modified++
 }
 return modified?encode(doc,[bin]):data
}
function slots(s,book){
 if(s.mode==='scene'){
  const e=book.examples[s.scene];
  return e.places.map(([id,x,z,deg,phase,size=1,h=e.seat,l=e.level])=>({id,offset:[x,h,z],rotate:deg*Math.PI/180,phase,size,level:l}))
 }
 let from=0,parts=[];
 for(let [j,id]of s.ids.entries()){
  const rotate=s.turns[j]*Math.PI/180,c=Math.cos(rotate),r=Math.sin(rotate);
  const [low,high]=book.items[id-1].files[s.level].windBox;
  const left=Math.min(low[0]*c,high[0]*c)+Math.min(low[2]*r,high[2]*r);
  const right=Math.max(low[0]*c,high[0]*c)+Math.max(low[2]*r,high[2]*r);
  parts.push({id,offset:[s.mode==='row'?from-left:0,0,0],rotate,phase:(192-j*s.delay)%48,size:1,level:s.level});
  from+=right-left+s.gap/100;
 }
 if(s.mode==='row')parts.forEach(k=>k.offset[0]-=(from-s.gap/100)/2);
 return parts
}
async function bake(s,book,load){
 const config=check(JSON.parse(JSON.stringify(s)),book);
 const parts=await Promise.all(slots(config,book).map(async p=>({...p,data:await load(p.id,p.level)})));
 const e=config.mode==='scene'?book.examples[config.scene]:null;
 if(e)parts.push({id:'Base',active:false,data:await load(e.base,0)});
 const title=e?e.name:config.mode==='row'?'WindRow':'Windward'+('00'+config.ids[0]).slice(-3);
 const raw=config.mode==='single'&&!config.turns[0]?parts[0].data:combine(parts,{name:title,clip:title});
 return recut(response(raw,config.gain),config)
}
module.exports={slots,check,bake,rows,breezes,sceneState,rowState,fresh,response};

