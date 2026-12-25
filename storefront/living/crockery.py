"""Midnight Diner. Enamel, earthenware, ingredients and timber staging."""
from enamel import *
P.update(
 JadePan='256B62',MintPot='78A995',VermilionPan='C5452A',AuberginePan='4C384C',CobaltBowl='335270',WasabiBowl='9AAA5D',PlumPot='883444',CoalPan='263139',IronPan='40535B',Bamboo='D49F56',BambooEdge='AA6C36',BambooTip='F5CF80',BlueTile='4B8394',Rice='FCF0CC',Yuzu='FFCD34',Curry='F2B64B',HoneyPork='C35B35',Pork='FFC5A0',Fat='FFDFB7',ShellPink='EF8871',Nori='24473F',Chive='407334',GreenHeart='AACC63',TeaLeaf='81A447',Dough='F6D79F',Caramel='AA4823',Stock='C16A28',Sesame='ECD693',Noodle='FAD677',Shoyu='763529',Prawn='EF5729',GingerPickle='DF594F',Miso='C66A34',ChocolateDip='532F28',Yolk='FF9F12',RedBean='833434',RosyCream='FFBCAB',BerrySyrup='DC343A',Mochi='FFECCA',Ceramic='FAEAC9',Soup='613220',TeaGlass='97CCBD',DinerApron='28596A',VermilionCloth='CC4432',Storm='2A3D53',Sake='FFFCE5',HouseGold='E7AF48',Pearl='FCF0D6')
FIBRE.update(['DinerApron','VermilionCloth'])
def glide(t):return pulse(t,.056,.396,.552,.955)
def mover(b,name,p,angle=None,axis=Y,**kwargs):return b.moving(name,p,angle,axis,par=b.layer,**kwargs)
def pot(b,p,r,h,m='CobaltBowl',trim='Pearl',foot='Ceramic',full=None):
 # A turned bowl with an actual inside and foot ring. Return the top surface of the contents.
 with b.local(p):
  profile=[(0,.432),(.071,.438),(.114,.417),(.153,.484),(.203,.572),(.294,.69),(.392,.772),(.549,.867),(.726,.944),(.904,.991),(.962,1),(.994,.99),(1,.972),(.988,.948),(.944,.935),(.762,.9),(.591,.831),(.437,.742),(.353,.676),(.244,.494),(.201,.281)]
  if b.lite:
   profile=profile[::2]
   cols=[foot,m,m,m,trim,m,trim,foot,foot,foot]
  else:cols=[foot,foot,m,m,m,m,m,m,trim,m,m,m,trim]+[foot]*7
  b.lathe(Z,[(h*v,r*u)for v,u in profile],cols)
  if full:b.disc((0,0,h*.777),r*.931,h*.125,full,UP,bev=.003)
 return p[2]+.8395*h
def saucer(b,p,r,m='Pearl',rim='CobaltBowl'):
 h=r*.174
 with b.local(p):
  b.lathe(Z,[(0,.627*r),(.33*h,.706*r),(.71*h,.972*r),(.884*h,r),(h,.981*r),(.895*h,.934*r),(.632*h,.792*r),(.502*h,.665*r)], [m,m,rim,rim,m,m,m])
 return p[2]+h*.502
def pressed(b,w=.467,d=.385,h=.066,m='JadePan',rim='HouseGold',feet=True,dial=False):
 a=.013 if feet else 0
 if feet:
  for k in SIDES:
   for j in SIDES:b.disc((k*w*.371,j*d*.345,.008),.022,.016,'CoalPan',UP,n=11,bev=.002)
 b.chamfer((0,0,.5*(h+a)),(w,d,h-a),m,min(w,d)*.155,.009)
 b.chamfer((0,0,a+(h-a)*.35),(w+.003,d+.004,.005),rim,min(w,d)*.156,.0014)
 if dial:
  p=(w*.222,-d*.5,.615*h)
  b.disc(p,.021,.014,'Brass',Y)
  b.disc(plus(p,(0,-.012,0)),.015,.018,'CoalPan',Y,bev=.003)
  if b.detail:b.plate(plus(p,(.003,-.021,.006)),(.003,.002,.009),'Oyster',.001,.0004)
 return h
def brassfeet(b,p,w,d,h,m='Teak'):
 with b.local(p):
  for k in SIDES:
   for j in SIDES:
    b.lathe((k*w*.5,j*d*.5,0),[(0,.017),(.009,.019),(h*.292,.016),(h*.414,.012),(h*.877,.022),(h,.022)],['Brass',m,m,m,'Brass'])
