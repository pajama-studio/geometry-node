"""Repair shop. A bent socket, a staged exploded drawing and a square assembly.
Solid parts separate at their mounts. Flexible ties can stretch. Each stop is held for an interval at both resolutions.
"""
from enamel import *
P.update(Cast='244345',Carbon='1C2B32',Varnish='97492F',Shale='33536B',Fire='B93626',SealRed='AB3328',LakePaint='166562',
 CopperLeaf='B76E39',Ermine='F7EDCB',Cerulean='427EA3',Celery='82A77B',DoveBlue='AAC8C8',Fox='C85138',BerryPaint='962C3D',TeaGreen='387A64',Marble='E8D8BB',Wax='F3B468',Linden='E9B872',Beech='C77F4D',Tulip='C77653',Tarnish='8F6034',Walnut='633D2E',Snuff='603824',CoalBlack='1F292E',BoneWhite='FFF0D9',Blade='A6AFAB',Celluloid='F6C350',Cherry='782E20',Hull='16373E',Whistle='C04728',Topaz='E59749',EnamelBlue='2F606D',HalfTone='354951',Crown='D48938',LakeBlue='5797A8',PaperLeaf='C2BB64')
METAL.update('Cast CopperLeaf Tarnish Blade'.split())
def vx(x):return x,0,0
def vy(y):return 0,y,0
def vz(z):return 0,0,z
def hand(s):return 'Left' if s<0 else 'Right'
def cut(t,a,b):return smooth((t-a)/(b-a))
def repairtime(t):
 u=min(t,1-t)
 return u
class Mend(Enamel):
 def __init__(self,*args,**kwargs):
  super().__init__(*args,**kwargs);self.loose=[];self.faults=0
 def radial(self,r,kind=0):
  d=r*max(norm(x)for x in self.ax)
  if self.detail:
   # Extra segments on exposed turned surfaces. Small fittings use a separate curve limit.
   return min(64,max(10,4*ceil(.795+sqrt(d)*25.7)))
  return min(26,max(7,2*ceil(1.42+sqrt(d)*17)))
 def split(self,name,p,view,angle=0,axis=Y,shift=Z,order=.5,twist=0):
  assert norm(view)>.003 and name not in self.loose
  self.loose.append(name)
  self.faults+=int(angle!=0 or norm(shift)>0)
  def draw(t):
   u=repairtime(t)
   return cut(u,.042+.046*order,.189+.029*order)*(1-cut(u,.272+.038*(1-order),.399+.044*(1-order)))
  def fault(t):return 1-cut(repairtime(t),.07,.199)
  def turn(t):return angle*fault(t)+twist*draw(t)
  def travel(t):return plus(scale(view,draw(t)),scale(shift,fault(t)))
  return self.moving(name,p,turn if angle or twist else None,axis,move=travel,par=self.layer)
 def base(self,name='Body'):return self.group(name,parent=self.layer)
 def end(self):
  assert self.faults>=1 and len(self.loose)>=2,(self.id,self.loose)
  assert len(self.layers)==len(self.nodes),self.id
 def pin(self,p,r=.011,m='Brass',axis=Y,cut=True):
  self.dowel(p,r,r*.638,m,axis,.196*r)
  if cut and self.detail:
   i,j,_=side_frame(axis);q=sub(p,scale(unit(axis),r*.319))
   self.rod2(sub(q,scale(i,r*.54)),plus(q,scale(i,r*.54)),r*.068,'Carbon')
 def knob(self,p,r=.02,m='Brass',a=UP):
  with self.at(p,axes=side_frame(a)):
   self.lathe(Z,[(-.32*r,.497*r),(.071*r,.61*r),(.52*r,.51*r),(.78*r,.69*r),(.89*r,.91*r),(1.16*r,r),(1.44*r,.899*r),(1.64*r,.672*r),(1.74*r,.33*r)],m)
 def plinth(self,sx,sy,h,c='Walnut',corner=.023,trim='Brass'):
  self.chamfer((0,0,h*.584),(sx,sy,h*.832),c,corner,min(.009,.097*h))
  self.chamfer((0,0,h*.147),(sx-.007,sy-.007,h*.294),trim,max(.003,corner*.918),min(.004,.075*h))
 def wheel(self,p,r,ax=Y,m='Carbon',hub='Brass',d=.04,spokes=0):
  if spokes:
   with self.at(p,axes=side_frame(ax)):
    self.sleeve(Z,r*.783,r,d,m,UP,.006)
    for u,v in circ(spokes):self.rod2((.05*r*u,.05*r*v,0),(.847*r*u,.847*r*v,0),r*.056,hub)
    self.dowel(Z,r*.21,d*1.14,m,UP,.004)
  else:
   self.dowel(p,r,d,m,ax,.156*r)
   self.dowel(p,.62*r,d*1.096,hub,ax,.077*r)
  self.dowel(p,.147*r,d*1.243,'Brass'if hub!='Brass'else 'Tarnish',ax,.004)
 def meter(self,p,r,angle=58,fill='Ermine',ink='Carbon',scaleMarks=12,c='Brass',rim=True):
  # The front is -Y. All depths are fractions of the dial radius.
  x,y,z=p
  self.disc(p,r,.24*r,c,Y,bev=.041*r)
  y-=.124*r
  self.disc((x,y,z),.911*r,.064*r,fill,Y,bev=.013*r)
  if rim:self.sleeve((x,y-.019*r,z),.878*r,.964*r,.094*r,c,Y,.011*r)
  for j in range(scaleMarks):
   a=j*TAU/scaleMarks
   self.rod2((x+r*sin(a)*.69,y-.033*r,z+r*cos(a)*.69),(x+r*sin(a)*.794,y-.033*r,z+r*cos(a)*.794),r*(.032 if j%3==0 else .019),ink)
  self.disc((x,y-.063*r,z),.091*r,.098*r,'CopperLeaf',Y,bev=.019*r)
  for i,h in enumerate([-53,angle]):
   with self.local((x,y-r*(.058+.029*i),z),roll=h):
    self.plate((0,0,r*(.169+.092*i)),(.059*r,.039*r,r*(.542+.172*i)),ink if not i else 'SealRed',r*.029,r*.006)
  self.disc((x,y-.117*r,z),.042*r,.037*r,'Gold',Y,bev=.011*r)
 def footed(self,sx,sy,h=.035,r=.021,c='Carbon',start=0):
  for x in SIDES:
   for y in SIDES:self.dowel((x*sx,y*sy,h*.5+start),r,h,c,UP,min(.006,h*.134))
 def strap(self,p,q,h,r,m,axis=UP):
  a=scale(axis,h)
  self.rope([plus(lerpv(p,q,t),scale(a,4*t*(1-t)))for t in graded(0,1,self.lod(23,12,9))],r,m)
 def ridges(self,p,r,d,m='Brass',axis=UP,n=3):
  for i in range(n):
   self.dowel(plus(p,scale(axis,(i-.5*(n-1))*d*.787)),r,.349*d,m,axis,.051*d)
 def pads(self,x0,y,z,r=.02,side=Y):
  for k in SIDES:self.pin((x0*k,y,z),r,'CopperLeaf',side)
 def spill(self,p,r,m='Linden'):
  # Two very small rubbed-through areas on a front edge, with grain aligned to the wear.
  if self.detail:
   x,y,z=p
   for a,h,k in [(0,0,.83),(.92,.21,.278)]:
    with self.local((x+r*a,y,z+r*h),roll=-4):self.oval(Z,(r*k,.063*r,r*.082),m,l=4)

