from form import *
def display_box(b,w,d,h,shade,trim):
 # Build around a recess. The narrow interior is open to the covered shopfront.
 x=w*.5;y=d*.5;dw=w-2.028;cx=.751
 z0=.737;z1=2.68;L=cx-dw*.5;Rt=cx+dw*.5
 b.box((0,.367,(h+.241)/2),(w,d-.734,h-.241),shade)
 for a,g,z,e in [(-x,L,.241,h),(Rt,x,.241,h),(L,Rt,.241,z0),(L,Rt,z1,h)]:
  b.box(((a+g)/2,-y+.367,(z+e)/2),(g-a,.734,e-z),shade)
 b.box((cx,-y+.718,1.696),(dw,.041,1.95),'Tarnish')
 b.box((cx,-y+.684,1.701),(dw-.068,.044,1.916),'Wheat')
 for side in [-1,1]:
  b.box((cx+side*(dw/2-.013),-y+.329,1.708),(.073,.755,1.948),'Oak')
  b.box((cx+side*(dw/2-.02),-y-.099,1.708),(.146,.227,2.041),trim)
 for z,m in [(.749,trim),(2.644,trim)]:
  b.box((cx,-y+.252,z),(dw+.077,.939,.129),m)
 b.box((cx,-y+.283,.834),(dw,.771,.067),'Oak')
 b.box((cx,-y-.163,.698),(dw+.16,.327,.117),'Sanded')
 b.box((cx,-y-.109,1.699),(dw-.055,.031,1.886),'Clear')
 for k in [-1,1]:b.box((cx+k*dw/6,-y-.162,1.714),(.068,.129,1.871),'Milk')
 b.box((cx,-y-.176,2.134),(dw-.087,.124,.068),'Milk')
 b.box((cx,-y+.193,2.57),(dw-.154,.085,.057),'Light')
 return (cx,-y+.261,.867),dw
def merchandise(b,j,opening):
 c,w=opening
 with b.at(c,layer='Window display'):
  if j==0:
   for x in [-.819,0,.819]:
    b.box((x,.046,.054),(.713,.482,.108),'Chestnut')
    for z,k in [(.236,0),(.504,1)]:
     if k and x>0: continue
     with b.at((x,.025,z),axes=(B,C,A)):
      b.turned([(-.292,.066),(-.225,.129),(.213,.14),(.302,.082)],'Amber' if k else 'Marigold',8)
     for xx in [-.132,0,.132]:
      b.bar((x+xx-.053,-.099,z-.044),(x+xx+.025,-.096,z+.073),.023,'Sail',5)
   b.box((0,.212,.929),(w-.201,.343,.066),'Brawn')
   for i in [-1,0,1]:
    b.box((i*.816,.158,1.057),(.481,.272,.198),'Sail')
    orb(b,(i*.816,.129,1.171),.194,'Oak',7,.767)
  elif j==1:
   for i in [-1,0,1]:
    x=i*.679;h=.753+(.207 if i else 0)
    b.box((x,.173,h/2),(.499,.304,h),['Peacock','Rust','Sea'][i])
    b.box((x,.159,.086),(.594,.426,.172),'Tarnish')
    b.box((x,.164,h),(.608,.433,.112),'Oak')
    face(b,(x,-.018,h-.261),.197,.099,'Milk',12)
    bolt(b,(x,-.072,h-.261),.029,'Tarnish')
    b.bar((x,-.086,h-.261),(x+.151*cos(i*2.17),-.086,h-.261+.151*sin(i*2.17) ),.018,'Iron',5)
    b.bar((x,-.086,h-.261),(x-.034,-.086,h-.124),.016,'Tile',5)
    b.bar((x,0,h-.473),(x,0,.197),.021,'LightBrass',5)
    orb(b,(x,-.026,.231),.077,'Brass')
  elif j==2:
   # Scale model on a little stand, its mast carries two contrasting sails.
   for x in [-.464,.464]:b.box((x,.091,.101),(.119,.218,.202),'Tarnish')
   b.loft([[(-l,-a,z),(l,-a,z),(l,a,z),(-l,a,z)] for l,a,z in [(.601,.094,.201),(.87,.139,.376),(.906,.171,.443)]],['Bottle','Tile'])
   b.cyl((-.085,0,.884),.029,1.041,'Oak',7)
   with b.at(tilt=pi/2):
    b.poly([(-.849,.492),(-.111,.492),(-.111,1.351)],-.027,.053,'Milk')
    b.poly([(-.059,.522),(.765,.522),(-.059,1.234)],-.027,.053,'Tile')
   for x in [-1.383,1.37]:
    for i in range(3):b.cyl((x+i*.1-.1,.112,i*.07+.272),.055,.544+i*.14,'Milk',7)
  elif j==3:
   b.box((0,.205,.604),(w-.064,.46,.063),'Sea')
   for k in [-1,0,1]:
    for a in [0,.633]:
     x=k*.522
     b.cyl((x,.086,a+.044),.188,.087,'Porcelain',10)
     b.cyl((x,.07,a+.192),.106,.254,'Tile' if k==0 else 'Bottle',9,r2=.151)
     wheel(b,(x+.15,.07,.222+a),.086,.03,.067,'Porcelain',9)
  elif j==4:
   for n in range(4):
    x=(n-1.5)*.748
    b.turned([(0,.204),(.088,.222),(.156,.152),(.59,.173),(.709,.238),(.796,.044)],['Iron','Brass','Lamp','Sea','Copper'],8,(x,.106))
    for s in [-1,1]:b.cyl((x+s*.154,.076,.413),.025,.565,'Ink',6)
    wheel(b,(x,.106,.884),.159,.047,.082,'Tarnish',10)
  else:
   for i in range(6):
    x=(i-2.5)*.377
    h=[.77,1.08,.79,.646,1.,1.165][i]
    b.cyl((x,.113,h/2),.133,h,['Sail','Tile','Peacock','Milk','Marigold','Sea'][i],9)
    b.cyl((x,.113,h+.061),.071,.131,'Oak',7)
    b.cyl((x,.113,h/2),.136,.124,'Rope',9)
  for k in [-1,1]:b.box((k*(w*.5-.129),.04,.589),(.084,.194,1.362),'Brass')
def shingles(b,extent,v,rise,h,col):
 # offset the standing seams to follow each roof slope
 for s in [-1,1]:
  v1=(0,0,h+rise-.045);v2=(s*(extent+.31),0,h-.05-rise*.31/extent)
  norml=unit((s*rise/extent,0,1))
  for k in [-.793,-.302,.177,.696]:
   p1=plus(v1,plus((0,v*k,0),scale(norml,.119)))
   p2=plus(v2,plus((0,v*k,0),scale(norml,.119)))
   b.bar(p1,p2,.024,'Copper' if col not in ['Sea','Iron'] else 'Bottle',5)
def roofline(b,u,v,rise,h,col):
 shingles(b,u,v,rise,h,col)
 for s in [-1,1]:
  x=s*(u+.216);z=h-.05-rise*.293/u-.116
  b.bar((x,-v-.273,z),(x,v+.273,z),.074,'Tarnish',7)
  x0=s*(u+.093)
  curve(b,[(x,.656*v,z),(x0,.656*v,h-.579),(x0,.656*v,.539),(x0+s*.17,.656*v,.383)],.056,'Copper',7)
  b.box((x0,.656*v,.598),(.262,.152,.059),'Brass')
  b.box((x0,.656*v,h-.846),(.262,.152,.059),'Brass')
