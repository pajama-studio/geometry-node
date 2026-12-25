// Maintain the skin, authored animation channels and texture-coordinate seams.
const enc=new TextEncoder(), dec=new TextDecoder()
export function parseGLB(bytes) {
 const view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength)
 if(view.getUint32(0,true)!==0x46546c67||view.getUint32(4,true)!==2||view.getUint32(8,true)!==bytes.length)throw Error("Damaged model. Re-extract the archive.")
 const n=view.getUint32(12,true), gltf=JSON.parse(dec.decode(bytes.subarray(20,20+n)))
 return {gltf,body:bytes.subarray(28+n)}
}
const align=n=>(n+3)&~3
function pack(gltf,parts) {
 const bodyLength=parts.reduce((acc,part)=>acc+align(part.byteLength),0)
 gltf.buffers[0].byteLength=bodyLength
 const text=enc.encode(JSON.stringify(gltf)), head=align(text.length), bytes=new Uint8Array(28+head+bodyLength)
 const dv=new DataView(bytes.buffer)
 for(const [off,v] of [[0,0x46546c67],[4,2],[8,bytes.length],[12,head],[16,0x4e4f534a],[20+head,bodyLength],[24+head,0x004e4942]])dv.setUint32(off,v,true)
 bytes.fill(32,20,20+head);bytes.set(text,20)
 let dest=head+28
 for(const b of parts){bytes.set(b,dest);dest+=align(b.length)}
 return bytes
}
const clamp=v=>Math.max(0,Math.min(1,v))
const toLinear=v=>v>.04045?Math.pow((v+.055)/1.055,2.4):v/12.92
const linearize=h=>[1,3,5].map(k=>toLinear(parseInt(h.slice(k,k+2),16)/255))
const table=Float32Array.from({length:256},(_,i)=>toLinear(i/255))
const encmap=Uint8Array.from({length:16385},(_,i)=>{let v=i/16384;return Math.round(255*(v>.0031308?1.055*Math.pow(v,1/2.4)-.055:12.92*v))})
const encode=v=>encmap[Math.min(16384,Math.max(0,Math.round(16384*v)))]
function chipSet(colors,f){
 const [base,ink,cream,alt,eyes,tape,nose]=colors.map(linearize)
 const mix=(a,b,t)=>a.map((v,i)=>v*(1-t)+b[i]*t)
 const dim=(a,d)=>a.map(v=>v*d)
 return {iris:eyes,irisBright:mix(eyes,linearize('#ffeba5'),.53),eyeDark:dim(eyes,.34),nose,noseDeep:dim(nose,.41),
   ear:[3,4,6].includes(f)?ink:base,earLight:mix(cream,base,.32),tape,tapeDark:dim(tape,.61)}
}
export function recolour(dst,original,weights,details,defaults,colors) {
 if(!colors.some((c,i)=>c!==defaults[i])){dst.set(original);return}
 const from=defaults.map(linearize),to=colors.map(linearize)
 const delta=[0,1,2,3,6].map(j=>to[j].map((a,k)=>(a-from[j][k])/214))
 const [b,x,c,a,p]=delta
 dst.set(original)
 if([0,1,2,3,6].some(i=>colors[i]!==defaults[i])){
  for(let i=0,j=0;i<dst.length;i+=4,j+=5){
   const M=weights[j],N=weights[j+1],O=weights[j+2],P=weights[j+3],Q=weights[j+4]
   if(!(M||N||O||P||Q))continue
   for(let k=0;k<3;k++)dst[i+k]=encode(table[original[i+k]]+b[k]*M+x[k]*N+c[k]*O+a[k]*P+p[k]*Q)
  }
 }
 const start=chipSet(defaults,details.family),end=chipSet(colors,details.family)
 const dc={}
 for(const k of Object.keys(start))dc[k]=end[k].map((v,i)=>v-start[k][i])
 const zero=[0,0,0]
 details.chips.forEach((labels,id)=>{
   if(!labels.some(t=>dc[t]))return
   const x=(id%51)*20,y=1024-(952+Math.floor(id/51)*20+20)
   const A=dc[labels[0]]||zero,B=dc[labels[1]||labels[0]]||zero,C=dc[labels[2]||labels[0]]||zero,D=dc[labels.at(-1)]||zero
   for(let dy=0;dy<20;dy++)for(let dx=0;dx<20;dx++){
     const i=4*((y+dy)*1024+x+dx),t=clamp((dx-5)/9),u=clamp((14-dy)/9)
     for(let k=0;k<3;k++)dst[i+k]=encode(table[original[i+k]]+(1-u)*(A[k]*(1-t)+B[k]*t)+u*(D[k]*(1-t)+C[k]*t))
   }
 })
}
export const shapeLimits={face:8,ears:16,plume:17,whiskers:17}
export const plainShape=()=>({face:0,ears:0,plume:0,whiskers:0})
export function sculpt(name,xyz,norm,details,shape) {
 let max=[-Infinity,-Infinity,-Infinity],min=[Infinity,Infinity,Infinity]
 const head=['Head','Ear.L','Ear.R','Eye.L','Eye.R','Muzzle','Whiskers'].includes(name),ear=name.startsWith('Ear')
 if(!head&&name!=='Tail')return null
 const bound=k=>Math.min(shapeLimits[k],Math.max(-shapeLimits[k],Number(shape[k])||0))*.01
 const width=1+bound('face'),earS=1+bound('ears'),whisker=bound('whiskers'),fluff=bound('plume')
 for(let i=0;i<xyz.length;i+=3){
    if(head){
      let sy=1,sx=width
      if(ear&&xyz[i+1]>details.earH) {
        sy=earS;xyz[i+1]=details.earH+(xyz[i+1]-details.earH)*sy
      }
      if(name==='Whiskers'){
       const pad=.066
       xyz[i]+=Math.sign(xyz[i])*Math.max(0,Math.abs(xyz[i])-pad)*whisker
       if(Math.abs(xyz[i])>pad)sx*=1+whisker
      }
      xyz[i]*=width
      if(sx!==1||sy!==1){
       norm[i]/=sx;norm[i+1]/=sy
       const inv=1/(Math.hypot(norm[i],norm[i+1],norm[i+2])||1)
       norm[i]*=inv;norm[i+1]*=inv;norm[i+2]*=inv
      }
    }else if(fluff){
      const ring=details.tailMap[i/3],c=details.centres[ring]
      // Prevent the inside of a short, cobby tail folding through the next section when seated.
      const u=details.guard&&fluff>0?clamp((Math.abs(ring-26.5)-2.5)/9):1
      const s=fluff*clamp((ring-1)/7)*u*u*(3-2*u)
      for(let k=0;k<3;k++)xyz[i+k]+=(xyz[i+k]-c[k])*s
    }
    for(let k=0;k<3;k++){min[k]=Math.min(min[k],xyz[i+k]);max[k]=Math.max(max[k],xyz[i+k])}
 }
 return {min,max}
}
export function mugAt(plan,time) {
 const t=clamp(time*24/(plan.y.length-1))*(plan.y.length-1),j=Math.floor(t),d=t-j
 return [plan.x,0,-(plan.y[j]*(1-d)+plan.y[Math.min(j+1,plan.y.length-1)]*d)]
}
function includeCup(g,blocks,tea,plan,move) {
 const {gltf:mug,body}=parseGLB(tea),view=g.bufferViews.length,a=g.accessors.length
 for(const bv of mug.bufferViews){
   const offset=bv.byteOffset||0
   blocks.push(body.subarray(offset,offset+bv.byteLength));g.bufferViews.push(bv)
 }
 for(const acc of mug.accessors){acc.bufferView+=view;g.accessors.push(acc)}
 const mesh=mug.meshes[0]
 for(const p of mesh.primitives){
   p.indices+=a;p.material+=g.materials.length
   for(const k of Object.keys(p.attributes))p.attributes[k]+=a
 }
 for(const m of mug.materials)g.materials.push(m)
 g.extensionsUsed=[...new Set([...(g.extensionsUsed||[]),...(mug.extensionsUsed||[])])]
 let o={mesh:g.meshes.length,name:'Tea-mug',translation:mugAt(plan,0),scale:[plan.sx,plan.sz,Math.abs(plan.sx)]}
 g.meshes.push(mesh)
 let node=g.nodes.push(o)-1
 g.scenes[g.scene||0].nodes.push(node)
 const values=new Float32Array(plan.y.length*3),times=new Float32Array(plan.y.length)
 for(let i=0;i<times.length;i++){times[i]=i/24;values.set([plan.x,0,-plan.y[i]],3*i)}
 function channel(arr,type,extra={}){
    const v=g.bufferViews.push({buffer:0,byteLength:arr.byteLength})-1
    blocks.push(new Uint8Array(arr.buffer))
    return g.accessors.push({bufferView:v,componentType:5126,type,count:times.length,...extra})-1
 }
 const input=channel(times,'SCALAR',{min:[0],max:[times.at(-1)]})
 const output=channel(values,'VEC3')
 const sampler=move.samplers.push({input,output,interpolation:'LINEAR'})-1
 move.channels.push({sampler,target:{node,path:'translation'}})
}
export function buildGLB(original,details,shape,texture=null,tea=null) {
 const {gltf:g,body}=parseGLB(original)
 const blocks=g.bufferViews.map(v=>body.slice(v.byteOffset||0,(v.byteOffset||0)+v.byteLength))
 const float3=id=>{
   const a=g.accessors[id],b=blocks[a.bufferView]
   if(a.componentType!==5126||a.type!=='VEC3'||g.bufferViews[a.bufferView].byteStride)throw Error('Unexpected attribute layout.')
   return new Float32Array(b.buffer,b.byteOffset+(a.byteOffset||0),3*a.count)
 }
 for(const mesh of g.meshes)for(const pr of mesh.primitives){
   const {POSITION,NORMAL}=pr.attributes
   const bbox=sculpt(mesh.name,float3(POSITION),float3(NORMAL),details,shape)
   if(bbox)Object.assign(g.accessors[POSITION],bbox)
 }
 if(texture){
   const v=g.images[0].bufferView;blocks[v]=texture;g.bufferViews[v].byteLength=texture.byteLength
 }
 // Keep a scene export distinct from the full twelve-clip actor.
 if(tea){
   const move=g.animations.find(a=>a.name==='Double take')
   includeCup(g,blocks,tea,details.cup,move)
   g.animations=[move]
   const keep=new Set()
   for(const m of g.meshes)for(const p of m.primitives){keep.add(p.indices);Object.values(p.attributes).forEach(x=>keep.add(x))}
   for(const s of g.skins)keep.add(s.inverseBindMatrices)
   for(const s of move.samplers){keep.add(s.input);keep.add(s.output)}
   const remap=new Map();g.accessors=g.accessors.filter((a,i)=>{if(!keep.has(i))return false;remap.set(i,remap.size);return true})
   for(const m of g.meshes)for(const p of m.primitives){p.indices=remap.get(p.indices);for(const k of Object.keys(p.attributes))p.attributes[k]=remap.get(p.attributes[k])}
   for(const s of g.skins)s.inverseBindMatrices=remap.get(s.inverseBindMatrices)
   for(const s of move.samplers){s.input=remap.get(s.input);s.output=remap.get(s.output)}
   const used=new Set([...g.images,...g.accessors].map(a=>a.bufferView))
   const ids=new Map()
   g.bufferViews=g.bufferViews.filter((v,i)=>{if(!used.has(i))return false;ids.set(i,ids.size);return true})
   const compact=blocks.filter((_,i)=>ids.has(i))
   blocks.splice(0,blocks.length,...compact)
   for(const a of [...g.images,...g.accessors])a.bufferView=ids.get(a.bufferView)
 }
 let pos=0
 g.bufferViews.forEach((v,i)=>{v.byteOffset=pos;pos+=align(blocks[i].byteLength)})
 return pack(g,blocks)
}
