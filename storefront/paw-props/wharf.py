"""Compact play mechanisms. Native coordinates use the south edge as the front."""
from joinery import *
from exporter import writekit
FRONT=(0,-1,0)
P.update(Burlap='CA985E',Sail='F5E2B4',Sage='528176',Salt='F1D7A0',Wear='E1A566',Water='365F63',LightSisal='E9BE80',AgedSisal='B77946',WornSisal='C78F55',NewSisal='DCAA6D',Marker='CB5034',Spindle='C58642')
FIBRE.update('Burlap Sail Sage Salt LightSisal AgedSisal WornSisal NewSisal Marker'.split())
def dab(b,point,axis,roll,r0,r1,h,mat):
 with b.at(point,axes=side_frame(axis)):
  with b.at(rot=roll):
   b.chamfer(Z,(r0,r1,h),mat,r1*.46,.0006,2)
def plinth(b,p,w,d):
 x,y,z=p
 b.chamfer((x,y,z+.035),(w,d,.07),'Chestnut',.056,.007)
 b.chamfer((x,y,z+.081),(w-.046,d-.046,.034),'Sea',.048,.005)
 for s in SIDES:
  for t in SIDES:
   b.screw((x+s*(w*.5-.084),y+t*(d*.5-.084),z+.098),.0125,UP)
def grab(b,point,span=.143,h=.082,mat='Marker',th=.014):
 x,y,z=point
 half=span*.5
 pts=[(x-half,y+.014,z),(x-half*.97,y-.027,z-.007),(x-half*.74,y-h*.86,z-.009),(x-half*.46,y-h,z-.007),(x+half*.39,y-h*1.018,z-.005),(x+half*.69,y-.9*h,z-.007),(x+half*.96,y-.032,z-.005),(x+half,y+.014,z)]
 b.rope(pts,th,mat,6 if b.lite else 9,guide=UP)
 for s in SIDES:
  b.dowel((x+s*half,y-.003,z),th*1.38,.021,'Brass',FRONT,.002,n=10)
def matfield(b,w,d,base,c):
 x,y,z=c
 count=12 if b.lite else 26
 b.chamfer((x,y,z-.021),(w+.014,d+.006,.023),'Burlap',.025,.004)
 for i in range(count):
  v=y+(i-(count-1)/2.)*(d/count)
  b.chamfer((x,v,z-.009),(w-.015,d/count-.00095,.018),('NewSisal','LightSisal','NewSisal','NewSisal','WornSisal')[i%5],.008,.003,1)
 for s in SIDES:
  b.chamfer((x+s*(w*.5-.004),y,z-.011),(.024,d+.012,.021),'Sail',.009,.002,1)
  if b.lite:continue
  for i in range(11):
   b.box((x+s*(w*.5-.003),y+(i-5)*d/11,z-.00045),(.005,.025,.0013),'Burlap',.0004)
  # Short claw tracks with fine curled ends lying on the cord.
  for a in range(3):
   u=s*.093+(a-1)*.017
   start=(a*.033+s*.028)*.639
   yy=y+start
   for i in range(3):
    b.rope([(x+u+.003*t+.002*sin((i+t)*4.3),yy+i*.049+.047*t,z-.0011+.0016*sin(t*pi))for t in graded(0,1,4)],.0015,'Patch' if a<2 else 'Thread',5,guide=X)
def slide(lite=False):
 b=Kit('SlidePad',lite)
 # The sled travels towards +Z, guided by bored cheeks and a pair of parallel brass runners.
 with b.part('Rails',note='Twin brass runners and two timber end stops. Keep the long channel clear.'):
  for x in (-.284,.284):
   b.chamfer((x,0,.031),(.094,1.266,.062),'Chestnut',.033,.006)
   b.box((x,0,.068),(.064,1.206,.024),'Rim',.004)
   b.dowel((x,0,.144),.015,1.167,'Brass',Y,n=12)
   for s in SIDES:
    b.chamfer((x,.567*s,.12),(.091,.092,.132),'Fir',.017,.007)
    b.dowel((x,.611*s,.144),.023,.018,'Oxide',Y,.004,n=10)
    b.screw((x,.621*s,.144),.014,(0,s,0))
  for y in (-.55,.55):
   b.chamfer((0,y,.049),(.573,.107,.07),'Paint',.023,.006)
  for i in range(5):
   b.chamfer((0,(i-2)*.184,.053),(.523,.179,.047),('Teak','Teak2','Teak3')[i%3],.015,.004,1)
  b.mark((0,.319,.076),UP,.073)
  for x in (-.163,.163):
   for i in range(3):b.dowel((x,.365-i*.066,.076),.015,.006,'Rim' if i else 'Flag',UP,n=10)
 with b.part('Sled',(0,.21,.208),note='Move towards +Z by up to 0.42 m. The working face travels with the sled.'):
  b.chamfer((0,.21,.143),(.489,.658,.063),'Sea',.031,.008)
  b.chamfer((0,.21,.173),(.455,.599,.017),'Rim',.023,.004)
  matfield(b,.426,.558,.175,(0,.21,.208))
  for x in (-.284,.284):
   for i in (-1,1):
    y=.21+i*.224
    b.mount((x,y,.144),.017,.036,.107,'Rim',Y,n=12)
    for t in SIDES:b.mount((x,y+t*.039,.144),.034,.039,.02,'Gold',Y,n=12)
    b.box((x*.843,y,.143),(.049,.072,.05),'Fir',.004)
  for s in SIDES:
   b.chamfer((0,.21+s*.307,.18),(.468,.047,.033),'Teak2',.013,.004)
   for x in (-.188,.188):b.screw((x,.21+s*.307,.197),.009,UP)
  grab(b,(0,-.115,.143),.137,.063)
  b.add('SlideGrip',(0,-.178,.136),'Sled','Painted webbing midpoint')
  b.add('SlideFace',(0,.21,.208),'Sled','Sisal centre. Working width 0.39 m and usable length 0.54 m.')
 b.notes=dict(surface=[.39,.54],travel=[0,.42])
 return b
