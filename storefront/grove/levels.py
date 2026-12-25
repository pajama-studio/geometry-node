"""Re-cut individual edges. A distant crown is still made of leaves.
The game slots index three views of the same vertex attributes."""
import numpy as np
from silhouette import extremities
from timber import fan,seam
def ringmesh(rings,bottom,top):
 n=len(rings[0])
 out=[(bottom,rings[0][(j+1)%n],rings[0][j]) for j in range(n)]
 for a,b in zip(rings,rings[1:]):
  for j in range(n):
   t=(j+1)%n
   out.extend([(a[j],a[t],b[t]),(a[j],b[t],b[j])])
 out.extend((top,rings[-1][j],rings[-1][(j+1)%n]) for j in range(n))
 return out
def resurface(code,i,n,typ,t,lod,raw):
 far=lod==0
 if typ and typ[0]=='drop':
  cols=typ[1];rows=(n-2)//cols
  if code=='Fruit':
   sel=[0,*range(2,rows-1,2),rows-1] if far else [*range(0,rows-1,1 if rows<=5 else 2),rows-1]
   cols2=min(cols,6 if far else 9)
   picker=sorted(set(int(v*cols/cols2) for v in range(cols2)))
   return ringmesh([[1+i+h*cols+c for c in picker] for h in sorted(set(sel))],i,i+n-1)
  return raw
 if typ and typ[0]=='tube':
  cols=typ[1];rows=(n-2)//cols
  if code=='Trunk' and far:
   return ringmesh([[i+h*cols+c for c in (range(0,cols,2) if cols==12 else (0,2,4,5,7,9,11,12))] for h in range(rows)],i+n-2,i+n-1)
  if code in ('Bough','Aerial root') and far and cols>=4:
   return ringmesh([[i+h*cols+c for c in ([0,2,3] if cols==5 else [0,1,2,3])] for h in range(rows)],i+n-2,i+n-1)
  return raw
 if typ and typ[0]=='ribbon':
  if not far:return raw
  return [(i,i+1,i+3),(i+1,i+4,i+3),(i+4,i+6,i+3),(i+4,i+7,i+6)]
 if code in ('Leaf','Leaflet','Petal','Needle','Calyx','Stamen','Cone scale'):
  if typ and typ[-1]=='inset':n-=2
  # First vertex = petiole, last vertex = raised keel, tip at opposite index.
  size=n-1;q=size//2
  if far:
   if code=='Petal':
    j=q-2
    return [(i,i+j,i+q),(i,i+q,i+size-j)]
   if q==2:return [(i,i+1,i+2),(i,i+2,i+3)]
   if q<=4 or typ and typ[0]=='long':
    a=i+q//2;b=i+q;c=i+size-q//2
    return [(i,a,b),(i,b,c)]
   if typ and typ[0]=='fan':
    # A folded fan with a pinched petiole and two shoulder points.
    # Preserve the full notch in middle and near views.
    u=max(2,round(q*.50))
    idx=[0,1,u,q-1,q+1,size-u,size-1]
    return [(i+j,i+idx[(a+1)%len(idx)],i+n-1)for a,j in enumerate(idx)]
   elif typ and typ[0] in ('star','maple'):j1,j2=2,q-2
   else:j1,j2=max(1,round(q*.33)),round(q*.7)
   verts=[i,i+j1,i+j2,i+q,i+size-j2,i+size-j1]
   return [(verts[0],verts[1],verts[5]),(verts[1],verts[2],verts[5]),(verts[2],verts[4],verts[5]),(verts[2],verts[3],verts[4])]
  if q<4:return raw
  if typ and typ[0] in ('maple','star'):
   arc=[1,2,3,4,q-3,q-2]
   idx=[0]+arc+[q]+[size-j for j in reversed(arc)]
   return [(i+j,i+idx[(a+1)%len(idx)],i+n-1) for a,j in enumerate(idx)]
  arc=[1,round(q*.55),q-1] if q>5 else [1,q-1]
  if code=='Petal':arc=[max(1,q-4),q-2]
  idx=[0]+arc+[q]+[size-j for j in reversed(arc)]
  return [(i+j,i+idx[(a+1)%len(idx)],i+n-1) for a,j in enumerate(idx)]
 return raw
def levels(st,pieces,meta):
 out=[];stats=[]
 extremes=extremities(st['POSITION'])
 own=np.repeat(np.arange(len(pieces)),[p[3] for p in pieces])
 protected=set(own[i] for i in extremes)
 for level in (0,1):
  ix=[];ranges=[]
  for (key,t,i,n,j,f,solid),typ in zip(pieces,meta):
   if t>level:continue
   raw=st['INDICES'][j:j+f]
   new=raw if len(ranges) in protected else resurface(key,i,n,typ,t,level,raw)
   ranges.append((key,t,len(ix),len(new),solid))
   ix.extend(new)
  out.append(np.array(ix,dtype='<u2'))
  stats.append(ranges)
 return out+[st['INDICES']],stats
def extract(st,ix):
 ids,inverse=np.unique(ix.ravel(),return_inverse=True)
 return {**{k:v[ids] for k,v in st.items() if k!='INDICES'},'INDICES':inverse.astype('<u2').reshape(-1,3)},ids
