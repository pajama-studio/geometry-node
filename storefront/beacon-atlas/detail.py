"""Masonry, joinery and miniature roofs."""
from craft import *
def lite(b,x,z,w,h,trim='Milk',depth=0,bar=1,dress=0,shutters=None,warm=False):
 # Face in -Y. Glazing sits in a tiny glazed box with an opaque back and a blind.
 with b.at((x,depth,z)):
  t=min(.079,w*.092)
  b.box((0,-.022,0),(w+.034,.084,h+.052),'Shade')
  b.box((0,-.067,.015),(w-.045,.022,h-.04),'Dusk' if warm else 'Window')
  if not warm:
   b.box((-.015,-.081,.27*h),(w*.8,.016,h*.25),'Mist')
   b.box((w*.28,-.082,.006),(w*.16,.014,.82*h),'Curtain')
  b.box((0,-.097,.008),(w-t,.017,h-t),'Glass')
  for s in [-1,1]:
   b.box((s*(w-t)*.5,-.098,0),(t,.119,h),trim)
   b.box((0,-.102,s*(h-t)*.5),(w-2*t,.105,t),trim)
   if shutters:
    u=w*.343
    b.box((s*(w+u+.065)/2,-.042,0),(u,.091,h*.99),shutters,.013,True)
    for zz in [-.28*h,.28*h]:b.box((s*(w+u+.065)/2,-.094,zz),(u-.03,.027,.051),trim)
  if bar:
   b.box((0,-.124,h*.05),(w-2*t,.051,.04),trim)
   if bar>1:b.box((0,-.128,0),(.037,.053,h-2*t),trim)
  b.box((0,-.094,-h/2-.034),(w+.165,.244,.091),'Ivory' if trim!='Iron' else 'Ash')
  if dress:
   b.box((0,-.076,h*.5+.056),(w+.218,.203,.112),trim)
   if dress==2:b.box((0,-.08,h*.5+.15),(w+.30,.278,.08),trim)
def door(b,x,z,w=.98,h=2.05,col='Bottle',trim='Milk',y=0,port=0,step=1):
 with b.at((x,y,z)):
  b.box((0,-.048,h*.5),(w+.048,.18,h),col,.02,True)
  for a in (-1,1):
   b.box((a*(w*.5+.054),-.082,h/2),(.118,.204,h),trim,.016,True)
  b.box((0,-.086,h+.073),(w+.246,.219,.154),trim)
  b.box((0,-.093,h+.176),(w+.378,.293,.062),'Cedar' if col in ('Poppy','Brick','Rust') else trim)
  panel='Iron' if col in ('Bottle','Navy','Green') else 'Mocha'
  for dz in (.14,.48):
   b.box((0,-.15,h*dz),(w*.83,.038,.077),panel)
  for n in (-1,0,1):b.box((n*w*.23,-.143,h*.315),(.021,.021,h*.32),panel)
  if port:
   with b.at((0,-.15,h*.738),tilt=pi/2):
    b.cyl((0,0,0),w*.225,.062,'Brass',16)
    b.cyl((0,0,.034),w*.173,.018,'Shade',16)
    b.cyl((0,0,.05),w*.164,.018,'Glass',16)
  else:
   b.box((0,-.148,h*.743),(w*.655,.065,h*.287),trim)
   b.box((0,-.184,h*.743),(w*.548,.024,h*.235),'Window')
   for sign in (-1,1):
    b.box((sign*w*.155,-.202,h*.745),(.030,.028,h*.235),trim)
   b.box((0,-.209,h*.744),(w*.55,.037,.036),trim)
  b.box((.34*w,-.152,h*.454),(.088,.053,.217),'Brass')
  b.globe((.34*w,-.205,h*.454),.059,'Honey',8)
  if step:
   for j in range(step):
    rise=z*(j+1)/step
    if rise>.001:
     b.box((0,-.19-(step-j-1)*.31,rise/2-z),(w+.53+(step-1-j)*.142,.55,rise),'Pebble' if j%2 else 'Dune',.032,True)
def roof(b,x,y,z,w,d,rise,col,edge='Milk',rib=4,trim=True):
 # ridge along Y. Two boarded fascia ends and a solid, pitched prism.
 with b.at((x,y,z)):
  with b.at((0,d*.5,0),tilt=pi/2):
   a=w*.5;h=.155
   b.poly([(-a,-h),(a,-h),(a,0),(0,rise),(-a,0)],0,d,edge)
  half=w/2+.179;top=rise+.148;l=hypot(half,rise+.06)
  # Local Y follows roof slope. Ridge along y
  for s in (-1,1):
   axis=((0,s,0),(-s*half/l,0,(rise+.06)/l),(s*(rise+.06)/l,0,half/l))
   with b.at((s*half/2,0,top-(rise+.06)*.5),axes=axis):
    b.box((0,0,0),(d+.43,l+.104,.189),col)
    if trim:
     for k in (-1,1):b.box((k*(d*.5+.212),.005,-.085),(.073,l+.1,.18),edge)
    if rib:
     for k in range(1,rib):
      b.box((0,l*(k/rib-.5),.103),(d+.43,.047,.042),col)
    b.box((0,-l*.5-.018,-.08),(d+.54,.142,.153),edge)
  b.box((0,0,top-.094),(.27,d+.451,.245),edge)
  b.box((0,0,top+.062),(.247,d+.57,.185),col,.043,True)
