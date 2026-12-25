from pathlib import Path
p=Path('review.html');s=p.read_text()
s=s.replace('哪些面在打架<span class="dot">？','建筑与树木重面检查<span class="dot">。').replace('右侧斜线是穿过车站的铁轨。','图中斜线是穿过车站的铁轨。').replace('还剩哪些风险<span class="dot">。','尚存的风险<span class="dot">。')
s=s.replace('207 个游戏文件对应 232 个资源名。','207 个游戏文件对应 232 个资源名。已验证 714 次后台传输。').replace('原件、背面接触及可独立拆用的实体依然保留。','另有四份旅店修正版消除了因坐标精度导致的退化面。背面接触和独立实体保留。')
s=s.replace('<option value="Motion">Motion</option>','<option value="Motion">Motion</option><option>Source</option><option>Test</option><option>Repaired</option><option>Generated</option><option>Garden</option><option>Library</option><option>Rest</option>')
s=s.replace('<button data-set="assets">素材库</button>', '<button data-set="field">游戏树木</button><button data-set="field-motion">风动树木</button><button data-set="assets">素材库</button>')
s=s.replace('<a href="Evidence/Results.json">实测数据</a>','<a href="Evidence/Station/Far.jpg">车站远景</a><a href="Evidence/Breakdown/Quayside-precision.json">旅店黄铜件</a><a href="Evidence/Breakdown/Worker-transport.json">解码实测</a><a href="Evidence/Results.json">实测数据</a><a href="Game-overlay.zip" download>游戏集成候选包 ↓</a><a href="Source/README.md">GLB 检查脚本</a>')
s=s.replace('<button id="reset">重置</button></div>', '<button id="reset">重置</button></div>\n<div class="filterline"><label><input id="paired" type="checkbox"> 同行对照原件和修正数据</label><button id="export">导出筛选结果 ↓</button></div>')
s=s.replace('<div class="call"><a class="primary"', '<div class="call"><a class="primary"')
s=s.replace('class="wrap" tabindex="0" aria-label="逐条模型数据"','class="wrap" tabindex="0" aria-label="逐条模型数据，可横向滚动"')
s=s.replace('</style>', '''.filterline{display:flex;gap:12px;align-items:center;flex-wrap:wrap;justify-content:space-between;margin:16px 0}
.filterline label{display:flex;gap:8px;align-items:center;font-size:15px}.filterline input{width:19px;min-width:0;height:19px;accent-color:#6f3db4;padding:0;margin:0}
tr.alt td{background:#eee7fa}tr.alt td:first-child{box-shadow:inset 4px 0 0 #6f3db4}
.wrap td:first-child small{white-space:normal;overflow-wrap:anywhere;line-height:1.3}td:first-child{font-variant-numeric:tabular-nums}
:focus-visible{outline:3px solid #6f3db4;outline-offset:3px}.links a{overflow-wrap:anywhere} #results code{font-size:13px}
@media(max-width:460px){.stats strong,.stats strong em{font-size:clamp(18px,5.45vw,24px)}.stats strong{overflow-wrap:normal}.call{flex-wrap:wrap}nav{flex-wrap:wrap}h1{line-height:1.18}#query{max-width:100%}}
</style>''')
p.write_text(s)
p=Path('inspect.js');s=p.read_text()
s=s.replace('function update(){','''const pairs={game:'candidate',candidate:'game',mainland:'inland',inland:'mainland',ancillary:'extras',extras:'ancillary'}
const rowId=(r,k=r[0])=>[k,r[1],r[2],r[14]].join('\\t')
const byKey=new Map(observations.filter(r=>pairs[r[0]]).map(r=>[rowId(r),r]))
function partner(r){return byKey.get(rowId(r,pairs[r[0]]))}
function update(){
 $('paired').disabled=!pairs[dataset.value]
 if($('paired').disabled)$('paired').checked=false
 $('paired').parentElement.hidden=$('paired').disabled
''')
s=s.replace(' const r=root.insertRow()',' const r=root.insertRow()')
s=s.replace("if(x&&i>=3&&[3,4,9,10].includes(i)","if(x&&i>=3&&[3,4,9,10].includes(i)")
s=s.replace(' for(const r of shown.slice(begin,begin+size)){',''' for(const entry of shown.slice(begin,begin+size)){
  for(const r of ($('paired').checked?[entry,partner(entry)].filter(Boolean):[entry])){''')
s=s.replace("?'　v'+r[13]","?'　v'+r[13]")
s=s.replace("r[13]!==''?","r[13]!==''&&r[13]!=null?").replace("r[14]!==''?","r[14]!==''&&r[14]!=null?")
s=s.replace("hint,'record')\n }","hint,'record')\n  if(r!==entry)tbody.lastElementChild.className='alt'\n  }\n }")
s=s.replace('function select(k){dataset.value=k;',"""$('export').onclick=()=>{
 const rows=[['dataset','asset','level','triangles','same','opposite','partialSame','partialOpposite','closeSame','closeOpposite','zero','colourDifference','source','variant','seconds'],...shown.flatMap(r=>$('paired').checked?[r,partner(r)].filter(Boolean):[r])]
 const field=x=>{let v=String(x??'');if(/^[=+@-]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'}
 const u=URL.createObjectURL(new Blob(['\\uFEFF',rows.map(r=>r.map(field).join(',')).join('\\r\\n')],{type:'text/csv;charset=utf-8'}))
 const a=document.createElement('a');a.href=u;a.download='Bellwater-'+(dataset.value||'all')+'-review.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)
}
$('paired').onchange=render
function select(k){dataset.value=k;$('paired').checked=false;""")
s=s.replace("['game','candidate','mainland','inland','ancillary','extras','assets','live-trees'","['game','candidate','mainland','inland','ancillary','extras','assets','gallery','sign','static','live-trees'")
s=s.replace(" $('position').textContent=", " $('export').disabled=shown.length===0; if($('paired').checked&&shown.length)$('count').textContent+=' 紫色行列出对应模型的另一份数据。';\n $('position').textContent=")
s=s.replace("function select(k){dataset.value=k;$('paired').checked=false;","function select(k){dataset.value=k;$('paired').checked=false;")
p.write_text(s)
