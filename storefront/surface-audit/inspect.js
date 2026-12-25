'use strict'
const $=id=>document.getElementById(id),q=s=>document.querySelector(s),fmt=n=>n.toLocaleString('en-US')
const names={game:'游戏原件',candidate:'游戏修正',ancillary:'港口与小道具',extras:'港口与道具修正',mainland:'长风原',inland:'长风原修正',assets:'素材库源文件',gallery:'灯塔栏杆修正',sign:'滑板店招修正',static:'其他源文件修正','live-trees':'游戏原树木','live-motion':'游戏原风动',grove:'独立树木',field:'新版游戏树木','field-motion':'新版风动','native-trees':'原生树库与庭院',pool:'庭院 GLB'}
const views=[['market-Stand-Tea','茶摊',34847,7],['market-Stand-Orchard','果摊',31210,12],['d15','根菜摊',22915,2],['d2','鱼市',3808,9],['market-Coffee-Mill','咖啡店',1689,13],['qb-Pavement-3x3','铺路砖',197,1],['rail-Post','邮车',159,9],['boat','船模铺',8,6],['bell-Lake-Bay','救援站',27,23],['house-07--','街屋',9,7]]
const dataset=$('dataset'),lod=$('lod'),flag=$('flag'),term=$('query'),tbody=q('#results tbody')
let page=0,shown=[],size=14
function option(v,t){let o=document.createElement('option');o.value=v;o.textContent=t;dataset.append(o)}
option('','所有资料组')
for(const [k,v]of Object.entries(names))option(k,v)
function line(root,e,hint='',color=''){
 const r=root.insertRow()
 for(const [i,x]of e.entries()){
  const td=r.insertCell();td.textContent=typeof x==='number'?fmt(x):x
  if(hint&&!i){const m=document.createElement('small');m.textContent=hint;td.append(m)}
  if(x&&i>=3&&[3,4,9,10].includes(i)&&typeof x==='number'&&color==='record')td.className='problem'
 }
}
for(let k of ['game','candidate','mainland','inland','ancillary','extras','assets','gallery','sign','static','live-trees','live-motion','grove','field','field-motion','native-trees','pool']){
 const a=observations.filter(r=>r[0]===k&&!r[2].startsWith('Motion '))
 line(q('#summary tbody'),[names[k],a.length,...Array.from({length:7},(_,j)=>a.reduce((n,d)=>n+d[j+4],0))])
}
const pairs={game:'candidate',candidate:'game',mainland:'inland',inland:'mainland',ancillary:'extras',extras:'ancillary'}
const rowId=(r,k=r[0])=>[k,r[1],r[2],r[14]].join('\t')
const byKey=new Map(observations.filter(r=>pairs[r[0]]).map(r=>[rowId(r),r]))
function partner(r){return byKey.get(rowId(r,pairs[r[0]]))}
function update(){
 $('paired').disabled=!pairs[dataset.value]
 if($('paired').disabled)$('paired').checked=false
 $('paired').parentElement.hidden=$('paired').disabled

 const txt=term.value.toLowerCase().trim(),mode=flag.value,lev=lod.value.toLowerCase()
 for(const b of document.querySelectorAll('#quick button'))b.setAttribute('aria-pressed',b.dataset.set===dataset.value)
 shown=observations.filter(r=>{
  if(dataset.value&&dataset.value!==r[0])return false
  const motion=r[2].startsWith('Motion ')
  if(!lev&&motion&&['game','candidate','mainland','inland'].includes(dataset.value))return false
  if(lev&&!r[2].toLowerCase().startsWith(lev))return false
  if(txt&&!(r[1]+' '+r[12]+' '+names[r[0]]).toLowerCase().includes(txt))return false
  return !mode||({same:r[4],exact:r[4]+r[5],partial:r[6]+r[7],parallel:r[8]+r[9],zero:r[10],color:r[11]})[mode]
 }).sort((a,b)=>b[11]-a[11]||b[4]-a[4]||b[5]-a[5]||b[6]-a[6])
 page=0;render()
}
function render(){
 const pages=Math.ceil(shown.length/size)
 tbody.replaceChildren()
 const begin=page*size
 for(const entry of shown.slice(begin,begin+size)){
  for(const r of ($('paired').checked?[entry,partner(entry)].filter(Boolean):[entry])){
  const hint=names[r[0]]+'　'+r[12]+(r[13]!==''&&r[13]!=null?'　v'+r[13]:'')+(r[14]!==''&&r[14]!=null?'　t '+Number(r[14]).toFixed(2):'')
  line(tbody,[r[1],r[2],...r.slice(3,11),['game','candidate'].includes(r[0])&&!r[2].startsWith('Motion ')?r[11]:'—'],hint,'record')
  if(r!==entry)tbody.lastElementChild.className='alt'
  }
 }
 $('count').textContent=shown.length?'符合条件的记录共 '+fmt(shown.length)+' 条。游戏与长风原默认统计静态层级，选择 Motion 可查看动作采样。':'没有符合条件的记录，试试其他筛选。'
 $('export').disabled=shown.length===0; if($('paired').checked&&shown.length)$('count').textContent+=' 紫色行列出对应模型的另一份数据。';
 $('position').textContent=(pages?page+1:0)+' / '+pages
 $('previous').disabled=!page;$('next').disabled=page+1>=pages
}
$('previous').onclick=()=>{page--;render()};$('next').onclick=()=>{page++;render()}
$('export').onclick=()=>{
 const rows=[['dataset','asset','level','triangles','same','opposite','partialSame','partialOpposite','closeSame','closeOpposite','zero','colourDifference','source','variant','seconds'],...shown.flatMap(r=>$('paired').checked?[r,partner(r)].filter(Boolean):[r])]
 const field=x=>{let v=String(x??'');if(/^[=+@-]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'}
 const u=URL.createObjectURL(new Blob(['\uFEFF',rows.map(r=>r.map(field).join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'}))
 const a=document.createElement('a');a.href=u;a.download='Bellwater-'+(dataset.value||'all')+'-review.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)
}
$('paired').onchange=render
function select(k){dataset.value=k;$('paired').checked=false;lod.value='';term.value='';flag.value='';update()}
for(const b of document.querySelectorAll('#quick button'))b.onclick=()=>select(b.dataset.set)
$('reset').onclick=()=>select('game')
for(const control of [dataset,lod,flag,term])control.oninput=update
for(let [key,title,before,after]of views){
 const b=document.createElement('button');b.type='button';b.textContent=title
 b.onclick=()=>{
  $('large').href=$('chosen').src='Evidence/Draw-order/'+key+'.jpg'
  $('chosen').alt=title+'的原始和修正绘制顺序差异'
  $('caption').textContent=title+'　四个视角合计从 '+fmt(before)+' 减至 '+fmt(after)+' 个变化像素。图中展示第一个视角。'
  for(const node of $('photos').children)node.setAttribute('aria-pressed',node===b)
 }
 $('photos').append(b)
}
$('photos').firstElementChild.click()
select('game')