def chimney(b,x,y,z,col='Brick',w=.54,h=1.46):
 b.box((x,y,z+h/2),(w,w*1.23,h),col,.027,True)
 b.box((x,y,z+h-.113),(w+.15,w*1.23+.132,.16),'Rust' if col=='Brick' else 'Pebble')
 for sign in (-1,1):
  b.tube((x,y+w*.273*sign,z+h+.102),.074,.119,.236,'Copper',8)
def porch(b,x,y,z,w,top,framecolor='Milk',m='Poppy'):
 with b.at((x,y,z)):
  b.box((0,-.596,.083),(w,1.37,.166),'Ash',.05,True)
  for s in (-1,1):
   b.box(((w/2-.153)*s,-1.093,(top+.14)/2),(.13,.13,top-.06),framecolor)
   b.timber(((w/2-.153)*s,-1.09,top-.54),((w/2-.153)*s,-.61,top-.009),.079,.097,framecolor,ref=(1,0,0))
  b.box((0,-1.089,top-.074),(w,.17,.19),framecolor)
  with b.at((0,-.633,top+.21),tilt=.225):
   b.box((0,0,0),(w+.26,1.553,.163),m)
   for k in (-.34,0,.34):b.box((w*k,0,.083),(.042,1.48,.032),m)
def lodge(b,w=5.6,d=5.2,h=3.15,wall='Milk',cap='Poppy',paint='Bottle',kind=0,story=1,front=True,chim=True,back=True):
 # oriented gable, clear front and back doors. Set on grade.
 trim='Milk' if wall not in ('Milk','Pearl','Chalk','Ivory') else 'Ivory'
 frame='Bottle' if wall in ('Milk','Pearl','Chalk','Ivory') and kind%3==0 else trim
 if kind%3==1 and wall not in ('Brick','Rust','Poppy','Vermilion','Cherry'):frame=paint
 if wall==paint:frame=trim
 b.box((0,0,.186),(w+.185,d+.185,.372),'Pebble',.06,True)
 b.box((0,0,(h+.34)/2),(w,d,h-.34),wall,.044,True)
 for s in (-1,1):
  for t in (-1,1):b.box((s*(w/2-.062),t*(d/2-.062),(h+.32)/2),(.167,.167,h-.32),frame)
 b.box((0,0,h-.117),(w+.143,d+.147,.21),trim)
 if story>1:b.box((0,0,h/story+.096),(w+.07,d+.07,.126),frame)
 if kind%5 in (0,3) and wall!='Brick':
  for i in range(1,int((h-.32)/.302)):
   z=.32+.302*i
   for s in (-1,1):
    b.box((0,s*d/2,z),(w-.2,.048,.034),wall)
    b.box((s*w/2,0,z),(.048,d-.2,.034),wall)
 for k in range(4):
  length,side=(w,d/2) if k%2==0 else (d,w/2)
  if not front and k==0:continue
  if not back and k==2:continue
  with b.at(xy(side,k*pi/2),k*pi/2):
   for j in range(story):
    z=.32+(h-.32)*(j+.52)/story
    if k==0 and j==0:
     door(b,0,.296,min(w*.226,1.03),min(2.04,(h-.32)/story-.30),paint,trim,port=kind%2,step=2)
     if w>4.56:
      for s in (-1,1):lite(b,w*s*.301,z,.8,1.198,frame,bar=2,dress=1,shutters=paint if w>5.39 else None,warm=s<0 and kind%2==1)
    else:
     n=max(1,round(length/2.42))
     for i in range(n):
      lite(b,((i+.5)/n-.5)*length,z,min(.91,length/n*.484),1.133,frame,bar=2,dress=kind%2,shutters=paint if length/n>2.17 and (kind+j)%3==2 else None,warm=(i+j+k+kind)%4==1)
 if front and kind%4==2:porch(b,0,-d/2,.002,2.28,2.61,trim,cap)
 rise=w*(.265+.038*(kind%4))
 roof(b,0,0,h,w,d,rise,cap,wall,4+(kind%3))
 if front and rise>1.215:
  with b.at((0,-d/2,0)):lite(b,0,h+rise*.344,.65,min(.804,rise*.422),frame,bar=2)
 if chim:chimney(b,w*.254,.248*d,h+rise*.32,'Brick' if wall!='Brick' else 'Buff',.489,rise*.57+.70)
def rail(b,z,r,n,h=1.0,col='Iron',rim=None,mids=1):
 # Posts and continuous handrails share a centreline. No loose arcs.
 rim=rim or col
 for p in ring(r,0,n):
  b.cyl((p[0],p[1],z+h*.5),.034,h+.055,col,6)
 for i in range(mids+1):
  a=z+h*(i+1)/(mids+1)
  t=.039 if i==mids else .023
  b.tube((0,0,a),r-t,r+t,t*1.9,rim if i==mids else col,n)
def flagstaff(b,x,y,z,h,flag='Poppy',base='Brass'):
 b.cyl((x,y,z+h/2),.028,h,base,7,.02)
 b.globe((x,y,z+h),.055,'Gold',7)
 with b.at((x,y+.025,z+h-.48),tilt=pi/2):b.poly([(0,0),(.926,.258),(0,.402)],0,.046,flag)
