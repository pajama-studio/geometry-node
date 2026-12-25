"""Night garden. Feathered antennae and individually patterned paired sails."""
from gossamer import *
def moth(b,j):
 H=[.077,.069,.089,.071,.084,.106,.082,.074,.062,.082][j]
 coat=['Wool','PollenLight','Whisker','Evening','Nutmeg','Wool','CopperShell','Mallow','Frost','Oyster'][j]
 trim=['Meadow','RosyMaple','Anise','IvorySilk','Tuber','Anise','BlackSatin','Moss','InkWing','ChestnutWing'][j]
 kf=[1.06,.831,1.,1.,1.085,.867,.91,.98,.921,1.001][j]
 mode='drift'if j in (2,6) else 'dip'if j==3 else 'still'
 travel=flight(mode,2,.031)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'drift'if mode=='drift' else 'probe'if j in (1,5,7) else 'idle',span=.129 if j==5 else .10*kf,rise=.006,between=.023*min(1,kf),hip=.0056 if j==5 else .015*kf,gauge=.003 if j==5 else .00439*kf,coat=trim,knee=coat,long=1.15)
  with b.local((0,0,H),s=kf):
   w=.019 if j==5 else .036
   b.oval((0,0,.002),(w,.056,w*1.051),coat)
   if j!=5:
    ruff(b,(0,-.023,.004),.0259,.029,.027,21 if j in(1,9) else 15,coat,trim)
   with b.bone('Abdomen',(0,.028,.003),lambda t:4*beat(t,2)+5*beat(t,1),X):
    width=[.021,.024,.028,.03,.032,.009,.028,.027,.022,.034][j]
    L=[.081,.068,.091,.082,.086,.091,.078,.107,.077,.071][j]
    def stripe(v):
     if j in (5,6,9,2):return trim if int(12*v)%3==1 else coat
     if j in (3,7):return 'ShellRed'if int(12*v)%3 else trim
     return coat
    hull(b,(0,.031+.78*L,.001),width,L,width,stripe,point=.136 if j!=7 else .342,count=24)
    if j in (2,6):
     for z in (-2,-1,0,1,2):
      b.capsule((.003*z,L*1.48+.025,0),(.011*z,L*1.981+.029,.007),.0072,'IvorySilk' if abs(z)==1 else 'Anise',.00238)
   if j==2:
    def feed(b,w,d,h):
     p=(0,-.015,-.007)
     with b.bone('Straw',p,lambda t:6+16*cycle(t,2),X):b.rodcurve([p,(0,-.047,-.029),(0,-.145,-.038),(0,-.173,-.064)],(.00416,.00155),'Whisker',b.lod(17,9,4))
   elif j==6:
    def feed(b,w,d,h):proboscis(b,d,h,.101,'Anise',-7,.767)
   else:feed=None
   face(b,(0,-.058,.002),(.017,.022,.018)if j==5 else (.026,.023,.024),coat,'Basalt','plume' if j in(0,1,4,9) else 'pilot'if j in(2,6) else 'straight',.084 if j!=5 else .097,.373,6,spec=feed,antennacolor=(trim,trim))
   for k in SIDES:
    for f in (False,True):
     p=(k*(.009 if j==5 else .019),-.021 if f else .014,(.012 if f else .006)if j==5 else (.030 if f else .0269 if j in(4,9) else .0214))
     def arc(t,f=f,k=k):
      off=.022*(not f)
      if j==0:return -k*(6+22*cycle(t,1,-off)+17*cycle(t,3,-off))
      if j==1:return -k*(32+19*beat(t,2,off)+5*cycle(t,4))
      if j in(2,6):return -k*(37+23*beat(t,8 if j==2 else 7,-off*4))
      if j==3:return -k*(14+41*pulse(t,.101,.343,.63,.85))
      if j==4:return -k*(18+38*cycle(t,1)+5*beat(t,6,-off))
      if j==5:return -k*(4+11*cycle(t,3,off))
      if j==7:return -k*(17+23*cycle(t,2,k*.013))
      if j==8:return -k*(4+7*beat(t,7)*pulse(t,.126,.219,.63,.75)+18*(1-pulse(t,.016,.248,.679,.944)))
      return -k*(21+20*cycle(t,1)+15*cycle(t,2,off))
     def yaw(t,f=f,k=k):
      v=0
      if j==3:v=(43 if f else 11)*(1-pulse(t,.082,.316,.643,.917))
      if j==5:v=9*cycle(t,2)*(1 if f else -1)
      if j==7:v=(27 if f else 7)+(20 if f else 11)*cycle(t,2)
      if j in(2,6):v=7*beat(t,7)
      if j==9:v=(13 if f else 1)+(13 if f else 6)*cycle(t,1)
      return k*v
     with b.bone(('Forewing' if f else 'Hindwing')+label(k),p,quat=lambda t,arc=arc,yaw=yaw:qmul(qrot(UP,yaw(t)*DEG),qrot(Y,arc(t)*DEG))):
      [luna,maple,hummer,tiger,atlas,plume,bee,elephant,pepper,silk][j](b,k,p,f)
