const fs=require('node:fs'),assert=require('node:assert/strict');
const {routes,trace,solutions,taps,guide,nextAim}=Function(fs.readFileSync(__dirname+'/logic.js','utf8')+';return {routes,trace,solutions,taps,guide,nextAim}')();
const data=[];
for(const level of routes){
  const n=level.pts.length,plans=solutions(level);let count=0,complete=0,max=0;
  assert(n==level.state.length && n==level.links.length&&plans.length);assert.equal(trace(level.state).solved,false);
  for(const [i,links] of level.links.entries()){
    assert(!links.includes(i));assert(links.every(k=>k>=0&&k<=n));
    assert(new Set(links).size==links.length);assert(links.includes(level.state[i]));
    assert(new Set(Array.from({length:links.length},(_,j)=>nextAim(level,level.state,i,j))).size==links.length)
  }
  function all(a){
    if(a.length<n){for(let j of level.links[a.length])all(a.concat(j));return}
    count++;let tr=trace(a);assert(tr.order.length<=n);if(tr.solved)complete++;
    let clean=[...a];let steps=0;
    while(!trace(clean).solved){
      let move=guide(level,clean);assert(move&&tr);
      let [i,v]=move;assert(level.links[i].includes(v));clean[i]=v;
      assert(++steps<=n,'Hints must finish');
    }
    max=Math.max(max,steps)
  }
  all([]);assert(complete===plans.length);
  data.push({level:level.name,configurations:count,validPaths:plans.length,maxHints:max,fewestTaps:Math.min(...plans.map(p=>taps(level,level.state,p)))});
}
console.log(JSON.stringify(data,null,2));
