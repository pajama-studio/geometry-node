"""Underleaf. Rigid single-bone weights on independent shells, with a real glTF 2.0 skin."""
from rounding import *
from copy import copy
from collections import defaultdict

class SkinWriter(Export):
 def __init__(self,b):
  self.segments=b.layers
  # Pose of each bone is sampled separately. Mesh positions are in the unposed bind frame.
  self.names=[n for n in b.nodes if n!=b.root]
  skeleton=copy(b)
  class Holder:
   def triangles(_):return b.ntri()
  skeleton.layers={b.root:Holder()}
  super().__init__(skeleton)
 def mesh(self,root):
  pools={}
  assert not root in self.segments
  for j,name in enumerate(self.names):
   if name not in self.segments:continue
   m=self.segments[name];origin=self.b.origins[name]
   normals,smoothed=encoded_positions(m)
   caches=defaultdict(dict)
   for i,(ring,tag,soft,n)in enumerate(zip(m.f,m.codes,m.smooth,normals)):
    material=surface(tag)
    if material not in ('Glass','Light'):material='Paint'
    if material not in pools:pools[material]=([],[],[],[],[])
    P,N,C,J,F=pools[material]
    output=[];cache=caches[material]
    for v in ring:
     normal=smoothed[v]if soft and dot(smoothed[v],n)>.025 else n
     key=(v,tag,*[round(x,7)for x in normal])
     if key not in cache:
      cache[key]=len(P)
      P.append(gl(plus(m.v[v],origin)));N.append(gl(normal));C.append(color(tag));J.append([j,0,0,0])
     output.append(cache[key])
    for k in range(2,len(output)):F.extend((output[0],output[k-1],output[k]))
  primitives=[]
  for mat,(pts,ds,colors,ids,idx)in pools.items():
   n=len(pts)
   def attr(data,w=3,fmt=5126,norm=False,bounds=False):return self.field(data,w,fmt,norm,bounds,34962)
   names=dict(POSITION=attr(pts,bounds=True),NORMAL=attr(ds),COLOR_0=attr(colors,4,5123,True),JOINTS_0=attr(ids,4,5123),WEIGHTS_0=attr([[65535,0,0,0]]*n,4,5123,True))
   primitives.append(dict(attributes=names,indices=self.field(idx,1,5123 if n<=65535 else 5125,target=34963),material=self.material(mat)))
  self.doc['meshes'].append(dict(name=root+'Shell',primitives=primitives))
  return 0
 def bones(self):
  matrices=[]
  for name in self.names:
   mat=np.eye(4);mat[:3,3]=-np.asarray(gl(self.b.origins[name]))
   matrices.append(mat.T)
  assert len(self.names)<255
  accessor=self.field(np.asarray(matrices),4)
  self.doc['accessors'][accessor].update(count=len(matrices),type='MAT4')
  skin=dict(name=self.b.root+'Rig',joints=[self.index[x]for x in self.names],inverseBindMatrices=accessor,skeleton=self.index[self.names[0]])
  self.doc['skins']=[skin]
  self.doc['nodes'][0]['skin']=0
  self.doc['nodes'][0].pop('translation',None)
