from detail import *
def accents(b,d):
 from lights import fence
 k=d.ref;r=d.base;u=d.upper;h=d.h
 with b.at(layer='Details'):
  if k in ('ME55','ME20','MI28'):
   hh=5.967;w=r*1.89;dd=w+.947
   if k in ('ME55','ME20'):
    for j in range(4):
     with b.at(xy(u+.038,j*pi/2,h-.966),j*pi/2,pi*.5):
      b.cyl((0,0,0),.359,.192,'Navy' if k=='ME55' else 'Iron',12)
      b.cyl((0,0,.11),.271,.042,'Window',12)
      b.cyl((0,0,.134),.264,.028,'Glass',12)
      for t in (-1,0,1):b.box((0,t*.107,.145),(.478-.034*abs(t),.038,.09),'Ivory')
   if k=='ME55':
    # Two hipped dormers frame the central lantern. The front roof pitch
    # on this house runs down to the long wall at -Y.
    for i in (-1,1):
     with b.at((dd*.295*i,-w*.404,hh+.055)):
      b.box((0,.762,.647),(1.298,1.726,1.611),'Ivory')
      roof(b,0,.756,1.451,1.458,1.822,.458,'Coal','Milk',1)
      lite(b,0,.803,.702,.851,'Navy',depth=-.106,bar=2)
    with b.at(rot=pi/2):porch(b,0,-dd/2,.003,3.43,2.752,'Milk','Coal')
   if k=='ME20':
    with b.at(rot=pi/2):
     porch(b,0,-dd/2,.001,w-.192,2.726,'Milk','Slate')
     for j in (-1,1):
      b.box((j*1.034,-dd/2-1.086,1.43),(.133,.126,2.684),'Ivory')
      b.box((j*(w*.25+.44),-dd/2-1.087,.681),(w*.5-1.184,.083,.075),'Iron')
      for i in range(9):
       b.box((j*(1.06+(w*.5-1.33)*i/8),-dd/2-1.083,.411),(.049,.049,.548),'Milk')
   if k=='MI28':
    # A lean-to wood rack is built against the back gable.
    with b.at((-dd/2,0,0),-pi/2):
     b.box((0,-.555,.124),(3.405,1.19,.248),'Ash')
     for x in (-1.539,0,1.539):
      b.box((x,-.998,1.326),(.139,.144,2.334),'Teak')
     with b.at((0,-.62,2.623),tilt=.224):b.box((0,0,0),(3.778,1.597,.196),'Cherry')
     for k1 in (-1,1):
      for row in range(4 if k1<0 else 7):
       for x in range(5-row%2):
        p=k1*.76-.494+row%2*.123+.247*x
        b.bar((p,-.095,.374+row*.216),(p,-1.02-.08*((row+2*x)%3),.374+row*.216),.119,'Teak' if row%3 else 'Cedar',7)
    with b.at(rot=pi/2):porch(b,0,-dd/2,.001,2.154,2.68,'Cherry','Cherry')
  if k=='MD10'  or k=='FL30' or k=='NC16':
   n=6 if k=='MD10' else 4
   z=h-(5.11 if k=='MD10' or n==4 else 3.84)+.087
   for x,y,_ in ring(r-.714,z,n):
    b.box((x,y,z+1.531),(.128,.128,3.091),'Milk')
   if k=='FL30':
    b.turned([(z+2.731,r+.058),(z+2.837,r+.084),(z+3.239,r-.693),(z+3.174,r-.765),(z+2.667,r+.014)],'Teak',4,seal=False)
    for j in range(4):
     with b.at(xy(r-.438,j*pi/2,z),j*pi/2):
      for i in (-3.36,-1.786,1.786,3.36):
       b.box((i,0,1.406),(.132,.145,2.812),'Ivory')
       for s in (-1,1):b.bar((i,0,2.244),(i+s*.441,0,2.906),.057,'Ivory',6)
  if k in ('CN4','MI35','CA5','CA24','NC17','CA27','MI28','MI6'):
   if k in ('CN4','CA5','MI28','CA27','MI6'):
    w=r*1.89;dd=w+.947;hh=5.967 if d.style=='manor' else 3.24
    with b.at(rot=pi/2):
     if k=='CN4':
      for j in range(4):
       a,c=(w,dd) if j%2==0 else (dd,w)
       with b.at(xy(c/2,j*pi/2),j*pi/2):
        parts=max(1,round(a/2.42))
        for i in range(parts-1):
         x=((i+1)/parts-.5)*a
         if not j and abs(x)<.98:continue
         b.box((x,-.023,(hh+.221)*.5),(.719,.074,hh-.44),'Poppy')
     if k=='CA27':
      with b.at((0,-dd/2,0)):porch(b,0,0,0,w-.082,2.68,'Milk','Slate')
     if k in ('MI6','MI28'):
      for i in (1,3):
       with b.at(xy(w/2,i*pi/2),i*pi/2):
        for j in (-.321*dd,0,.321*dd):b.box((j,-.094,hh-.131),(.182,.231,.381),'Ivory')
   if k in ('MI35','CA24','NC17'):
    w=5.84+d.key%3*.35;dd=5.173+d.key%4*.365
    side=1 if d.key%2==0 else -1
    x=side*(r+w*.5-.147);y=-r*1.01+.697
    if k in ('NC17','MI35'):
     porch(b,x,y,0,w-.236,2.63,'Ivory','Cherry' if k=='NC17' else 'Iron')
    if k=='CA24':
     for i in (-1,1):
      b.box((i*(r-.128),-r+.034,2.44),(.105,.129,4.514),'Teak')
  if k in ('EN69','FR26','NL18','EN107','MI100','FR40','CA14','FR5','FR32','NL5','EN20'):
   n=4 if k not in ('EN69','FR40','EN107') else 6 if k=='FR40' else 8 if k=='EN107' else 32
   zt=h-(2.38 if d.style in ('steps','gothic','crown') else 1.214 if k in ('EN107',) else .328)
   def radius(z):return lerp(r,u,(z-.48)/(zt-.48))
   def wall(i,t):return b.at(xy(radius(t),i*TAU/n,t),i*TAU/n,-atan((r-u)/(zt-.48)))
   if k=='EN69':
    for i in (0,8,16,24):
     with wall(i,h-1.969):
      with b.at((0,-.052,0),tilt=pi/2):
       b.cyl((0,0,0),.543,.145,'Iron',24)
       b.cyl((0,0,.084),.453,.085,'Milk',24)
       for j in range(12):b.cyl(xy(.371,TAU*j/12,.135),.029,.037,'Teak',6)
       b.bar((0,0,.162),(.223,.246,.162),.022,'Iron',7);b.bar((0,0,.162),(-.194,.153,.162),.024,'Iron',7)
       b.cyl((0,0,.142),.058,.091,'Brass',8)
   if k=='EN107':
    z=h*.526;q=radius(z)
    b.cyl((0,0,z),q+.448,.18,'Teak',8)
    rail(b,z+.08,q+.274,8,.749,'Iron','Brass')
   if k in ('FR32','NL18','CA14','FR40','MI100','FR5','NL5','EN20','FR26'):
    for i in range(n):
     zmid=(zt+.48)*.5;H=(zt-1.96)/cos(atan((r-u)/(zt-.48)))
     with wall(i,zmid):
      if k in ('CA14','FR40','MI100','FR5','FR26'):
       for j in [-1,1]:
        off=u*.635 if k!='FR40' else u*.456
        b.box((off*j,-.035,.093),(.178,.095,H-.647),'Slate' if k in ('CA14','FR40') else 'Ash')
        b.box((off*j,-.081,.093),(.102,.075,H-.645),'Ivory' if k in ('MI100','FR26') else 'Teak')
      if k in ('NL18','FR32','EN20','NL5'):
       off=u*.627
       for j in [-1,1]:
        b.box((off*j,-.075,.145),(.235,.185,H+.397),'Buff' if k=='NL18' else 'Almond')
        for t in range(1,1+int(H/3.105)):
         z=-H/2+3.105*t-.933
         if k!='NL5':
          lite(b,off*j*.672,z,.796 if k=='NL18' else .479,1.456,'Teak' if k=='NL18' else 'Sand',bar=1,dress=1)
     if k in ('FR5','FR26','NL18','EN20'):
      z=zt-.257
      with wall(i,z):
       for t in range(-2,3):
        x=t*u*.34
        b.box((x,-.064,0),(.212,.301,.495),'Rock' if k=='FR5' else 'Sand')
    if k=='FR32':
     b.turned([(0,r+.706),(.145,r+.811),(.316,r+.644)],'Sand',12)
     for f in (.225,.464,.778):
      z=h*f;q=radius(z)
      b.cyl((0,0,z),q+.329,.327,'Almond',4,b=.043)
      fence(b,q+.226,z+.169,4,'Teak',(),.684)
  if k in ('EN10','EN28','EN94','EN50'):
   start=h-3.016
   if k=='EN10':
    for i in (0,2):
     with b.at(xy(u-.061,i*pi/2,start+1.304),i*pi/2,-.075):
      b.box((0,-.018,0),(.826,.127,2.728),'Poppy')
   for x,y,_ in ring(u,start,4):
    b.box((x,y,start+1.333),(.116,.116,2.799),d.trim)
   if k in ('EN28','EN94'):
    a=r-.132
    for j in (-1,1):
     b.timber((j*.614,-a-2.81,.09),(j*.614,-u-.159,start),.127,.129,d.trim,ref=(1,0,0))
     b.timber((j*.614,-a-2.81,.844),(j*.614,-u-.159,start+.803),.071,.073,d.trim,ref=(1,0,0))
     for k2 in range(5):
      t=k2/4
      b.box((j*.614,lerp(-a-2.81,-u-.159,t),start*t+.422),(.071,.088,.844),d.trim)
    steps=ceil(start/.3)
    for i in range(steps):
     t=(i+1)/steps
     b.box((0,lerp(-a-2.81,-u-.159,t),t*start-.094),(1.27,.39,.11),d.trim)
    with b.at((0,-u-.024,start-.011)):door(b,0,.021,.8,1.767,'Iron','Milk',port=1,step=0)
  if k in ('ME49','NJ16','FL37','FL29','NC6','FR32','ME45','NC13','FR40'):
   if k=='ME49':
    for i in range(16):
     with b.at(xy(u+.258,TAU*i/16,h-.711),TAU*i/16):
      b.box((0,0,0),(.224,.389,.628),'Ivory')
      b.box((0,-.117,.244),(.314,.427,.188),'Milk')
   if k=='FL37':
    b.cyl((0,0,.263),r+.39,.526,'Brick',12,b=.034)
    b.cyl((0,0,h-.858),u+.123,.12,'Gold',32)
   if k in ('NC6','FL29'):
    for j in range(1,int(h*1.31)):
     z=.631+j*.709;t=(z-.48)/(h-1.691);q=lerp(r,u,t)
     for i in range(2):
      a=((j*17+i*9)%32)*TAU/32
      if abs(sin(a*2))<.49:continue
      with b.at(xy(q,a,z),a,-atan((r-u)/(h-1.692))):
       b.box((0,.012,0),(.441,.065,.164),'Rust' if i else 'Clay')
  if k=='NC12':
   for i in range(6):
    a=TAU*i/6
    b.bar(xy(r+.04,a,.16),xy(r+.425,a,.16),.062,'Iron')