def luna(b,k,p,f):
 s=Sail(b,k,p,.214 if f else .154,.074 if f else .088,-.083 if f else .091,'MothGreen','MothMint',.121,.224 if f else -.186,-.031 if f else .019,.003,.014,.021 if f else .046,line='Plum',flip=-.047)
 s.ribcage('Meadow',4,.00126,False)
 s.vein((.023,-.22),(.97,-.928),'Plum',.00232,.00196)
 s.eye(.509 if f else .456,-.19 if f else .301,.0189,('Whisker','Wool','Evening','IceBlue'if 'IceBlue'in P else 'Robin'))
 if not f:leaf_tail(s,.594,.825,'Tail','MothGreen',.152,1.)
def maple(b,k,p,f):
 s=Sail(b,k,p,.15 if f else .11,.059 if f else .056,-.03 if f else .077,lambda u,v,t:'PollenLight'if .353<u<.706 or not f else 'RosyMaple','RosyMaple',.23,.711 if f else .239,-.018 if f else .013,.005,.004,.029,flip=-.094)
 s.ribcage('Mallow'if f else 'DawnGold',3,.0013)
 if f:s.spot(.423,.027,.0084,'Wool')
def hummer(b,k,p,f):
 s=Sail(b,k,p,.175 if f else .099,.046 if f else .051,-.029 if f else .079,lambda u,v,t:('Whisker' if .56<u<.73 else 'CopperEye') if f else 'Puff','Anise',.164,.339 if f else .167,-.015 if f else .006,.011,.014,.026,flip=.119)
 s.ribcage('Whisker'if f else 'DawnGold',4,.00131,False)
 if f:s.spot(.427,-.214,.0069,'Tuber')
def tiger(b,k,p,f):
 s=Sail(b,k,p,.188 if f else .146,.064 if f else .058,-.037 if f else .094,lambda u,v,t:'IvorySilk' if f and (.317<u<.396 or .624<u<.713)else 'Evening'if f else 'Poppy','TigerWhite'if f else'Puff',.132,.446 if f else .174,-.014 if f else .011,.007,.013,.033,flip=-.121)
 if f:
  for i in range(3):
   s.vein((.153+i*.242,-.911),(.365+i*.264,.955),'IvorySilk',.0033,.00252)
   s.spot(.179+.325*i,-.407+.43*(i%2),.00731,'Oyster')
 else:
  for i in range(5):s.spot(.371+.121*i,.415*cos(3.14*i),.01265,'NightBlue',1.31)
