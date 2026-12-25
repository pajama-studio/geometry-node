from form import *
def blade(b,o,h,w,m):
 with b.at(o,tilt=pi/2):
  b.poly([(-w*.29,0),(w*.29,0),(w*.5,.77*h),(w*.318,h),(-w*.318,h),(-w*.5,.77*h)],-.025,.05,m)
def flower(b,c,col,s=1):
 with b.at(c):
  b.bar((0,0,0),(.044*s,.01*s,.349*s),.021*s,'Leaf',5)
  orb(b,(.044*s,.01*s,.389*s),.103*s,col,6,.84)
def stalls():
 out={}
 b=part(47,'Tide kiosk','Serve tickets or refreshments at this open booth.')
 b.box((0,0,.106),(2.418,1.627,.212),'Iron')
 b.box((0,0,.589),(2.29,1.48,.974),'Sea')
 for i in range(8):
  b.box(((i-3.5)*.266,-.752,.627),(.237,.076,.688),'Verdigris' if i%2==1 else 'Aqua')
 b.box((0,0,1.128),(2.56,1.878,.159),'Pinewood',.065)
 for s in [-1,1]:
  for k in [-1,1]:b.box((s*1.062,k*.623,1.758),(.156,.159,2.438),'Milk')
 b.box((0,.655,1.818),(2.183,.096,1.268),'Bottle')
 b.box((0,.565,1.78),(1.866,.156,.082),'Oak')
 for i in range(4):
  x=-.66+i*.357;b.cyl((x,.5,1.981),.103,.331,'Milk' if i!=3 else 'Tile',8)
  b.cyl((x,.5,2.148),.077,.071,'Tarnish',8)
 for k in [-1,1]:
  for i in range(11):
   x=(i-5)*.266
   m='Canvas' if i%2 else 'Clayred'
   b.timber((x,0,3.136),(x,k*1.061,2.597),.099,.266,m,A)
   b.box((x,k*1.045,2.516),(.266,.112,.213),m)
 b.bar((-1.478,0,3.156),(1.478,0,3.156),.086,'Tarnish',8)
 out[47]=b
 b=part(49,'Louvred cupola','Set the skirt into a sloping roof.','Base of housing')
 b.box((0,0,.353),(.824,.82,1.542),'Sea')
 for i in range(3):b.box((0,0,.376+i*.221),(.965,.96,.087),'Sail')
 b.turned([(.987,.923),(1.063,.949),(1.583,.238),(1.622,.191)],['Copper','Tile','Brass'],4)
 orb(b,(0,0,1.755),.16,'Brass')
 out[49]=b
 b=part(50,'Flower box','Hang below a window or along the front of a market stall.','Back centre at base')
 b.box((0,-.193,.189),(1.408,.398,.378),'Sea')
 b.box((0,-.21,.377),(1.518,.466,.087),'Oak')
 for j in [-1,1]:b.box((j*.459,-.22,.218),(.075,.459,.436),'Brass')
 for j in range(5):flower(b,((j-2)*.254,-.221,.405),'Poppy' if j in [0,3] else 'Marigold' if j==1 else 'Milk',.87+.19*(j%3))
 out[50]=b
 return out
