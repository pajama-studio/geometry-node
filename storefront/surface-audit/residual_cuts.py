from report import *
for s in sys.argv[1:]:
 for e in data(s):
  if e['level'].startswith('Motion')or e['level']=='Native':continue
  f=W/'top'/(e['id']+'.csv')
  z=np.loadtxt(f,delimiter=',').astype('i4')
  x=z[(z[:,1]==2)&(z[:,5]>0)];n=x[:,5].sum()
  if n<150:continue
  e0=next(row for row in data('restore')if row['source']==e['source'] and row['level']==e['level'])
  c=W/'cuts'/e0['id']
  ids=np.fromfile(c.with_suffix('.refs'),dtype='u4').reshape(-1,3)
  tx=json.load(open(c.with_suffix('.json')))['replace']
  rev=np.array([i for i in range(len(ids)) for _ in range(len(tx[str(i)])//3 if str(i) in tx else 1)])
  assert len(rev)==e['faces']
  pts=np.fromfile(c.with_suffix('.ints'),dtype='u1').reshape(-1,16)[:,:6].copy().view('<u2').reshape(-1,3)[ids]
  i,j=rev[x[x[:,5].argmax(),2:4]]
  print(e['aliases'][0],e['level'],n,i,j,('clipped' if str(i) in tx or str(j) in tx else ''),end=' | ')
  for m in [i,j]:
   a=pts[m][:,np.ptp(pts[m],0)>0].astype('i4')
   print(a.tolist(),end=' ')
  print()
