"""Four distinct serving counters. Z up and front towards -Y in the editable source."""
from platforms import *
from crockery import *
from supper import crest,sushi
P.update(Paprika='C84931',Wake='387370',Rye='E9BC7C',IndigoCloth='274358',PineCounter='164F51',NightKitchen='283647',RailRed='A83325',FanGold='FCCA6B',TenToTwo='713531',PorcelainTile='E5D8BE',ThinSmoke='748D8D',WalnutEdge='6B463A')
def stool(b,p,red):
 with b.local(p):
  b.lathe(Z,[(0,.179),(.016,.194),(.039,.191),(.061,.141),(.076,.066),(.109,.039),(.373,.036),(.472,.045),(.489,.132),(.522,.155)],['NightKitchen','Brass','NightKitchen','NightKitchen','Brass','Nickel','Brass','WalnutEdge','Chestnut'])
  b.loop((0,0,.171),.138,.014,'Brass',UP)
  for i in range(3):b.rod2((0,0,.16),(.138*cos(i*TAU/3),.138*sin(i*TAU/3),.171),.011,'IronPan')
  b.lathe((0,0,.514),[(0,.146),(.016,.186),(.052,.192),(.073,.185),(.084,.167),(.091,.128),(.095,.085)],['WalnutEdge',red,red,red,red,red])
  b.loop((0,0,.553),.190,.005,'BambooTip',UP)
def lantern(b,p,m):
 with b.local(p):
  b.rod2((0,0,.22),(0,0,.452),.012,'Brass')
  b.lathe(Z,[(-.256,.092),(-.224,.096),(-.197,.138),(-.122,.169),(0,.177),(.127,.169),(.195,.142),(.23,.093),(.255,.094)],['NightKitchen']+[m]*6+['NightKitchen'])
  for i in range(-3,4):
   b.loop((0,0,i*.057),.176-.00205*i*i-.006*(abs(i)==3),.0042,'RailRed'if m=='VermilionPan'else 'BambooEdge',UP)
  b.disc((0,-.171,.015),.09,.02,'DinerApron' if m!='VermilionPan'else 'Paprika')
  crest(b,(0,-.182,.017),.067)
def deck(b,w,palette=0):
 wood=['Chestnut','Wall','PineCounter','IndigoCloth'][palette]
 if palette==1:wood='RailRed'
 b.chamfer((0,-.243,.047),(w+.261,2.531,.094),wood,.164,.026)
 b.chamfer((0,-.243,.094),(w+.218,2.479,.037),'Brass',.144,.011)
 b.chamfer((0,-.243,.13),(w+.2,2.456,.04),'Storm',.148,.01)
 cnt=round(w/.275)
 for i in range(cnt):
  x=((i+.5)/cnt-.5)*w
  b.chamfer((x,-.246,.154),(w/cnt-.007,2.348,.042),['Teak','Fir','Teak','Oak','Teak','Chestnut'][(i+palette)%6],.03,.005)
 for k in SIDES:b.chamfer((k*(w*.5+.028),-.245,.16),(.059,2.312,.046),'WalnutEdge',.021,.007)
 return .175
def carcass(b,w,main,edge,row=.0,raiseBy=.381):
 # Recessed toe board, pierced by the supports of the foot rail.
 b.chamfer((0,0,.237),(w-.294,1.224,.17),'NightKitchen',.062,.012)
 b.chamfer((0,0,.576),(w-.129,1.401,.599),main,.089,.019)
 b.chamfer((0,0,.318),(w-.119,1.409,.031),edge,.09,.005)
 cols=round(w/.49)
 for i in range(cols):
  x=((i+.5)/cols-.5)*(w-.332)
  b.plate((x,-.701,.586),((w-.332)/cols-.026,.023,.433),edge,.031,.005)
  b.plate((x,-.713,.585),((w-.332)/cols-.045,.012,.404),main,.029,.004)
  if i==cols//2 and cols%2==1:
   b.disc((x,-.717,.59),.142,.028,'VermilionPan')
   crest(b,(x,-.733,.596),.087)
  else:
   for a in SIDES:b.plate((x+a*.037,-.721,.584),(.026,.011,.308),edge,.012,.004)
 for k in [-1,0,1]:
  x=(w*.5-.23)*k
  b.rod2((x,-.67,.353),(x,-.843,.353),.021,'Brass')
 b.rail((-w*.5+.101,-.841,.353),(w*.5-.101,-.841,.353),.024)
 b.chamfer((0,0,.877),(w,1.636,.126),'Teak',.117,.026)
 b.chamfer((0,0,.888),(w+.007,1.641,.014),'BambooTip',.118,.005)
 if raiseBy:
  b.chamfer((0,.412,.932+(raiseBy-.056)*.5),(w-.125,.731,raiseBy-.056),main,.06,.011)
  b.chamfer((0,.406,.898+raiseBy),(w-.051,.803,.084),'BambooTip',.074,.014)
  b.chamfer((0,.407,.895+raiseBy),(w-.041,.808,.02),edge,.079,.005)
