// A field packet is a compressed, shared vertex set plus three independent index arrays.
// Unpack only the selected tree. All byte streams remain local to this browser.
export const levels=['Far','Mid','Near']
export const paints=['Original','Fern','Honey','Russet']
const pending=new Map()
const utf8=s=>new TextEncoder().encode(s)
window.groveData=(id,buffer)=>{
 const waiter=pending.get(id)
 if(waiter)waiter.accept(buffer)
}
function load(id){
 if(pending.has(id))return pending.get(id).promise
 let accept,fail
 const promise=new Promise((ok,no)=>{accept=ok;fail=no})
 pending.set(id,{promise,accept})
 const el=document.createElement('script')
 el.onload=el.onerror=()=>{fail(Error('Check the Guide/Trees folder and reopen START.html.'));el.remove();pending.delete(id)}
 el.src='Guide/Trees/'+id+'.js'
 document.head.append(el)
 return promise
}
export async function unpack(rec){
 const encoded=await load(rec.id)
 const src=Uint8Array.from(atob(encoded),x=>x.charCodeAt(0))
 const plain=await new Response(new Blob([src]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()
 const [n,...counts]=new Uint32Array(plain,0,4)
 if(!n||counts.some((x,i)=>x!==rec.counts[i]))throw Error('Model data and the plant list do not match.')
 let offset=16
 function get(Type,length){
  const data=new Type(plain,offset,length)
  offset+=data.byteLength
  return data
 }
 const position=get(Float32Array,3*n),normal=get(Float32Array,3*n),color=get(Uint8Array,4*n)
 const flex=get(Float32Array,2*n),bud=get(Float32Array,4*n),ix=counts.map(c=>get(Uint16Array,c*3))
 const tag=get(Uint8Array,n)
 if(offset!==plain.byteLength)throw Error('Incomplete tree data.')
 return {n,rec,position,normal,color,flex,bud,ix,tag}
}
export function rest(tree,state){
 let {n,position:source,normal:old,color:tone,bud:anchor,tag,flex,ix}=tree
 let position=source.slice(),normal=old.slice(),color=tone.slice(),bud=anchor.slice()
 const {height,spread,paint}=state,h=height/100,d=spread/100
 const dye=[[1,1,1],[.433,1.01,.331],[1.48,.808,.132],[1.47,.286,.117]][paint]
 for(let j=0;j<n;j++){
  const p=j*3,t=j*4
  if(h!==1||d!==1){
   position[p]*=d;position[p+1]*=h;position[p+2]*=d
   bud[t]*=d;bud[t+1]*=h;bud[t+2]*=d
   const a=old[p]/d,b=old[p+1]/h,c=old[p+2]/d
   const norm=1/Math.hypot(a,b,c)
   normal[p]=a*norm;normal[p+1]=b*norm;normal[p+2]=c*norm
  }
  if(paint&&tag[j]){
   let lum=Math.min(243,Math.sqrt((.32*tone[t]+.59*tone[t+1]+.09*tone[t+2])*168))
   for(let i=0;i<3;i++)color[t+i]=Math.min(255,Math.round(.121*tone[t+i]+.91*lum*dye[i]))
  }
 }
 return {n,position,normal,color,bud,flex,ix}
}
export function entryName(spec,state){
 return spec.id+'-'+spec.title.replaceAll(' ','-')+'-'+paints[state.paint]+'-H'+state.height+'-W'+state.spread
}
export function saveGLB(spec,data,state,level){
 const source=data.ix[level]
 const used=new Uint8Array(data.n),map=new Uint16Array(data.n)
 for(let i of source)used[i]=1
 let size=0;for(let i=0;i<data.n;i++)if(used[i])map[i]=size++
 const ix=new Uint16Array(source.length)
 for(let i=0;i<source.length;i++)ix[i]=map[source[i]]
 const views=[],accessors=[],attributes={},parts=[]
 let length=0
 const min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity]
 function stream(a,itemSize,kind,index=false){
  const bytes=new Uint8Array(a.buffer,a.byteOffset,a.byteLength)
  views.push({buffer:0,byteOffset:length,byteLength:bytes.length,target:index?34963:34962})
  const acc={bufferView:views.length-1,componentType:kind,count:a.length/itemSize,type:itemSize===1?'SCALAR':'VEC'+itemSize}
  if(kind===5121)acc.normalized=true
  accessors.push(acc)
  parts.push(bytes)
  length+=bytes.length
  if(length%4){const pad=4-length%4;parts.push(new Uint8Array(pad));length+=pad}
  return accessors.length-1
 }
 for(const [key,name,width] of [['POSITION','position',3],['NORMAL','normal',3],['COLOR_0','color',4],['_FLEX','flex',3],['_BUD','bud',3]]){
  const src=data[name],a=new src.constructor(size*width)
  for(let i=0;i<data.n;i++){
   if(!used[i])continue
   for(let d=0;d<width;d++){
    const v=key==='_FLEX'?(d===2?data.bud[i*4+3]:src[i*2+d]):key==='_BUD'?src[i*4+d]:src[i*width+d]
    a[map[i]*width+d]=v
    if(key==='POSITION'){min[d]=Math.min(min[d],v);max[d]=Math.max(max[d],v)}
   }
  }
  attributes[key]=stream(a,width,key==='COLOR_0'?5121:5126)
 }
 accessors[0].min=min;accessors[0].max=max
 const label=spec.id+' '+spec.title+' '+levels[level],index=stream(ix,1,5123,true)
 const meta={id:spec.id,family:spec.family,level:levels[level],height:+(spec.h*state.height/100).toFixed(5),spread:+(spec.d*state.spread/100).toFixed(5),finish:paints[state.paint]}
 const gltf={asset:{version:'2.0',generator:'Pajama Miniatures | Grove 1.0.0',copyright:'Pajama Miniatures 2026'},scene:0,scenes:[{name:label,nodes:[0]}],
  nodes:[{name:label,mesh:0,extras:meta}],meshes:[{name:label,primitives:[{attributes,indices:index,mode:4,material:0}]}],materials:[{name:'Brush colour',doubleSided:true,pbrMetallicRoughness:{roughnessFactor:.84,metallicFactor:0}}],accessors,bufferViews:views,buffers:[{byteLength:length}]}
 const json=utf8(JSON.stringify(gltf))
 const bytes=(json.length+3)&~3
 const result=new Uint8Array(28+bytes+length)
 new Uint32Array(result.buffer,0,5).set([0x46546c67,2,result.length,bytes,0x4e4f534a])
 result.fill(32,20,20+bytes);result.set(json,20)
 new Uint32Array(result.buffer,20+bytes,2).set([length,0x004e4942])
 let p=28+bytes
 for(const part of parts){result.set(part,p);p+=part.byteLength}
 return result
}
// Small STORE archives keep the export self-contained, including the art terms.
const crcTable=Array.from({length:256},(_,i)=>{
 let t=i
 for(let b=0;b<8;b++)t=t&1?0xedb88320^(t>>>1):t>>>1
 return t>>>0
})
function crc(bytes){let x=0xffffffff;for(let b of bytes)x=(x>>>8)^crcTable[(x^b)&255];return (~x)>>>0}
export function groupZip(files){
 const dir=[],all=[]
 let off=0,table=0
 for(let [label,bytes]of files){
  if(typeof bytes==='string')bytes=utf8(bytes)
  const name=utf8(label),c=crc(bytes)
  const header=new DataView(new ArrayBuffer(30))
  header.setUint32(0,0x04034b50,true);header.setUint16(4,20,true)
  header.setUint16(6,0x800,true);header.setUint16(12,0x5d01,true)
  header.setUint32(14,c,true);header.setUint32(18,bytes.length,true);header.setUint32(22,bytes.length,true)
  header.setUint16(26,name.length,true)
  const central=new DataView(new ArrayBuffer(46))
  central.setUint32(0,0x02014b50,true);central.setUint16(4,20,true)
  new Uint8Array(central.buffer,6,26).set(new Uint8Array(header.buffer,4,26))
  central.setUint32(42,off,true)
  all.push(header.buffer,name,bytes)
  dir.push(central.buffer,name)
  off+=30+name.length+bytes.length;table+=46+name.length
 }
 const end=new DataView(new ArrayBuffer(22))
 end.setUint32(0,0x06054b50,true);end.setUint16(8,files.length,true);end.setUint16(10,files.length,true)
 end.setUint32(12,table,true);end.setUint32(16,off,true)
 return new Blob([...all,...dir,end.buffer],{type:'application/zip'})
}
export function download(bytes,name,mime){
 const a=document.createElement('a')
 const u=URL.createObjectURL(bytes instanceof Blob?bytes:new Blob([bytes],{type:mime}))
 a.href=u;a.download=name
 document.body.append(a);a.click();a.remove()
 setTimeout(()=>URL.revokeObjectURL(u),30000)
}
