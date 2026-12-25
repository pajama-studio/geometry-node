from priority import *
import shutil, hashlib
def ranked():
 choices=['restore','planar-a','planar-b','planar-c','planar-d']
 for suf in 'efg':
  if (W/('planar-'+suf+'.jsonl')).exists():choices+=['planar-'+suf]
 groups=collections.defaultdict(dict);raw={};invalid=set()
 for tag in choices:
  for e in data(tag):
   if e['level'].startswith('Motion')or e['level']=='Native':continue
   row=groups[e['source']].setdefault(tag,dict(faces=0,color=0,normal=0,finish=0,bottom=0,areas=0.,pairs=0,hash=e['sha256'],same=0))
   assert row['hash']==e['sha256']
   if e['id']not in raw:raw[e['id']]=[screen(e),screen(e,'depth')]
   a,b=raw[e['id']]
   row['color']+=a[3];row['normal']+=a[5];row['finish']+=a[4];row['bottom']+=b[3]
   row['faces']+=e['faces'];row['areas']+=float(e['tot'][2:4,1].sum());row['pairs']+=int(e['tot'][2:4,0].sum())
   row['same']+=int(e['tot'][2,0]);row['coincident']=row.get('coincident',0.)+float(e['tot'][2,1])
   if e['zero'] or (e['tot'][:2,0]!=0).any():invalid.add((e['source'],tag))
 for source,tag in sorted(invalid):groups[source].pop(tag)
 def score(q):
  d=q[1]
  return (d['color'], d['finish']+d['normal'],d['bottom'],d['coincident']*500+d['areas']*45+d['same']+.10*d['pairs']+.05*d['faces'],d['faces'])
 best={f:min(v.items(),key=score) for f,v in groups.items()}
 print('Variants',collections.Counter(x[0]for x in best.values()))
 print('Selected', {k:sum(q[1][k]for q in best.values())for k in ('faces','color','normal','bottom','same','pairs')})
 print('worst',sorted([(q[1]['color'],n) for n,q in best.items()],reverse=True)[:6])
 (W/'compare-options.json').write_text(json.dumps(groups))
 (W/'selected.json').write_text(json.dumps(best,indent=1))
 return best
def install(what):
 meta={};hist=[];out=W/'selection';ori=json.load(open(Path(os.environ['MW'])/'web/library.json'))['registry']
 (out/'scene').mkdir(parents=True,exist_ok=True)
 assert not list((out/'scene').glob('*')),'non-empty selection'
 byfile={e['source']:e for e in data('game')}
 for source,e in byfile.items():
  mode,stats=what.get(source,('restore',None))
  folder=W/('reinstate'if mode=='restore' else mode)
  file=folder/source
  if not file.exists():continue
  row=next(p for p in json.load(open(folder/'packet-checks.json')) if p['source']==source)
  assert row['sha256']==e['sha256'] and (row['afterSHA256']==stats['hash']if stats else True)
  patch=json.load(open(folder/'registry-changes.json'))
  originals=Path(os.environ['MW'])/'web/public'/source
  assert hashlib.sha256(file.read_bytes()).hexdigest()==row['afterSHA256']
  assert hashlib.sha256(originals.read_bytes()).hexdigest()==row['sha256']
  for a in row['aliases']:
   assert patch[a]['file']==ori[a]['file']and ('native'in ori[a])==('native'in patch[a])
   meta[a]=patch[a]
  hist.append(dict(**row,choice=mode))
  shutil.copyfile(file,out/source)
 for f,o in [('packet-checks.json',hist),('registry-changes.json',meta)]:
  (out/f).write_text(json.dumps(o,indent=1)+'\n')
 print('Files and names',len(hist),len(meta))
if __name__=='__main__':
 d=ranked()
 if 'stage'in sys.argv:install(d)
