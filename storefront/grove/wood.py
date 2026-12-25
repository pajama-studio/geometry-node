"""Living stems and signed branch coordinates."""
from leaves import *
from profiles import plates
from names import spec
import random
GOLDEN=pi*(3-5**.5)
def mark(m,p,q,r,tint,style,axis,tier,g):
 # The sides of a blemish lie on one planar skin triangle, the ridge stands proud.
 normal=(q-p).cross(r-p).unit()
 if g.random()<.5 and style!='birch':q,r=r,q
 a=p*.06+q*.13+r*.81
 b=p*.11+q*.765+r*.125
 if style!='birch':
  b=p*.665+q*.304+r*.031
  a=p*.077+q*.089+r*.834
 tangent=b-a
 across=(p-(a+b)*.5)
 across=(across-tangent.unit()*across.dot(tangent.unit())).unit()
 l=min(abs((p-(a+b)*.5).dot(across)),abs((r-(a+b)*.5).dot(across)),abs((q-(a+b)*.5).dot(across)))
 w=l*.54
 center=blend(a,b,g.uniform(.33,.67));c=center+normal*.002
 verts=[a,center+across*w,b,center-across*w*.78,c]
 if (verts[1]-a).cross(b-a).dot(normal)<0:verts[1],verts[3]=verts[3],verts[1]
 m.atom('Bark fleck',verts,fan(4,0,4),[tint*.9,tint*.73,tint,tint*1.3,tint*.91],tier,center,False)
