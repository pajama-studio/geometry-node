// SPDX-License-Identifier: GPL-3.0-or-later
// Load only the two selected cast files. Embedded artwork follows ART-LICENCE.txt.
// The stage is designed for local file URLs and never needs an online account.
'use strict';
globalThis.LocalCast=(()=>{
  const by=id=>document.getElementById(id);
  const requests=new Map(),cache=new Map();
  const digits=n=>String(n).padStart(3,'0');
  async function unpack(n,encoded){
    const raw=atob(encoded),bytes=Uint8Array.from(raw,x=>x.charCodeAt(0));
    const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    const buf=await new Response(stream).arrayBuffer();
    const hash=await crypto.subtle.digest('SHA-256',buf);
    const hex=[...new Uint8Array(hash)].map(i=>i.toString(16).padStart(2,'0')).join('');
    if(hex!==Ensemble[n-1].sha256)throw Error('The cast file does not match the release.');
    cache.set(n,buf);
    while(cache.size>6)cache.delete(cache.keys().next().value);
    return buf;
  }
  function accept(n,encoded){
    const item=requests.get(n);
    if(!item||item.received)return;
    item.received=true;
    unpack(n,encoded).then(item.resolve,item.reject).finally(()=>requests.delete(n));
  }
  function read(n){
    if(!Number.isInteger(n)||n<1||n>100)return Promise.reject(Error('Unknown cast number.'));
    if(cache.has(n))return Promise.resolve(cache.get(n));
    if(requests.has(n))return requests.get(n).promise;
    let pending={received:false};
    pending.promise=new Promise((resolve,reject)=>{pending.resolve=resolve;pending.reject=reject});
    requests.set(n,pending);
    const tag=document.createElement('script');
    tag.src='People/'+digits(n)+'.js';
    function loaded(){
      tag.remove();
      if(!pending.received){requests.delete(n);pending.reject(Error('This local file is unavailable.'))}
    }
    tag.onerror=tag.onload=loaded;
    document.head.appendChild(tag);
    return pending.promise;
  }
  function card(take,a,b){
    const fallback=by('fallback'),r=by('paper');
    const preset=take>=0&&take<Scenes.length;
    if(preset){
      const img=by('shot-'+take);
      fallback.src=img.getAttribute('src');fallback.alt=img.alt;
      r.href=img.getAttribute('src');r.title='Original Blender still · '+Scenes[take].title;
    }
    fallback.hidden=r.hidden=!preset;
    by('headnote').textContent=preset?'The still shows the saved pairing in Blender.':'Your custom cast uses the original actions.';
    for(const button of document.querySelectorAll('#scene-grid button')){
      button.setAttribute('aria-pressed',String(Number(button.dataset.pair)===take));
    }
  }
  function init(select){
    by('films').hidden=true;
    for(const b of document.querySelectorAll('#scene-grid button')){
      b.onclick=()=>select(Number(b.dataset.pair));
    }
  }
  return {accept,read,card,init};
})();

