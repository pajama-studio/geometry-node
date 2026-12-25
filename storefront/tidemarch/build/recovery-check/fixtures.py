"""Tests that rely on geometry fit rather than counting unattached solids."""
from obstacles import *
from studies import *
from mathutils import Quaternion
from collections import defaultdict
def subassemblies():
 lib=models()
 results={}
 # A bore rotates about a smaller shaft without touching its triangles.
 # Check inscribed vs circumscribed radii, spindle range and positive overlap of the retainers.
 posts=[]
 for i,bore,ns,shaft,depth in [(31,.357,16,.333,.547),(32,.201,10,.187,.573)]:
  radial=bore-shaft/cos(pi/14)
  lip=shaft*1.193-bore/cos(pi/ns)
  near=.383-.156/2-depth/2
  far=.44-.179/2-depth/2
  assert min(radial,lip,near,far)>0
  posts.append(dict(part=i,minRadialClearance=radial,retainingLip=lip,backSideClearance=near,frontSideClearance=far))
 results['wheelBearings']=posts
 # A rigid non-orthogonal transform of a round trip must keep the same mounts.
 nodes=make_study(2);o=expand(nodes,lib)
 def loc(k):return next((n for n in nodes if n['mesh']==k),None)
 plane=[]
 def floor(x,y,expected):
  rays=[]
  for name,m in o.items():
   p,n,k,d=m[2].ray_cast(Vector((x,y,5)),Vector((0,0,-1)),8)
   if p is not None:rays.append((p.z,name))
  assert rays,(x,y)
  z=max(rays)[0];assert abs(z-expected)<.00005,(x,y,z,expected,rays)
  plane.append(z)
 for x in [-.545,0,.545]:
  for k in range(8):floor(x,-2.997-k*.3-.15,1.2-k*.15)
  for y in [-2.926,-2.859,-1.538,-1.469,-.328,.058,.89]:floor(x,y,1.2)
 results['steps']=dict(downwardRays=len(plane),maxZ=max(plane),lowStep=min(plane))
 trestle=lib[60].bounds()[1][2];panel=1.2+lib[51].bounds()[0][2]
 assert .0<trestle-panel<.025,(trestle,panel)
 results['panelOnTrestles']=dict(trestleTop=trestle,beamBase=panel,seat=trestle-panel)
 # Each 3 m module is checked across its joining direction and after a common yaw.
 steps=[]
 for rz in [0,pi/2,.721]:
  left=make_study(2)
  for obj in left:
   obj['at']=qvec(yaw(rz),obj['at']);obj['q']=qmul(yaw(rz),obj['q'])
  right=[dict(o,name='Twin_'+o['name'],at=plus(o['at'],qvec(yaw(rz),(3.,0,0)))) for o in left]
  for u,v in zip(left,right):
   a,b=lib[u['mesh']].bounds()
   if u['mesh'] in [51,52,53]:
    dist=norm(sub(v['at'],u['at']))
    gap=dist-(b[0]-a[0]);assert abs(gap)<.000001
    steps.append(dict(part=u['mesh'],yaw=rz,gap=gap))
 results['joinedEdgeTests']=steps
 # Run an intersection sanity check on stationary assemblies. Non-touching gear bores are expected.
 for i in range(3):
  key=studykeys[i];links=overlap(expand(make_study(i),lib));connected=set(a for e in links for a in e)
  for n in make_study(i):
   if i!=1:assert n['name'] in connected,(key,n['name'])
  results[key]=dict(fittedContactPairs=[list(v) for v in links])
 # Keep the known table-top example free of unrelated intersections.
 data=expand(quay_layout(),lib);matches=overlap(data)
 assert set(data)==set(d for pair in matches for d in pair)
 results['pierNodes']=len(data)
 data=expand(rig()+layout(),lib);hits=overlap(data);loose=set(data)-set(o for pair in hits for o in pair)
 assert loose==set('Drive_%02d'%i for i in range(1,5))|set('Follower_%02d'%i for i in range(1,5))
 results['clearanceFitWheelsOnly']=sorted(loose)
 results['distinctParts']=len(set(l['mesh'] for l in layout()+rig()+quay_layout())-{0})
 print('Fixture checks',len(plane),len(steps),results['distinctParts'])
 return results
if __name__=='__main__':(W/'fixtures.json').write_text(json.dumps(subassemblies(),indent=1)+'\n')
