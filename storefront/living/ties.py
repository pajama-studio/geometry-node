"""Point GLB face collisions back to individual authored solids."""
from anatomy import *
import collections
from functools import lru_cache
@lru_cache(None)
def groups(n,i,l):
 d,index,fn=coords(n);o=fn(i,index[i-1][2],l);s={}
 for k,m in o.layers.items():
  a=collections.defaultdict(list)
  for slot,(v,nv,f,nf)in enumerate(m.atom):
   for idx in range(f,f+nf):
    tag=surface(m.codes[idx])
    if o.lite and tag not in ('Brass','Glass','Water','Light'):tag='Paint'
    a[tag].extend([(k,slot,o.where[k,slot].split(':')[-1],m.codes[idx])]*(len(m.f[idx])-2))
  s[k]=list(a.values())
 if n==6 or (n==10 and o.weights):
  pools=collections.defaultdict(list)
  for k in list(o.nodes)[1:]:
   if k not in o.layers:continue
   m=o.layers[k]
   for slot,(v,nv,f,nf)in enumerate(m.atom):
    for idx in range(f,f+nf):
     tag=surface(m.codes[idx])
     if tag not in (('Glass','Light','Brass')if n==10 else ('Glass','Light')):tag='Paint'
     pools[tag].extend([(k,slot,o.where[k,slot],m.codes[idx])]*(len(m.f[idx])-2))
  return {o.root:list(pools.values())}
 return s
def find(n,d,hide=False,ids=None):
 d=Path(d);s=json.loads((d/'Report.json').read_text());A=collections.Counter();B={};current=None
 for r in s['rows']:
  p=Path(r['file'])
  if not p.name[:3].isdigit():continue
  i=int(p.name[:3]);l=int(p.parent.stem[-1])if p.parent.stem.startswith('LOD')or p.parent.stem.isdigit() else 0
  if ids and i not in ids:continue
  if r['partialSame']+r['closeSame']+r['bitSame']+r['fullSame']+r['fullOpposite']==0:continue
  g=groups(n,i,l);q=json.loads((d/r['objectFile']).read_text());ls=[];serial=collections.Counter()
  for oo in q:
   node=oo['name'].split(' / ')[-1].split('Geometry')[0]
   if node not in g:
    k=oo['name'].split()[0];node=k if k in g else node
   arr=g[node][serial[node]];serial[node]+=1;assert len(arr)==oo['faces'],(node,len(arr),oo)
   ls+=arr
  for row in csv.reader((d/(r['id']+'.csv')).open()):
   if row[0] not in '0124':continue
   a,b=ls[int(row[1])],ls[int(row[2])]
   def label(y):return y[2]+(':'+str(y[1]) if not hide else '')+y[3]
   u,v=sorted([label(a),label(b)])
   k=(i,u,v)
   A[k]+=float(row[5])
   B[k]=[int(r['seconds']or 0),l]+[round(float(v),4) for v in row[7:13]]
 for k,value in sorted(A.items()):print(*k,round(value,6),*B[k])
if __name__=='__main__':find(int(sys.argv[1]),Path('build/tests')/sys.argv[2],True if 'simple' in sys.argv else False)

