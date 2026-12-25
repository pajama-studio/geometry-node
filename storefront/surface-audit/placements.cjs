// Replay deterministic placement only. No services, graphics context or storage.
const fs=require('fs'),{MW,W}=process.env,read=f=>fs.readFileSync(MW+'/web/'+f,'utf8')
const {cultivar,groveTree}=require(W+'/snapshot-trees.cjs')
const library=JSON.parse(read('library.json')), quay=JSON.parse(read('quay.json'))
const land=read('land.js'),scenery=read('scenery.js')
const between=(s,a,b)=>{let x=s.indexOf(a),y=s.indexOf(b,x);if(x<0||y<=x)throw Error(a+' not found');return s.slice(x,y)}
const evalPort=require('esbuild').buildSync({entryPoints:[MW+'/web/ports.js'],format:'cjs',bundle:true,platform:'node',outfile:W+'/snapshot-ports.cjs'})
const {address,coastal,mechanical}=require(W+'/snapshot-ports.cjs')
const fit=between(scenery,'  function fit(name','  function boxes(')
const program=between(land,'  const city = address(isle)','  const pts =')+'\n'+between(land,'  const tiles =','  const beds =').replace(/^  flag\(.*$/mg,'')
const placeModels=new Function('isle','g','parent','place','cultivar','groveTree','library','address','coastal','mechanical',fit+'\n'+program)
const B=fs.readFileSync(W+'/islands.bin'),map=new Float32Array(B.buffer,B.byteOffset,B.byteLength/4)
const building=name=>/^(boat$|house\/|tower[0-9]|light\/(001-Barber-Cape|H0[1-8])|h[1-8]$|haven|d[0-7]$|rail\/(Tea-House|Juniper-Halt)|lake\/(Parcel-Post|Palm-House|Rose-Cottage)|wheel\/Cycle-Works|bell\/(Engine-Hall|Lake-Bay)|market\/(Flower-House|Coffee-Mill)|board\/Boardwalk-Shop|ferry\/Ferry-Stop)/.test(name)
const pairs=new Map(),counts={},blocks=[],codes={},summary={islands:0,harbours:1,placed:0,buildings:0,trees:0,checked:0,broad:0,treeCandidates:0}
const id=e=>[e.key,+e.scale.toFixed(8),+e.turn.toFixed(8)]
let db,main,home
function place(name,x,z,scale=1,turn=0,y=0){
 const live=cultivar(name,home[0]+x,home[1]+z),meta=live||library.registry[name]
 if(!meta)throw Error('Missing '+name)
 const key=live?live.file:name,[l,b,r]=meta.min,[t,h,u]=meta.max
 const c=Math.cos(turn),s=Math.sin(turn)
 const X=x+scale*(c*(l+t)+s*(r+u))*.5,Z=z+scale*(c*(r+u)-s*(l+t))*.5
 const dx=scale*(Math.abs(c)*(t-l)+Math.abs(s)*(u-r))*.5
 const dz=scale*(Math.abs(s)*(t-l)+Math.abs(c)*(u-r))*.5
 let e={key,x,y,z,scale,turn,x0:X-dx,x1:X+dx,z0:Z-dz,z1:Z+dz,y0:y+b*scale,y1:y+h*scale,building:building(key),live:!!live}
 db.push(e);summary.placed++
 if(e.building){main.push(e);summary.buildings++;counts[key]=(counts[key]||0)+1}
 if(e.live)summary.trees++
}
function check(){
 let city=home.join(',')
 const dim=.0002
 for(const a of main){
  for(const b of db){
   if(a===b||b.building&&a.key>b.key)continue
   summary.checked++
   if(a.x1+dim<b.x0||a.x0>b.x1+dim||a.y1+dim<b.y0||a.y0>b.y1+dim||a.z1+dim<b.z0||a.z0>b.z1+dim)continue
   if(b.live)summary.treeCandidates++
   let rel=[b.x-a.x,b.y-a.y,b.z-a.z].map(x=>+x.toFixed(7))
   const name=JSON.stringify([...id(a),...id(b),...rel])
   summary.broad++
   if(!pairs.has(name))pairs.set(name,{a:id(a),b:id(b),rel,city,origin:[a.x,a.y,a.z],n:0})
   pairs.get(name).n++
  }
 }
 if(home[0]===0&&home[1]===0)fs.writeFileSync(W+'/harbour.json',JSON.stringify(db))
}
home=[0,0];db=[];main=[]
for(const [key,x,z,scale,deg,y] of quay.props)if(!library.people.includes(key))place(key,x,z,scale,deg*Math.PI/180,y)
check()
for(let i=0;i<map.length;){
 const center=[map[i++],map[i++]],tower=map[i++],biome=map[i++],n=map[i++],coast=map.slice(i,i+32)
 i+=32;const lots=[]
 for(let j=0;j<n;j++)lots.push({at:[map[i++],map[i++]],radius:map[i++],asset:map[i++]})
 const isle={center,tower,biome,coast,lots},g={position:{x:center[0],z:center[1]},userData:{}}
 db=[];main=[];home=center
 placeModels(isle,g,g,place,cultivar,groveTree,library,address,coastal,mechanical)
 check();summary.islands++
 if(summary.islands%5000===0)console.log(summary.islands,pairs.size)
}
summary.distinct=pairs.size
summary.buildingTypes=Object.keys(counts).length
fs.writeFileSync(W+'/complete.json',JSON.stringify({summary,counts,pairs:[...pairs.values()]}))
console.log(summary)
