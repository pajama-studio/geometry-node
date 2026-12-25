from pathlib import Path
import itertools, csv, json, collections, numpy as np, os,sys
W=Path(os.environ.get('W','build'))
QA=Path(os.environ.get('QA','build/audit'))
def data(tag):
 for row in (W/(tag+'.jsonl')).read_text().splitlines():
  x=json.loads(row);p=W/'results'/(x['id']+'.counts')
  if p.exists():
   counts=np.array([float(v) for v in p.read_text().strip().split(',')])
   x.update(tot=counts[3:].reshape(6,4),zero=int(counts[1]),tiny=int(counts[2]))
  yield x
def result(e):return W/'results'/(e['id']+'.csv')
def hits(e):
 with result(e).open() as f:
  for line in f:
   v=line.rstrip().split(',')
   yield dict(kind=int(v[0]),i=int(v[1]),j=int(v[2]),a=int(v[3]),b=int(v[4]),area=float(v[5]),gap=float(v[6]),center=list(map(float,v[7:10])),normal=list(map(float,v[10:13])),exterior=int(v[13]),ray=list(map(float,v[14:17])))
def table(tag):
 rows=[e for e in data(tag) if 'tot' in e]
 if not rows:return
 c=collections.Counter()
 print(tag,len(rows),'tri',sum(r['faces'] for r in rows),'degenerate',sum(r['zero'] for r in rows))
 for l in sorted(set(d['level'] for d in rows))[:10]:
  grp=[e for e in rows if e['level']==l]
  r=np.array([e['tot'] for e in grp])
  print(l,len(grp),'pairs',r[:,:,0].sum(0).astype(int).tolist(),'same exterior',r[:,0:4:2,2].sum(0).astype(int).tolist(),'files',((r[:,0:4:2,2]).sum(1)>0).sum(),'area',round(r[:,0:4:2,3].sum(),3))
 if tag=='grove':
  for e in rows:
   if e['tot'][:4,0].sum()>0:print(e['level'],e['aliases'][0],e['tot'][:4,0].tolist());c[e['level']]+=1
   if sum(c.values())>=12:break
if __name__=='__main__':
 for t in sys.argv[1:]:table(t)
