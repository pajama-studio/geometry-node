"""Named small animal parts, channelled leaves and low-fired clay."""
from parts import *
def leaf(b,root,tip,width,mat='Cypress',spine='NewLeaf',bow=.029,sag=.009,axis=UP,th=.004):
 # Curled, keeled and tapered, with thickness at each edge.
 tangent=unit(sub(tip,root))
 if abs(dot(axis,tangent))>.988:axis=Y
 across=unit(cross(axis,tangent));out=cross(tangent,across)
 rows=[];ridge=[]
 n=5 if b.lite else 10
 for t in graded(0,1,n):
  p=plus(lerpv(root,tip,t),scale(out,bow*sin(pi*t)))
  w=width*(.032+.968*sin(pi*t)**.72)*(.8+.3*t)
  lift=th*.5+sag*sin(pi*t);low=scale(out,-lift);u=plus(p,low)
  edge=[plus(u,scale(across,w)),p,plus(u,scale(across,-w))]
  rows.append(edge+[plus(u,scale(out,-th*.93))])
  ridge.append(p)
 b.loft(rows,mat,soft=True)
 if not b.lite and spine:b.rope(ridge[:-2],min(.0026,width*.086),spine,5,guide=across)
def sprout(b,p,r=.145,tall=.24,count=7):
 for i in range(count):
  a=2.4*i;d=r*(.82+.18*cos(a))
  leaf(b,plus(p,(.019*cos(a),.019*sin(a),0)),plus(p,(d*cos(a),d*sin(a),tall*(.635+.293*sin(a)))),r*.234,'Cypress'if i%2 else'Moss','NewLeaf',r*.316)
def pot(b,x,y,z,r,h,mat='Terra'):
 b.turned([(z,r*.69),(z+.015,r*.76),(z+h*.83,r*.924),(z+h*.878,r),(z+h*.968,r),(z+h,r*.963),(z+h,r*.83),(z+h*.798,r*.808),(z+h*.104,r*.64)],mat,b.n,(x,y),seal=False)
 # The hollow wall ends in a buried root plug.
 disk(b,(x,y,z+.023),r*.712,.042,'Dull')
 disk(b,(x,y,z+h*.824),r*.884,.039,'Pitch')
 b.mount((x,y,z+h*.88),r*.936,r*1.015,h*.046,'Cream',n=b.n)
def archhouse(b,c,w,d,h,wall='Sea',roof='Flag'):
 x,y,z=c
 for s in SIDES:
  box(b,(x+s*(w/2-.034),y,z+h*.434),.062,d,h*.868,wall,.007)
  box(b,(x+s*(w/2-.034),y,z+h*.858),.08,d+.045,.043,'Teak2',.005)
  b.rod((x,y,z+h*1.18),(x+s*(w/2+.049),y,z+h*.828),.048,d+.089+.002*s,roof,Y,.005)
 box(b,(x,y,z+h*1.168),.065,d+.107,.053,'Chestnut',.007)
 box(b,(x,y+d/2-.018,z+h*.42),w-.077,.034,h*.834,wall,.003)
 convex(b,(x,y-d/2+.011,z+h*.86),[(-w*.476,0),(w*.476,0),(0,h*.315)],.034,'Teak')
 convex(b,(x,y+d/2-.017,z+h*.842),[(-w*.48,-.009),(w*.48,-.009),(0,h*.33)],.038,wall)
 button(b,(x,y-d/2-.007,z+h*.963),SOUTH,.019)
def bead(b,c,r,m='Flag',band='Sail',n=None):
 n=n or (12 if b.lite else 20)
 knots=[(-1,.063),(-.867,.493),(-.574,.814),(-.219,.967),(.218,.967),(.557,.819),(.852,.507),(1,.057)]
 b.loft([[(c[0]+x*r*w,c[1]+y*r*w,c[2]+h*r) for x,y in circ(n)] for h,w in knots],[m,m,m,band,m,m,m],soft=True)
def finch(b,p,k=1,m='Tangerine',wings=True):
 x,y,z=p
 def loc(u,v,w):return (x+u*k,y+v*k,z+w*k)
 oval(b,p,(k*.094,k*.12,k*.099),m)
 oval(b,loc(0,-.074,-.009),(k*.071,k*.05,k*.072),'Porcelain')
 oval(b,loc(0,-.065,.089),.078*k,m)
 b.roundbar(loc(0,-.121,.077),loc(0,-.164,.077),k*.019,'Gold',8,.006)
 for s in SIDES:
  eye(b,loc(s*.041,-.126,.104),.009*k,SOUTH)
  if wings:oval(b,loc(s*.076,.019,.008),(.027*k,.092*k,.058*k),'Tide')
  b.rod(loc(s*.015,.082,.011),loc(s*.034,.2,.079),.047*k,.021*k,'Tide',ref=UP,bevel=.003)