def atlas(b,k,p,f):
 s=Sail(b,k,p,.262 if f else .188,.094 if f else .092,-.096 if f else .106,lambda u,v,t:'TigerWhite'if .678<u<.733 else'ChestnutWing'if u<.727 else'Puff','AmberEye',.191,.109 if f else .026,-.023 if f else .022,.006,.018,.05,flip=-.128 if f else .071)
 s.ribcage('Tuber',4,.00146,False)
 s.spot(.542,.062,.027,'Evening',.798)
 s.spot(.542,.062,.023,'TigerWhite',.797,.00178)
 s.spot(.542,.062,.018,'DewGrey',.711,.00321)
 if f:
  p0=s.surface(.81,-.56,0);q=plus(p0,(.072*k,-.021,.014))
  with b.at(p0,rot=.49*k):
   b.oval((.034*k,0,0),(.041,.017,.0057),'CopperEye')
   b.oval((.053*k,-.004,.0034),(.013,.0064,.0032),'BlackSatin')
   b.oval((.057*k,-.005,.006),(.0048,.0043,.00183),'Wool')
  s.vein((.742,.614),(.931,-.011),'Anise',.0031,.00181)
 else:s.beads(7,lambda t:.226+.574*t,lambda t:.826-.07*t,.00642,'Parsnip')
def plume(b,k,p,f):
 if f:
  s=Sail(b,k,p,.19,.013,-.003,'Frost','Wool',.126,.354,-.009,.008,.005)
  s.vein((.097,.0),(.975,.0),'Butter',.00168)
  for j in range(11 if b.detail else 6):
   a=s.surface(.29+.049*j,-.704,0)
   b.capsule(a,plus(a,(.032*k,-.012,.002)),.00221,'IvorySilk',.00068)
 else:
  for j in range(3):
   a=(.007*k,.013,.003-j*.0013)
   with b.bone('Lobe'+str(j+1)+label(k),a,lambda t,k=k,j=j:k*(4*cycle(t,1)+3*j*cycle(t,2))):
    s=Sail(b,k,a,.182-j*.018,.0082,.013+.029*j,'Wool','Candle',.118,.354,-.002,.004,.002,th=.00212)
    s.vein((.012,0),(.972,0),'PollenLight',.0013)
def bee(b,k,p,f):
 s=Sail(b,k,p,.186 if f else .108,.053 if f else .047,-.071 if f else .066,'Glazing','CopperShell',.251,.463,-.007 if f else .014,.003,.009,.032,line='Whisker')
 s.ribcage('Spore',5,.00156)
def elephant(b,k,p,f):
 s=Sail(b,k,p,.197 if f else .121,.051 if f else .053,-.068 if f else .07,lambda u,v,t:'Mallow'if abs(v)>.433 or u>.856 or not f else 'Moss','RosyMaple',.131,.136 if f else .644,-.023 if f else .009,.003,.001,.0)
 s.vein((.038,-.495),(.982,.634),'Mallow',.0043,.0031,16)
 if f:s.spot(.54,-.411,.0072,'Wool')
def pepper(b,k,p,f):
 s=Sail(b,k,p,.186 if f else .122,.08 if f else .069,-.066 if f else .08,'Frost','Hoop',.141,.56 if f else .032,-.014 if f else .009,.006,.012,.054)
 s.ribcage('Steel',4,.00115)
 for i in range(16 if b.detail else 7):
  s.spot(.153+((i*7)%17)*.044,.674*sin(i*8.+.7),.00237+.0014*(i%4),'InkWing'if i%3 else'Nickel',1.34)
def silk(b,k,p,f):
 s=Sail(b,k,p,.166 if f else .134,.066 if f else .061,-.046 if f else .062,lambda u,v,t:'Wool'if u<.614 or u>.731 else 'Wheat','Dune',.125,.314,-.016 if f else .03,.006,.002,.093,flip=.113)
 s.ribcage('Wheat',4,.00134,False)
 s.spot(.526,.084,.0094,'AmberEye',.746)
 s.spot(.526,.084,.00618,'IvorySilk',.698,.0012)
def assemble(b,j):moth(b,j)
