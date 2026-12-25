// SPDX-License-Identifier: GPL-3.0-or-later
// Room to Talk | local planner and parts picker • Pajama Miniatures
'use strict';
(function(data,S){
  const $=id=>document.getElementById(id), all=selector=>Array.from(document.querySelectorAll(selector));
  const elem=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e};
  const press=(e,value)=>e.setAttribute('aria-pressed',String(value)),fmt=n=>n.toLocaleString('en-US');
  const words=k=>k.replaceAll('-',' '), pad=n=>String(n).padStart(2,'0');
  const themes=data.themes, names=data.labels;
  const choices={'Willow-House':'Willow House','Garden-Practice':'Garden Practice','First-Visit':'First Visit',Kit:'Open day courtyard',
    Row1:'Gallery · 2 rooms',Row2:'Gallery · 4 rooms',Row3:'Gallery · 6 rooms',Row4:'Gallery · 8 rooms'};
  const info={'Willow-House':'One gallery, two entrances and eight rooms. Open Plan to see the numbers.',
    'Garden-Practice':'Four pairs of rooms around a garden court. Switch to Roof off to see inside.',
    'First-Visit':'Two neighboring rooms with a small entry court. Change either room below.',
    Kit:'An outdoor reading and coffee area. This example has no enclosed rooms.'};
  let mode='room',room=S.options('Individual'),practice=S.options('Willow-House'),tray=new Set();
  let view=null,lib=null,rows=[],shown=[],name='',stem='',plan=false,running=false;
  const keys=Object.keys(data.parts);
  const state=()=>mode==='room'?room:practice;
  const signal=text=>{$('error').textContent=text||'';$('error').hidden=!text};
  const option=(box,text,value)=>box.add(new Option(text,value));
  const textFor=k=>[words(k),k,...Object.values(data.items[k]).filter(x=>typeof x==='string')].join(' ').toLowerCase();
  const index=Object.fromEntries(keys.map(k=>[k,textFor(k)]));
  for(const k of themes){
    const tile=elem('button'),img=elem('img');
    tile.dataset.room=k; img.src='../Guide/Rooms/'+k+'.jpg';img.alt='';
    tile.append(img,elem('span','',names[k]));
    tile.onclick=()=>{room={...room,id:k,assignment:[k]};refresh()};
    $('roomList').append(tile);
  }
  for(const [v,label] of Object.entries(choices))option($('preset'),label,v);
  option($('families'),'All sets','');for(const k of data.sets)option($('families'),names[k],k);
  option($('kinds'),'All categories','');
  for(const k of Array.from(new Set(Object.values(data.parts).map(p=>p[1]))).sort())option($('kinds'),k,k);
  function positions(){
    const {id,assignment}=practice;
    $('preset').value=id;
    $('presetInfo').textContent=info[id]||'A compact gallery without the outer site. Numbered positions match the plan. Repeats are allowed.';
    $('positions').replaceChildren();
    assignment.forEach((theme,i)=>{
      const line=elem('label'),pick=elem('select');
      for(const k of themes)option(pick,names[k],k);
      pick.value=theme; pick.setAttribute('aria-label','Room '+(i+1));
      pick.onchange=()=>{practice.assignment[i]=pick.value;refresh()};
      line.append(elem('span','',pad(i+1)),pick);$('positions').append(line);
    });
  }
  function filter(){
    const q=$('query').value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    const set=$('families').value,kind=$('kinds').value;
    shown=keys.filter(k=>(!set||set===data.parts[k][0])&&(!kind||kind===data.parts[k][1])&&q.every(v=>index[k].includes(v)));
    $('found').textContent=fmt(shown.length)+' of 400 parts';
    const list=document.createDocumentFragment();
    for(const k of shown){
      const tile=elem('button'),img=elem('img'),part=data.items[k];
      tile.dataset.key=k;press(tile,tray.has(k));
      tile.title=words(k)+' · '+part.extent.map(t=>t.toFixed(2)).join(' × ')+' m\n'+part.description;
      img.src='../Guide/Parts/'+k+'.jpg';img.loading='lazy';img.alt='';
      tile.append(img,elem('span','',words(k)));
      tile.onclick=()=>{if(tray.has(k))tray.delete(k);else tray.add(k);refresh()};
      list.append(tile);
    }
    if(!shown.length)list.append(elem('p','','No matches. Try a shorter search or clear a filter.'));
    $('items').replaceChildren(list);
    $('addShown').disabled=shown.every(k=>tray.has(k));
  }
  function sections(){
    $('roomsHead').hidden=mode!=='room';$('presets').hidden=mode!=='practice';
    $('trays').hidden=mode!=='tray';$('shell').hidden=$('switches').hidden=mode==='tray';
    $('cuts').hidden=mode==='practice'&&practice.id==='Kit';
    const s=state(),kin=s.id==='Kit';
    all('[data-mode]').forEach(e=>press(e,e.dataset.mode===mode));
    all('[data-room]').forEach(e=>press(e,e.dataset.room===room.id));
    all('[data-cut]').forEach(e=>press(e,e.dataset.cut===s.cut));
    for(const id of ['furnished','people','contents','doors']){
      const box=$(id);box.checked=s[id];box.disabled=false;
    }
    $('doors').disabled=kin||s.cut==='studio';
    if($('doors').disabled)$('doors').checked=false;
    $('furnished').closest('label').hidden=$('doors').closest('label').hidden=kin;
    if(mode==='room'&&!s.furnished){$('people').disabled=true;$('contents').disabled=true;$('people').checked=$('contents').checked=false}
    if(mode==='tray'){
      $('trayCount').textContent=fmt(tray.size)+' selected';
      $('clear').disabled=!tray.size;$('addShown').disabled=shown.every(k=>tray.has(k));
      all('[data-key]').forEach(tile=>press(tile,tray.has(tile.dataset.key)));
    }
  }
  function display(value){
    const plan=!!value||!view;
    $('live').hidden=plan;$('viewControls').hidden=plan||!rows.length;$('liveMode').disabled=!view;
    $('plan').hidden=!plan;press($('liveMode'),!plan);press($('planMode'),plan);
    $('hint').textContent=plan?'Plan · footprints in metres · north is up':'Drag to orbit · Shift-drag to pan · Scroll to zoom';
    if(!rows.length)$('hint').textContent='Choose parts to preview and export';
    if(!plan&&rows.length)view.request();
  }
  function turn(x,y,d){
    const a=d*Math.PI/180;return [Math.cos(a)*x-Math.sin(a)*y,Math.sin(a)*x+Math.cos(a)*y];
  }
  function footprint(r){
    const {minimum:[x,y],maximum:[u,v]}=data.items[r.key];
    const p=[[x,y],[u,y],[u,v],[x,v]].map(([a,b])=>{
      const [px,py]=turn(a,b,r.deg);return [px+r.x,-py-r.y]});
    return {r,p,area:(u-x)*(v-y)};
  }
  function drawPlan(){
    const root=$('plan');
    if(!rows.length){
      const invite=elem('div','empty');invite.append(elem('h2','','Start a parts tray'),elem('p','','Choose any of the 400 miniatures. Export a single part or arrange a group at full scale.'));
      root.replaceChildren(invite);return;
    }
    const objects=rows.map(footprint).sort((a,b)=>b.area-a.area);
    const coords=objects.flatMap(x=>x.p),xs=coords.map(p=>p[0]),ys=coords.map(p=>p[1]);
    const xa=Math.min(...xs),ya=Math.min(...ys),w=Math.max(...xs)-xa,h=Math.max(...ys)-ya,u=Math.max(w,h)/100,m=4*u;
    const parts=[],labels=[];
    const palette={People:'#b65536',Ground:'#abc1ac',Rug:'#ddc389',Shell:'#fffaf0',Seating:'#8eb3a3',
      Storage:'#b78d67',Table:'#deb37b',Plant:'#6a966c',Roof:'#6a9285',Structure:'#a1b6a3',Garden:'#619568'};
    for(const {r,p} of objects){
      const type=data.parts[r.key][1];
      if(mode!=='tray'&&['Roof','Front','Door','Wing','Cladding'].includes(type))continue;
      const col=palette[type]||'#d6ad85',edge=type==='Shell'?'#315d4c':'#424e3b';
      parts.push('<polygon points="'+p.map(q=>q.join(',')).join(' ')+'" fill="'+col+'" fill-opacity="'+(type==='Shell'?1:.8)+'" stroke="'+edge+'" stroke-width="'+(type==='Shell'?.28:.07)*u+'"><title>'+words(r.key)+' · '+r.index+'</title></polygon>');
      if(mode!=='tray'&&type==='Shell'){
        const x=r.x,y=-r.y;
        const size=Math.min(.62,2.73*u);
        const pts=[[1.27,-3],[2.36,-3]].map(([a,b])=>{const [s,t]=turn(a,b,r.deg);return (x+s)+','+(y-t)});
        labels.push('<polyline fill="none" stroke="#ba6b16" stroke-width=".18" points="'+pts.join(' ')+'"/><circle cx="'+x+'" cy="'+y+'" r="'+size+'" fill="#174c40"/><text x="'+x+'" y="'+(y+.34*size)+'" font-family="sans-serif" font-weight="bold" text-anchor="middle" font-size="'+size+'" fill="#fff7df">'+pad(r.plot+1)+'</text>');
      }
    }
    const dim=s=>s>=1?s.toFixed(2)+' m':Math.round(1000*s)+' mm';
    root.innerHTML='<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Approximate plan of part footprints" viewBox="'+[xa-m,ya-m,w+2*m,h+2.8*m].join(' ')+'">'+parts.join('')+labels.join('')+'<text text-anchor="middle" x="'+(xa+w/2)+'" y="'+(ya+h+1.24*m)+'" fill="#214d42" font-size="'+3.17*u+'" font-family="sans-serif">'+dim(w)+' × '+dim(h)+'</text></svg>';
  }

  function refresh(){
    try{
      sections();
      const s=state(),single=tray.size===1?[...tray][0]:null;
      if(mode==='tray'){
        name=single?words(single):'Parts tray';stem=single||'Parts-'+tray.size;
        $('overline').textContent='Catalogue  /  '+tray.size+' selected';
        rows=!tray.size?[]:S.prepare(single?{part:single}:{tray:S.trayCode([...tray])});
        $('notice').textContent=single?data.items[single].description+' · '+data.items[single].anchor+'.':'A single part keeps its authored origin. Groups rest on the same display plane.';
      }else{
        name=mode==='room'?names[s.id]:choices[s.id];stem=s.id+'-'+(s.id==='Kit'?'court':s.cut)+'-'+s.rotate;
        $('overline').textContent=(mode==='room'?pad(themes.indexOf(s.id)+1)+' / ROOM · 6 × 6 m':s.assignment.length?s.assignment.length+' rooms / Practice':'House kit / Outdoors')+(s.rotate?'  ·  '+s.rotate+'°':'');
        rows=S.prepare(s);
        $('notice').textContent=s.id==='Kit'?'All parts in the courtyard can also be picked from the tray.':
          s.cut==='lift'?'Roof panels are raised by 1.60 m in both the preview and export.':
          s.cut==='studio'?'The front, right wall and roof are off. Choose Whole to enclose the rooms.':
          s.doors?'Door panels are static. Uncheck Close room doors to open the route.':
          'Room doorways are open. The amber marks on the plan indicate entrances.';
      }
      $('name').textContent=name;
      const stats=S.stats(rows),table=$('stats');table.replaceChildren();
      for(const [k,v] of [['Parts',stats.distinct],['Placed',stats.placed],['Triangles',stats.triangles],['People',stats.people]]){
        const cell=elem('span');cell.append(elem('b','',fmt(v)),k);table.append(cell);
      }
      $('glb').disabled=!lib||!rows.length||running;$('csv').disabled=!rows.length;
      $('filename').textContent=rows.length?'RT-'+stem+'.glb':'Select parts to start your export.';
      drawPlan();
      if(view&&rows.length)try{
        view.update(rows,mode+'/'+(mode==='tray'?S.trayCode([...tray]):s.id+'/'+s.rotate+'/'+s.cut),mode==='room'?'rooms':mode==='tray'&&single?'part':mode);
      }catch(e){lost(e.message)}
      display(plan||!rows.length);
    }catch(e){signal(e.message);$('glb').disabled=$('csv').disabled=true}
  }
  function lost(message){
    view?.dispose();view=null;signal(message||'3D preview unavailable. Try Plan or export the model.');display(true);
  }
  function change(next){
    mode=next;
    document.querySelector('.controlScroll').scrollTop=0;
    if(mode==='practice')positions();
    if(mode==='tray')filter();
    if(mode==='tray'&&!tray.size)plan=false;
    refresh();
  }
  function fromLink(){
    const h=new URLSearchParams(location.hash.slice(1)),id=h.get('room'),loc=h.get('practice'),part=h.get('part');
    if(h.has('tray')||part){
      try{
        if(part&&!keys.includes(part))throw Error('Choose a part from the catalogue.');
        tray=new Set(part?[part]:S.trayKeys(h.get('tray')));change('tray');
      }catch(e){signal(e.message);change('tray')}
    }else if(Object.hasOwn(choices,loc)){practice=S.options(loc);change('practice')}
    else {room=S.options(themes.includes(id)?id:'Individual');change('room')}
  }
  function download(ext,data,type){
    const a=elem('a');
    a.href=URL.createObjectURL(new Blob([data],{type}));a.download='RT-'+stem+'.'+ext;
    document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000);
  }
  $('csv').onclick=()=>{if(rows.length)download('csv',S.csv(rows),'text/csv;charset=utf-8')};
  $('glb').onclick=()=>{
    if(!lib||!rows.length||running)return;
    try{
      running=true;$('glb').disabled=true;
      const bytes=S.glb(lib,rows,name);
      download('glb',bytes,'model/gltf-binary');
      $('filename').textContent='RT-'+stem+'.glb  ·  '+(bytes.length/1048576).toFixed(2)+' MiB';
    }catch(e){signal(e.message)}finally{running=false;$('glb').disabled=false}
  };
  $('preset').onchange=()=>{practice=S.options($('preset').value);positions();refresh()};
  $('reset').onclick=()=>{
    if(mode==='room')room=S.options(room.id);
    if(mode==='practice')practice=S.options(practice.id);
    if(mode==='tray'){tray.clear();$('query').value=$('families').value=$('kinds').value=''}
    change(mode);view?.home();
  };
  $('zoomIn').onclick=()=>view?.magnify(1.24);$('zoomOut').onclick=()=>view?.magnify(1/1.24);
  $('fit').onclick=()=>view?.home();$('topView').onclick=()=>view?.home(true);
  $('rotate').onclick=()=>{state().rotate=(state().rotate+90)%360;refresh()};
  $('liveMode').onclick=()=>{plan=false;display(!rows.length)};
  $('planMode').onclick=()=>{plan=true;display(true)};
  $('clear').onclick=()=>{tray.clear();refresh()};
  $('addShown').onclick=()=>{shown.forEach(k=>tray.add(k));refresh()};
  $('query').oninput=filter;$('families').onchange=filter;$('kinds').onchange=filter;
  for(const box of all('#switches input'))box.onchange=()=>{state()[box.id]=box.checked;refresh()};
  for(const e of all('[data-cut]'))e.onclick=()=>{state().cut=e.dataset.cut;refresh()};
  for(const e of all('[data-mode]'))e.onclick=()=>change(e.dataset.mode);
  window.addEventListener('hashchange',fromLink);
  async function activate(file){
    try{
      const model=await S.open(file);
      view?.dispose();lib=model;$('rescue').hidden=true;signal('');
      try{view=RTViewer($('live'),model,lost)}catch(e){lost(e.message)}
      refresh();
    }catch(e){manual(e.message)}finally{$('wait').hidden=true}
  }
  function manual(message){
    $('wait').hidden=true;$('rescue').hidden=false;
    signal(message||'Open the original GLB below to use the local preview and model export.');
    display(true);
  }
  $('catalogue').onchange=()=>{const f=$('catalogue').files[0];if(f)activate(f)};
  async function start(){
    fromLink();
    if(typeof DecompressionStream==='undefined'){manual();return}
    try{
      await new Promise((resolve,reject)=>{
        const script=elem('script');script.src='Models/library.js';script.onload=resolve;script.onerror=reject;document.body.append(script);
      });
      const raw=atob(globalThis.RT_BINARY);delete globalThis.RT_BINARY;
      const bytes=new Uint8Array(raw.length);
      for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);
      const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
      await activate(await new Response(stream).blob());
    }catch{manual()}
  }
  start();
})(globalThis.RT_DATA,globalThis.RTScene);
