"""Replace construction marks with an integrated, two-flank painted midvein.
Both halves of each leaf share the root, raised tip, spine and side edges.
The low and middle meshes fall back to the original rim around the common spine.
"""
from timber import *
def sew(s):
 m=s.m
 ribs=[r for layer in m.layers for r in layer if r[0]=='Midrib']
 if not ribs:return
 # A petiole can serve several lobes. The raised midpoint disambiguates their marks.
 plan={}
 for name,vs,faces,cs,a,closed in ribs:
  high=a+(vs[0]-a)*(1/.065)
  token=tuple(round(v,7)for v in high)
  assert token not in plan
  plan[token]=(vs,cs)
 for tier in range(3):
  out=[];shapes=[];roles=[]
  for rec,shape,owner in zip(m.layers[tier],m.draw[tier],m.owners[tier]):
   name,vs,faces,cs,a,closed=rec
   if name=='Midrib':continue
   token=tuple(round(v,7)for v in vs[-1])if name=='Leaf'else None
   if token in plan:
    assert not tier
    points,col=plan.pop(token)
    center=len(vs)-1;tip=center//2
    lo=center+1;hi=lo+1
    flank=(points[3]-points[1])*.50
    high=vs[center]
    # Match the tangent just below the crest. The outer silhouette does not move.
    light=blend(cs[center],col[-1],.83)
    shade=cs[center]*.94
    vs=list(vs)+[high-flank,high+flank]
    cs=list(cs[:center])+[light,shade,shade]
    faces=[(lo,i,i+1)for i in range(tip)]+[(hi,i,(i+1)%center)for i in range(tip,center)]
    faces.extend([(lo,tip,center),(lo,center,0),(hi,0,center),(hi,center,tip)])
    shape=tuple(shape)+('inset',)
    rec=(name,vs,faces,cs,a,closed)
   out.append(rec);shapes.append(shape);roles.append(owner)
  m.layers[tier]=out;m.draw[tier]=shapes;m.owners[tier]=roles
 # Marks for already pruned blades are intentionally dropped.
 return len(ribs)-len(plan)
