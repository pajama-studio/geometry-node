from report import *
def screen(r,source='top'):
 a=np.loadtxt(W/source/(r['id']+'.csv'),delimiter=',').astype(int)
 q=a[(a[:,1]>=0)&(a[:,1]<4)]
 v=q[(q[:,1]==0)|(q[:,1]==2)]
 t=q[(q[:,1]==1)|(q[:,1]==3)]
 return [r['aliases'][0],r['level'],*q[:,4:].sum(0).tolist(),int(v[:,5].sum()),int(t[:,5].sum()),int(a[a[:,1]<0,4].sum())]
if __name__=='__main__':
 rows=[r for r in data('game') if not r['level'].startswith('Motion')]
 for tag in ['top','depth']:
  ans=[screen(r,tag)for r in rows]
  print(tag,'n',len(ans),'rgb issue',sum(bool(m[3])for m in ans),sum(m[6]>0 for m in ans))
  for r in sorted(ans,key=lambda x:-x[6])[:12 if tag=='top' else 2]:print(*r)