class Study:
 def __init__(s,k):
  sp=s.sp=spec(k);s.k=k;s.group=sp['shape']
  s.h=sp['h'];s.r=sp['d']/2;s.n=sp['n'];s.base=sp['base']
  s.reach,s.arch,s.swerve,s.lean,s.taper,s.swell,s.kind,paint=plates[k-1]
  s.palm=s.group=='palm';s.narrow=s.group=='upright';s.fir=s.group=='fir'
  s.weep=s.group=='weeping';s.pine=s.group=='pine';s.shade=s.group=='umbrella'
  s.orchard=s.group=='fruit';s.autumn=s.group=='autumn'
  s.birch=k in [31,41,42,50,67]
  s.blossom=s.group=='blossom' or k in [64,65]
  s.flower='accent' in sp and not s.orchard
  s.accent=rgb(sp.get('accent',sp['color']))
  s.crown=rgb(sp['color']);s.wood=rgb(paint);s.m=Mesh()
  s.rng=g=random.Random(1016041+k*4219);s.phase=g.random()*tau
  s.trunk=s.h*(.0183 if s.birch or s.narrow else .0232 if s.palm else .023 if s.fir else .035 if s.pine or k in (22,25,33,61,68,100) else .029)
  if k in (83,84,87,90):s.trunk*=1.23
  s.drift=s.phase+g.uniform(-.89,.89)
  s.tip=s.base if s.palm else .923 if (s.fir or s.narrow) else .848 if (s.shade or s.pine) else .826
  s.leafbase=rgb({1:0x9b924e,2:0x978249,3:0x98a350,4:0x84463a,5:0x799f51,6:0x789543,7:0x838d42,8:0x9a8d48,9:0x77a04b,10:0x768955,64:0x9d854b,65:0x996a44,95:0x98a449}.get(k,sp['color']))
  s.sun=blend(s.leafbase,rgb(0xffd862),.205 if not s.autumn else .23)
  s.shadow=blend(s.leafbase,rgb(0x274034) if not s.autumn else rgb(0x9e3a22),.38)*.81
  s.forkData=[]
 def spine(s,t):
  f=t/s.tip
  move=s.lean*s.r
  b=sin(f*pi)*move*(.627 if s.palm else .344 if s.pine else .329)
  d=sin(1.77*f*pi)*move*(.108 if s.pine else .085)
  bow=.0 if s.fir or s.narrow or s.palm else .186 if s.pine else .181 if s.blossom or s.weep else .151
  yaw=s.r*s.swerve*bow*(sin(f*pi*1.779)+.146*sin(4.316*pi*f))
  heel=min(1,f*2.84)
  heel=.475+.525*heel*heel*(3.-2.*heel)
  return rad(s.drift,(b+d)*heel+.211*move*f,s.h*t)+rad(s.drift+pi*.5,(d*.89+yaw)*heel)
 def thickness(s,t):
  f=t/s.tip
  if s.palm:return s.trunk*(1-.34*f+.083*cos(f*pi*2.24)+(.14*f**5 if s.k in [81,83,89] else -.046*f))
  if s.fir or s.narrow:return s.trunk*(1-f*.902)
  return s.trunk*(1-.35*f-.508*f*f)
 def stem(s):
  m=s.m;g=s.rng;h=s.h;k=s.k
  N=14 if not s.palm else 12
  times=[0,s.trunk*.58/h,s.trunk*1.83/h]
  times += [times[-1]+(s.tip-times[-1])*j/17 for j in range(1,18)]
  multipliers=[g.uniform(1.52,2.58) if j%2==0 else g.uniform(1.10,1.32) for j in range(N)]
  vs=[];cs=[];fs=[];rings=[]
  for j,t in enumerate(times):
   a=s.spine(t);ring=[]
   for jj in range(N):
    phase=s.phase+tau*jj/N+.16*sin(6.16*t)+.011*g.random()
    scale=(1+(multipliers[jj]-1)*([1,.552,.082][j] if j<3 else 0))
    scale*=1+.061*sin(jj*3.58+j*.34)+.026*cos(j*2.115+.73*jj)
    painted=.83+.14*cos(3.44*jj+.18*j)+.049*sin(1.232*j+3.104*jj)
    if j==0:painted*=.67
    if s.birch:painted+=.141
    vs.append(a+rad(phase,s.thickness(t)*scale));ring.append(vs[-1])
    cs.append(s.wood*painted)
   if j:fs+=seam(N,N*(j-1),N*j)
   rings.append(ring)
  summit=s.spine(s.tip)
  if s.fir or (s.narrow and s.kind=='scale'):
   # Continue the same cross-section to the leader. There is no inner end cap.
   end=summit+U*(s.h*.066)
   startIndex=len(vs)
   for point in rings[-1]:
    vs.append(end+(point-summit).unit()*.0032);cs.append(s.wood*1.03)
   fs+=seam(N,startIndex-N,startIndex)
   summit=end
  fs+=fan(N,0,len(vs),True)+fan(N,len(vs)-N,len(vs)+1)
  vs+=[O,summit];cs+=[s.wood*.65,s.wood]
  m.atom('Trunk',vs,fs,cs,mark=('tube',N))
  if not s.palm:
   for j in range(2,11):
    for i in range(N):
     if g.random()>(.417 if s.birch else .418 if k==25 else .24):continue
     a=rings[j][i];b=rings[j][(i+1)%N];p=rings[j+1][(i+1)%N]
     tint=rgb(0x563c2f) if s.birch else blend(s.wood,CREAM,.22) if k==25 and i%2 else s.wood*(.51 if j%3 else 1.362)
     if s.birch:
      # Horizontal birch lenticels fit inside a triangular sector.
      mark(m,p,a,b,tint,'birch',U,1 if j%2 else 2,g)
     else:mark(m,a,b,p,tint,'oak',U,2,g)
  else:
   # A continuous tapered trunk under overlapping leaf scars.
   b=13+(s.k%4)*3
   for i in range(b):
    t=s.tip*(.07+.905*i/b);end=t+s.tip*(.021 if k in (84,87,90) else .015)
    c=s.spine(t)
    m.tube('Leaf scar',[c,s.spine(end),s.spine(end+.006)],[s.thickness(t)*.94,s.thickness(end)*1.115,s.thickness(end)*.935],s.wood,10,1,c,U,[.42,.72,1.27],start=rad(s.phase))
  # Chisel fine raised seams and forked lenticels into the skin. These edges
  # are sampled on the actual loft so no markings hover off the trunk.
  rg=random.Random(55791+k*974)
  for j in range(1,14):
   for i in range(N):
    if s.palm or rg.random()>(.32 if s.birch else .54):continue
    idx=(i+1)%N
    a=rings[j][i];b=rings[j][idx];c=rings[j+1][idx];d=rings[j+1][i]
    if s.birch:
     a,b,c,d=b,c,d,a
    low=blend(a,b,rg.uniform(.18,.72))
    high=blend(d,c,rg.uniform(.20,.73))
    q=rg.uniform(.32,.67)
    mid=blend(a,c,q) if not s.birch else blend(b,d,q)
    # Clamp a pair of edges along the cross-seam to avoid drift.
    if s.birch:
     f=rg.uniform(.22,.85)
     l=blend(rings[j][i],rings[j+1][i],f)
     r=blend(rings[j][idx],rings[j+1][idx],f)
     mid=blend(rings[j][i],rings[j+1][idx],f)
     low=blend(l,mid,.062);high=blend(r,mid,.034)
     width=(rings[j+1][i]-rings[j][i])*rg.uniform(.024,.088)
    else:
     f=rg.uniform(.15,.86)
     low=blend(a,b,f);high=blend(d,c,f)
     mid=blend(a,c,f)
     width=(b-a)*rg.uniform(.041,.135)
    u=(b-a).cross(c-a).unit()
    tint=rgb(0x5b4030) if s.birch else s.wood*(.41 if rg.random()<.677 else 1.388)
    vs=[low,mid+width+u*.00122,high,mid-width*.736+u*.00139,mid+u*rg.uniform(.0021,.0041)]
    if (vs[1]-low).cross(high-low).dot(u)<0:vs[1],vs[3]=vs[3],vs[1]
    m.atom('Bark streak',vs,fan(4,0,4),[tint,tint*.73,tint,tint,tint*.931],1 if (i+j)%3==0 else 2,mid,False)
  s.intervals=times;s.centers=[s.spine(t) for t in times]
  return rings
 def base_paint(s,f):
  g=s.rng
  light=min(1,max(0,.087+f*.88+g.uniform(-.164,.115)))
  ink=blend(s.shadow,s.leafbase,min(1,light*1.81)) if light<.51 else blend(s.leafbase,s.sun,(light-.51)*1.612)
  if s.autumn:ink=blend(ink,rgb(0xf26620 if s.k!=40 else 0x913748),g.uniform(0,.215))
  return ink
 def fork(s,i):
  """Compose a curved primary bough. Return branch axis, crown centre and scale."""
  h=s.h;r=s.r;m=s.m;g=s.rng
  f=i/(s.n-1)
  theta=s.phase+GOLDEN*i+g.uniform(-.275,.275)+s.swerve*(f-.45)
  t=s.base+(.88-s.base)*f**s.arch+g.uniform(-.029,.029)*(1-f)
  z=rad(theta);side=rad(theta+pi*.5)
  if s.fir:
   length=.72*(1-.829*f)**s.taper
   origin=max(.103,min(t+.029-.061*f,s.tip))
   size=r*.393*(1-f*.513)
  elif s.narrow:
   length=(.32+.115*sin(3.94*f))*(1-.554*f**3)*(.82 if s.kind=='scale' else 1)
   origin=max(.082,min(s.tip,t-.144+f*.092))
   size=r*.433*(1-.39*f**2)
  elif s.pine:
   length=.694*(1-f**2*.78)**s.taper
   origin=max(.124,min(s.tip,t-.158+f*.094))
   size=r*.344*(1-.241*f)
  elif s.shade:
   length=.655*(1-f**1.73)**s.taper+.015
   origin=max(.164,min(s.tip,t-.223+.139*f))
   size=r*.389*(1-.16*f)
  elif s.weep:
   length=.687*(1-.897*f**1.94)**s.taper
   origin=max(.115,min(s.tip,t-.216+.152*f))
   size=r*.351*(1-.126*f)
  else:
   length=(.57+.091*sin(pi*f))*(1-.905*f**2)**s.taper
   origin=max(.101,min(s.tip,t-.183+.121*f))
   size=r*.354*(1-.076*f)
  length*=r*s.reach*g.uniform(.898,1.076);size*=s.swell*g.uniform(.892,1.112)
  idx=next(a for a in range(1,len(s.intervals)) if origin<=s.intervals[a]+1e-7)
  a=blend(s.centers[idx-1],s.centers[idx],(origin-s.intervals[idx-1])/(s.intervals[idx]-s.intervals[idx-1]))
  p=s.spine(min(t,s.tip))+z*length+U*(h*(t-min(t,s.tip)))
  push= (side*s.swerve*g.uniform(.078,.221)*r*(1-f*.72))
  dz=(.016 if s.fir else .021 if s.weep else -.051 if s.shade or s.pine else -.031)*h*(1-f*.711)
  if s.narrow:dz=-.013*h
  elbow=blend(a,p,.447)+push+U*dz
  shoulder=blend(a,p,.758)+push*.32+U*(dz*.29)+side*g.uniform(-.04,.04)*size
  w=min(s.thickness(origin)*.80,s.trunk*(.47-.255*f))
  if s.fir:w*=.773
  # The centre of the cap of each primary has explicit wood-to-shoot attachments.
  s.middle=lambda t:blend(elbow,shoulder,t)
  if s.fir or s.narrow:
   m.tube('Bough',[a,elbow,shoulder,p],[w,w*.76,w*.49,w*.21],s.wood,4,streak=.18)
  else:
   collar=blend(a,elbow,.47)+U*.021*min(size,(a-elbow).norm())
   fork=blend(elbow,shoulder,.416)+(-U*.069+side*.033)*min(size,(elbow-shoulder).norm()*1.2)
   s.middle=lambda t:blend(elbow,fork,t/.416) if t<.416 else blend(fork,shoulder,(t-.416)/.584)
   m.tube('Bough',[a,collar,elbow,fork,shoulder,p],[w*1.39,w*.968,w*.78,w*.55,w*.441,w*.19],s.wood,5,streak=.225)
  s.forkData.append((a,elbow,shoulder,p))
  return f,theta,z,side,p,shoulder,elbow,size,w,s.base_paint(f)
