"""Restore whole components where a simplification flattened two sides into one plane."""
from clusters import *
def cost(model,idx,screenFolder='top'):
 v=np.loadtxt(W/screenFolder/(model['id']+'.csv'),delimiter=',').astype(int)
 v=v[(v[:,1]>=0)&(v[:,1]<4)]
 weights=collections.Counter()
 for r in v:
  for c in set(idx[r[2:4]]):
   weights[int(c)]+=float(1.5*r[5]+.065*r[6]+.02*r[7]+.002*r[4])
 return weights
def plan(first,second):
 if min(first['faces'],second['faces'])<=0:return
 a,b=clusters(first,second)
 near=cost(first,a);far=cost(second,b)
 cx=np.bincount(a);cy=np.bincount(b,minlength=len(cx))
 result=[]
 for k,score in far.items():
  if k>=len(cx) or not cx[k]:continue
  delta=score-near[k]
  diff=int(cx[k]-cy[k])
  if delta<2.7 or delta < score*.22 or delta<max(diff,1)*.038:continue
  result.append((k,round(delta,4),diff))
 selection=[];spare=int(len(b)*.62)
 for k,impact,penalty in sorted(result,key=lambda t: -t[1]/max(1,t[2])):
  if penalty>spare:continue
  selection.append(k);spare-=penalty
 if not selection:return
 return dict(file=second['source'].split('/')[-1],key=first['aliases'][0],groups=len(selection),nearCount=len(a),farCount=len(b),add=np.where(np.isin(a,selection))[0].tolist(),omit=np.where(np.isin(b,selection))[0].tolist())
if __name__=='__main__':
 rows=[r for r in data('deep') if r['level']=='Far']
 high={r['source']:r for r in data('deep')if r['level']=='Near'}
 tasks=[]
 for r in rows:
  q=plan(high[r['source']],r)
  if q:tasks.append(q)
 (W/'reinstate.json').write_text(json.dumps(tasks))
 print('Restoring',len(tasks),sum(t['groups']for t in tasks),sum(len(t['add'])-len(t['omit']) for t in tasks))
