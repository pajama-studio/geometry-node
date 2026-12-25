const line=require('./conveyor.cjs');
module.exports=line.presets.map(({title,name},n)=>{
 const level=n===3?1:0,route={...line.initial(n),level};
 return {title,name,level,places:line.prepare(route).map(({id,offset:[x,y,z]})=>[id,x,z,0,0,1,y]),route}
})
