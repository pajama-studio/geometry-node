"""Vinyl corner and the reading room. Record centre is 3 cm left of deck centre."""
from shopmodel import *
graphite='303038';vinyl='282434';silver='9eadab';ebony='191f26';mint='8cb7a4'
@item('Turntable','Belt-drive turntable')
def phonograph(g):
   for s in [-1,1]:
    for t in [-1,1]:
     g.lathe('Foot',graphite,(s*16.85,t*11.73,0),[(0,2.48),(.17,2.69),(.76,2.69),(1,2.51),(1.69,2.51)],seg=24)
   g.cube('Plinth',oak,(0,0,3.22),(43.6,35.5,3.89),.678,corner=2.31,q=6)
   g.cube('Black plate',graphite,(0,0,5.32),(42.76,34.83,.73),.174,corner=2.09,q=5)
   g.lathe('Platter',ebony,(-3,0,0),[(5.59,13.92),(5.79,15.13),(6.29,15.676,silver),(6.49,15.71,silver),(6.78,15.54),(6.944,15.39),(7.0,14.97),(7,12.62)],seg=80)
   g.lathe('Spindle',silver,(-3,0,0),[(6.68,.263),(8.23,.263),(8.28,.251),(8.32,.17)],seg=18)
   g.lathe('Pivot',silver,(17,12.73,0),[(5.566,2.75),(5.97,2.95),(6.47,2.83),(6.62,2.5,graphite),(8.15,2.31),(8.31,2.058),(8.32,.879),(9.87,.829)])
   g.cord('Tonearm',silver,[(17.01,14.97,9.53),(17,12.67,9.52),(15.34,1.36,9.21),(14.71,-1.57,9.18),(13.92,-3.16,9.15),(12.64,-4.18,9.07),(10.02,-5.66,9.04)],.42,(1,0,0),seg=14)
   g.lathe('Counterweight',graphite,(17.01,14.73,9.53),[(-.68,1.2),(-.51,1.413),(1.54,1.41),(1.71,1.29)],aim(-90),seg=21)
   g.cube('Cartridge',gold,(9.49,-5.77,8.831),(4.31,2.33,1.44),.334,aim(z=17),corner=.511)
   g.lathe('Stylus',silver,(8.98,-5.627,7.287),[(0,.043),(.299,.096),(.872,.187)],seg=12)
   for x,y,r,cap in [(17.28,-12.26,2.172,clay),(17.28,-6.574,1.096,brass),(-18.69,-14.18,1.336,gold)]:
    g.lathe('Switch',graphite,(x,y,5.6),[(0,r),(.69,r),(.72,r*.79,cap),(1.34,r*.79,cap),(1.409,r*.68,cap)],seg=22)
   g.cube('Lifter',ink,(16.82,1.836,7.36),(1.46,1.56,3.43),.334)
   g.cube('Catch',graphite,(16.03,1.832,8.661),(2.97,1.25,.64),.22)
@item('Long-play','Twelve-inch record',.329)
def lp(g):
    g.lathe('Vinyl',vinyl,(0,0,0),[(.036,.348),(.015,.42),(0,5.15),(0,14.913),(.025,15.008),(.085,15.059),(.22,15.06),(.271,15.01),(.287,14.88),(.285,5.13),(.308,5.077,clay),(.31,1.54,clay),(.315,1.45,cream),(.316,.42,cream),(.286,.354,cream)],seg=96,loop=True)
    for j in range(6):g.loop('Track','48404f',(0,0,.284),5.68+j*1.593,.034,seg=96,tube=6)
    g.loop('Label',cream,(0,0,.306),4.77,.043,seg=72,tube=7)
    g.badge('Star',cream,(0,3.07,.289),star(6,1.269,.414),.047)
    for j in range(3):g.cube('Type',cream,(0,-2.48-j*.51,.308),(4.81-.716*j,.211,.021),.007,q=2)
