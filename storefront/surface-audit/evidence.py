"""Export model-level figures, winding-aware independent repeats and placement tests."""
from priority import *
import hashlib,shutil
from datetime import datetime,timezone
D=QA/'Evidence'
B=D/'Breakdown'
B.mkdir(parents=True,exist_ok=True)
def js(p):return json.loads(p.read_text())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sheet(p,rows):
 with p.open('w',newline='')as f:
  fields=list(dict.fromkeys(a for r in rows for a in r))
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def kinds(level):return 'Motion'if level.startswith('Motion')else ('Garden' if level.startswith('Garden') else level)
def gather():
 sets='game candidate ancillary extras mainland inland assets gallery sign static live-trees live-motion grove field field-motion native-trees pool'.split()
 exact={r[0]:[int(x)for x in r[1:]]for r in csv.reader((W/'exact-final.csv').open())}
 groups={};allrows=[];baseNames=['full_same','full_opposite','partial_same','partial_opposite','close_same','close_opposite']
 for tag in sets:
  group=[]
  for e in data(tag):
   assert 'tot'in e and 'zero'in e and e['id']in exact
   n,a,b,d=exact[e['id']]
   assert n==e['faces']
   name=' | '.join(e['aliases']) or Path(e['source']).name
   counts=e['tot'][:,0].astype(int)
   entry=dict(dataset=tag,level=e['level'],asset=name,triangles=n,**dict(zip(baseNames,counts.tolist())),zero_area=e['zero'],bit_identical_same=a,bit_identical_opposite=b,duplicate_vertex_faces=d,
    visible_same=int(e['tot'][0,2]),visible_partial=int(e['tot'][2,2]),visible_close=int(e['tot'][4,2]),
    full_same_m2=float(e['tot'][0,1]),partial_same_m2=float(e['tot'][2,1]),close_same_m2=float(e['tot'][4,1]),tiny_fragments=e['tiny'],source=e['source'],record=e['id'],source_sha256=e.get('sha256',''),origin=e.get('origin')or'',variant=e.get('variant',''),province=e.get('province',''),seconds=e.get('phase',''),range=e.get('range',''))
   if tag in ['game','candidate']and not e['level'].startswith('Motion'):
    metrics=screen(e)
    entry.update(tied_samples=metrics[2],colour_difference=metrics[3],surface_difference=metrics[4],normal_difference=metrics[5],covered_pixels=metrics[8],bottom_colour_difference=screen(e,'depth')[3])
   group.append(entry)
  groups[tag]=group;allrows.extend(group)
 assert set(exact)==set(r['record']for r in allrows)
 cols=baseNames+['triangles','zero_area','bit_identical_same','bit_identical_opposite','duplicate_vertex_faces','visible_same','visible_partial','visible_close','full_same_m2','partial_same_m2','close_same_m2','tied_samples','colour_difference','surface_difference','normal_difference','covered_pixels','bottom_colour_difference']
 def summary(tag,lab,rows):
  d=dict(scope=tag,level=lab,entries=len(rows),affected_full_same=sum(r['full_same']>0 for r in rows),affected_full_opposite=sum(r['full_opposite']>0 for r in rows),affected_partial_same=sum(r['partial_same']>0 for r in rows),affected_close_same=sum(r['close_same']>0 for r in rows))
  for k in cols:d[k]=round(sum(v.get(k,0)for v in rows),6)
  return d
 aggregate=[];sums={}
 for tag,rows in groups.items():
  base=[r for r in rows if not r['level'].startswith('Motion')]
  primary=summary(tag,'main',base);sums[tag]=primary;aggregate.append(primary)
  for l in sorted(set(kinds(v['level'])for v in rows)):
   items=[v for v in rows if kinds(v['level'])==l]
   if len(items)!=len(rows):aggregate.append(summary(tag,l,items))
 sheet(B/'All-tests.csv',allrows);sheet(B/'Counts.csv',aggregate);sheet(B/'Source-GLB.csv',groups['assets'])
 sheet(B/'Grove.csv',[r for r in allrows if r['dataset'] in ['grove','field','field-motion','native-trees','pool']])
 modelmap={}
 for tag in ['game','candidate']:
  modelmap[tag]={(r['source'],r['level']):r for r in groups[tag] if not r['level'].startswith('Motion')}
 pairs=[];labels=[];lookup={}
 for key,e in modelmap['game'].items():
  f=modelmap['candidate'][key]
  assert f['asset']==e['asset']
  table=dict(asset=e['asset'],level=e['level'],packet=e['source'],origin=e['origin'],replacement=e['source_sha256']!=f['source_sha256'])
  for col in ['triangles',*baseNames,'zero_area','tied_samples','colour_difference','surface_difference','normal_difference','covered_pixels','bottom_colour_difference','source_sha256']:
   table['before_'+col]=e[col];table['after_'+col]=f[col]
  pairs.append(table)
  for a in e['asset'].split(' | '):labels.append(dict(alias=a,**table))
 pairs.sort(key=lambda q:-q['before_colour_difference']);sheet(B/'Game-by-level.csv',pairs)
 sheet(B/'Every-alias.csv',sorted(labels,key=lambda q:(q['alias'],q['level'])))
 assert len(set(r['alias'] for r in labels if r['packet'].startswith('scene/')))==295
 sheet(B/'Remaining.csv',sorted([r for r in pairs if any(r['after_'+k]for k in baseNames)],key=lambda x:(-x['after_colour_difference'],-x['after_surface_difference'],-x['after_normal_difference'])))
 for row in js(QA/'Candidates/Comparison.json')+js(W/'legacy-masks.json'):
  lookup[row['before']]=row['after']
 assert len(lookup)==51
 sources={r['source']:r for r in groups['assets']}
 fixes={r['source']:r for g in ['gallery','sign','static']for r in groups[g]}
 assert set(lookup)=={r['source']for r in groups['assets']if r['full_same']}
 links=[]
 for a,b in sorted(lookup.items()):
  e=sources[a];f=fixes[b];assert f['full_same']==0
  links.append(dict(source=a,revision=b,original_hash=e['source_sha256'],revised_hash=f['source_sha256'],before_same=e['full_same'],after_same=f['full_same'],removed=e['triangles']-f['triangles'],remaining_opposite=f['full_opposite'],remaining_partial_same=f['partial_same'],remaining_close_same=f['close_same']))
 sheet(B/'Static-repairs.csv',links)
 masks=[js(W/(lab+'-candidate-masks.json'))for lab in ('game','restore')]
 silhouette=js(W/'retention.json');draw=js(D/'Draw-order/WebGL.json')
 routing={lab:js(W/('checked-'+lab+'.json'))for lab in ['buildings','legacy','study','game-ready','repair','replacement']}
 geo={i:{k:x[k]for k in ['summary','counts']}for i,x in [(i,js(W/(i+'.json')))for i in ('latest','after-mainland')]}
 runs={n:js(W/('switches-'+n+'.json'))for n in ('current','candidate','field')}
 for r in runs.values():assert all(x['maxObjectsPerPlacement']==1 for x in r['tested'])
 inputs=js(W/'latest-source.json')
 status={k:sha(Path(os.environ['MW'])/k)==v for k,v in inputs['sha256'].items()}
 old={r['source']:r for r in groups['game']}
 status['packets']=all(sha(Path(os.environ['MW'])/'web/public'/q)==e['source_sha256'] for q,e in old.items())
 windows=[[row['different'] for row in m] for m in masks]
 combined=dict(snapshot=inputs['time'],compiled=datetime.now(timezone.utc).isoformat(),inputMatch=status,uniqueMeshes=len(exact),observations=len(allrows),gameKeys=len(set(r['alias']for r in labels)),totals=sums,layouts=geo,contacts=routing,cuts=[dict(meshes=len(q),views=len(q)*8,diffPixels=sum(q),changed=sum(n>0 for n in q))for q in windows],sourceExamples={'models':len(lookup),'unchangedViews':len(lookup)*8,'removedFaces':sum(x['removed']for x in links)},lodAgreement={k:float(np.mean([r[k]for r in silhouette]))for k in ['raw','new']},drawOrder={m:sum(v['different']for r in draw if r['mode']==m for v in r['views'])for m in ('original','candidate')},switches={k:{s:b[s]for s in ('placements','frames','downloads')}for k,b in runs.items()})
 save(D/'Results.json',combined)
 for n in ['exact-final.csv','latest-source.json','switches-current.json','switches-candidate.json','switches-field.json','game-candidate-masks.json','restore-candidate-masks.json','retention.json','legacy-masks.json','static-validate.json','checked-buildings.csv','checked-repair.csv']:
  shutil.copyfile(W/n,B/n)
 for key in ['current-ground','proposed-ground']:
  x=np.loadtxt(W/('cross-'+key+'.stats'),delimiter=',');assert len(x)==969
  save(B/(key+'.json'),dict(cases=len(x),pairs=x[:,5::4].sum(0).astype(int).tolist()))
 print('Snapshots',status)
 print('Source',combined['sourceExamples'],'records',len(allrows),'separate meshes',len(exact))
 print('Ties', [(g,sums[g]['colour_difference'],sums[g]['covered_pixels'],sums[g]['surface_difference'],sums[g]['normal_difference'],sums[g]['bottom_colour_difference'])for g in ['game','candidate']])
 print('Game',combined['switches'])
 print('Mainland',[(g,sums[g]['full_same'],sums[g]['full_opposite'])for g in ['mainland','inland']])
 fields=['dataset','asset','level','triangles',*baseNames,'zero_area','colour_difference','source','variant','seconds']
 subset=[[r.get(k,0)for k in fields]for r in allrows]
 (D/'data.js').write_text('const observations='+json.dumps(subset,ensure_ascii=False,separators=(',',':'))+';\n')
if __name__=='__main__':gather()