def shore():
 out={}
 for num,title,x,y in [(51,'Deck panel',3,1.5),(52,'Landing square',3,3)]:
  b=part(num,title,'Tile edge to edge at surface height. Both sides accept rail 053.','Walking surface centre')
  for i in range(round(y/.25)):
   b.box((0,-y/2+.125+i*.25,-.051),(x,.243,.102),['Sawn','Oak','Sawn','Sanded'][i%4])
  for s in [-1,1]:
   b.box((s*1.175,0,-.211),(.231,y,.232),'Beam')
   b.box((0,s*(y*.5-.128),-.271),(x,.207,.187),'Beam')
  if num==52:
   for s in [-1,1]:
    for k in [-1,1]:b.cyl((s*1.167,k*1.325,-.627),.162,1.146,'Sea',8)
  out[num]=b
 b=part(53,'Harbour rail','Guard a 3 m straight edge along local X.')
 for x in [-1.407,0,1.407]:
  b.box((x,0,.566),(.104,.104,1.132),'Sea')
  b.box((x,0,.098),(.173,.171,.196),'Iron')
 for z,m in [(.431,'Sea'),(.723,'Sea'),(1.131,'Oak')]:b.box((0,0,z),(3,.137,.086),m)
 out[53]=b
 b=part(54,'Rope barrier','Mark a queue or protect loose freight. Length 2.4 m.')
 for x in [-1.115,1.115]:
  b.turned([(0,.141),(.055,.137),(.186,.067),(.844,.067),(.883,.109),(.931,.109)],['Iron','Bottle','Sea','Brass','Brass'],10,(x,0))
 for z in [.515,.866]:curve(b,[(x*1.115/5,0,z-.187*(1-(x/5)**2)) for x in range(-5,6)],.037,'Rope',6)
 out[54]=b
 b=part(55,'Wharf steps','Climb 1.2 m toward +Y. Eight steps over 2.4 m.','Top edge projected to ground')
 for i in range(8):b.box((0,-i*.3-.15,1.132-i*.15),(1.48,.311,.136),'Oak')
 for x in [-.556,.556]:
  b.timber((x,0,.99),(x,-1.818,.08153),.1823,.205,'Sea',A)
  b.box((x,-2.086,.036),(.205,.576,.072),'Sea')
  b.box((x,-1.948,.089),(.205,.264,.178),'Sea')
 out[55]=b
 b=part(56,'Wicket gate','Close a 1.5 m service entry. Turn the slab at the left pin.','Left post foot')
 b.box((0,0,.621),(.16,.16,1.242),'Sea')
 b.box((0,0,1.264),(.22,.221,.089),'Brass')
 for x in [.21,.47,.73,.99,1.25]:
  b.box((x,0,.586),(.198,.093,.893),'Milk')
 for z in [.267,.893]:
  b.box((.72,.068,z),(1.439,.064,.143),'Sea')
  face(b,(.068,-.059,z),.071,.177,'Brass',8)
 b.timber((.147,.126,.245),(1.357,.126,.94),.083,.102,'Sea')
 out[56]=b
 b=part(57,'Mooring bit','Tie a tender at the side of the pier.')
 b.box((0,0,.06),(.623,.462,.12),'Iron',.054)
 b.cyl((0,0,.29),.14,.428,'Dark',10)
 b.cyl((0,0,.522),.252,.121,'Marigold',10)
 for s in [-1,1]:
  for k in [-1,1]:b.cyl((s*.229,k*.133,.123),.042,.051,'Brass',6)
 out[57]=b
 b=part(58,'Deck capstan','Take up rope at the loading station.')
 b.turned([(0,.459),(.122,.498),(.189,.46),(.241,.32),(.829,.32),(.943,.498),(1.049,.498),(1.133,.238)],['Dark','Sea','Brass','Oak','Tarnish','Sea','Brass'],12)
 for i in range(5):b.tube((0,0,.363+.085*i),.307,.38,.076,'Rope',12)
 for a,x,y in circle(1.003,3):b.bar((0,0,.968),(x,y,.968),.048,'Chestnut')
 out[58]=b
 b=part(59,'Freight davit','Rig a small crane. The hook stands 3.4 m along X.')
 b.turned([(0,.729),(.141,.729),(.336,.557),(.415,.535),(.446,.253),(3.573,.239),(3.72,.332),(3.813,.332)],['Iron','Sea','Tarnish','Brass','Sea','Brass','Iron'],12)
 b.timber((0,0,1.811),(3.427,0,4.37),.334,.31,'Oak')
 b.bar((0,0,3.652),(3.44,0,4.382),.064,'Iron')
 b.bar((.02,0,.913),(1.324,0,2.826),.109,'Brass')
 face(b,(3.43,0,4.375),.293,.341,'Sea',14);bolt(b,(3.43,-.186,4.375),.102)
 face(b,(0,0,1.491),.442,.819,'Copper',14)
 curve(b,[(.237,-.307,1.742),(3.39,-.181,4.634),(3.596,-.116,4.592),(3.703,0,4.331),(3.705,0,1.82)],.046,'Rope')
 curve(b,[(3.705,0,1.96),(3.705,0,1.622),(3.596,0,1.502),(3.434,0,1.516),(3.327,0,1.676)],.058,'Brass',7)
 out[59]=b
 b=part(60,'Gangway trestle','Support the underside of a 3 m panel or an elevated dock at 1.2 m.')
 for x in [-1.161,1.161]:
  b.box((x,0,.371),(.277,.32,.742),'Chestnut')
  b.box((x,0,.103),(.359,.396,.206),'Sea')
  b.timber((x,.153,.132),(-x,.153,.734),.11,.086,'Beam')
 b.box((0,0,.758),(2.885,.364,.191),'Oak')
 out[60]=b
 return out
