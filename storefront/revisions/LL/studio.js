// SPDX-License-Identifier: GPL-3.0-or-later
// Pajama Miniatures / Lakeside Life. All work stays in this page.
'use strict';
(function(){
const $=id=>document.getElementById(id), all=q=>[...document.querySelectorAll(q)];
const data=LL_DATA,studio=LLScene,starting=data.presets['Lakeside-Town'];
const fmt=n=>n.toLocaleString('en-US'),titlecase=s=>s.replaceAll('-',' ');
let grid=studio.read(starting),mode='town',curr=[1,1],rows=[],title='',sceneID='',source=null,view=null,pending='',in3d=false;
const chosen={sets:'R',rooms:'Lakeside-Inn',part:'Ada-Boarding',tray:''};
const directions=['South','East','North','West'];
const keys={G:'Park',R:'Station',P:'Post',B:'Books',V:'Palm House',M:'Mill',F:'Studio',T:'Tailor',I:'Inn'};
const shortName=(x,y)=>String.fromCharCode(65+x)+(y+1);
const setPressed=(el,status)=>el.setAttribute('aria-pressed',String(status));
const option=(k,t)=>new Option(t,k);
const text=(k,t)=>$(k).textContent=t;
const notify=(t='',err=false)=>{$('message').classList.toggle('error',err);text('message',t)};
for(const [k,label] of Object.entries(data.labels))$('district').add(option(k,label));
function refit(){
  if(mode!=='town'||in3d)return;
  const w=$('sheet').clientWidth,h=$('sheet').clientHeight;
  const s=Math.floor(Math.min((.897*w-4*(grid[0].length-1))/grid[0].length,(.91*h-4*(grid.length-1))/grid.length));
  if(s>0)$('grid').style.gridTemplateColumns='repeat('+grid[0].length+','+s+'px)';
}
if(typeof ResizeObserver!=='undefined')new ResizeObserver(refit).observe($('board'));
window.addEventListener('resize',refit);
function focusPlot(i,j){
  curr=[i,j];
  const [letter,q]=grid[j][i];
  $('district').value=letter;
  $('slot').value=i+','+j;
  text('plotName',shortName(i,j)+'  /  '+data.labels[letter]);
  text('facing','Facing '+directions[q].toLowerCase());
  all('.plot').forEach(b=>setPressed(b,b.dataset.plot===shortName(i,j)));
}
function drawGrid(){
  const board=$('grid'),list=$('slot');
  board.replaceChildren();list.replaceChildren();
  const ww=grid[0].length,hh=grid.length;
  $('rows').value=hh;$('columns').value=ww;
  for(let j=hh-1;j>=0;j--)for(let i=0;i<ww;i++){
    const loc=shortName(i,j),[key,turn]=grid[j][i];
    const button=document.createElement('button');
    button.className='plot';button.dataset.plot=loc;
    const image=document.createElement('img');
    image.className='map';image.alt='';image.draggable=false;
    image.src='../Guide/District-'+data.maps[key]+'.jpg';
    // Half of the outer road is owned by the neighbouring tile. Crop at the
    // centre of the street so map edges meet, as they do in the exported GLB.
    const ratio=45/39*100;
    image.style.width=image.style.height=ratio+'%';
    image.style.top=image.style.left=((100-ratio)/2)+'%';
    image.style.transform='rotate('+(-90*Number(turn))+'deg)';
    const label=document.createElement('span'),num=document.createElement('span'),name=document.createElement('span'),way=document.createElement('span');
    label.className='id';way.className='way';name.className='long';num.textContent=loc;
    name.textContent='  '+keys[key];way.textContent=directions[turn].slice(0,1);
    label.append(num,name);button.append(image,label,way);
    button.setAttribute('aria-label',loc+', '+data.labels[key]+', facing '+directions[turn]);
    button.title=loc+' · '+data.labels[key]+' · '+directions[turn];
    button.onclick=()=>focusPlot(i,j);board.append(button);list.add(option(i+','+j,loc));
  }
  $('code').value=studio.write(grid);
  all('[data-preset]').forEach(btn=>setPressed(btn,preset(btn.dataset.preset)===$('code').value));
  focusPlot(...curr);refit();refresh();
}
function choosePlot(deg){
  const [i,j]=curr;
  grid[j][i]=$('district').value+((Number(grid[j][i][1])+deg+4)%4);
  drawGrid();
}
function resize(){
  const w=Number($('columns').value),h=Number($('rows').value),base=studio.read(starting);
  grid=Array.from({length:h},(_,y)=>Array.from({length:w},(_,x)=>grid[y]?.[x]||base[y][x]));
  curr=[Math.min(curr[0],w-1),Math.min(curr[1],h-1)];
  drawGrid();
}
function loadCode(code){
  try{
    const next=studio.read(code);
    grid=next;curr=[Math.floor(grid[0].length/2),Math.floor(grid.length/2)];
    drawGrid();notify('Plan loaded.');
  }catch(error){notify(error.message,true);$('code').focus()}
}
const preset=n=>({'1':'LL1-R0','2':data.presets['Weekend-by-Rail'],'3':starting})[n];
all('[data-preset]').forEach(button=>button.onclick=()=>loadCode(preset(button.dataset.preset)));
$('slot').onchange=e=>focusPlot(...e.target.value.split(',').map(Number));
$('columns').onchange=$('rows').onchange=resize;
$('turnLeft').onclick=()=>choosePlot(1);
$('turnRight').onclick=()=>choosePlot(-1);
$('district').onchange=()=>choosePlot(0);
$('apply').onclick=()=>loadCode($('code').value);
$('code').onkeydown=e=>{if(e.key==='Enter')loadCode($('code').value)};
$('code').oninput=()=>notify('Use the code to update the plan. Export follows the displayed layout.');
$('copy').onclick=async()=>{
  const code=studio.write(grid);
  $('code').value=code;
  try{await navigator.clipboard.writeText(code);notify('Copied the displayed plan code.')}
  catch(err){$('code').focus();$('code').select();notify('Code selected. Use Copy on your device.')}
};
function listItems(){
  const list=$('asset');list.replaceChildren();
  let count=0,first='',query=$('search').value.toLowerCase().trim();
  const source=mode==='part'?data.parts:data[mode];
  const menu=Object.keys(source).map(id=>{
    const label=mode==='sets'?data.scene_labels[id]:mode==='rooms'?(data.annex[id]||titlecase(id)):titlecase(id)+'  /  '+data.labels[data.parts[id][0]];
    return [id,label];
  }).filter(([id,label])=>mode!=='part'||(label+' '+id+' '+source[id].slice(1).join(' ')).toLowerCase().includes(query));
  if(mode!=='sets')menu.sort((a,b)=>a[1].localeCompare(b[1],'en'));
  for(const [id,label] of menu){if(!first)first=id;list.add(option(id,label));count++}
  if(!menu.some(([id])=>id===chosen[mode])&&first)chosen[mode]=first;
  list.value=chosen[mode];list.disabled=!count;
  text('assetLabel',mode==='part'?fmt(count)+' matching '+(count===1?'part':'parts'):mode==='sets'?'Choose a scene':'Choose a furnished assembly');
  if(!count){notify('No match. Clear the search to see every part. Your last selection is still displayed.',true);return}
  refresh();
}
function showTray(){
  const id=chosen.tray,keys=studio.trayKeys(id),board=$('trayImages');
  text('trayLabel',fmt(keys.length)+(keys.length===1?' selected part':' selected parts'));
  $('editTray').href='../START.html#picks-'+id;
  if(board.dataset.selection===id)return;
  board.dataset.selection=id;board.replaceChildren();
  for(const key of keys){
    const tile=document.createElement('button'),photo=document.createElement('img');
    photo.src='../Guide/Index/'+key+'.jpg';photo.alt='';photo.loading='lazy';
    tile.append(photo,titlecase(key));
    tile.onclick=()=>{chosen.part=key;switchMode('part')};
    board.append(tile);
  }
}
function showStill(){
  const id=chosen[mode],m=data.items[id];
  const main=mode==='rooms'?data.rooms[id][0][0]:id;
  const picture=mode==='sets'?'../Guide/Set-'+data.maps[id]+'.jpg':'../Guide/Index/'+main+'.jpg';
  if($('stillImage').getAttribute('src')!==picture)$('stillImage').src=picture;
  $('stillImage').alt=title+' reference view';
  text('stillNote',mode==='rooms'?'Exterior reference. Open 3D view to see the furnished assembly.':'Reference image from the original model.');
  const line=mode==='part'?data.parts[id][2]+' '+m.anchor+'.':mode==='rooms'?
    (data.annex[id]?'A furnished workshop in the Coach House. ':data.parts[main][2]+' ')+
    (main==='Mill-and-Oven'?'Choose Scene for the external waterwheel and leat. ':'')+
    'Site '+data.items[main].site.join(' × ')+' m.':
    id==='H'?'A compact 45 m pedestrian waterfront with all eight locations and 24 figures. For the separate road layouts, choose Town.':'The complete small set with its own ground, architecture and props. For the surrounding streets use Town.';
  text('explanation',line);
}
function meter(n){return n.toFixed(3).replace(/0+$/,'').replace(/\.$/,'')}
function refresh(){
  notify();
  const isTown=mode==='town',id=isTown?studio.write(grid):chosen[mode],cut=$('cut').value;
  const entry=mode==='rooms'?data.rooms[id][0][0]:id;
  const cuttable=mode!=='part'||data.buildings.includes(entry)||entry==='Darkroom-Booth';
  $('cut').disabled=!cuttable;
  const canLift=mode==='rooms'&&cut==='whole';
  if(!canLift)$('lift').value='0';
  $('separation').hidden=!canLift;
  const lift=Number($('lift').value);
  text('liftValue',lift+' m');$('restore').disabled=!lift;
  $('lift').setAttribute('aria-valuetext',lift?lift+' metres per level':'Assembled');
  text('liftNote',lift?(entry==='Lakeside-Inn'?'Bedrooms +'+lift+' m. Roof +'+(2*lift)+' m.':'Roof +'+lift+' m in the export.'):'Spacing in the 3D view and export');
  rows=studio.prepare(mode,id,{lift,cut:cuttable?cut:'whole',figures:$('figures').checked,traffic:$('traffic').checked,turn:Number($(mode==='tray'?'trayTurn':'turn').value)});
  title=isTown?(id===starting?'Lakeside Town':id===preset('2')?'Weekend by Rail':grid.length*grid[0].length===1?data.labels[grid[0][0][0]]:'Custom town'):
    mode==='tray'?'Selection of '+fmt(rows.length):mode==='sets'?data.scene_labels[id]:(data.annex[id]||titlecase(id));
  text('previewTitle',title);
  const stats=studio.stats(rows);
  for(const [key,val] of Object.entries({nParts:stats.placed,nKinds:stats.distinct,nPeople:stats.people,nDrawn:stats.triangles,nStored:stats.unique}))text(key,fmt(val));
  let size;
  if(isTown)size=[39*grid[0].length+6,39*grid.length+6];
  else if(mode==='tray'){
    showTray();
    size=studio.tray(id).size;
    if(Number($('trayTurn').value)%2)size.reverse();
  }else{
    showStill();
    if(mode==='sets'){
      const [a,b]=data.files[data.maps[id]].bounds;
      size=[b[0]-a[0],b[1]-a[1]];
    }else size=mode==='rooms'?[...data.items[entry].site]:data.items[entry].extent.slice(0,2);
    if(Number($('turn').value)%2)size.reverse();
  }
  text('bounds',(mode==='rooms'?'Site  ':'')+size.map(meter).join(' × ')+' m');
  sceneID=mode+' / '+id;
  if(in3d&&view){
    try{view.update(rows,sceneID,mode)}
    catch(e){show3D(false);notify('Could not update the preview. Try a smaller scene or use the exporter.',true)}
  }
}
function switchMode(kind){
  const isTown=kind==='town';
  mode=kind;
  all('[data-mode]').forEach(btn=>setPressed(btn,btn.dataset.mode===kind));
  $('grid').hidden=$('north').hidden=$('townPane').hidden=$('carsGroup').hidden=!isTown;
  $('still').hidden=$('piecePane').hidden=isTown||kind==='tray';
  $('trayImages').hidden=$('trayPane').hidden=kind!=='tray';
  $('trayMode').hidden=!chosen.tray;
  $('filterGroup').hidden=kind!=='part';$('peopleGroup').hidden=kind==='part'||kind==='tray';
  $('search').value='';$('turn').value='0';$('trayTurn').value='0';$('cut').value='whole';$('lift').value='0';
  $('figures').checked=$('traffic').checked=true;
  if(isTown)drawGrid();else if(kind==='tray')refresh();else listItems();
  explain();
}
all('[data-mode]').forEach(btn=>btn.onclick=()=>switchMode(btn.dataset.mode));
$('search').oninput=listItems;
$('asset').onchange=e=>{chosen[mode]=e.target.value;refresh()};
$('lift').addEventListener('input',()=>{refresh();if(!in3d&&source)show3D(true)});
$('restore').onclick=()=>{$('lift').value='0';refresh()};
for(const id of ['turn','trayTurn','cut','figures','traffic'])$(id).onchange=refresh;
function explain(){
  text('plan',mode==='town'?'Plan':mode==='tray'?'Parts':'Photo');
  text('hint',in3d?'Drag to orbit. Shift-drag to pan. Scroll to zoom.':mode==='town'?'Select a plot. North is up. Each shared street appears once.':mode==='tray'?'Click a part for a closer look. Switch to 3D for the whole tray.':'Reference view. Switch to 3D to inspect changes.');
}
function show3D(on){
  if(on&&!source){pick('3D');return}
  in3d=on;$('sheet').hidden=on;$('viewer').hidden=!on;
  setPressed($('plan'),!on);setPressed($('model'),on);explain();
  if(on){
    try{
      if(!view)view=new LLViewer($('canvas'),source,t=>{view?.dispose();view=null;show3D(false);notify(t,true)});
      view.update(rows,sceneID,mode);
    }catch(e){
      console.warn(e.message);
      show3D(false);notify('WebGL 2 preview unavailable. The map and GLB exporter still work.',true);
    }
  }else refit();
}
$('plan').onclick=()=>show3D(false);
$('model').onclick=()=>show3D(true);
$('fitView').onclick=()=>view?.home();
$('top').onclick=()=>view?.home(true);
$('out').onclick=()=>view?.magnify(.75);
$('in').onclick=()=>view?.magnify(1.333333);
function pick(next){
  pending=next;
  notify('Choose Library / Catalogue.glb from the unzipped Lakeside-Life folder.');
  $('catalog').click();
}
$('load').onclick=()=>pick('3D');
$('catalog').onchange=async e=>{
  const f=e.target.files[0];
  e.target.value='';
  if(f)await accept(f);
};
let reading=false;
async function accept(file){
  if(reading)return;
  reading=true;$('busy').hidden=false;$('load').disabled=true;
  const next=pending;pending='';
  try{
    const lib=await studio.open(file);
    view?.dispose();view=null;source=lib;
    text('fileLabel','Catalogue ready');text('fileNote','400 local models available. No upload needed.');text('load','Reopen');
    notify('The library is ready.');
    if(next==='save')save();else show3D(true);
  }catch(e){
    notify(e.message || 'Could not read the original Catalogue.glb.',true);
  }finally{
    $('busy').hidden=true;$('load').disabled=false;reading=false;
  }
}
for(const ev of ['dragenter','dragover'])document.addEventListener(ev,e=>{e.preventDefault();document.body.classList.add('over')});
document.addEventListener('dragleave',e=>{if(!e.relatedTarget)document.body.classList.remove('over')});
document.addEventListener('drop',e=>{e.preventDefault();document.body.classList.remove('over');pending='3D';if(e.dataTransfer.files[0])accept(e.dataTransfer.files[0])});
function download(bytes,type,ext){
  const sep=rows.find(r=>r.lift)?.lift;
  const name=(mode==='town'?studio.write(grid):title.replaceAll(' ','-'))+($('cut').disabled||$('cut').value==='whole'?'':'-'+$('cut').value)+(sep?'-separated-'+sep+'m':'')+'.'+ext;
  const url=URL.createObjectURL(new Blob([bytes],{type}));
  const a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),20000);
  return name;
}
function save(){
  if(!source){pick('save');return}
  try{
    const b=studio.glb(source,rows,title);
    const name=download(b,'model/gltf-binary','glb');
    notify('Prepared '+name+' · '+(b.length/1048576).toFixed(2)+' MiB');
  }catch(e){notify('Export failed. Reopen the original Catalogue.glb or try a smaller layout.',true)}
}
$('save').onclick=save;
$('manifest').onclick=()=>notify('Prepared '+download(studio.csv(rows),'text/csv;charset=utf-8','csv'));
function fromLink(){
  let [kind,key]=location.hash.slice(1).split('/');
  if(kind==='town'&&key){try{grid=studio.read(key);curr=[0,0]}catch(e){grid=studio.read(starting)}}
  else if(kind==='tray'){
    try{studio.trayKeys(key);chosen.tray=key}catch(e){switchMode('town');notify(e.message,true);return}
  }
  else if(['part','sets','rooms'].includes(kind)&&Object.hasOwn(kind==='part'?data.parts:data[kind],key))chosen[kind]=key;
  else kind='town';
  switchMode(kind);
}
window.addEventListener('hashchange',fromLink);
fromLink();
})();