@item('Monitor','Walnut bookshelf speaker')
def speaker(g):
    g.cube('Cabinet',bark,(0,0,16),(18.73,19.64,32),.661,corner=1.014)
    g.cube('Veneer',oak,(0,-.16,16),(18.91,18.71,31.94),.547)
    g.cube('Baffle',graphite,(0,-9.92,16),(17.44,1.043,30.92),.329)
    for z,r in [(22.91,4.747),(10.72,7.311)]:
     g.lathe('Driver',ebony,(0,-10.37,z),[(0,r),(.48,r),(.736,r*.97),(.86,r*.906,silver),(.872,r*.854,silver),(.739,r*.774,graphite),(.841,r*.668,'514853'),(.563,r*.41,'514853'),(.47,r*.32,ebony)],aim(x=90),seg=56)
     g.pod('Dust cap',vinyl,(0,-10.773,z),(r*.339,.843,r*.339))
    g.cube('Plaque',brass,(0,-10.478,2.182),(6.32,.133,.98),.058)
    for i in [-1,1]:
      for j in [-1,1]:
       g.pod('Screw',silver,(i*7.56,-10.412,16+13.66*j),(.187,.109,.187),seg=10,bands=6)
    g.lathe('Bass port',ink,(0,9.71,20.81),[(0,2.33),(.31,2.33),(.36,2.27),(.37,1.96,ebony),(.199,1.91,ebony)],aim(-90))
@item('Stereo-amp','Integrated amplifier',.418)
def amplifier(g):
    for i in [-1,1]:
     for j in [-1,1]:
      g.lathe('Foot',ebony,(i*15.92,j*11.41,0),[(0,2.04),(1.462,2.04)],seg=21)
    g.cube('Case',graphite,(0,0,5.74),(41.65,29.56,9.13),.442)
    for s in [-1,1]:g.cube('Veneer',oak,(21.09*s,0,5.74),(1.161,29.89,9.18),.239)
    g.cube('Panel',silver,(0,-14.85,5.71),(40.73,.609,8.72),.177)
    for u in [-6.08,4.87]:
     g.cube('Meter',ebony,(u,-15.12,6.87),(9.85,.351,4.84),.132)
     g.cube('Dial',cream,(u,-15.35,6.95),(8.83,.228,3.955),.081)
     for i in range(9):g.cube('Tick',clay if i>6 else graphite,(u+3.94*(i/4-1),-15.45,7.967),(.127,.081,.91-.309*(i%2)),.033)
     g.cord('Needle',clay,[(u,-15.457,5.08),(u+(-2.31 if u<0 else .52),-15.47,8.04)],.079,axis=(0,1,0),seg=8)
    for x,r in [(-15.81,3.111),(14.77,3.611)]:
     g.lathe('Dial',ebony,(x,-15.082,5.88),[(0,r),(.172,r),(.268,r*.866,silver), (1.87,r*.821,silver),(1.96,r*.732,silver)],aim(x=90),seg=32)
     g.cube('Mark',ink,(x,-17.05,5.87+r*.531),(.19,.094,1.431),.041)
    for j in range(6):g.cube('Key',clay if j==0 else graphite,(-8.8+3.21*j,-15.51,3.26),(2.34,1.21,.781),.14)
    for j in range(11):g.cube('Vent',ebony,((j-5)*2.15,3,10.304),(.87,14.7,.04),.017,corner=.414,q=2)
@item('Album-jacket','Printed album jacket')
def cover(g):
    g.cube('Sleeve',pine,(0,0,.324),(31.67,31.67,.648),.113,corner=.31)
    g.lathe('Sun',gold,(1.639,3.13,.624),[(0,9.14),(.05,9.14),(.063,9.11)],seg=62)
    for j in range(5):
      g.cord('Sound wave',cream,[(i*.476,-3.44-j*1.95+(1.67-j*.092)*sin(i*.173+.166*j),.682)for i in range(-29,30)],.222,axis=(0,0,1),seg=9)
    g.badge('Spark',cream,(-9.31,9.48,.619),star(4,3,.212),.136)
    g.badge('Spark',cream,(-5.73,11.67,.619),star(4,1.192,.228),.136)
