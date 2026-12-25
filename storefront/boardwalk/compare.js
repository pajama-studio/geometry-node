// The source strips were shot orthographically with 13.6% total headroom.
// Register the nominal tail on zero. Body, overhangs and axles keep their real proportions.
export function comparison(items,buttons,show,open){
 const byId=id=>items[Number(id)-1],$=id=>document.getElementById(id);
 let rows=['037','001','092','090'],last='';
 const ruler=$('rule'),grid=$('compareGrid'),span=1470;
 for(let n=0;n<=12;n++){
  const el=document.createElement('div');
  el.style.bottom=(100*(105+n*100)/span)+'%';
  if(n%3===0){el.className='major';el.textContent=String(n*100)}
  ruler.append(el);
 }
 function cell(id,k){
  const q=byId(id),col=document.createElement('article'),num=document.createElement('select'),photo=document.createElement('button'),img=document.createElement('img'),openBtn=document.createElement('button');
  num.setAttribute('aria-label','Comparison board '+(k+1));
  for(const b of items)num.add(new Option(b.id+' · '+b.name,b.id));
  num.value=q.id;
  photo.className='scale-shot';photo.title='Open '+q.name;
  photo.setAttribute('aria-label','Open '+q.name);
  const from=Math.floor((q.n-1)/5)*5,lens=Math.max(...items.slice(from,from+5).map(v=>v.L))*1.136;
  img.alt='';img.src='Guide/Views/'+id+'-tile.webp';
  img.style.height=(100*lens/span)+'%';img.style.bottom=(100*(105+(q.L-lens)/2)/span)+'%';
  photo.append(img);
  const labels=document.createElement('div'),name=document.createElement('b');
  name.textContent=q.cut;labels.append(name);
  for(const [key,val] of [['Deck',q.L+' × '+q.W],['Axles',q.span],['Wheel Ø',q.dia],['Track',q.track]]){
   const dt=document.createElement('div'),dd=document.createElement('strong');dt.textContent=key;dd.textContent=val;dt.append(dd);labels.append(dt);
  }
  openBtn.textContent='Open in workshop →';openBtn.className='open-board';
  photo.onclick=openBtn.onclick=()=>open(q);
  labels.className='scale-spec';labels.append(openBtn);col.append(photo,num,labels);
  num.onchange=()=>{
   rows[k]=num.value;
   const next=cell(num.value,k);
   col.replaceWith(next);next.querySelector('select').focus({preventScroll:true});
  };
  return col;
 }
 function refresh(){
  grid.replaceChildren(...rows.map(cell));
  $('pinCompare').disabled=buttons.size===0;
  $('pinCompare').title=buttons.size?'Starts with the first four boards you starred':'Star a board in Workshop to add it here';
 }
 $('pinCompare').onclick=()=>{rows=[...new Set([...buttons,...rows,...items.slice(0,4).map(q=>q.id)])].slice(0,4);refresh()};
 $('resetCompare').onclick=()=>{rows=['037','001','092','090'];refresh()};
 $('tabCompare').onclick=()=>{
  const q=show();
  if(last!==q.id&&!rows.includes(q.id))rows[1]=q.id;
  last=q.id;refresh();
 };
}