def wall(b,w,h,j):
 # A tiled backsplash with timber mullions. The upper paper panels are screened on both sides.
 m=['PineCounter','NightKitchen','WalnutEdge','PineCounter'][j]
 b.plate((0,.875,(.232+h)*.5),(w-.101,.069,h-.232),m,.03,.01)
 for k in SIDES:
  x=k*(w*.5-.074)
  b.block((x,.846,(.163+h)*.5),(.11,.122,h-.132),'WalnutEdge',.018)
  b.plate((x,.776,h-.197),(.077,.027,.33),'Brass',.015,.005)
 b.chamfer((0,.839,h),(w+.126,.303,.119),m,.094,.021)
 b.block((0,.69,h), (w+.056,.026,.039),'FanGold',.008)
 cols=round((w-.298)/.45)
 for i in range(cols):
  x=((i+.5)/cols-.5)*(w-.333)
  d=(w-.333)/cols
  b.plate((x,.833,h-.61),(d-.024,.036,1.034),'PorcelainTile' if j!=1 else 'ThinSmoke',.015,.004)
  if j!=2:b.block((x,.812,h-.561),(.016,.014,.867),m,.004)
 for i in range(3):
  y= .803
  b.block((0,y,h-.993+i*.31),(w-.224,.043,.03),m,.006)
 # Distinct marks, never lettering.
 for k in SIDES:
  p=(k*(w*.5-.226),.576,h-.505)
  b.bend([(p[0],.85,h-.142),(p[0],.796,h-.073),(p[0],.594,h-.073),(p[0],.576,h-.102)],.019,'Brass')
  lantern(b,p,'VermilionPan'if j==0 or j==2 else 'FanGold')
 if j in(0,2):
  b.plate((0,.775,h-.165),(.88,.077,.267),'Teak',.063,.008)
  b.plate((0,.727,h-.166),(.833,.047,.233),'IndigoCloth',.061,.008)
  crest(b,(0,.703,h-.173),.102)
  for k in SIDES:
   for i in range(3):b.plate(((.206+.039*i)*k,.702,h-.161),(.021,.012,.146-.025*i),'Brass',.009,.003)
 if j==1:
  # Last train clock.
  b.disc((0,.751,h-.271),.18,.126,'WalnutEdge')
  b.disc((0,.674,h-.271),.159,.035,'Pearl')
  for i in range(12):b.disc((.137*cos(i*pi/6),.655,h-.271+.137*sin(i*pi/6)),.007,.006,'IndigoCloth')
  b.rod2((0,.651,h-.271),(-.056,.651,h-.212),.009,'NightKitchen')
  b.rod2((0,.648,h-.271),(-.023,.648,h-.153),.007,'RailRed')
  b.disc((0,.644,h-.271),.014,.012,'Brass')
def build():
 for j,(base,w,h) in enumerate([('NoodleBar',3.612,2.48),('Hearth',3.714,2.447),('Station',4.025,2.717),('TeaCounter',2.472,0)]):
  # Keep the round barstools, brass footrests and soft countertop profiles on every base.
  b=Enamel(base,0)
  d=deck(b,w,j)
  main=['PineCounter','RailRed','IndigoCloth','JadePan'][j]
  edge=['Brass','NightKitchen','BambooEdge','Pearl'][j]
  carcass(b,w,main,edge,raiseBy=[.381,.321,.292,.42][j])
  if j<3:wall(b,w,h,j)
  for i in range(3 if j in (0,3)else 4):
   x=[.999,.829,.933,.784][j]*(i-(1 if j in(0,3)else 1.5))
   stool(b,(x,-1.151+.039*sin(i+j),d-.002),['VermilionPan','JadePan','Paprika','PlumPot'][j])
  emit(4,base,b)
