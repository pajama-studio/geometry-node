"""Wing vein patterns and the little loads carried by foragers."""
from gossamer import *
def flight_pair(b,kind,pivot,w,hue,rib,beatfn,sweepfn,ratio=.316,meet=0,ring=False,dots=False,second=0,thin=False):
 for k in SIDES:
  for f in (True,False)if second else (True,):
   p=(k*pivot[0],pivot[1]+(.024 if not f else 0),pivot[2]-(.0078 if not f else 0))
   def flap(t,k=k,f=f):
    theta=beatfn(t,f,k)
    opening=sweepfn(t,f,k)
    return qmul(qrot(UP,k*DEG*opening),qrot(Y,-k*DEG*theta))
   with b.bone(('Forewing'if f else 'Hindwing')+label(k),p,quat=flap):
    L=w*(1 if f else second)
    M=L*ratio*(.956 if f else 1.18)
    dy=(-.09 if f and second else .374 if second else .142)*L
    shade=hue if not ring else lambda u,v,top:rib if .645<u<.788 else hue
    s=Sail(b,k,p,L,M,dy,shade,rib,.148 if not thin else .081,.737 if f else .331,(-.067 if f else .031)*L,.004 if not thin else .0005,.007 if f else -.002,.0,th=.0023 if not thin else .00186,station=b.lod(24,12,8))
    s.ribcage(rib,3 if f else 2,.00122 if not thin else .00091,True)
    if not thin:
     s.vein((.295,-.814),(.431,.724),rib,.00126,.00104)
     s.vein((.478,.737),(.683,.267),rib,.00104,.00083)
    if dots:
     for i in range(4):s.spot(.226+.189*i,.42*cos(3.141*i),.00515,rib)
def jaws(b,w,d,h,c='Whisker',grip=10,extension=1):
 for k in SIDES:
  q=(.45*w*k,-.67*d,-.35*h)
  with b.bone('Jaw'+label(k),q,lambda t,k=k:k*(1+grip*cycle(t,2)),UP):
   b.rodcurve([q,(.62*w*k,-1.12*d,-.49*h),(.462*w*k,-(1.22+.242*extension)*d,-.753*h),(.021*w*k,-(1.08+.32*extension)*d,-.606*h)],(.221*w,.047*w),c,b.lod(10,6,4))
def leaf_load(b,p,length,wide,green='Sprout',stem='PineWing',roll=-31):
 # A lifted fragment, cut close to the leaf midrib. Bow and veins share the same skin.
 with b.bone('LeafStem',p,lambda t:roll+7*beat(t,3),Y):
  with b.local(p,tip=32),b.at(axes=(UP,(0,-1,0),X)):
   s=Sail(b,1,Z,length,wide,-.015,green,'Caterpillar',.078,-.247,.014,.006,.003,.051,th=.0036)
   s.ribcage(stem,4,.00142)
   b.capsule((-.007,0,0),(.044,.006,.001),.00374,stem,.0022)
def striped(u,palette):
 return palette[min(len(palette)-1,int(u*len(palette)))]
def banded(b,c,r,colors,taper=.168,arc=0):
 w,d,h=r
 hull(b,c,w,d,h,lambda u:striped(u,colors),point=taper,curve=arc,count=max(15,len(colors)*3))
def trimstripe(b,p,w,d,h,ink,n=2):
 x,y,z=p
 for j in range(n):
  a=y+d*(j-.5*(n-1))*.51
  for k in SIDES:
   b.capsule((x+k*w*.56,a,z+.69*h),(x+k*w*.06,a-.003,z+1.005*h),.076*w,ink,.061*w)
def bee_waist(b,H,mode,lift,gauge=.005,kf=1,form='plain',hip=.015,leg='Anise',joint='Whisker'):
 legs(b,H,lift,mode,form,span=.112*kf,rise=.006,hip=hip*kf,gauge=gauge*kf,coat=leg,knee=joint,long=1.3,between=.021*kf)
