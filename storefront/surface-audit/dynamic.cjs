// Independent CPU reproduction of the 4-class tree displacement at representative phases.
function samples(a,ix,field,level,variant,metadata,emit) {
 const p=a.position.array,flex=a.flex.array,bud=a.bud.array
 const dist={near:[.25,8.9,12.05],mid:[13.1,20.5,24.05],far:[25.12,34,61]}[level]
 const mix=(edge,t)=>{const s=Math.min(1,Math.max(0,(t-edge+8)/8));return s*s*(3-2*s)}
 for(let k=0;k<3;k++){
  const t=[.13,6.6,13.7][k]+variant*1.8,d=dist[k]
  const dst=new Float32Array(p.length)
  const tz=variant?-3.25:12.34,tx=variant?5.125:-7.56
  for(let i=0;i<p.length/3;i++){
   let v=i*3,u=i*4,f=i*2
   let tier=bud[u+3],w=flex[f+1]
   let r=tier>0?mix(tier>1.5?13:25,d):0
   let x=p[v]-bud[u]*r,y=p[v+1]-bud[u+1]*r,z=p[v+2]-bud[u+2]*r
   if(w>0){
    if(flex[f]!==4)throw Error('unexpected wind class')
    let q=.83*(x+tx)+.56*(z+tz)
    let wave=.5+.5*Math.sin(.61*t-.186*q+.59*Math.sin(.27*t+(z+tz)*.18))
    let u=(.22+.74*wave**2+.12*Math.sin(1.28*t-.61*q))*w
    let flutter=Math.sin(5.6*t-q*2.3+y*2.62)
    let drift=u*(.20+.092*Math.sin(t*1.94-q*.71)+.034*flutter)
    x+=.83*drift;y+=u*.016*flutter;z+=.56*drift
   }
   dst[v]=x;dst[v+1]=y;dst[v+2]=z
  }
  emit(dst,ix,{...metadata,phase:t,range:d,variant,level},metadata.aliases[0])
 }
}
module.exports={samples}
