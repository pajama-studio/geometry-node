"""The neighbours. Arm continuity and the two-handed tray pivot share the same bind pose."""
from mascots import *
def face(b,origin,mode,skin,hair,m,elder):
 with b.local(origin):
  b.oval(Z,(.226,.202,.243),skin,n=b.lod(24,14,9),l=b.lod(16,9,6))
  b.oval((0,.052,.104),(.239,.206,.187),hair)
  for s in SIDES:
   b.oval((s*.210,.008,-.01),(.043,.039,.061),skin)
   b.oval((s*.212,-.019,-.011),(.024,.016,.041),'Ear')
   b.oval((s*.186,-.057,.109),(.053,.081,.109),hair)
   button_eye(b,(s*.082,-.185,.0),.786)
   if not b.far:
    b.oval((s*.128,-.151,-.057),(.035,.014,.017),'Rosy')
    b.bend([(s*.058,-.191,.066),(s*.091,-.18,.076),(s*.121,-.164,.072)],[.008,.011,.007],hair)
   if elder:
    b.loop((s*.089,-.218,-.016),.064,.007,'Brass',Y)
    b.rod2((s*.151,-.216,.0),(s*.224,-.013,.019),.006,'Brass')
    b.peb((s*.214,-.018,-.066),.019,'Gold')
  if elder:
   b.arc((0,-.219,-.015),X,UP,.027,.014,.006,'Brass',14,167)
   b.oval((.048,.169,.255),(.138,.122,.131),hair)
   b.loop((.049,.119,.195),.107,.014,'Wine',UP)
   for j in [-2,-1,0,1,2]:
    with b.local((j*.072,-.10+.012*abs(j),.186-.008*abs(j)),roll=28-6*j):
     b.oval(Z,(.076,.063,.107),hair if j else 'Cloud')
  else:
   with b.local((-.074,-.119,.158),roll=61):
    b.oval(Z,(.054,.058,.129),hair)
   if mode=='baker':
    b.lathe((0,0,.191),[(0,.224),(.066,.227),(.118,.21),(.121,.19)],'Cream')
    for j in range(7):
     with b.at(rot=j*TAU/7):b.oval((0,.148,.324+.02*cos(j)),(.128,.116,.109),'Oyster')
    b.oval((0,0,.347),(.178,.173,.108),'Oyster')
   elif mode=='watch':
    b.oval((0,0,.228),(.246,.205,.126),m)
    b.plate((0,-.182,.192),(.363,.146,.042),m)
    for s in SIDES:
     b.loop((s*.089,-.218,-.016),.061,.006,'Ink')
     b.rod2((s*.151,-.216,.0),(s*.224,-.013,.019),.006,'Ink')
    b.arc((0,-.219,-.005),X,UP,.031,.014,.006,'Ink',8,172)
   elif mode=='harbour':
    b.oval((.133,-.047,.142),(.094,.085,.086),hair)
   else:
    b.oval((.093,-.072,.197),(.146,.129,.103),hair)
  b.oval((0,-.192,-.037),(.035,.041,.034),skin)
  b.arc((0,-.184,-.087),X,UP,.041,.013,.0055,'Wine',185,352,8)
