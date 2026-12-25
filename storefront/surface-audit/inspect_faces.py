from report import *
for r in data('restore'):
 if r['aliases'][0]!=sys.argv[1] or r['level']!=sys.argv[2]:continue
 d=W/'cuts'/r['id']
 ix=np.fromfile(d.with_suffix('.refs'),'<u4').reshape(-1,3)
 v=np.fromfile(d.with_suffix('.ints'),'u1').reshape(-1,16)
 p=v[:,:6].copy().view('<u2').astype('i4').reshape(-1,3)
 a=np.loadtxt(W/'top'/(r['id']+'.csv'),delimiter=',').astype(int)
 q=a[(a[:,1]>=0)&(a[:,1]<4)];idx=q[q[:,5].argmax(),2:4]
 b=json.load(open(d.with_suffix('.json')))['replace']
 flat=p[ix]
 for i in idx:
  s=flat[i];t=np.all((flat.min(1)==s.min(0))&(flat.max(1)==s.max(0)),1)
  print('requested',i,'found',np.where(t)[0])
  for j in np.flatnonzero(t)[:3]:
   print(j,b.get(str(j)),ix[j],flat[j].tolist(),v[ix[j]][:,6:].tolist())
