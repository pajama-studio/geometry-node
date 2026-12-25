"""Paw Island stockroom. All dimensions are in metres. Original geometry from profiles and joinery."""
from wharf import *
from controls import *
from catalog import KITS
from math import acos,asin
P.update(Kraft='CB9059',Corrugation='AF7048',KraftLight='DEA56D',Tape='E9C187',Toffee='C2844D',Tide='365D62',Dull='A46B37',Rusty='91472E',Glint='FFE3A9',Pebble='C9BAA2',Fog='DDD2BE',Moon='F3DBAC',Smoke='59483F',Jam='98332B',Tangerine='DE673E',Plum='815454',ReefBlue='458488',Porcelain='F0E4C8',Cobalt='315B74',White='FFF3CE',Deep='173B39',Seed='D4A452',Cypress='6B8A5A',NewLeaf='A7B766',Petal='EA946C',Turf='7C9757',Stem='507448',Rubber='334442',Lake='63AFAC',FoamBlue='B1DBCD',Mist='9CC9BC',Moss='80966A',Flour='F7DFB6',Terra='B95536',Plush='EDDDB9',PebbleRed='CD5C47',Peach='F1AF79',Marsh='AFBD8B',Walnut='76513A',Cherry='BA6547',Balsa='DEA564',Ginger='D0894B')
FIBRE.update('Kraft Corrugation KraftLight Tape Plush PebbleRed'.split())
WOODS.update('Walnut Cherry Balsa Ginger'.split())
METAL.update(('Dull',))
N=(0,1,0);SOUTH=(0,-1,0);E=X;WEST=(-1,0,0)
OAK=('Teak','Teak2','Teak3','Grain','Teak2')
def cliptime(t,a=.04,b=.43,c=.58,d=.961):return smooth((t-a)/(b-a))-smooth((t-c)/(d-c))
def one(key,label,node,channel,dist,text='Move the working part and return.',curve=cliptime,maximum=1.,minimum=0.,span=3.5,eye=None,t=.438):
 RIGS[key]=({label:control(minimum,maximum,text)},[bind(node,channel,label,dist)])
 DEMO[key]=lambda u:{label:curve(u)}
 TIMES[key]=span
 if eye:EYES[key]=(eye,t)
def schedule(name,controls,channels,curve,eye=(5.,-10.,5.9),peek=.42,duration=4.):
 RIGS[name]=(dict((a,control(*b)) for a,b in controls.items()),[bind(*s) for s in channels])
 DEMO[name]=curve;TIMES[name]=duration;EYES[name]=(eye,peek)
def register(key,func):
 KITS[key]=func
def oval(b,c,r,m,axis=UP,squash=1,n=None,low=0):
 # Closed spherical surface with small flat end pads to avoid pole degeneracy.
 if isinstance(r,(float,int)):r=(r,r,r)
 samples=n or (10 if b.lite else 16)
 cuts=(5 if b.lite else 9) if not low else (4 if b.lite else 6)
 with b.at(c,axes=frame()if axis==UP else side_frame(axis)):
  loops=[]
  for u in graded(-pi*.5+.066,pi*.5-.066,cuts):
   loops.append([(r[0]*cos(u)*x,r[1]*cos(u)*y,r[2]*sin(u)*squash)for x,y in circ(samples)])
  b.loft(loops,m,soft=True)
def disk(b,c,r,d,m,axis=UP,n=None):
 b.dowel(c,r,d,m,axis,min(d*.22,.005),n or (10 if b.lite else 18))
def squircle(b,c,w,d,h,m,r=.038,bevel=.004):
 b.chamfer(c,(w,d,h),m,r,bevel,2)
def box(b,c,w,d,h,m='Fir',r=.005):b.box(c,(w,d,h),m,r)
def stake(b,c,h,r,m='Chestnut',n=None):disk(b,plus(c,(0,0,h/2)),r,h,m,UP,n)
def button(b,c,axis=SOUTH,r=.019,m='Brass',top='Gold'):
 disk(b,c,r,r*.61,m,axis,10 if b.lite else 14)
 if not b.lite:b.dowel(plus(c,scale(axis,r*.36)),r*.57,r*.29,top,axis,n=8)
def footing(b,w,d,h=.077,p=(0,0),paint='Paint',wood='Teak',r=.044):
 x,y=p
 squircle(b,(x,y,h*.32),w,d,h*.64,wood,r,.007)
 squircle(b,(x,y,h*.783),w-.021,d-.021,h*.434,paint,max(.014,r-.006),.005)
 if w>.19 and d>.18:
  for s in SIDES:
   for q in SIDES:b.screw((x+(w*.5-.059)*s,y+(d*.5-.058)*q,h),.0105,UP)
