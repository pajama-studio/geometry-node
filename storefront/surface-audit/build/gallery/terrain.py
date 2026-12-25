"""Irregular, sculpted headland. Build the control surface only. Requires NumPy + SciPy."""
from plan import *
import numpy as np
from scipy.spatial import Delaunay,cKDTree
HULL=[(-181,-93),(-172,-108),(-151,-115),(-137,-101),(-125,-85),(-99,-86),(-81,-75),(-68,-78),(-53,-62),(-56,-51),(-43,-32),(-26,-25),(-17,-14),(6,-13),(31,-18),(42,-34),(53,-47),(57,-60),(77,-63),(91,-77),(99,-103),(122,-114),(146,-116),(155,-101),(171,-85),(167,-66),(181,-44),(184,-6),(191,13),(174,35),(190,63),(170,91),(155,109),(159,134),(136,150),(127,174),(115,175),(97,168),(81,181),(65,174),(40,179),(17,163),(4,150),(-13,153),(-39,172),(-65,185),(-81,194),(-104,186),(-113,174),(-128,169),(-148,157),(-151,145),(-160,127),(-173,116),(-169,89),(-175,72),(-191,59),(-180,32),(-190,5),(-184,-30),(-190,-56),(-198,-72)]
def within(x,y,poly):
 odd=np.zeros(len(x),dtype=bool)
 for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
  if abs(y2-y1)>.0001:odd^=((y>y1)!=(y>y2))&(x<x1+(x2-x1)*(y-y1)/(y2-y1))
 return odd
def path_cuts(a):
 cuts=[]
 for site in a['lots']:
  if site['ocean']:continue
  x,y,z=site['loc'];u,v,q=site['lane']
  rot=site['rot']; s,c=sin(rot),cos(rot)
  dep=site['d']/2
  p=(x+s*(dep-.1),y-c*(dep-.1),z)
  # Front gate to curb, kept at the parcel's street elevation
  road=(a['roads']+a['links'])[site['index']]
  stop=road['width']*.5-.104
  end=tuple(lerp(cc,ee,stop/xylen((u,v),p)) for cc,ee in zip((u,v,q),p))
  track=Route(road['ps'],False);s=site['station']
  az=atan2(end[1]-p[1],end[0]-p[0])
  t=track.tangent(s,.83)
  slope=(track.locate(s+.672)[2]-track.locate(s-.672)[2])/1.344
  grad=slope*sin(az-t)
  ps=Route([p,end],False).intervals(.672)
  dx=end[0]-u;dy=end[1]-v
  dz=slope*(dx*cos(t)+dy*sin(t))
  ps=[(x0,y0,z0+dz*k/(len(ps)-1)) for k,(x0,y0,z0) in enumerate(ps)]
  cuts.append(dict(name='Apron '+str(site['id']),width=1.736,ps=ps,slope=grad))
 return cuts
