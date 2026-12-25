from priority import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def surfaces(a):
 return np.fromfile(W/'meshes'/(a['id']+'.flat'),dtype='<f4').reshape(-1,10)[:,:9].reshape(-1,3,3)
def clusters(near,far):
 v,w=surfaces(near),surfaces(far)
 pts=np.concatenate([v,w],axis=0).reshape(-1,3)
 pts[pts==0]=0.
 _,r=np.unique(pts.view('V12'),return_inverse=True)
 r=r.reshape(-1,3);num=int(r.max()+1)
 A=coo_matrix((np.ones((len(r)*2,),dtype='i1'),(r[:,[0,1]].ravel(),r[:,[1,2]].ravel())),shape=(num,num))
 length,m=connected_components(A,directed=False)
 labels=m[r[:,0]];return labels[:len(v)],labels[len(v):]
def diagnose(first,second):
 k,l=clusters(first,second)
 v=np.loadtxt(W/'top'/(second['id']+'.csv'),delimiter=',').astype(int)
 v=v[(v[:,1]>=0)&(v[:,1]<4)&(v[:,1]%2==1)]
 q=collections.Counter()
 for r in v:
  for i in set(l[r[2:4]]):q[i]+=float(r[5]+.03125*r[6]+.015625*r[7])
 return k,l,q
if __name__=='__main__':
 rows=[r for r in data('deep') if r['level']=='Far']
 high={r['source']:r for r in data('deep')if r['level']=='Near'}
 for r in sorted(rows,key=lambda x:-screen(x)[7]-.035*screen(x)[4]-.015*screen(x)[5])[:16]:
  first=high[r['source']];a,b,q=diagnose(first,r);v=q.most_common(1)
  u=np.where([x in {k for k,d in q.items()if d>12} for x in np.arange(max(a.max(),b.max())+1)])[0]
  n0=int(np.isin(a,u).sum());n1=int(np.isin(b,u).sum())
  print(r['aliases'][0],len(set(b)),first['faces'],r['faces'],int(sum(q.values())),len(u),n0,n1,n0-n1)