@item('Record-bin','Crate of LP sleeves')
def records(g):
    g.cube('Bottom',oak,(0,0,1.18),(38.54,31.6,2.36),.337)
    for s in [-1,1]:
     g.cube('End',elm,(s*18.32,0,12),(2.13,31.47,24),.341)
     g.cube('Face',elm,(0,s*14.88,10.09),(36.13,1.744,20.18),.374)
     g.cube('Handle',bark,(0,15.81*s,14.13),(12.71,.294,4.52),.144,corner=2.21)
     for x in [-1,1]:
      for y in [3.88,15.17]:g.pod('Nail',ink,(x*17.57,s*15.65,y),(.22,.21,.24),seg=10,bands=6)
    for j in range(21):
      c= [clay,pine,cream,blue,night,ink,brass][(j*3+j//6)%7]
      y=-11.65+j*1.18
      g.cube('Sleeve',c,(.42*sin(j),y,17.93),(31.6,.97,31.58),.166)
      if j in (0,):g.lathe('Moon',gold,(0,y-.438,24.32),[(0,6.84),(.09,6.85)],aim(90),seg=36)
@item('Studio-stool','Timber stool')
def stool(g):
    for s in [-1,1]:
     for t in [-1,1]:
      # Every foot is flat on the floor, even on the splayed legs.
      y=t*14;x=s*14
      g.lathe('Glide',night,(x,y,0),[(0,1.811),(.172,1.921),(1.08,1.82)],seg=20)
      g.cord('Leg',elm,[(x,y,.62),(s*10,t*10,38.32)],[1.69,2.18],axis=(1,0,0),seg=14)
     g.cord('Bar',elm,[(s*12.752,-13,12.36),(s*12.752,13,12.36)],1.041)
     g.cord('Bar',elm,[(-12.51,s*12.49,14.47),(12.51,s*12.49,14.47)],1.041,(0,1,0))
    g.lathe('Seat',elm,(0,0,0),[(37.8,17.82),(38.24,18.481),(39.15,18.73),(40.06,18.73),(40.9,18.45),(41.3,17.96),(41.32,17.66)],seg=56)
@item('Reading-mat','Woven oval rug')
def rug(g):
    g.lathe('Woven field',mint,(0,0,0),[(0,(63,52)),(.177,(63.55,52.52)),(.49,(63.56,52.5)),(.769,(63.24,52.35)),(.84,(62.8,52.06)),(.84,(60.12,49.37)),(.84,(59.9,49.15),cream),(.84,(58.68,47.93),cream),(.84,(58.52,47.77)),(.84,(57.29,46.54)),(.84,(57.15,46.40),pine),(.84,(54.91,44.16),pine),(.84,(54.86,44.11)),(.84,(53.83,43.08))],seg=92)
    for j in range(46):
     a=j*tau/46
     g.cord('Whipstitch',cream,[(62.87*sin(a),52.082*cos(a),.745),(63.48*sin(a+.003),52.5*cos(a+.003),.35),(63*sin(a+.005),52.067*cos(a+.005),.122)],.11,axis=(cos(a),-sin(a),0),seg=7)
@item('Open-book','Open illustrated field guide')
def book(g):
    for side in [-1,1]:
     g.cube('Cover',pine,(side*8.64,0,.293),(17.49,22.63,.586),.161)
     g.cube('Pages',cream,(side*8.4,0,1.218),(16.89,22.16,1.61),.421)
     for k in range(2):g.cube('Page',milk,(side*8.41,0,1.984+k*.183),(16.55,21.89,.208),.099)
    g.cord('Spine',gold,[(0,-11.12,1.174),(0,11.12,1.174)],1.172,axis=(1,0,0),seg=18)
    for k in [-1,1]:
     for j in range(9):
       if k==-1 and j<6:continue
       g.cube('Text',ink,(k*8.41,.341*(25-5*j),2.27),(10.14-1.23*(j%3),.379,.052),.019,q=2)
    g.lathe('Illustration',gold,(-8.53,4.33,2.25),[(0,3.91),(.05,3.91)],seg=40)
    g.badge('Compass',pine,(-8.53,4.33,2.271),star(8,3.81,.32),.061)
    g.cube('Bookmark',berry,(12.81,-10.99,1.942),(2.512,6.53,.13),.049)