def planks(b,c,w,d,h,n=4,front=False,palette=OAK):
 x,y,z=c
 for j in range(n):
  s=(j+.5)/n-.5
  if front:p=(x+s*w,y,z);dim=(w/n-.004,d,h)
  else:p=(x,y+s*d,z);dim=(w,d/n-.004,h)
  b.chamfer(p,dim,palette[j%len(palette)],.016,.004,2)
def cable(b,p,q,r=.008,m='Sisal',n=7):b.roundbar(p,q,r,m,n,min(r*.25,.002))
def arc(b,c,r,t,a1,a2,m,axis=UP,n=20):
 with b.at(c,axes=frame()if axis==UP else side_frame(axis)):
  b.rope([(r*cos(k),r*sin(k),0) for k in graded(a1,a2,n//2 if b.lite else n)],t,m,6 if b.lite else 8,guide=UP)
def plate(b,p,w,h,d,m,r=.014,axis=SOUTH):
 with b.at(p,axes=frame()if axis==UP else side_frame(axis)):b.chamfer(Z,(w,h,d),m,r,min(.003,d*.25),2)
def convex(b,p,points,h,m,axis=SOUTH):
 ps=points[:]
 if sum(u[0]*v[1]-u[1]*v[0]for u,v in zip(ps,ps[1:]+ps[:1]))<0:ps.reverse()
 with b.at(p,axes=frame()if axis==UP else side_frame(axis)):b.poly(ps,-h*.5,h,m)
def wheel(b,c,r,w,axis=X,rim='Rim',hub='Gold',spokes=5,roundel=False):
 n=12 if b.lite else 20
 with b.at(c,axes=frame()if axis==UP else side_frame(axis)):
  if roundel:
   b.dowel(Z,r,w,rim,UP,min(.006,w*.16),n,smooth=True)
   b.dowel(Z,r*.745,w+.004,'Teak',UP,.003,n)
  else:
   b.mount(Z,r*.746,r,w,rim,n=n)
   for i in range(spokes):
    a=i*TAU/spokes;v=(cos(a),sin(a),0)
    b.rod(scale(v,r*.208),scale(v,r*.8),r*.126,w*.54,'Teak2'if i else 'Red',ref=UP,bevel=.002)
  b.dowel(Z,r*.268,w+.014,hub,UP,.003,n=10)
  for q in SIDES:button(b,(0,0,(w*.5+.008)*q),scale(UP,q),r*.124,'Iron','Gold')
def eye(b,c,r=.013,axis=SOUTH):
 disk(b,c,r,.006,'Ink',axis,n=10)
 if not b.lite:
  normal=side_frame(axis);p=plus(plus(c,scale(normal[0],-.22*r)),scale(normal[1],.373*r))
  b.dowel(plus(p,scale(axis,.003)),r*.263,.002,'Glint',axis,n=7)
def fish(b,p,l,m='Brass',detail='Flag',axis=SOUTH):
 with b.at(p,axes=frame()if axis==UP else side_frame(axis)):
  g=l/4
  def point(x,y,d=0):return(x*g,y*g,d*g)
  pts=[(-1.95,0),(-1.64,-.39),(-.77,-.638),(.15,-.575),(.94,-.235),(1.32,0),(.94,.235),(.139,.56),(-.752,.655),(-1.65,.365)]
  b.poly([(u*g,v*g)for u,v in pts],-.082*g,.164*g,m)
  for j in SIDES:
   convex(b,point(0,0,-.027),[(g*a,g*v*j)for a,v in [(1.,.013),(1.982,.034),(1.933,.604),(1.035,.075)]],.138*g,detail,UP)
  b.dowel(point(-1.256,.13,.081),g*.133,.071*g,'Ink',UP,n=10)
  if not b.lite:
   b.dowel(point(-1.277,.163,.118),g*.051,.024*g,'Cream',UP,n=7)
   for k in range(3):
    alpha=.14*k
    b.rope([point(-.661+.52*k+.162*cos(a),sin(a)*(.443-.085*k),.084)for a in graded(-1.227,1.191,8)],.035*g,'Oxide' if m=='Brass'else 'Cream',5,guide=UP)
def mark_fish(b,c,size=.25):fish(b,c,size,'Rim','Flag')
def fix(b,name='Stand',note='Stationary mounting. Keep the root at grade.'):
 return b.part(name,note=note)
def ship(b,name,where,note,host=None):b.add(name,where,host or b.layer,note)
