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
  s.full=sp.polygons(s.pts) if len(ids)==1 else sp.multipoints(s.pts).convex_hull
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
 # Adjacent triangles along any common edge may form one projected quad, even on a slope.
 # Only group faces with one shared, oppositely traversed edge. New points interpolate original corner data.
 eligible=np.flatnonzero(ok)
 first,second,third=ix[eligible,0],ix[eligible,1],ix[eligible,2]
 segments=np.column_stack((first,second,third)).astype('u8')
 sig=(np.minimum(segments,np.roll(segments,-1,axis=1))<<32)+np.maximum(segments,np.roll(segments,-1,axis=1))
 lookup=np.argsort(sig.ravel());keys=sig.ravel()[lookup]
 def adjacent(i):
  a,b,c=map(int,ix[i])
  sub=[(min(u,w)<<32)+max(u,w)for u,w in ((a,b),(b,c),(c,a))]
  mates=[]
  for e in sub:
   f,g=keys.searchsorted(e),keys.searchsorted(e,side='right')
   for cell in lookup[f:g]:mates.append(int(eligible[cell//3]))
  return sorted(set(mates)-{i},key=lambda j:(abs(i-j),j))
 cells={}
 def cell(i):
  if i in cells:return cells[i]
  group=[i]
  axis=int(planes[i]);U=(axis+1)%3;V=(axis+2)%3
  def area(m,n,t):return int(p[n,U]-p[m,U])*int(p[t,V]-p[m,V])-int(p[n,V]-p[m,V])*int(p[t,U]-p[m,U])
  opts=[]
  for j in adjacent(i):
   if j in cells or planes[j]!=axis:continue
   common=set(ix[i])&set(ix[j])
   if len(common)!=2:continue
   a,b=common
   c=next(iter(set(ix[i])-common));e=next(iter(set(ix[j])-common))
   if area(a,b,c)*area(a,b,e)>=0 or area(c,e,a)*area(c,e,b)>=0:continue
   if np.ptp(v[[a,b,c,e],15])>0 or np.max(np.ptp(v[[a,b,c,e],8:11],0))>12:continue
   # Prefer central diagonals and original edge pairing over a neighbouring strip.
   flags=(v[[a,b,c,e],7]==v[a,7]).all()
   if not flags:continue
   diff=(p[a]+p[b]-p[c]-p[e]).astype('f8')
   opts.append([diff@diff,abs(i-j),j])
  if opts:group.append(min(opts)[2])
  u=Cell(i,group,axis,ix,p)
  for j in group:cells[j]=u
  return u
 for i,j in pairs:
  a=cell(i);b=cell(j)
  if a is b:raise RuntimeError('Non-partition in rectangle')
  if a.rank>b.rank:a,b=b,a
  a.cover.add(b)
 # Reuse original vertices in their own layer. New points on a cut edge use its source triangle.
 repl={};vertices=[];proof=0.;kinds=collections.Counter()
 def patch(c):
  nonlocal proof
  blockers=[b.full for b in sorted(c.cover,key=lambda u:u.rank)]
  shield=sp.union_all(blockers) if len(blockers)>1 else blockers[0]
  new=c.full.difference(shield)
  if new.area>=c.full.area-1e-6: return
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
