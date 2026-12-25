from crown import *
from binary import *
import sys,hashlib
from levels import *
from silhouette import promote
from ridges import sew
from collections import Counter
def seedling(k):
 s=Study(k)
 s.stem()
 if s.palm:
  from fronds import palm
  palm(s)
 else:
  for j in range(s.n):
   f=s.fork(j)
   if s.pine or s.fir or s.weep or s.kind=='scale':
    from fronds import special
    special(s,j,f)
   else:shoots(s,j,f)
 return s
def trim(s):
 if not s.orchard:return
 d=S/'data'/'pruning.json'
 if not d.exists():return
 recipe=json.loads(d.read_text())[str(s.k)]
 owners=sum(s.m.owners,[])
 skip=set(recipe['remove'])
 assert len(owners)==recipe['original_count']
 for parts in [s.m.draw,s.m.layers,s.m.owners]:
  j=0
  for tier in range(3):
   n=len(parts[tier])
   parts[tier]=[x for i,x in enumerate(parts[tier]) if i+j not in skip]
   j+=n
def make(k):
 s=seedling(k);trim(s);sew(s);promote(s)
 streams,cuts,pieces,adjust=s.m.finalize(s.h,s.r*2)
 dataByLOD,rr=levels(streams,pieces,sum(s.m.draw,[]))
 cuts=[];sha=[];sizes=[]
 for t in range(3):
  path=destination(k,t);path.parent.mkdir(parents=True,exist_ok=True)
  st,idx=extract(streams,dataByLOD[t])
  cuts.append((len(idx),len(dataByLOD[t])))
  data=encode(k,t,st,cuts)
  path.write_bytes(data)
  sha.append(hashlib.sha256(data).hexdigest());sizes.append(len(data))
 saved=W/'index'
 saved.mkdir(parents=True,exist_ok=True)
 for j,ix in enumerate(dataByLOD[:2]):(saved/(code(k)+'-'+str(j)+'.idx')).write_bytes(ix.tobytes())
 counts=Counter(e[0] for e in pieces)
 write(track(k),dict(cuts=cuts,pieces=pieces,marks=sum(s.m.draw,[]),lower=rr,adjust=adjust,sha256=sha,byteSizes=sizes,counts=counts,branches=s.forkData))
 print('%-25s'%title(k),'/'.join(str(nf) for _,nf in cuts),'tris',sum(counts[key] for key in ['Leaf','Leaflet','Pinna','Fan leaf','Needle']),'leaves',counts['Petal'],'petals',counts['Fruit'],'fruit',flush=True)
if __name__=='__main__':
 for k in which(sys.argv[1:]):make(k)
