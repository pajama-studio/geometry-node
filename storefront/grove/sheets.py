from binary import *
from collections import Counter
def check(k,level):
 st,doc=decode(destination(k,level));rec=json.loads(track(k).read_text())
 pts=st['POSITION'][st['INDICES']].astype('f8')
 n=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
 groups=rec['lower'][level] if level<2 else [[key,t,j,f,c]for key,t,i,n1,j,f,c in rec['pieces']]
 bind=np.repeat(np.arange(len(groups)),[p[3] for p in groups])
 avg=np.zeros((len(groups),3));np.add.at(avg,bind,n)
 back=np.where((avg[bind]*n).sum(1)<0)[0]
 out=Counter()
 for p in set(bind[back]):
  name,l,j,f,c=groups[p]
  if not c:out[(name,(rec['marks'][p] or [''])[0],level)]+=1
 return out
if __name__=='__main__':
 c=Counter()
 for k in range(1,101):
  for t in range(3):c+=check(k,t)
 print(c)
