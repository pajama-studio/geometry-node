"""A painted cast-iron and timber toy fair. Apparatus designed in X / depth / height."""
from enamel import *
P.update(ThinSteel='889CA0',PearlPaint='F4E8CE',RubberBlack='33353C',PierRed='C74939',CherryPaint='A5373B',Balloon='EF7665',SeaBlue='245570',Midnight='182F40',Pond='499D9D',IceGreen='93CDB9',SunCream='FFEDC4',HoneyGold='F7B245',VioletInk='513F65',Sugar='EBB1B4',WaterGlint='A5DAD1',Copper='BF6B39',RopeEdge='FBC56C',Carbon='283038',RoofBoard='406B7D',Gull='F7E7D5',FloatRed='E54832',SeatHide='8E452D',DrumRed='CC4631',MidnightCloth='25475D',CounterLight='FFE59F',ConeBlue='5186A4',TicketRed='BB5241')
METAL.update(['Copper'])
FIBRE.update(['MidnightCloth'])
class Ride(Enamel):
 def radial(self,r,kind=0):
  # Keep small hinges light and give the largest wheels a genuine curve at the edge.
  r*=max(norm(a)for a in self.ax)
  if self.detail:
   if r<=.018:return 8
   if r<.039:return 10
   if r<.074:return 14
   if r<.112:return 16
   if r<.196:return 22
   if r<.296:return 28
   if r<.51:return 36
   if r<.92:return 48
   if r<1.39:return 64
   if r<1.99:return 76
   return 96
  return min(36,max(6,round(5+math.sqrt(r)*19)))
 def bead(self,p,r,m):
  if self.detail and r<.071:
   with self.at(p):
    n=8 if r<.041 else 10
    self.turned([(-.965*r,.225*r),(-.777*r,.627*r),(-.421*r,.906*r),(0,r),(.421*r,.906*r),(.777*r,.627*r),(.965*r,.225*r)],m,n,smooth=True)
  else:self.disc(p,r,1.1*r,m,Y,n=self.lod(9,7,5),bev=.35*r)
def active(b,name,p,rot=None,axis=Y,**kwargs):return b.moving(name,p,rot,axis,par=b.layer,**kwargs)
def rise(t):return pulse(t,.041,.428,.597,.957)
def band(b,z,r,h,m,over='Brass',axis=UP):
 b.disc((0,0,z+h/2),r,h,m,axis,bev=min(.027,.213*h))
 if axis==UP:b.disc((0,0,z+.69*h),r+.012,.16*h,over,axis,bev=.006)
 return z+h
def platform(b,w,d,h=.182,m='SeaBlue',e='Gold',top='Teak'):
 b.chamfer((0,0,h*.39),(w,d,h*.78),m,min(w,d)*.123,.022)
 b.chamfer((0,0,h*.523),(w+.013,d+.016,.133*h),e,min(w,d)*.124,.006)
 b.chamfer((0,0,h*.842),(w-.07,d-.076,.316*h),top,min(w,d)*.111,.013)
 return h
def bunting(b,p,rise,fall,side='PierRed'):
 with b.local(p):
  b.rod2((0,0,-.02),(0,0,rise),.022,'Brass');b.peb((0,0,rise),.043,'HoneyGold')
  with b.local((0,0,rise-.183),tip=-90):
   b.fan([(.008,-.127),(.39,.069),(.008,.122)],-.009,.018,side)
def token(b,p,r,face='PierRed',mark='SunCream'):
 with b.local(p,s=r):
  b.disc(Z,1,.289,'Gold',Y,bev=.061)
  b.disc((0,-.139,0),.872,.128,face,Y,bev=.066)
  b.star((0,-.19,0),.699,.113,mark)
def quarter(b,p,r,m):
 with b.local(p):
  b.disc(Z,r,.241*r,m,UP,bev=.022*r)
  b.disc((0,0,.113*r),.759*r,.047*r,'HoneyGold',UP,bev=.01*r)
  with b.local((0,0,.134*r),tip=-90):b.star(Z,.533*r,.06*r,'SunCream')
def tent(b,p,r,h,m='PierRed',trim='SunCream',segments=12):
 # A continuous shell with alternating canvas panels and a curved top finial.
 with b.local(p):
  n=segments*(6 if b.detail else 3)
  a=[m if i//(n//segments)%2==0 else trim for i in range(n)]
  loops=[[(r*u*x,r*u*y,h*z)for x,y in circ(n)]for z,u in [(0,.958),(.038,.992),(.117,1),(.178,.97),(.31,.719),(.533,.398),(.851,.161),(1,.076)]]
  with b.direct():b.loft(loops,['Gold','Gold',a,a,a,a,a],True)
  b.disc((0,0,h),r*.093,h*.101,'Brass',UP)
  b.peb((0,0,h*1.113),r*.057,'Gold')
def hoop(b,p,inner,outer,h,m='SunCream',axis=UP):
 b.sleeve(p,inner,outer,h,m,axis,bead=min(.017,h*.174))
def axle(b,a,c,r=.044,shaft='Brass',button='Gold'):
 b.rod2(a,c,r,shaft)
 b.disc(a,r*1.51,r*.892,button,sub(c,a))
 b.disc(c,r*1.51,r*.892,button,sub(c,a))
def twoeyes(b,p,w,s=.035,m='Midnight'):
 for k in SIDES:b.oval(plus(p,(w*k,0,0)),(s,.44*s,1.18*s),m)
def interval(t,poses):
 # Smooth, closed ramp curve. First and last coordinates must agree.
 return tuple(seqkey(t,*[(when,p[i])for when,p in poses])for i in range(3))
def ring_axis(b,p,r,m='SeaBlue'):
 b.disc(p,r,r*.45,m,Y,bev=r*.09)
 b.disc(plus(p,(0,-.203*r,0)),r*.614,r*.15,'Brass',Y,bev=r*.03)