def standing(b,mode,tilt):
 elder=mode=='gardener';skin='SkinB'if mode=='baker'else 'Skin';hair='Nickel' if elder else 'Chocolate' if mode=='watch' else 'Coffee'
 jacket={'baker':'Oyster','gardener':'Rose','watch':'Wedge','barber':'SeaGlass'}.get(mode,'Flake')
 apron={'baker':'Sea','gardener':'Leaf','watch':'Leather','barber':'Harbour'}.get(mode,'Wine')
 floor=(.134 if not b.far else .1235)-b.z
 with b.group('Resident',(0,.787,floor)):
  # One softly tapered trouser leg through the flexed knee.
  for s in SIDES:
   y=.783+s*.053
   boot=(s*.139,y-.033,floor)
   with b.local(boot,yaw=s*8):
    b.chamfer((0,0,.021),(.187,.32,.042),'Coffee',.074,.006)
    b.chamfer((0,0,.066),(.181,.314,.074),'Leather',.069,.021)
    b.oval((0,.047,.095),(.089,.111,.074),'Leather')
   pts=[(s*.137,y+.012,floor+.109),(s*.14,y+.004,floor+.193),(s*.139,y-.034,floor+.34),(s*.132,y-.021,floor+.42),(s*.117,.796,-.026),(s*.116,.796,.071)]
   b.bend(pts,[.077,.081,.085,.093,.116,.112],'Harbour',b.lod(14,10,7))
   b.dowel((s*.138,y+.01,floor+.135),.088,.056,'SlateBlue')
  with b.at((0,.801,0)):
   b.lathe(Z,[(-.102,.204),(-.066,.232),(.124,.212),(.273,.225),(.393,.236),(.47,.211),(.513,.118)],jacket)
   b.lathe(Z,[(.46,.102),(.536,.115),(.579,.112),(.619,.086),(.631,.076)],skin)
   b.lathe(Z,[(.48,.117),(.51,.145),(.553,.116)],apron)
   b.plate((0,-.217,.225),(.32,.041,.406),apron,.056)
   b.lathe(Z,[(-.208,.257),(-.12,.256),(.065,.234),(.091,.229)],apron)
   for s in SIDES:
    b.rod2((s*.129,-.219,.389),(s*.116,-.05,.514),.022,apron)
    b.disc((s*.123,-.243,.392),.015,.013,'Gold')
   if b.detail:
    b.plate((0,-.241,.185),(.224,.016,.107),'Rim'if mode=='baker'else jacket,.027)
    b.block((0,-.25,.238),(.206,.008,.012),'Cream')
 with b.moving('Gaze',(0,.803,.571),lambda t:9+tilt(t),axis=X):
  face(b,(0,.749,.794),mode,skin,hair,apron,elder)
 return skin,jacket
def wristpair(b,skin,jacket,lift):
 with b.moving('Sleeves',(0,.781,.432),lift,X,note='Common shoulder line, with an uninterrupted bend through each elbow'):
  for s in SIDES:
   # A broad shoulder is seated in the jacket. Narrow the wrist, sweep through the elbow.
   pts=bezier([(s*.177,.783,.413),(s*.343,.774,.424),(s*.427,.626,.192),(s*.438,.516,.174),(s*.429,.396,.184),(s*.417,.332,.185)],b.lod(14,9,6))
   b.bend(pts,graded(.103,.065,len(pts)-1),jacket,b.lod(14,10,7))
   b.dowel((s*.419,.347,.185),.073,.076,'Cream'if jacket!='Oyster'else 'Linen',Y,.008)
   b.rod2((s*.417,.328,.186),(s*.407,.277,.175),.049,skin,.044)
 with b.moving('Grip',(0,.288,.181),lambda t:-lift(t),X,par='Sleeves',note='Both hands and the tray share a level carrier'):
  for s in SIDES:
   b.oval((s*.412,.225,.174),(.049,.095,.047),skin)
   # Finger pads wrap the underside. The thumb rests above the lip, across the palm.
   for i in range(4):
    y=.158+i*.030
    w=[.0136,.0144,.014,.0125][i]
    q=(s*[.334,.323,.329,.341][i],y,.133)
    b.bend([(s*.412,y+.016,.179),(s*.415,y+.002,.144),(s*.391,y,.126),(s*.361,y,.129),q],[w*1.21,w*1.073,w,w*.96,w*.94],skin,b.lod(9,6,5))
    b.peb(q,(w,w,w),skin)
   b.bend([(s*.406,.257,.186),(s*.395,.243,.212),(s*.376,.219,.222),(s*.344,.201,.215)],[.023,.022,.019,.017],skin)
   b.peb((s*.344,.201,.215),.017,skin)
def tray(b,skin,jacket,lift,load,mat='Teak2'):
 wristpair(b,skin,jacket,lift)
 with b.at(layer='Grip'):
  b.chamfer((0,.121,.172),(.754,.389,.049),mat,.043,.005)
  for y in (-.061,.303):b.block((0,y,.216),(.688,.022,.051),mat,.006)
  for i in range(2):
   for j in (-1,1):b.nail((j*.298,-.073,.2+i*.023),.006,'Brass')
  with b.at((0,.122,.1965)):load(b)
