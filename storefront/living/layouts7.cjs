const waterway=require('./channel.cjs');
module.exports=waterway.presets.map(({title,name},n)=>{
 const level=n===3?1:0,s={...waterway.initial(n),level};
 return {title,name,level,places:waterway.prepare(s).map(({id,offset:[x,y,z],rotate,phase})=>[id,x,z,rotate?180:0,phase,1,y]),slope:waterway.profile(s).map(q=>q.to-q.from)}
})