def seat(b,w=.482,d=.381,m='Teak',trim='Old',h=.032,rounding=.038):
 b.chamfer((0,0,h*.5),(w,d,h),m,rounding,.007)
 if trim:
  for k in SIDES:
   b.chamfer((k*(w*.5-.037),0,h-.0015),(.009,d-.051,.006),trim,.004,.001)
 return h
def hinge(b,p,size=.094,r=.012,axis=X,m='Brass'):
 b.disc(p,r,size,m,axis,n=15,bev=r*.19)
 for k in SIDES:
  b.disc(plus(p,scale(axis,(size-.012)*.5*k)),r*1.3,.011,'Gold',axis,n=14,bev=.001)
def finial(b,p,r=.023,m='Teak'):
 with b.local(p,s=r):
  b.lathe(Z,[(-.119,.62),(.149,.64),(.327,.46),(.611,.592),(.73,.861),(.98,.92),(1.161,.668),(1.216,.41)],['Brass','Brass',m,m,m,m,m])
def wheel(b,p,r,axis=Y,m='IronPan',count=4,handle=True):
 with b.at(p,axes=side_frame(axis)):
  b.loop(Z,r,.073*r,m,UP)
  b.disc(Z,.207*r,.323*r,'Brass',UP)
  for q in around(count,r):b.rod2(Z,q,.068*r,m)
  if handle:
   b.rod2((r,0,0),(r,0,.913*r),.072*r,'Brass')
   b.disc((r,0,.649*r),.134*r,.661*r,'Chestnut',UP,bev=.004)
def cylinders(b,p,r,h,m='CoalPan',lining='IronPan',band='Brass',thick=.011):
 # Straight-sided metal pot, rolled rim and an inset base.
 with b.local(p):
  b.lathe(Z,[(0,.861*r),(.004,.933*r),(.013,.984*r),(.021,r),(h-.021,r),(h-.014,r+.003),(h-.01,r+.003),(h-.006,r),(h-.005,r),(h,r-.003),(h,r-thick+.004),(h-.005,r-thick),(h-.021,r-thick),(.031,r-thick),(.022,r-.015),(.017,r-.026)], [m,m,m,m,band,band,band,m,m,lining,lining,lining,lining,lining,lining])
def grab(b,p,r,axis=X,m='Teak'):
 # Clear span is 2r. Brass shoulders socket into a hardwood handle.
 with b.local(p,yaw=90 if axis==Y else 0):
  for s in SIDES:
   b.bend([(s*r,0,-.004),(s*r,0,.027),(s*(r-.011),0,.036),(s*(r-.032),0,.036)],.0063,'Brass')
  b.disc((0,0,.036),.011,2*r-.043,m,X,bev=.003)
def onion(b,p,s=.015,tilt=0,m='Chive'):
 with b.local(p,tip=tilt):b.sleeve(Z,.54*s,s,.008,m,bead=.001)
def sprout(b,p,w=.048):
 for j in range(3):
  with b.local(p,yaw=j*109,roll=-(16+12*j)):
   b.oval((.39*w,0,.0),(.59*w,.266*w,.129*w),'GreenHeart' if j==1 else 'Chive')
def egg(b,p,tilt=17,yaw=-16,s=1):
 with b.local(p,tip=tilt,yaw=yaw,s=s):
  b.oval((0,0,-.009),(.039,.047,.019),'Pearl')
  b.oval((0,-.006,.007),(.024,.025,.009),'Yolk')
  if b.detail:b.oval((-.009,-.013,.014),(.004,.002,.002),'Yuzu')
def roll(b,p,r=.044,tilt=0,yaw=0):
 with b.local(p,tip=tilt,yaw=yaw):
  b.disc(Z,r,.018,'HoneyPork',UP,bev=.0031)
  b.disc((0,0,.0062),.915*r,.008,'Pork',UP,bev=.002)
  ns=b.lod(37,19,12)
  points=[]
  for j in range(ns):
   a=j/ns*TAU*2.287;f=(.146+.676*j/ns)*r
   points.append((f*cos(a),f*sin(a),.0105))
  b.bend(points,.0022,'Fat'if tilt>12 else 'Miso',7)
def hot(b,p,r,h,m='VermilionPan'):
 b.lathe(p,[(0,r*.83),(.015,r),(.051*h+.021,r),(.666*h,.974*r),(.771*h,r),(h-.009,r),(h,r-.006)], ['CoalPan',m,m,'Brass',m,'IronPan'])
 b.disc(plus(p,(0,-r,h*.519)),.018,.018,'Brass')
 b.disc(plus(p,(0,-r-.013,h*.519)),.013,.02,'Pitch')
def flame(b,p,r):
 for j in range(10 if b.detail else 6):
  with b.local(p,yaw=j*(36 if b.detail else 60)):
   q=(r,0,.015);b.oval(q,(.009,.012,.021),'GlowAmber')

