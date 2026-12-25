
from shopmodel import *
@item('Bread-counter','Paneled shop counter')
def counter(g):
    # Countertop has a flat 148 x 94 cm work surface, 88 cm above finished floor.
    g.cube('Plinth',night,(0,0,4),(139.4,85.6,8),.58)
    g.cube('Carcass',pine,(0,0,45.8),(142.4,87.4,78.1),.64)
    for y in [-1,1]:
      for i,x in enumerate((-47,0,47)):
       g.cube('Field',lagoon,(x,43.88*y,36.8),(42.17,1.32,50.46),.45)
       for j in range(7):
        g.cube('Reed','509483',(x+5.84*(j-3),44.55*y,36.8),(5.76,.93,49.33),.224)
       g.cube('Drawer',night,(x,43.9*y,73.4),(42.55,1.45,14.1),.67)
       g.cube('Drawer face','438477',(x,44.8*y,73.4),(41.88,1.34,13.46),.44)
       g.cube('Label holder',brass,(x,45.63*y,75.29),(10.4,.52,3.98),.235)
       g.cube('Ticket',cream,(x,45.91*y,75.29),(8.48,.091,2.87),.043)
       for s in [-1,1]:g.pod('Screw',bark,(x+s*4.71,45.903*y,75.28),(.195,.081,.195),seg=10,bands=6)
       g.cord('Pull',brass,[(x+u,yy*y,71.39) for u,yy in [(-4.19,45.14),(-4.19,46.55),(-3.76,47.31),(-3.16,47.43),(3.17,47.43),(3.69,47.31),(4.17,46.47),(4.17,45.1)]],.353,(0,0,1),14)
      g.cube('Apron',night,(0,44.4*y,82.24),(142.88,2.5,2.55),.61)
      g.cube('Inlay',brass,(0,45.52*y,82.74),(141.83,.58,.36),.125)
    for x in [-1,1]:
      g.cube('Side inset','428274',(x*71.08,0,45),(1.8,79.7,67.5),.66)
      for y in [-1,1]:g.cube('Corner post',pine,(x*70.64,y*43.19,45.5),(4.67,4.67,77.3),.765)
    g.cube('Base molding',pine,(0,0,8.6),(145.8,90.5,3.6),.695)
    g.cube('Oak skirt',bark,(0,0,84.1),(148.7,94.8,2.14),.557)
    g.cube('Worktop',elm,(0,0,86.31),(151.4,97.2,3.38),.61,corner=2.54,q=6)
    g.cube('Banding',honey,(0,0,85.59),(151.43,97.23,.41),.131,corner=2.53,q=6)
    # Light scoring on the front edge and a pair of offset plugs, kept clear of the stage.
    for x,y in [(-70,-42),(70,-42),(70,42),(-70,42)]:g.pod('Dowel',oak,(x,y,87.99),(.75,.75,.026),seg=14,bands=6)
    for j in [1,2,4,7,9,14,16]:
     g.pod('Knife mark',oak,(-15-j*.446,-48.586,87.069-j*.021),(.466+.15*(j%3),.037,.06),aim(0,-j*1.34),seg=12,bands=8)
@item('Cake-stand','Scalloped cake stand',.36)
def plate(g):
    g.lathe('Foot',lagoon,(0,0,0),[(0,6.61),(.196,6.87),(.658,6.86),(.81,6.66),(1.57,4.82),(2.66,2.97),(3.62,2.64),(6.62,2.64),(7.88,3.3),(8.65,5.2),(9.12,5.51)],seg=48)
    g.lathe('Plate',cream,(0,0,0),[(8.82,7.76),(9.02,11.52),(9.32,12.88),(9.96,14.42),(10.58,14.93),(10.83,14.96,gold),(10.96,14.89,gold),(10.97,14.73),(10.87,14.53),(10.12,13.67),(10,12.23),(10,8.41)],seg=80)
    g.loop('Bead',milk,(0,0,6.17),2.72,.31)
    for i in range(32):
     a=i*tau/32
     g.pod('Petal',cream,(14.38*sin(a),14.38*cos(a),10.42),(1.57,.878,.41),rot=aim(z=-i*360/32),seg=16,bands=8)
