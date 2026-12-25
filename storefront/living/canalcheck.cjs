/* Verify assembly grids, all 1–6-section elevation profiles, and the real motion curves. */
'use strict';
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const {product,digest}=require('./arrange.cjs'),{pathToFileURL}=require('node:url');
const routing=require('./channel.cjs');
async function inspect(){
 globalThis.self=globalThis;
 const T=await import(pathToFileURL(path.join(path.dirname(require.resolve('three')),'three.module.js')));
 const {GLTFLoader}=await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')));
 const {root,job,manifest}=product(7),library=process.env.READER||job;
 const loader=new GLTFLoader();loader.register(()=>({name:'OnlyGeometry',loadTexture(){return Promise.resolve(new T.Texture())}}))
 const record={profiles:0,joins:0,realIntervals:0,clearances:[],cycles:[],checkedPresets:0,interfacePoints:[]};
 for(let cells=1;cells<=6;cells++)for(let bits=0;bits<3**cells;bits++){
  let s={ids:[],beds:[],level:0,columns:1},q=0,levels=[0];
  for(let k=0;k<cells;k++){
   const code=Math.floor(bits/3**k)%3,choice=[1,13,-1][code];
   q+=1-code;levels.push(q);routing.append(s.ids,s.beds,[choice,18,22]);
  }
  routing.check(s);let tiles=routing.profile(s),parts=routing.prepare(s);
  for(let [k,t]of tiles.entries()){
   let lo=Math.min(...levels);
   assert.equal(t.from,levels[k]-lo);assert.equal(t.to,levels[k+1]-lo);
   assert.equal(parts.filter(p=>p.offset[0]===t.x&&p.id==='Plinth').length,Math.min(t.from,t.to));
   assert.equal(parts.filter(p=>p.offset[0]===t.x&&p.id==='Basin').length,t.water===1?0:1);
   if(k){
    assert.equal(tiles[k-1].x+3,t.x-3);assert.equal(tiles[k-1].to,t.from);
    record.joins++
   }
  }
  record.profiles++
 }
 for(let level of[0,1]){
  let minEnd=1,side=1,outside=1,gap=1,tests=0;
  for(let i=2;i<=25;i++){
   const [a,b]=manifest.items[i-1].files[level].sweep;
   minEnd=Math.min(minEnd,3+a[0],3-b[0]);
   if(i<6){outside=Math.min(outside,4.5+a[2],4.5-b[2]);continue}
   if(i<16){side=Math.min(side,1.8+a[2],1.8-b[2]);continue}
   outside=Math.min(outside,4.5-3.19+a[2]);
   for(let j=6;j<16;j++)for(let sign of [-1,1]){
    const [u,v]=manifest.items[j-1].files[level].sweep;
    gap=Math.min(gap,3.19-b[2]-(sign<0?-u[2]:v[2]));tests++
   }
  }
  console.log('clearances',level,minEnd,side,outside,gap,tests);
  assert(minEnd>.18&&side>.0004&&outside>.04&&gap>.11);
  record.clearances.push({level,minEnd,side,outside,gap,tests});
  // Inspect the finished water and walking surfaces at each end, independent of planner logic.
  for(let [type,file,rise]of [['Chamber',path.join(library,manifest.items[0].files[level].path),.42],['Basin','build/temp/7bases/Basin'+level+'.glb',0]]){
   let b=fs.readFileSync(file),obj=(await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'')).scene;
   obj.updateMatrixWorld(true);
   let pt=new T.Vector3(),edges=[[],[]];
   obj.traverse(v=>{
    if(!v.geometry)return;
    let a=v.geometry.attributes.position;
    for(let k=0;k<a.count;k++){
     pt.fromBufferAttribute(a,k);v.localToWorld(pt);if(Math.abs(pt.x)>2.979)edges[+(pt.x>0)].push(pt.clone())
    }
   });
   for(let [j,e]of edges.entries()){
    let water=e.filter(v=>Math.abs(Math.abs(v.z)-1.812)<.0021&&Math.abs(v.x)>2.99999);
    let h=Math.max(...water.map(v=>v.y));assert(Math.abs(h-(.72+j*rise))<.00001);
    let tow=[-1,1].map(s=>Math.max(...e.filter(v=>v.z*s>2.34&&v.z*s<4.316).map(v=>v.y)));
    assert(tow.every(t=>Math.abs(t-1.36-j*rise)<.00001));
    record.interfacePoints.push({level,type,j,h,tow})
   }
  }
  for(const id of [1,2,4,11,12]){
   let f=manifest.items[id-1].files[level];
   const b=fs.readFileSync(path.join(library,f.path));assert.equal(digest(b),f.sha256);
   const g=await loader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.length),'');
   const scene=g.scene,clip=g.animations[0],mix=new T.AnimationMixer(scene);mix.clipAction(clip).play();
   const get=n=>scene.getObjectByName(n),point=(n,x=0,y=0,z=0)=>get(n).localToWorld(new T.Vector3(x,y,z));
   const notes={file:f.path,intervals:1152,errors:{},ranges:{}};
   const err=(n,d,t)=>{notes.errors[n]=Math.max(notes.errors[n]||0,Math.abs(d));assert(Math.abs(d)<t,n+' '+d+' > '+t)};
   const track=(n,v)=>{let [a,b]=notes.ranges[n]||[Infinity,-Infinity];notes.ranges[n]=[Math.min(a,v),Math.max(b,v)]};
   for(let k=0;k<=1152;k++){
    mix.setTime(clip.duration*k/1152);scene.updateMatrixWorld(true);
    if(id===1){
     let a=point('LeafA').y,b=point('LeafB').y,h=point('Chamber',0,.56).y;
     err('mutualExclusion',a*b,1e-5);err('draft',h-.223-point('Pilot').y,1e-5);
     if(a>.005)err('lowerLevel',h-.72,.00015);if(b>.005)err('upperLevel',h-1.14,.00015);
     track('lowGate',a);track('highGate',b);track('stage',h)
    }
    if(id===2){
     for(let side of['A','B'])for(let edge of ['A','B']){
      const n='Tie'+side+edge,p=point(n),t=point(n,0,1,0);
      err('verticalTie',Math.hypot(p.x-t.x,p.z-t.z),.0001)
     }
    }
    if(id===4){
     const u=point('SkyDeck').y,b=point('BalanceAA').y;track('deck',u);
     if(k===0)notes.chain=u+b;err('chain',u+b-notes.chain,.00001)
    }
    if(id===11){
     let pos=point('ChainFerry').z;track('travel',pos);assert(Math.abs(pos)<.889);
     err('deckY',point('ChainFerry').y,1e-6);
    }
    if(id===12){
     err('crankPin',point('Flywheel',.216).distanceTo(point('Rod')),.0001);
     err('sliderPin',point('Rod',1.174).distanceTo(point('Crosshead')),.0001);
     track('slider',point('Crosshead').x)
    }
   }
   for(let [name,[a,b]]of Object.entries(notes.ranges))assert(b-a>.405,name);
   console.log(level,id,notes.errors);
   record.realIntervals+=notes.intervals;record.cycles.push(notes)
  }
 }
 for(const ex of JSON.parse(fs.readFileSync(path.join(root,'Verification/Footprints.json'))).assemblies){
  assert.equal(ex.positiveIntersections.length,0);record.checkedPresets++;
 }
 console.log(record.profiles,record.joins,record.realIntervals);
 fs.writeFileSync(path.join(root,'Verification','Canal-check.json'),JSON.stringify(record,null,2))
}
inspect().catch(e=>{console.error(e);process.exitCode=1})
