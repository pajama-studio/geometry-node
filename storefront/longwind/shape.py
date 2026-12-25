"""Checks convex cap orientation and grounded placement for the catalogue."""
from parts import *
from collections import Counter
def inspect(b):
 bad=Counter()
 for layer,d in b.layers.items():
  for ai,(v0,nv,f0,nf)in enumerate(d.atom):
   for fi in range(f0,f0+nf):
    f=d.f[fi]
    if len(f)<4:continue
    v=[d.v[i]for i in f]
    nn=[cross(sub(q,p),sub(r,q))for p,q,r in zip(v,v[1:]+v[:1],v[2:]+v[:2])]
    avg=tuple(sum(n[t]for n in nn)for t in range(3))
    if min(dot(n,avg)for n in nn)<-1.e-17:
     bad[(b.scopes[b.labels[(layer,ai)]][1:3],d.codes[fi],len(f))]+=1
 if bad:print(b.n,b.lod,dict(bad.most_common(6)))
 if b.info.get('base')in ['ground','hang'] and abs(b.bounds()[0][2])>1e-5:print(b.n,b.lod,'lowest',b.bounds()[0][2])
if __name__=='__main__':
 os.environ['TRACE']='1'
 for n in seq(sys.argv[1:]or['1-100']):
  for l in (0,1,2):inspect(piece(n,l))
