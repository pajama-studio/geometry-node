/* Ferry light puzzle. A single beam leaves the boat. Every buoy has to glow before docking. */
const routes=[
  {name:"The outer pier",time:"16:45",air:0,
   line:"The last ferry was meant to leave at quarter to five.",
   note:"A shift ran late. Someone is still out on the water.",
   pts:[[239,.654],[420,.466],[654,.621]], links:[[1,2],[2,0],[3,1]], state:[2,0,3]},
  {name:"Blueglass Bay",time:"17:10",air:1,
   line:"The windows went dark, one house at a time.",
   note:"On the quay, one person stayed to light the way.",
   pts:[[198,.621],[340,.438],[445,.718],[604,.493],[753,.709]],
   links:[[1,2],[0,3,2],[0,1,3,4],[1,2,5,4],[3,5,2]], state:[1,3,0,5,3]},
  {name:"The home lights",time:"17:40",air:2,
   line:"Through the snow, a small red scarf on the pier.",
   note:"Somebody brought a second cup of tea.",
   pts:[[192,.735],[215,.442],[373,.588],[458,.783],[613,.676],[562,.425],[759,.537]],
   links:[[1,2,3],[0,5,2],[0,1,3,5,4],[0,2,4],[2,3,5,6],[1,2,6,4],[4,5,7]],state:[2,0,5,2,6,1,4]}
];
function trace(aim){
  let order=[],next=0;
  while(next>=0&&next<aim.length&&!order.includes(next)){order.push(next);next=aim[next]}
  return {order,next,loop:order.includes(next),dock:next===aim.length,solved:next===aim.length&&order.length===aim.length};
}
function solutions(level){
  const valid=[],n=level.pts.length;
  function visit(index,trail,plan){
    if(index===n){if(trail.length===n)valid.push(plan);return}
    if(trail.includes(index))return;
    for(const v of level.links[index]){
      let a=plan.slice();a[index]=v;
      visit(v,trail.concat(index),a);
    }
  }
  visit(0,[],[]);
  return valid;
}
function taps(level,aim,plan){
  return plan.reduce((cost,next,i)=>{
    const l=level.links[i];return cost+(l.indexOf(next)-l.indexOf(aim[i])+l.length)%l.length;
  },0);
}
function guide(level,aim){
  const plans=solutions(level).sort((p,q)=>taps(level,aim,p)-taps(level,aim,q));
  if(!plans.length)throw Error('No safe route');
  const best=plans[0],i=trace(best).order.find(j=>aim[j]!==best[j]);
  return i==null?null:[i,best[i]];
}
function nextAim(level,aim,i,delta=1){
  const l=level.links[i];return l[(l.indexOf(aim[i])+delta+l.length)%l.length];
}
