import {comparison} from './compare.js';
import {Turntable} from './preview.js';
import {loadBoard,buildGLB,printBytes,localPrint} from './glb.js';
const $=id=>document.getElementById(id),$$=sel=>Array.from(document.querySelectorAll(sel));
const items=window.BoardwalkList;
let view,mode='print',active,bytes,visible=items,rev=0,inGallery=false,spin=false,selection='all',busy=false;
const store=new Map(),pins=new Set(),undoStack=new Map();
let fresh=()=>({colours:{},plate:'stock',print:null,label:''}),current=()=>store.get(active.id)||fresh();
try{for(const id of JSON.parse(localStorage.getItem('bw-pin-1')||'[]'))if(items.some(p=>p.id===id))pins.add(id)}catch{}
const opt=(name,val)=>new Option(name,val);
const unique=key=>[...new Set(items.map(p=>p[key]))];
const status=(t,who='report')=>{$(who).textContent=t};
const pressed=(el,isOn)=>el.setAttribute('aria-pressed',String(!!isOn));
function lock(isBusy){
 busy=isBusy;$('download').disabled=isBusy;
 $('plate').disabled=isBusy;$('local').disabled=isBusy;$$('#colours input').forEach(i=>i.disabled=isBusy);
 $('undo').disabled=isBusy||!undoStack.get(active.id)?.length;
 $('reset').disabled=isBusy||!store.has(active.id);
}
function stillPhoto(){
 $('still').hidden=false;
 let k=['edge','grip'].includes(mode)?mode:'print';
 $('still').src='Guide/Views/'+active.id+'-'+k+'.webp';
 $('still').alt=active.name+' • original '+k;
 $('orbitHint').textContent='Original studio photo · 3D unavailable';
 $$('.zoom,#spin,[data-view="detail"],[data-view="parts"]').forEach(el=>el.hidden=true);
}
async function paint(token){
 if(!view){stillPhoto();return}
 await view.set(buildGLB(bytes,active,current()),active);
 if(token!==rev)return;
 $('still').hidden=true;
}
function toggleSpin(s){
 spin=s;pressed($('spin'),s);view?.play(s);$('spin').textContent=spin?'Ⅱ Pause':'▷ Wheels';
}
function chooseCamera(m){
 mode=m;
 $$('[data-view]').forEach(b=>pressed(b,b.dataset.view===mode));
 if(view)view.position(m);else stillPhoto();
}
function photo(q){
 const el=document.createElement('img');
 el.src='Guide/Views/'+q.id+'-tile.webp';el.alt='';el.loading='lazy';el.decoding='async';el.width=98;el.height=294;
 el.onerror=()=>{el.onerror=null;el.src='Guide/Views/'+q.id+'-print.webp'};
 return el;
}
function pinButton(){
 const b=$('pin'),p=pins.has(active.id);
 pressed(b,p);b.textContent=p?'★':'☆';b.title=p?'Remove favourite':'Save as favourite';b.setAttribute('aria-label',b.title);
}
for(const use of unique('use'))$('family').add(opt(use,use));
function updateResults(){
 const term=$('query').value.trim().toLowerCase().split(/\s+/);
 const family=$('family').value;
 const pinned=$('saved').getAttribute('aria-pressed')==='true';
 visible=items.filter(p=>{
  const s=[p.id,p.name,p.use,p.cut,p.series,p.note,p.shapeNote,p.gear,p.extra,...p.pieces,p.L,p.dia+'mm',p.powered?'electric e-board motor battery':'',p.air?'mountain air offroad all-terrain treaded':'',p.gear==='Through'?'drop-through slotted':'',p.gear==='TKP'?'traditional kingpin':'',p.gear==='RKP'?'reverse kingpin':''].join(' ').toLowerCase();
  return (!family||p.use===family)&&(!pinned||pins.has(p.id))&&term.every(t=>/^#?\d{3}$/.test(t)&&Number(t.replace('#',''))<=100?p.id===t.replace('#',''):s.includes(t));
 });
 status(visible.length+(visible.length===1?' board':' boards'),'matchCount');
 const result=$('choices'),frag=document.createDocumentFragment();
 for(const p of visible){
  const b=document.createElement('button');
  b.className='board';b.dataset.id=p.id;pressed(b,p.id===active?.id);
  const fig=document.createElement('figure'),wrap=document.createElement('span'),n=document.createElement('i'),name=document.createElement('b'),shape=document.createElement('small');
  fig.append(photo(p));n.textContent=p.id+(pins.has(p.id)?' ★':'');if(pins.has(p.id))n.className='picked';
  name.textContent=p.name;shape.textContent=p.cut;
  wrap.append(n,name,shape);b.append(fig,wrap);
  b.onclick=()=>{showGallery(false);select(p)};
  frag.append(b);
 }
 result.replaceChildren(frag);
 if(!visible.length){
  const m=document.createElement('p');m.textContent=pinned?'No favourites match. Select the star on a board to save it.':'No matching boards. Clear the filters or try “surf”, “60mm” or “ferry”.';m.className='message';result.append(m)
 }
 $('prev').disabled=$('next').disabled=visible.length<1;
}
function emphasis(scroll=false){
 for(const button of $$('.board')){
  const found=button.dataset.id===active.id;pressed(button,found);
  if(found&&scroll&&!inGallery){
   const list=$('choices'),delta=button.getBoundingClientRect().top-list.getBoundingClientRect().top;
   if(delta<0||delta+button.clientHeight>list.clientHeight)list.scrollTop+=delta-list.clientHeight*.42;
  }
 }
}
function showGallery(on,compare=false){
 $('pairing').hidden=!compare;$('shell').hidden=compare;
 pressed($('tabCompare'),compare);
 if(compare){inGallery=true;pressed($('tabShop'),false);pressed($('tabIndex'),false);toggleSpin(false);window.scrollTo(0,0);return}
 inGallery=on;$('shell').classList.toggle('gallery',on);pressed($('tabShop'),!on);pressed($('tabIndex'),on);
 if(on)toggleSpin(false);
 if(!on)requestAnimationFrame(()=>{emphasis(true);view?.fit()});
 window.scrollTo(0,0);
}
function sync(){
 const q=active,p=current();
 pinButton();status(q.id+' / 100','counter');status(q.name,'title');
 status(q.id+'   /   '+q.cut,'type');
 status(q.series+'   ·   '+q.use,'series');
 status(q.note+'.','form');
 let cells=[['Deck',q.L+' × '+q.W+' mm'],['Axle span',q.span+' mm'],['Wheel Ø × width',q.dia+' × '+q.breadth+' mm'],['Track',q.track+' mm'],['Truck setup',q.gear==='Through'?'Drop-through':q.gear==='Surf'?'Swivel front':q.gear],['Triangles',q.tri.toLocaleString('en-US')]];
 if(q.extra!=='Standard')cells[4][1]=q.extra;
 $('spec').replaceChildren();
 for(const [label,val] of cells){
  const d=document.createElement('div'),key=document.createElement('dt'),v=document.createElement('dd');key.textContent=label;v.textContent=val;d.append(key,v);$('spec').append(d);
 }
 $('file').href=q.file;$('file').download=q.slug+'.glb';
 $('template').href='Artwork/'+q.slug+'/Registration.svg';$('template').download=q.slug+'-Registration.svg';
 $('vector').href='Artwork/'+q.slug+'/Print.svg';$('vector').download=q.slug+'-Print.svg';
 $('colours').replaceChildren();
 for(const [label,key] of [['Wheels',q.wheel],['Trucks',q.truck],['Pinstripe',q.band],['Core','Core '+q.id]]){
  const wrap=document.createElement('label'),chip=document.createElement('i'),input=document.createElement('input');
  chip.className='chip';input.type='color';input.disabled=busy;input.value='#'+(p.colours[key]||q.colors[key]);
  input.setAttribute('aria-label',label);input.dataset.key=key;
  chip.style.setProperty('--colour',input.value);
  wrap.append(chip,document.createTextNode(label),input);$('colours').append(wrap);
  input.oninput=()=>{chip.style.setProperty('--colour',input.value);view?.colour(key,input.value.slice(1))};
  input.onchange=()=>{
   if(q.id!==active.id||busy)return;
   let old=current(),next={...old,colours:{...old.colours,[key]:input.value.slice(1)}};
   if(input.value.toLowerCase()==='#'+q.colors[key].toLowerCase())delete next.colours[key];
   commit(next,false);
  };
 }
 $('plate').replaceChildren(opt('Original · '+q.name,'stock'));
 for(const i of items)if(i!==q)$('plate').add(opt(i.id+' · '+i.name,i.id));
 if(p.plate==='local')$('plate').add(opt('My image · '+p.label,'local'));
 $('plate').value=p.plate;
 const extra=q.pieces.find(x=>['Drive housings','Guards','Bindings'].includes(x)),el=$('scope').querySelector('[value=equipment]');
 el.hidden=el.disabled=!extra;el.textContent=extra||'Accessories';
 if(!extra&&selection==='equipment')selection='all';
 $('scope').value=selection;
 updateScope();
 $('custom').textContent=p.plate==='local'?'Fitted to the print panel. Check the trim at the nose and tail.':p.plate!=='stock'?'Print stretched to the selected deck. Check the trim before saving.':'Changes stay here until you close or refresh.';
 document.title=q.id+' '+q.name+' • Boardwalk';
}
function updateScope(){
 selection=$('scope').value;
 $('travel').disabled=selection!=='all';if(selection!=='all')$('travel').checked=false;
 status(selection==='wheel'?'Centred on its axle.':selection!=='all'?'Uses the original installed position.':$('travel').checked?'Forward travel along −Z in glTF.':'');
}
async function select(q){
 if(!q)return;
 const token=++rev;active=q;bytes=null;lock(true);toggleSpin(false);sync();emphasis(true);
 $('rendering').hidden=false;status('Opening '+q.id+'…','rendering');
 try{
  const arr=await loadBoard(q.id);if(token!==rev)return;
  bytes=arr;
  try{await paint(token)}catch(err){if(token===rev){console.warn('Switching to photographs',err);fallback()}}
  if(token!==rev)return;
  try{history.replaceState(null,'','#'+q.id)}catch{}
  lock(false);
 }catch(err){
  if(token!==rev)return;
  status('Use Original GLB or open the Boards folder.');stillPhoto();
 }finally{if(token===rev)$('rendering').hidden=true}
}
async function commit(next,repaint=true,remember=true){
 const token=rev,key=active.id,before=store.get(key);
 if(remember){
  const hist=undoStack.get(key)||[];
  hist.push(before||null);if(hist.length>10)hist.shift();undoStack.set(key,hist);
 }
 if(!next||(!Object.keys(next.colours).length&&next.plate==='stock'))store.delete(key);else store.set(key,next);
 lock(true);sync();
 try{if(repaint)await paint(token)}
 catch(error){
  if(token!==rev)return;
  if(before)store.set(key,before);else store.delete(key);
  sync();status('That edit could not be applied. Try a smaller image.');
 }finally{if(token===rev)lock(false)}
}
$('plate').onchange=async()=>{
 const id=$('plate').value,token=rev;
 if(busy||id==='local')return;
 lock(true);
 try{
  const print=id==='stock'?null:printBytes(await loadBoard(id));if(token!==rev)return;
  await commit({...current(),plate:id,print,label:''});if(token===rev)chooseCamera('print');
 }catch(e){if(token===rev){sync();lock(false);status('Print unavailable. Extract the whole folder and try again.')}}
};
$('local').onchange=async()=>{
 const f=$('local').files[0],token=rev;$('local').value='';
 if(!f||busy)return;
 lock(true);
 try{
  const print=await localPrint(f,active,active.palette[1]);
  if(token!==rev)return;
  await commit({...current(),plate:'local',print,label:f.name.slice(0,36)});if(token===rev)chooseCamera('print');
 }catch(error){if(token===rev){lock(false);status('Use a valid PNG, JPEG or WebP under 24 MB and 40 megapixels.')}}
};
$('reset').onclick=()=>commit(null);
$('undo').onclick=()=>commit(undoStack.get(active.id)?.pop()||null,true,false);
$('scope').onchange=updateScope;$('travel').onchange=updateScope;
function saveBlob(name,content,type){
 const href=URL.createObjectURL(new Blob([content],{type}));
 const a=document.createElement('a');a.href=href;a.download=name;
 document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(href),45000);
}
$('file').onclick=e=>{
 if(!bytes)return;
 e.preventDefault();saveBlob($('file').download,bytes,'model/gltf-binary')
};
for(const [idx,k] of ['template','vector'].entries())$(k).onclick=e=>{
 const str=window.BoardwalkArt?.[active.id]?.[idx];
 if(str){e.preventDefault();saveBlob($(k).download,str,'image/svg+xml')}
};
$('csv').onclick=e=>{
 if(window.BoardwalkArt?.CSV){e.preventDefault();saveBlob('Board-index.csv',window.BoardwalkArt.CSV,'text/csv')}
};
$('download').onclick=()=>{
 if(!bytes||busy)return;
 try{
  const take=$('travel').checked&&selection==='all';
  const data=buildGLB(bytes,active,current(),selection,take);
  const filename=active.slug+(store.has(active.id)?'-edited':'')+(selection==='all'?'':'-'+selection)+(take?'-roll':'')+'.glb';
  saveBlob(filename,data,'model/gltf-binary');
  status('Download requested · '+Math.round(data.byteLength/1024)+' KiB');
 }catch(e){status('Save failed. Try Original GLB.')}
};
$('home').onclick=$('tabShop').onclick=()=>showGallery(false);$('tabIndex').onclick=()=>showGallery(true);
function adjacent(d){
 let n=visible.indexOf(active);if(!visible.length)return;
 select(n<0?visible[d<0?visible.length-1:0]:visible[(n+d+visible.length)%visible.length]);
}
$('prev').onclick=()=>adjacent(-1);$('next').onclick=()=>adjacent(1);
$('query').oninput=$('family').onchange=updateResults;
$('clear').onclick=()=>{$('family').value=$('query').value='';pressed($('saved'),false);$('saved').textContent='☆';updateResults();emphasis(true)};
$('saved').onclick=()=>{const on=$('saved').getAttribute('aria-pressed')!=='true';pressed($('saved'),on);$('saved').textContent=on?'★':'☆';updateResults()};
$('pin').onclick=()=>{
 const id=active.id;if(pins.has(id))pins.delete(id);else pins.add(id);
 try{localStorage.setItem('bw-pin-1',JSON.stringify([...pins]))}catch{}
 pinButton();updateResults();emphasis(true);
};
$$('[data-view]').forEach(el=>el.onclick=()=>chooseCamera(el.dataset.view));
$('spin').onclick=()=>toggleSpin(!spin);$('less').onclick=()=>view?.zoom(1/1.22);$('more').onclick=()=>view?.zoom(1.22);
$('frameView').onclick=()=>view?.fit();
window.addEventListener('keydown',e=>{
 if(/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||inGallery||e.metaKey||e.ctrlKey||e.altKey)return;
 if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();adjacent(e.key==='ArrowLeft'?-1:1)}
});
function fallback(){
 view?.play(false);$('viewport').querySelector('canvas')?.remove();view=null;
 if(active)stillPhoto();
}
try{view=new Turntable($('viewport'));view.renderer.domElement.addEventListener('webglcontextlost',fallback)}
catch(e){fallback()}
comparison(items,pins,()=>{showGallery(false,true);return active},q=>{showGallery(false);select(q)});
updateResults();select(items.find(p=>'#'+p.id===location.hash)||items[0]);