@item('Pastry-bag','Folded kraft bag')
def bag(g):
    g.lathe('Kraft',elm,(0,0,0),[(0,(6.4,4.3)),(.67,(7.1,4.7)),(16.37,(6.75,4.49)),(19.42,(6.71,3.96)),(23.18,(6.47,1.01)),(24.37,(6.32,.5))],seg=28)
    g.cube('Roll','ca8b4c',(0,.29,23.27),(12.92,1.77,3.25),.471)
    g.cube('Tape',ecru,(0,1.039,23.17),(2.43,.49,3.31),.123)
    g.pod('Seal',clay,(0,-4.463,11.96),(3.37,.418,3.3),power=.933)
    g.pod('Paw',cream,(0,-4.832,11.31),(1.396,.113,1.135),power=.852)
    for j in range(4):
      g.pod('Toe',cream,((j-1.5)*.998,-4.78,12.92+.37*(1-abs(j-1.5))),(.38,.145,.574),aim(y=(j-1.5)*21),seg=14,bands=10)
@item('Sprig','Potted basil')
def herb(g):
    g.lathe('Clay pot',clay,(0,0,0),[(0,6.52),(.35,6.91),(11.87,8.94),(12,9.67),(14.16,9.91),(14.49,9.53),(14.46,8.98),(14.12,8.76),(12,8.39),(11.8,8.29)],seg=46)
    g.lathe('Soil','603d29',(0,0,0),[(11.76,8.42),(12.43,8.62),(12.6,7.91),(12.81,4.43)],seg=42)
    for j in range(10):
     a=j*2.4;d=5.9+3.6*sin(j*2.78);h=16.8+12.4*(1-j/10)
     line=[V3((d*cos(a)*t,d*sin(a)*t,11.96+(h-11.96)*(1-(1-t)**1.48)))for t in np.linspace(0,1,11)]
     g.cord('Stem','578249',line,.182,axis=(1,0,0),seg=9)
     for k in range(3):
      b=a+[-1.18,1.33,0][k]
      R=aim(y=3-15*cos(j),z=degrees(b));base=line[[6,8,10][k]]
      origin=base+R@V3((2.51,0,0))
      g.pod('Leaf',['698947','578752','8dac62','548244'][(j+k)%4],origin,(3.64,1.98,.499),R,power=1.085,seg=14,bands=8)
      g.cord('Vein','a3b564',[origin+R@V3(v)for v in [(-2.8,0,.27),(-1.04,0,.466),(1.8,0,.388),(2.61,0,.283)]],.085,axis=(0,1,0),seg=7)
@item('Cafe-window','Open serving window')
def window(g):
    # Open sash. No black glass or opaque substitute.
    for x in [-48,-16,16,48]:
     g.cube('Upright',pine,(x,0,37.5),(3.1 if abs(x)>17 else 1.9,4.16,73.8),.356)
    for h in [3.83,54.61,73.28]:g.cube('Rail','36736b',(0,0,h),(98.95,4.68,2.39 if h==54.61 else 4.24),.344)
    g.cube('Sill',pine,(0,0,1.54),(106,11.8,3.08),.677)
    g.cube('Fascia',night,(0,0,77.64),(104.5,7.1,6.3),.459)
    for i in range(13):
     x=(i-6)*8
     shade=cream if i%2 else clay
     g.cube('Canvas',shade,(x,-7.94,76.09),(8.02,15.82,1.4),.18,aim(x=27.5))
     g.cube('Drop',shade,(x,-14.76,69.82),(8.02,1.04,5.14),.213)
     g.pod('Scallop',shade,(x,-14.755,67.633),(4.01,.529,3.99),power=.856)
    for s in [-1,1]:
     g.cord('Arm',brass,[(48*s,-1.58,58),(48*s,-14.61,71.762)],.55,axis=(1,0,0),seg=14)