def build(a):
 rng=np.random.default_rng(1204);anchors=[];cutpts=[];hard=[];weights=[]
 def fix(x,y,z,wt=1):
  hard.append((x,y,z));weights.append(wt)
 for site in a['lots']:
  if site['ocean']:continue
  w=site['w'];d=site['d'];pos=site['loc'];rot=site['rot']
  for j in range(4):
   A=rectangle(site)[j];B=rectangle(site)[(j+1)%4]
   n=ceil(xylen(A,B)/.973)
   for k in range(n):
    x,y,z=[lerp(u,v,k/n) for u,v in zip(A,B)]
    fix(x,y,z-.252);cutpts.append([x,y,z-.252])
  fix(*pos[:2],pos[2]-.252)
  for s in (-1,1):
   for t in (-1,1):
    x,y,z=plus(pos,xf((s*w*.371,t*d*.336,0),frame(rot)))
    fix(x,y,z-.252)
 for t in a['roads']+a['links']+a['aprons']:
  if t.get('ocean'):continue
  r=t['width']/2
  for j,p in enumerate(t['ps']):
   u,v=t['ps'][max(j-1,0)],t['ps'][min(j+1,len(t['ps'])-1)]
   o=atan2(v[1]-u[1],v[0]-u[0]);x,y,z=p
   gap=.361 if t.get('stair') else .202
   for k in (-r-.288,-r-.052,-r*.504,0,r*.504,r+.052,r+.288):
    pos=(x-sin(o)*k,y+cos(o)*k,z-gap-k*t.get('slope',0)*j/(len(t['ps'])-1))
    if k:cutpts.append(pos)
    fix(*pos)
 boundary=Route([(*h,0) for h in HULL+[HULL[0]]],False).intervals(1.982)
 shore=np.array(boundary)[:,:2]
 shore+=rng.uniform(-.737,.737,size=shore.shape)
 def excluded(pts):
  mask=np.zeros(len(pts),dtype=bool)
  for lot in a['lots']:
   if lot['ocean']:continue
   x,y,z=lot['loc'];rot=lot['rot'];v=pts[:,0]-x;t=pts[:,1]-y
   mask|=(np.abs(v*cos(rot)+t*sin(rot))<lot['w']/2+.514)&(np.abs(t*cos(rot)-v*sin(rot))<lot['d']/2+.514)
  return mask
 shore=shore[~excluded(shore)]
 anchors=np.array(hard);hardtree=cKDTree(anchors[:,:2])
 dist=hardtree.query(shore)[0];shore=shore[dist>1.84]
 shoret=cKDTree(shore)
 points=[]
 for j in range(119):
  y=-149+j*2.953
  for i in range(133):
   x=(i-j%2*.5)*3.063-200
   points.append((x+rng.uniform(-1.01,1.01),y+rng.uniform(-1.045,1.045)))
 for x,y in shore:
  for _ in range(2):points.append((x+rng.uniform(-5,5),y+rng.uniform(-5,5)))
 bg=np.array(points);sd=shoret.query(bg)[0];rd=hardtree.query(bg)[0]
 good=(rd>1.202)&(sd>.93)&(~excluded(bg));bg=bg[good];sd=sd[good];rd=rd[good]
 x,y=bg.T
 land=within(x,y,HULL)
 dist,ix=hardtree.query(bg,430)
 weights=1/(.11+dist)**2.58
 alt=(weights*anchors[ix,2]).sum(axis=1)/weights.sum(axis=1)
 gr=sd/(rd*.942+sd)
 # twin ridges sloped to sunlit terraces
 rise=np.minimum(rd/7,1)
 wave=(2.066*np.sin(.087*x-.076*y)+1.03*np.cos(x*.25+.11*y)+.86*np.sin(x*.085+y*.249)+rng.uniform(-1,1,len(rd)))
 peak=np.maximum(0,np.minimum(1,(y+79)/140))
 aim=alt+rise*(wave*.637+2.38*peak+np.minimum(rd*.258,5.339))
 aim=np.maximum(.16,aim)
 # The far wall falls away in a steeper, broken rhythm.
 gr=np.where((y>65)|(abs(x)>146),gr**1.156,1-(1-gr)**1.164)
 # Broader northern headlands break into grass terraces and short ledges.
 deep=sd/(sd+rd*.783)
 crest=np.clip((y-103)/26,0,1)
 terraces=.82*deep+.18*(np.sin(deep*pi/2)**3)+.054*np.sin(deep*6*pi+.012*x)*np.sin(deep*pi)
 gr=(1-crest)*gr+crest*terraces
 h=np.where(land,aim*gr,-.78-np.minimum(1.485,sd*.323))
 bg=np.c_[bg,h]
 shore3=np.c_[shore,rng.uniform(-.245,.331,len(shore))]
 corners=np.array([[-210,-155,-2.8],[210,-155,-2.8],[210,202,-2.8],[-210,202,-2.8]])
 cloud=np.vstack([np.array(cutpts),anchors,shore3,bg,corners])
 # Reject near-duplicates at road junctions
 count=0;ix=[];occupied={}
 for j,p in enumerate(cloud):
  i,k=np.floor(p[:2]/.124).astype(int)
  if any(sum((p[h]-cloud[z,h])**2 for h in (0,1))<.122**2 for a1 in range(i-1,i+2) for b1 in range(k-1,k+2) for z in occupied.get((a1,b1),[])):continue
  ix.append(j);occupied.setdefault((i,k),[]).append(j)
 cloud=cloud[ix]
 # Fit all nearby underlay anchors below a continuous ribbon using a
 # closest-point projection. This matters at splayed junctions.
 neighbour=cKDTree(cloud[:,:2])
 for t in a['roads']+a['links']+a['aprons']:
  if t.get('ocean'):continue
  r=t['width']/2;ns=np.asarray(t['ps'])
  samples=neighbour.query_ball_point(ns[:,:2],r+1.751)
  for j,gg in enumerate(samples[:-1]):
   u,v=ns[j],ns[j+1];d=v[:2]-u[:2];gg=np.asarray(gg)
   k=(cloud[gg,:2]-u[:2])@d/d.dot(d)
   part=u+k[:,None]*(v-u)
   err=np.sum((cloud[gg,:2]-part[:,:2])**2,axis=1)
   if t.get('slope'):
    q=np.array([d[1],-d[0]])/np.linalg.norm(d)
    part[:,2]+=((cloud[gg,:2]-part[:,:2])@q)*t['slope']*(k+j)/(len(ns)-1)
   cloud[gg,2]=np.minimum(cloud[gg,2],np.where((err<(r+.363)**2)&(k>-.263)&(k<1.263),part[:,2]-.148,np.inf))
 ds=Delaunay(cloud[:,:2]);tri=ds.simplices.copy()
 np.savez_compressed(W/'terrain.npz',v=cloud.astype(np.float32),f=tri.astype(np.int32),edge=ds.convex_hull)
 print('Terrain',cloud.shape,tri.shape,cloud.min(axis=0),cloud.max(axis=0))
if __name__=='__main__':
 a=json.loads((W/'districts.json').read_text());a['aprons']=path_cuts(a)
 (W/'map.json').write_text(json.dumps(a))
 build(a)
