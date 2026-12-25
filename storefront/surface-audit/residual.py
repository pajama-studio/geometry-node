from priority import *
for s in sys.argv[1:]:
 c=collections.Counter()
 for e in data(s):
  if e['level'].startswith('Motion'):continue
  a=(W/'top'/(e['id']+'.csv'))
  if not a.exists()or a.stat().st_size<90:continue
  m=np.loadtxt(a,delimiter=',').astype(int)
  for q in m[(m[:,1]>=0)&(m[:,1]<4)&(m[:,5]>0)]:
   c[e['aliases'][0],e['level'],int(q[1])]+=int(q[5])
 print(s,len(c),sum(c.values()),str(c.most_common(8))[:342])
