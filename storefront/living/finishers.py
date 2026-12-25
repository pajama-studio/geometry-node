"""Tooling above the standard tin. A centre height of 1.024 m is the contact plane."""
from factory import *
def assemble(b,j):globals()[('seal','buffer','cabinet','ribbon','hammer')[j]](b)
def seal(b):
 plain(b,long=True)
 c='EnamelRed';z=2.028
 gantry(b,z,0,c,.243,.788)
 b.chamfer((0,0,z),(.561,.578,.285),'EnamelRed',.111,.019)
 b.chamfer((0,0,z+.127),(.591,.604,.059),'IronDark',.151,.011)
 b.dowel((0,0,z),.172,.433,'Brass',UP,.016)
 for q in SIDES:
  b.disc((0,.543*q,1.457),.041,1.074,'Steel',UP,bev=.007)
  b.chamfer((0,.656*q,.939),(.283,.333,.137),'IronDark',.058,.008)
  for h in(1.023,1.866):b.disc((0,.543*q,h),.067,.141,'Bronze',UP,bev=.01)
 h=RAM+.411
 with b.link('Ram',Z,move=lambda t:(0,0,-.411*arc(t))):
  b.disc((0,0,h+.735),.094,1.315,'Steel',UP,bev=.009)
  b.disc((0,0,h+1.396),.149,.107,'IronDark',UP,bev=.013)
  b.chamfer((0,0,h+1.442),(.116,.254,.084),'Brass',.057,.008)
  b.chamfer((0,0,h+.192),(.294,1.175,.111),'EnamelRed',.041,.011)
  for k in SIDES:b.disc((0,.543*k,h+.192),.081,.178,'Bronze',UP,bev=.01)
  b.lathe(pad(h),[(0,.184),(.019,.189),(.054,.175),(.071,.217),(.121,.218),(.161,.177),(.173,.154)],['Gold','Brass','Bronze','IronDark','Bottle','Bottle'])
 # The checking hand is coupled to the return stroke.
 dial(b,(0,-.983,2.064),.225)
 with b.link('Force',(0,-1.051,2.064),lambda t:-101+192*arc(t)):
  needle(b,0,-1.051,2.064,.174)
  b.disc((0,-1.037,2.064),.019,.059,'Gunmetal')
def buffer(b):
 plain(b,long=True)
 x=0;y=.793;z=1.994
 post(b,x,y,z,c='WallGreen',w=.207)
 b.chamfer((0,.341,z),(.377,1.011,.172),'WallGreen',.076,.023)
 b.disc((0,0,z),.224,.299,'Gunmetal',UP,bev=.016)
 b.sleeve((0,0,z+.116),.108,.244,.073,'Brass',UP,.009)
 for i in range(4):
  with b.local(Z,yaw=90*i):
   b.block((.169,0,z-.147),(.104,.071,.064),'CopperTrim',.011)
 v=RAM+.281
 with b.link('Polisher',Z,lambda t:1080*t,UP,move=lambda t:(0,0,-.281*arc(t))):
  b.dowel(pad(v+.721),.079,1.219,'Steel',UP,.008)
  b.disc(pad(v+1.337),.141,.111,'Bottle',UP,bev=.015)
  b.rod2((0,0,v+1.384),(.085,0,v+1.384),.017,'Gold')
  b.lathe(pad(v),[(0,.177),(.023,.226),(.061,.231),(.083,.188),(.114,.207),(.151,.199),(.167,.149),(.214,.094)],['WoolWhite','PearlPaint','WoolWhite','EnamelRed','PoppyPaint','CopperTrim','Bronze'])
  for a,c in circ(6):b.disc((a*.126,c*.126,v+.165),.023,.041,'Brass',UP,bev=.004)
 # One fixed helical spring sits round the sliding spindle.
 b.rope([(.138*cos(a),.138*sin(a),z-.133-.0139*a)for a in graded(0,TAU*3.25,b.lod(108,57,42))],.016,'Brass')
 b.sleeve(pad(z-.431),.099,.151,.086,'IronDark',UP,.009)
 b.block((.0,.385,z-.43),(.137,.575,.087),'WallGreen',.009)