def column(b,z0,z1,r):
 # A continuous two-tone helix with one visible tracer near the bottom splice.
 n=round((z1-z0)/.032)
 step=(z1-z0)/n
 b.dowel((0,0,(z1+z0)/2),r-.009,z1-z0+.024,'AgedSisal',bevel=.004,n=12 if b.lite else 20)
 if b.lite:
  for j in range(n//2):
   b.dowel((0,0,z0+(2*j+1)*step),r+.012,step*1.96,'Sisal'if j%3!=0 else 'Manila',n=12)
 else:
  segs=24
  path=[(r*sin(t),-r*cos(t),z0+step*t/TAU) for t in graded(0,n*TAU,n*segs)]
  b.rope(path,step*.488,['Manila'if (j//segs)%7 not in (0,4)else 'NewSisal'for j in range(n*segs)],8,guide=UP)
  # Twine tucks between the top coils, away from the moving swivel.
  for i in range(4):
   v=z0+step*(n-4+i)
   b.rope([((r+.013)*sin(t),-(r+.013)*cos(t),v+step*t/TAU+.008*cos(t*6)) for t in graded(-.32,.47,10)],.0026,'Fray' if i!=2 else'LightSisal',5,guide=UP)
 for z in (z0,z1):
  b.dowel((0,0,z),r+.024,.057,'Paint',bevel=.007)
  b.dowel((0,0,z+.006),r+.028,.019,'Brass')
def post(lite=False):
 b=Kit('RopePost',lite)
 with b.part('Mooring',note='Climb the rope core to the teak perch. Keep a radius of 0.98 m clear for the bobber.'):
  plinth(b,Z,.706,.706)
  b.turned([(.082,.211),(.126,.213),(.152,.181),(.187,.148),(.203,.133)],'Fir',b.n)
  column(b,.225,1.261,.116)
  b.dowel((0,0,1.39),.083,.221,'Chestnut',n=18)
  b.dowel((0,0,1.309),.128,.041,'Brass',bevel=.004)
  b.dowel((0,0,1.466),.126,.05,'Brass',bevel=.004)
  b.dowel((0,0,1.5),.211,.044,'Rim',bevel=.006)
  b.chamfer((0,0,1.555),(.859,.855,.083),'Fir',.127,.009)
  for i in range(5):
   b.chamfer((0,(i-2)*.164,1.610),(.79 if i in (0,4) else .837,.161,.04),('Teak','Teak2','Teak3','Teak','Teak2')[i],.051 if i in(0,4)else .019,.006,2)
  for s in SIDES:
   b.screw((s*.216,-.43,1.558),.013)
  b.add('Perch',(0,0,1.63),'Mooring','Perch plane. Comfort area 0.74 m square.')
  b.add('ClimbFace',(0,-.132,.712),'Mooring','Rope core faces out radially from the central shaft')
 with b.part('Yardarm',(0,0,1.386),note='Swivel freely about local Y. The cork is a child of this node.'):
  b.mount((0,0,1.386),.087,.123,.095,'Sea',n=18)
  b.chamfer((.391,0,1.386),(.585,.087,.076),'Teak',.033,.006)
  for x in (.143,.565):
   b.box((x,0,1.386),(.036,.097,.088),'Brass',.006)
  b.dowel((.637,0,1.362),.046,.083,'Rim',bevel=.003,n=12)
  b.dowel((.637,0,1.322),.021,.020,'Gold',bevel=.003,n=10)
  b.dowel((.637,0,1.281),.012,.093,'Iron',X,n=10)
  for s in SIDES:
   b.box((.637+.034*s,0,1.302),(.014,.038,.06),'Brass',.004)
   b.dowel((.637+.046*s,0,1.281),.015,.015,'Gold',X,n=10)
 with b.part('Cork',(.637,0,1.281),'Yardarm','Swing about local X, up to 0.61 rad each side.'):
  b.mount((.637,0,1.281),.014,.025,.034,'Oxide',X,n=12)
  b.dowel((.637,0,1.014),.0095,.505,'Manila',n=8)
  b.dowel((.637,0,.754),.023,.064,'AgedSisal',bevel=.005,n=10)
  b.turned([(.492,.024),(.503,.037),(.545,.066),(.595,.079),(.619,.079),(.66,.073),(.681,.063),(.722,.036),(.738,.023)],
    ['Rim','Fir','RedShade','Cream','Flag','Cream','Flag','Rim'],b.n,(.637,0),smooth=True)
  b.dowel((.637,0,.49),.027,.04,'Brass',bevel=.004,n=12)
  for j in range(5):
   a=TAU*j/5
   b.rope([(.637+.012*cos(a),.012*sin(a),.482),(.637+.022*cos(a),.022*sin(a),.451),(.637+.034*cos(a+.2),.034*sin(a+.2),.412-.013*sin(a))],.0088,'Manila'if j!=3 else'Marker',6)
  b.add('Bop',(.637,0,.607),'Cork','Strike the painted bobber here. Nominal radius 0.079 m.')
 b.notes=dict(perchHeight=1.63,pivotRadius=.637,corkRadius=.079,tipDrop=.883)
 return b
if __name__=='__main__':
 for fn in (slide,post):writekit(fn)
