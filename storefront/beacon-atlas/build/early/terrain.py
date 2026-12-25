"""Irregular, sculpted headland. Build the control surface only. Requires NumPy + SciPy."""
from plan import *
import numpy as np
from scipy.spatial import Delaunay,cKDTree
HULL=[(-183,-60),(-169,-77),(-142,-80),(-115,-74),(-93,-73),(-73,-69),(-56,-74),(-40,-71),(-26,-64),(-8,-59),(10,-60),(30,-69),(59,-73),(80,-81),(110,-82),(136,-81),(157,-76),(172,-67),(182,-55),(177,-39),(179,-23),(171,-18),(165,-5),(172,6),(170,21),(163,30),(168,49),(171,70),(157,83),(131,83),(127,98),(108,102),(92,115),(64,105),(39,116),(11,112),(-11,118),(-45,111),(-69,117),(-88,109),(-113,104),(-123,86),(-148,82),(-165,68),(-166,49),(-179,39),(-186,13),(-190,-7),(-182,-32),(-190,-47)]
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
  cuts.append(dict(name='Apron '+str(site['id']),width=1.736,ps=Route([p,(u,v,q)],False).intervals(.812)))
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
   for k in (-r,0,r):
    pos=(x-sin(o)*k,y+cos(o)*k,z-gap)
    if k:cutpts.append(pos)
    fix(*pos)
 boundary=Route([(*h,0) for h in HULL+[HULL[0]]],False).intervals(1.982)
 shore=np.array(boundary)[:,:2]
 shore+=rng.uniform(-.737,.737,size=shore.shape)
 anchors=np.array(hard);hardtree=cKDTree(anchors[:,:2])
 dist=hardtree.query(shore)[0];shore=shore[dist>1.84]
 shoret=cKDTree(shore)
 points=[]
 for j in range(85):
  y=-120+j*2.953
  for i in range(128):
   x=(i-j%2*.5)*3.063-195
   points.append((x+rng.uniform(-1.01,1.01),y+rng.uniform(-1.045,1.045)))
 for x,y in shore:
  for _ in range(2):points.append((x+rng.uniform(-5,5),y+rng.uniform(-5,5)))
 bg=np.array(points);sd=shoret.query(bg)[0];rd=hardtree.query(bg)[0]
 good=(rd>1.042)&(sd>.93);bg=bg[good];sd=sd[good];rd=rd[good]
 x,y=bg.T
 land=within(x,y,HULL)
 dist,ix=hardtree.query(bg,30)
 weights=1/(.11+dist)**2.3
 alt=(weights*anchors[ix,2]).sum(axis=1)/weights.sum(axis=1)
 gr=sd/(rd*.942+sd)
 # twin ridges sloped to sunlit terraces
 rise=np.minimum(rd/7,1)
 wave=(2.066*np.sin(.087*x-.076*y)+1.03*np.cos(x*.25+.11*y)+.86*np.sin(x*.085+y*.249)+rng.uniform(-1,1,len(rd)))
 peak=np.maximum(0,np.minimum(1,(y+79)/140))
 aim=alt+rise*(wave*1.29+2.4*peak+np.minimum(rd*.258,5.339))
 aim=np.maximum(.16,aim)
 # The far wall falls away in a steeper, broken rhythm.
 gr=np.where((y>65)|(abs(x)>146),1-(1-gr)**1.75,1-(1-gr)**1.36)
 h=np.where(land,aim*gr,-.78-np.minimum(1.485,sd*.323))
 bg=np.c_[bg,h]
 shore3=np.c_[shore,rng.uniform(-.245,.331,len(shore))]
 corners=np.array([[-207,-127,-2.8],[207,-127,-2.8],[207,129,-2.8],[-207,129,-2.8]])
 cloud=np.vstack([np.array(cutpts),anchors,shore3,bg,corners])
 # Reject near-duplicates at road junctions
 count=0;ix=[];occupied={}
 for j,p in enumerate(cloud):
  i,k=np.floor(p[:2]/.124).astype(int)
  if any(sum((p[h]-cloud[z,h])**2 for h in (0,1))<.122**2 for a1 in range(i-1,i+2) for b1 in range(k-1,k+2) for z in occupied.get((a1,b1),[])):continue
  ix.append(j);occupied.setdefault((i,k),[]).append(j)
 cloud=cloud[ix];ds=Delaunay(cloud[:,:2]);tri=ds.simplices.copy()
 np.savez_compressed(W/'terrain.npz',v=cloud.astype(np.float32),f=tri.astype(np.int32),edge=ds.convex_hull)
 print('Terrain',cloud.shape,tri.shape,cloud.min(axis=0),cloud.max(axis=0))
if __name__=='__main__':
 a=json.loads((W/'settled.json').read_text());a['aprons']=path_cuts(a)
 (W/'map.json').write_text(json.dumps(a))
 build(a)
