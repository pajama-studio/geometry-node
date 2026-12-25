// SPDX-License-Identifier: GPL-3.0-or-later
// Interpolate both skins in the shared four-second take. Column-major matrices, Y up, seconds.
'use strict';
globalThis.PairMotion=(model)=>{
  const {doc,array}=model,jointIDs=doc.skins.flatMap(s=>s.joints);
  const bind=new Float32Array(jointIDs.length*16);
  doc.skins.forEach((s,i)=>bind.set(array(s.inverseBindMatrices),i*57*16));
  const roots=doc.scenes[0].nodes,n=doc.nodes;
  const parent=Array(n.length).fill(-1);
  n.forEach((node,i)=>{for(let j of node.children||[])parent[j]=i});
  const clips=doc.animations.map(a=>a.channels.map(({sampler,target})=>{
    const s=a.samplers[sampler],t=array(s.input),v=array(s.output);
    return {times:t,values:v,what:target.path,node:target.node,d:t.at(-1),len:t.length-1};
  }));
  function matrix({translation:t=[0,0,0],rotation:q=[0,0,0,1],scale:s=[1,1,1]}){
    const [x,y,z,w]=q,[a,b,c]=s;
    return [(1-2*y*y-2*z*z)*a,(2*x*y+2*z*w)*a,(2*x*z-2*y*w)*a,0,
      (2*x*y-2*z*w)*b,(1-2*x*x-2*z*z)*b,(2*y*z+2*x*w)*b,0,
      (2*x*z+2*y*w)*c,(2*y*z-2*x*w)*c,(1-2*x*x-2*y*y)*c,0,t[0],t[1],t[2],1];
  }
  function mul(a,b,offset=0){
    const r=[];
    for(let k=0;k<16;k+=4){
      const i=offset+k,x=b[i],y=b[i+1],z=b[i+2],w=b[i+3];
      for(let j=0;j<4;j++)r.push(a[j]*x+a[j+4]*y+a[j+8]*z+a[j+12]*w);
    }
    return r;
  }
  function sample(ch,seconds){
    const f=Math.min(ch.len,Math.max(0,seconds*24)),i=Math.min(ch.len-1,Math.floor(f));
    const t=Math.max(0,Math.min(1,(seconds-ch.times[i])/(ch.times[i+1]-ch.times[i])));
    let aa=1-t,bb=t,rot=ch.what==='rotation',cnt=rot?4:3;
    const v=ch.values,k=i*cnt;
    if(rot){
      const dot=v[k]*v[k+4]+v[k+1]*v[k+5]+v[k+2]*v[k+6]+v[k+3]*v[k+7];
      if(Math.abs(dot)<.99995){
        let a=Math.acos(Math.abs(dot)),h=Math.sin(a);
        aa=Math.sin((1-t)*a)/h;bb=Math.sin(t*a)/h;
      }
      if(dot<0)bb=-bb;
    }
    const out=[];
    for(let j=k;j<k+cnt;j++)out.push(aa*v[j]+bb*v[j+cnt]);
    if(rot){const len=Math.hypot(...out);for(let j=0;j<4;j++)out[j]/=len}
    return out;
  }
  const transforms=roots.map(id=>matrix(n[id]));
  const names=jointIDs.map(id=>n[id].name.split(' / ').at(-1));
  const lines=jointIDs.map((id,j)=>[parent[id],id,names[j],j]).filter(c=>!roots.includes(c[0]));
  function evaluate(clip,seconds){
    const data=n.map(node=>({translation:node.translation,rotation:node.rotation,scale:node.scale}));
    for(const ch of clips[clip]||[])data[ch.node][ch.what]=sample(ch,seconds);
    let world=[],bones=new Float32Array(115*16),locations=[{},{}],points=[];
    roots.forEach((r,i)=>{world[r]=transforms[i]});
    jointIDs.forEach((id,j)=>{
      let m=world[id]=mul(world[parent[id]],matrix(data[id]));
      bones.set(mul(m,bind,j*16),j*16);
      points[id]=locations[Math.floor(j/57)][names[j]]=m.slice(12,15);
    });
    bones.set(matrix({}),114*16); // stationary floor
    return {bones,points,locations};
  }
  return {evaluate,lines};
};

