"""Remove hidden layers by partitioning coincident faces on their original integer lattice.
Only operate on static surfaces with matching flex and no transmission in the packed format.
Do not move existing vertices. Reject a cut unless both area and coverage are conserved.
"""
from report import *
sys.path.insert(0,str(W/'vendor'))
import shapely as sp
D=W/'cuts'
class Cell:
 def __init__(s,t,ids,plane,index,data):
  s.ix=t;s.face=ids;s.axis=plane;s.project=[(plane+1)%3,(plane+2)%3]
  s.rank=max(ids);s.pts=s.coords(index,data)
  if len(ids)==1:s.full=sp.polygons(s.pts)
  else:
   triangles=sp.polygons(np.array(s.pts).reshape(-1,3,2))
   s.full=sp.union_all(triangles).simplify(0)
   if abs(s.full.area-sp.area(triangles).sum())>1e-5:s.full=None
  s.cover=set()
 def coords(s,idx,pos):
  pts=[pos[v,s.project] for i in s.face for v in idx[i]]
  return pts
def run(r):
 base=D/r['id']
 dest=base.with_suffix('.json')
 if dest.exists():dest.unlink()
 if not r['tot'][2:4,0].sum():return
 ix=np.fromfile(base.with_suffix('.refs'),dtype='<u4').reshape(-1,3)
 v=np.fromfile(base.with_suffix('.ints'),dtype='u1').reshape(-1,16)
 p=v[:,:6].copy().view('<u2').astype('i4').reshape(-1,3)
 flat=p[ix]
 low=flat.min(1);high=flat.max(1)
 axis=high==low;stationary=(v[ix,15]&127).max(1)==0
 ok=stationary&(axis.sum(1)==1)
 planes=axis.argmax(1)
 pairs=[];seen=set()
 for h in hits(r):
  if h['kind']>3:continue
  i,j=h['i'],h['j']
  if not ok[i] or not ok[j] or planes[i]!=planes[j] or low[i,planes[i]]!=low[j,planes[j]]:continue
  pairs.append((i,j));seen.update((i,j))
 if not seen:return
 # Index adjacency captures every triangle in a planar, same-pigment panel.
 # Reject angled edges, material boundaries, nonmanifold edges and opposite winding.
 rowid=np.flatnonzero(ok)
 u=ix[rowid].astype('i8');a=u.ravel();b=np.roll(u,-1,axis=1).ravel()
 keys=(np.minimum(a,b)<<32)+np.maximum(a,b)
 order=np.argsort(keys);ks=keys[order]
 matches=np.flatnonzero(ks[:-1]==ks[1:])
 e=order[matches];f=order[matches+1]
 aa=rowid[e//3];bb=rowid[f//3]
 # Store a face-oriented graph. Only transitive neighbours in one plane may merge.
 fixed=v[ix[rowid],15];rgb=v[ix[rowid],8:11]
 constant=(np.ptp(fixed,axis=1)==0)&(np.ptp(rgb,axis=1).max(1)<=4)
 select=constant[e//3]&constant[f//3]&(planes[aa]==planes[bb])&(a[e]==b[f])&(v[ix[aa,0],7]==v[ix[bb,0],7])
 graph=collections.defaultdict(list)
 for j,k in zip(aa[select].tolist(),bb[select].tolist()):
  graph[j].append(k);graph[k].append(j)
 cells={}
 def cell(i):
  if i in cells:return cells[i]
  group={i}
  todo=[i]
  while todo:
   for j in graph[todo.pop()]:
    if j not in group and j not in cells:
     group.add(j);todo.append(j)
  group=sorted(group)
  u=Cell(i,group,int(planes[i]),ix,p)
  if u.full is None or not u.full.is_valid:
   group=[i];u=Cell(i,group,int(planes[i]),ix,p)
  for j in group:cells[j]=u
  return u
 for i,j in pairs:
  a=cell(i);b=cell(j)
  if a is b:raise RuntimeError('Non-partition in rectangle')
  if os.getenv('LAYER')=='area':
   if (a.full.area,a.rank)>(b.full.area,b.rank):a,b=b,a
  elif os.getenv('LAYER')=='first':
   if a.rank<b.rank:a,b=b,a
  elif a.rank>b.rank:a,b=b,a
  a.cover.add(b)
 # Reuse original vertices in their own layer. New points on a cut edge use its source triangle.
 repl={};vertices=[];proof=0.;kinds=collections.Counter()
 marked=None
 if os.getenv('INSET')=='marked':
  marked=set()
  for key in ['top','depth']:
   probe=np.loadtxt(W/key/(r['id']+'.csv'),delimiter=',',ndmin=2)
   a=probe[(probe[:,1]>=0)&(probe[:,1]<4)&(probe[:,5:].sum(1)>0)]
   marked.update(int(k)for k in a[:,2:4].flatten())
 def patch(c):
  nonlocal proof
  blockers=[b.full for b in sorted(c.cover,key=lambda u:u.rank)]
  shield=sp.union_all(blockers) if len(blockers)>1 else blockers[0]
  new=c.full.difference(shield).simplify(0)
  if new.area>=c.full.area-1e-6: return
  if os.getenv('INSET')and new.area>0:
   coords=sp.get_coordinates(new)
   if np.max(np.abs(coords-np.rint(coords)))>1e-6:
    if marked is not None and not marked.intersection(c.face):return
    overlap=c.full.intersection(shield)
    if overlap.area<900:return
    # A tilted contact can hit a fractional sample on the 16-bit coordinate grid.
    # Cut the largest strictly enclosed polygon, preserving a fine margin.
    # It is forbidden to cut beyond either contributor.
    guard=sp.set_precision(overlap.buffer(-.79,join_style='mitre'),1)
    guard=sp.set_precision(guard,0)
    if guard.is_empty or guard.area<.75*overlap.area or (not c.full.covers(guard)) or (not shield.covers(guard)):return
    new=c.full.difference(guard).simplify(0)
    if abs(c.full.area-new.area-guard.area)>1.e-6:raise RuntimeError('grid cut not interior')
    kinds['margin']+=1
  made=[]
  if new.area>1e-6:
   pieces=sp.get_parts(sp.constrained_delaunay_triangles(new))
   if len(pieces)>96:kinds['complex']+=1;return
   for q in pieces:
    if not q.area:continue
    tri=sp.get_coordinates(q)[:3]
    if np.max(np.abs(tri-np.rint(tri)))>1e-6:kinds['noninteger']+=1;return
    made.append(np.rint(tri).astype('i4'))
   if not made:return
   newpieces=sp.polygons(np.array(made))
   merged=sp.union_all(newpieces)
   if abs(sum(x.area for x in newpieces)-merged.area)>1e-5:raise RuntimeError('overlap in new triangulation')
   proof+=merged.symmetric_difference(new).area
   if proof>1e-5:raise RuntimeError('coverage not conserved')
  # Only publish vertices if the complete patch has passed.
  mapping={tuple(p[i,c.project]):int(i) for f in c.face for i in ix[f]}
  def get(q):
   kk=tuple(q)
   if kk in mapping:return mapping[kk]
   for t in c.face:
    a,b,z=p[ix[t]][:,c.project].astype('f8')
    s=np.linalg.solve(np.stack([b-a,z-a],axis=-1),q-a)
    bary=[1.-s[0]-s[1],s[0],s[1]]
    if min(bary)<-1e-8:continue
    if len(set(v[ix[t],15]))!=1:raise RuntimeError('mixture of material flags')
    pos=p[ix[t][0]].copy();pos[c.project]=q
    vertices.append((int(t),pos.tolist(),bary));mapping[kk]=-len(vertices)
    return -len(vertices)
   raise RuntimeError('uncovered cut point')
  def winding(tri):
   a,b,q=tri.astype('i8')
   return (b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0])
  orient=winding(p[ix[c.ix]][:,c.project])>0
  order=[]
  for q in made:
   if (winding(q)>0)!=orient:q=q[::-1]
   if winding(q)==0:raise RuntimeError('flat triangle')
   order.extend(get(pt)for pt in q)
  for j in c.face:repl[int(j)]=[]
  repl[int(c.rank)]=order
  kinds['split' if len(made) else 'buried']+=1
 for a in sorted(set(cells.values()),key=lambda k:k.rank):
  if a.cover:patch(a)
 if repl:dest.write_text(json.dumps(dict(replace=repl,vertices=vertices,deltaArea=proof)))
 return kinds
if __name__=='__main__':
 stats=collections.Counter();streams=0
 for row in data('restore'):
  if row['level'] not in ('Near','Far','Shared'):continue
  if len(sys.argv)>1 and row['aliases'][0] not in sys.argv[1:]:continue
  a=run(row)
  if a: stats.update(a);streams+=1
 print(streams,stats)