class Beetle(Art):
 def extend(self,w):
  if isinstance(w,SkinWriter):w.bones()
  else:super().extend(w)
 def save(self,path,rig=True):
  info=self.spec()
  assert len(self.paths)and self.root not in self.layers
  self.center();clip=self.take()
  writer=SkinWriter(self)if rig else Export(self)
  d=writer.write(Path(path),[clip],self.sample(0))
  d.update(bounds=[gl(info['min']),gl(info['max'])],solids=info['solids'],seconds=self.seconds,tracks={k:list(v.keys())for k,v in self.paths.items()},joints=list(self.nodes)[1:]if rig else [])
  d['bounds']=[list(x)for x in zip(*[sorted(v)for v in zip(*d['bounds'])])]
  return d
 def bone(self,name,p,rot=None,axis=UP,move=None,parent=None,scale=None,note=None,quat=None):
  parent=parent or self.layer
  if any(v is not None for v in (rot,move,scale,quat)):
   return self.moving(name,p,rot,axis,move,scale,par=parent,note=note,quaternion=quat)
  return self.group(name,p,parent,note)
 def sample(self,t):
  f=super().sample(t)
  for a in f.values():
   if 'rotation'in a:
    q=a['rotation'];N=math.sqrt(sum(z*z for z in q))
    a['rotation']=tuple(min(1.0,max(-1.0,z/N))for z in q)
  return f
 def spanform(self,rows,head,tail,colors):
  # Encircle a swept volume with smooth quads. Give each tip a single centre pole.
  span=len(rows);n=len(rows[0]);verts=[head]+[v for row in rows for v in row]+[tail]
  faces=[];tags=[]
  def insert(indices,i,j):
   faces.append(indices)
   m=colors if isinstance(colors,str)else colors[i]
   tags.append(m if isinstance(m,str)else m[j])
  for j in range(n):
   k=(j+1)%n
   insert((0,1+k,1+j),0,j)
   for i in range(span-1):
    a=1+i*n;insert((a+j,a+k,a+k+n,a+j+n),i,j)
   w=1+(span-1)*n
   insert((w+j,w+k,len(verts)-1),span-2,j)
  self.raw(verts,faces,tags,True)
 def radial(self,r,kind=0):
  d=r*max(norm(a)for a in self.ax)
  if self.detail:
   if d<.0034:return 8
   if d<.0062:return 10
   if d<.011:return 14
   if d<.016:return 17
   if d<.022:return 20
   if d<.044:return 25
   if d<.079:return 30
   if d<.115:return 36
   return 42
  return min(17,max(6,round(5+math.sqrt(d)*31)))
 def oval(self,p,r,m,n=None,l=None):
  x,y,z=vec(r);a=self.radial(max(x,y));t=self.radial(max(min(x,y),z))
  if self.lite:return super().oval(p,r,m,n=max(a,n or 0),l=max(4,min(8,round(t*.54))))
  if max(x,y,z)<.0161:
   # Keep small ocelli cheap. Rounded latitude rings reach the actual poles.
   a=max(a,n or 0);L=max(l or 0,min(8,max(6,round(.59*t))))
   ca=circ(a);vs=[(p[0],p[1],p[2]-z)]+[plus(p,(x*u*cos(q),y*v*cos(q),z*sin(q))) for q in graded(-pi/2,pi/2,L)[1:-1] for u,v in ca]+[(p[0],p[1],p[2]+z)]
   fs=[]
   for j in range(a):
    k=(j+1)%a;fs.append((0,1+k,1+j))
    for base in range(1,1+(L-2)*a,a):fs.append((base+j,base+k,base+k+a,base+j+a))
    fs.append((1+(L-2)*a+j,1+(L-2)*a+k,len(vs)-1))
   self.raw(vs,fs,m,True)
  else:super().oval(p,r,m,n,l)
 def capsule(self,a,c,r,m,tip=None,bulge=.04):
  R=r if tip is None else tip;L=norm(sub(c,a));n=self.radial(max(r,R))
  profile=[(-.56*r,r*.33),(-.32*r,.86*r),(0.,r),(L*.42,(r*.58+R*.42)*(1+bulge)),(L,R),(L+.32*R,.86*R),(L+.56*R,.33*R)] if self.detail else [(0.,r),(L*.48,(r+R)*.5*(1+bulge)),(L,R)]
  with self.at(a,axes=side_frame(sub(c,a))):
   with self.direct():self.loft([[(u*w,v*w,z)for u,v in circ(n)]for z,w in profile],m,True)
 def button(self,p,r,m):
  self.oval(p,r,m,n=9 if self.detail else 6,l=6 if self.detail else 4)
if __name__=='__main__':
 b=Beetle('RigTest',0,clip='Check')
 with b.bone('Thorax',(0,0,.1),move=lambda t:(0,0,.06*cycle(t))):
  b.oval((0,0,.1),(.08,.1,.05),'Night')
  for k in [-1,1]:
   with b.bone('Wing'+('L' if k<0 else 'R'),(.037*k,0,.118),lambda t,k=k:k*50*beat(t,3),Y):
    b.oval((k*.14,0,.118),(.126,.04,.016),'Sprout')
 print(b.save('build/temp/arig/Pilot.glb'))