def cabinet(b):
 plain(b,long=True,hand=False)
 for a in SIDES:
  y=k=.741*a
  b.plate((0,y,1.298),(1.418,.252,1.308),'Cobalt',.182,.022)
  b.plate((0,.861*a,1.381),(.991,.064,.771),'CopperTrim',.118,.012)
  b.plate((0,.894*a,1.381),(.903,.038,.654),'IronDark',.097,.01)
  for j in range(5):
   b.plate((-.296+.148*j,.922*a,1.377),(.046,.034,.571),'ShellPaint',.019,.005)
  for q in SIDES:
   b.chamfer((q*.746,.607*a,1.375),(.094,.154,1.446),'EnamelRed',.023,.007)
 for a in SIDES:
  x=a*.746
  for j in SIDES:
   b.plate((x+.084*j,0,1.842),(.054,1.331,.544),'EnamelRed',.023,.009)
   for k in SIDES:b.block((x+.076*j,.524*k,1.282),(.032,.108,.736),'CopperTrim',.009)
  b.chamfer((x,0,2.117),(.21,1.343,.06),'CopperTrim',.031,.011)
  with b.link('Door'+pos(a),Z,move=lambda t:(0,0,-.561*arc(t))):
   b.chamfer((x,0,1.739),(.064,1.018,.604),'AshBoard',.027,.007)
   for i in range(5):b.block((x,0,1.5+.117*i),(.081,1.023,.095),'FineWood'if i%2 else'AshBoard',.009)
   b.block((x,0,1.461),(.103,1.03,.066),'Gunmetal',.009)
   for k in SIDES:b.block((x,.517*k,1.707),(.057,.041,.484),'Brass',.004)
 b.chamfer((0,0,1.947),(1.267,1.746,.14),'Cobalt',.095,.016)
 for x in [-.251,.218]:
  b.disc((x,-.751,2.157),.104,.391,'Brass',UP,bev=.016)
  b.disc((x,-.751,2.332),.121,.071,'IronDark',UP,bev=.012)
  b.chamfer((x,0,1.854),(.101,1.222,.066),'GlowGold',.034,.01)
 for k in SIDES:
  b.dowel((.438,.626*k,2.075),.061,.183,'Bronze',UP,.005)
 with b.link('Vent',(.441,0,2.093),lambda t:34*arc(t),Y):
  b.chamfer((0,0,2.089),(.933,1.184,.037),'GlassBlue',.051,.005)
  for k in SIDES:b.chamfer((.437*k,0,2.087),(.07,1.309,.061),'Brass',.026,.006)

def ribbon(b):
 plain(b,long=True)
 h=1.372;x=-.581
 post(b,x,.726,h+.071,c='Bottle',w=.192)
 b.plate((x, .481,h),(.237,.612,.133),'Bottle',.051,.011)
 b.dowel((x,.195,h),.068,.081,'Gold',Y,.006)
 r=.136
 def pull(t):return .524*arc(t,.31,.444,.56,.687)
 with b.link('Bobbin',(x,0,h),lambda t:-pull(t)/r/DEG,Y):
  b.dowel((x,0,h),r,.236,'CanvasTape',Y,.012)
  for k in SIDES:
   b.disc((x,k*.118,h),.181,.033,'Cobalt',Y,bev=.011)
   for u,v in circ(5):b.disc((x+.13*u,k*.139,h+.13*v),.019,.019,'Brass',Y,bev=.005)
  b.disc((x,0,h),.051,.377,'Gold',Y,bev=.009)
  b.plate((x,-.15,h),(.083,.042,.051),'IronDark',.017)
 b.plate((0,.719,1.078),(.946,.141,.097),'Cobalt',.04,.008)
 b.chamfer((.537,.711,1.117),(.201,.18,.939),'Bottle',.042,.009)
 b.dowel((.537,.714,1.594),.132,.066,'Gold',UP,.009)
 b.disc((0,.732,1.344),.046,1.045,'Brass',X,bev=.006)
 with b.link('GaugeSlide',Z,move=lambda t:(pull(t),0,0)):
  b.dowel((-.307,.732,1.344),.082,.174,'IronDark',X,.009)
  b.plate((-.307,.354,1.367),(.112,.77,.133),'EnamelRed',.036)
  b.chamfer((-.307,0,1.213),(.104,.209,.249),'Bronze',.027,.009)
  b.dowel((-.307,0,1.096),.073,.102,'IronDark',UP,.008)
  b.fasten((-.307,-.108,1.176),.029)
 with b.link('Ribbon',(x,0,h-r),size=lambda t:(1+pull(t)/.274,1,1)):
  b.block((x+.137,0,h-r),(.274,.141,.015),'CanvasTape',.003)
  for j in range(8):b.block((x+.07+.020*j,-.037,h-r+.007),(.006,.058 if j%2 else .082,.006),'IronDark',.001)
def hammer(b):
 plain(b,long=True,c='PorcelainBlue')
 x=-.584;z=1.294
 for k in SIDES:
  post(b,x,k*.701,z+.048,c='Bottle',w=.164)
  bearing(b,(x,k*.702,z),.134,.222,'IronDark',Y)
  for j in SIDES:b.rod2((x+j*.331,.693*k,.68),(x+j*.021,.693*k,1.214),.031,'Bronze')
 def swing(t):
  return -34+34*max(arc(t,.317,.399,.411,.521),arc(t,.505,.567,.583,.684))
 with b.link('Mallet',(x,0,z),swing,Y):
  b.disc((x,0,z),.062,1.818,'Brass',Y,bev=.006)
  b.disc((x,0,z),.127,.294,'IronDark',Y,bev=.012)
  b.plate((-.252,0,z),(.936,.137,.106),'Linseed',.063,.01)
  b.dowel((.106,0,1.231),.102,.299,'IronDark',UP,.018)
  b.lathe((.106,0,RAM),[(0,.076),(.021,.082),(.043,.082),(.054,.06),(.083,.062)],['CopperTrim','Brass','CopperTrim','Gold'])
  b.disc((.106,0,1.343),.122,.091,'EnamelRed',UP,bev=.011)
  b.disc((.106,0,1.387),.051,.03,'Steel',UP,bev=.005)
  b.plate((x,-.879,z),(.433,.068,.082),'CopperTrim',.036,.008)
  b.disc((x-.174,-.895,z),.093,.123,'Bronze',Y,bev=.009)

