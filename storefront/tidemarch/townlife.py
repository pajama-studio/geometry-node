from waterfront import *
from signs import fan
def street():
 out={}
 b=part(81,'Quay clock','Set on a wall. Its hands mark the 10.08 departure.','Rear of dial')
 face(b,(0,-.104,0),.667,.209,'Sea',24)
 face(b,(0,-.213,0),.599,.061,'Milk',24)
 wheel(b,(0,-.234,0),.636,.045,.088,'Brass',24)
 for j in range(12):
  a=j*pi/6
  b.bar((.452*sin(a),-.254,.452*cos(a)),(.545*sin(a),-.254,.545*cos(a)),.028 if j%3==0 else .019,'Iron',5)
 b.bar((0,-.276,0),(-.274,-.276,.186),.041,'Iron')
 b.bar((0,-.276,0),(.345,-.276,.319),.027,'Iron')
 bolt(b,(0,-.298,0),.064,'Tile')
 out[81]=b
 b=part(82,'Bakery sign','A scored golden loaf above the shop door.','Rear of plaque')
 b.box((0,-.069,0),(1.643,.161,.806),'Bottle',.073)
 wheel(b,(-.601,-.172,.023),.137,.046,.052,'LightBrass',10)
 wheel(b,(.601,-.172,.023),.137,.046,.052,'LightBrass',10)
 with b.at((0,-.227,0),axes=(B,C,A)):
  b.turned([(-.55,.053),(-.429,.139),(-.275,.185),(.25,.185),(.43,.142),(.545,.043)],'Marigold',9)
 for x in [-.186,0,.186]:b.bar((x-.064,-.401,-.063),(x+.039,-.401,.101),.023,'Sail',6)
 out[82]=b
 b=part(83,'Route board','Show the four lights and a marked coastal route on the quay.')
 for x in [-.931,.931]:
  b.box((x,0,1.088),(.139,.126,2.176),'Sea')
  b.box((x,0,.132),(.256,.37,.264),'Tarnish')
 b.box((0,0,1.434),(2.012,.121,1.328),'Chestnut')
 b.box((0,-.058,1.434),(1.756,.078,1.18),'Pale')
 b.box((0,0,2.169),(2.224,.471,.139),'Sea')
 fan(b,[(-.799,.882),(.799,.882),(.799,1.826),(.285,1.692),(.165,1.289),(-.521,1.137)],-.104,.024,'Pinewood')
 points=[(-.653,1.446),(-.154,1.78),(.291,1.449),(.667,1.153)]
 for i,(x,z) in enumerate(points):
  if i:
   u,v=points[i-1];b.bar((x,-.133,z),(u,-.133,v),.018,'Sea',6)
  face(b,(x,-.143,z),.076,.058,'Tile',9)
  face(b,(x,-.173,z),.034,.013,'Milk',7)
 out[83]=b
 b=part(84,'Copper kettle','Stage tea at a counter or on the picnic table.')
 b.turned([(0,.153),(.058,.221),(.169,.237),(.284,.189),(.311,.161),(.33,.182),(.369,.104)],['Tarnish','Copper','Copper','Brass','Brass','Sea'],12)
 orb(b,(0,0,.401),.055,'Dark')
 curve(b,[(.153,0,.098),(.276,0,.125),(.377,0,.243),(.41,0,.368),(.473,0,.379)],.054,'Copper',7)
 curve(b,[(-.179,0,.239),(-.288,0,.297),(-.378,0,.231),(-.375,0,.136),(-.24,0,.082),(-.122,0,.118)],.033,'Iron',6)
 out[84]=b
 b=part(85,'Tea table','Tabletop is at Z 0.79 m.')
 b.turned([(0,.426),(.061,.414),(.158,.188),(.211,.103),(.579,.101),(.657,.247),(.682,.306)],['Iron','Sea','Brass','Sea','Brass','Bottle'],12)
 b.cyl((0,0,.731),.749,.118,'Sanded',16)
 b.tube((0,0,.738),.718,.762,.066,'Chestnut',16)
 out[85]=b
 b=part(86,'Slatted bench','The sitter faces local -Y. Seat height is 0.49 m.')
 for x in [-.737,.737]:
  for y in [-.208,.205]:b.box((x,y,.207),(.087,.113,.414),'Sea')
  b.box((x,0,.415),(.116,.628,.084),'Sea')
  b.timber((x,.214,.319),(x,.308,1.137),.086,.105,'Sea',A)
 for j in range(4):b.box((0,(j-1.5)*.144,.451),(1.856,.126,.078),'Oak')
 for j in range(3):b.box((0,.225+.017*j,.722+.157*j),(1.856,.116,.123),'Sanded')
 out[86]=b
 b=part(87,'Parasol','Shade two chairs or a quay stall. The base is freestanding.')
 b.cyl((0,0,.068),.373,.136,'Sea',12);b.cyl((0,0,1.534),.048,3.04,'Oak',8)
 c=['Sail','Tile']*6
 b.turned([(2.274,1.518),(2.429,1.522),(2.896,.455),(3.004,.119)],[c,c,c],12)
 for a,x,y in circle(1.528,6,pi/12):b.bar((0,0,2.179),(x,y,2.341),.024,'Iron',5)
 orb(b,(0,0,3.047),.131,'Brass')
 out[87]=b
 b=part(88,'Boat cradles','Set the tender keel at Z 0.30 m, bow along X.')
 for x in [-1.192,1.192]:
  b.box((x,0,.15),(.237,1.996,.3),'Beam')
  for s in [-1,1]:
   b.timber((x,.848*s,.168),(x,.641*s,.549),.158,.176,'Oak',A)
 b.box((0,.087,.168),(2.464,.221,.141),'Sea')
 out[88]=b
 b=part(89,'Herb trough','Bring a strip of planted colour to the street.')
 b.box((0,0,.319),(2.254,.752,.638),'Limewash')
 b.box((0,0,.643),(2.378,.832,.124),'Stone')
 b.box((0,0,.701),(2.178,.667,.046),'Beam')
 for i in range(7):
  orb(b,((i-3)*.279,.103*sin(i*2.5),.818+.077*(i%2)),.244,'Fern' if i%3 else 'Cypress',7,1.08)
  if i%2:flower(b,((i-3)*.302,0,.994),'Marigold' if i==3 else 'Milk',.727)
 out[89]=b
 b=part(90,'Harbour lamp','Stand along the promenade to mark a path.')
 b.turned([(0,.274),(.124,.287),(.211,.169),(.647,.149),(.83,.079),(2.546,.062),(2.686,.126),(2.786,.239),(3.262,.297),(3.321,.372),(3.597,.085)],['Iron','Brass','Sea','Brass','Sea','Brass','Dark','Lamp','Bottle','Sea'],8)
 for a,x,y in circle(.241,4,pi/4):b.bar((x,y,2.751),(x*1.269,y*1.269,3.312),.026,'Dark',5)
 orb(b,(0,0,3.635),.081,'Brass')
 out[90]=b
 return out
def garden():
 out={}
 b=part(93,'Flower pot','Set at the edge of a window seat or beside the bakery.')
 b.cyl((0,0,.174),.173,.348,'Tile',9,r2=.249)
 b.cyl((0,0,.349),.283,.094,'Clayred',10)
 for i in range(4):
  a=i*2.259;flower(b,(.141*sin(a),.141*cos(a),.368),['Poppy','Milk','Marigold','Apricot'][i],1.24-.159*i)
 out[93]=b
 b=part(94,'Pocket lawn','Use this raised oval island as a planted meeting place. Centre surface Z 0.14 m.')
 elm(b,[(0,2.716,1.995),(.075,2.718,1.992),(.135,2.589,1.924),(.14,2.533,1.869)],['Stone','Stone','Grass'],18)
 for j in range(8):
  a=.624+j*.216
  with b.at((sin(a)*2.329,-cos(a)*1.531,.133),rot=a):
   orb(b,(0,0,.154),.246 if j%2 else .186,'Leaf' if j%3==0 else 'Fern',6,1.16)
   if j in [0,3,4,6]:flower(b,(0,0,.181),'Daisy' if j%2 else 'Marigold',.748)
 out[94]=b
 b=part(95,'Box hedge','Define a path with a planted three metre edge.')
 b.box((0,0,.196),(2.98,.776,.392),'Stone',.064)
 for i in range(5):
  b.box(((i-2)*.56,0,.73),(.654,.841,.884+.11*sin(i*.97)),'Fern' if i%2 else 'Cypress',.164)
 out[95]=b
 b=part(96,'Lookout gull','Perch on a rail with its beak pointing along X.')
 for x in [-.071,.071]:
  b.bar((0,x,.012),(.039,x,.242),.019,'Marigold',6)
  b.box((.071,x,.016),(.162,.066,.032),'Marigold')
 with b.at((0,0,.309),axes=(B,C,A)):orb(b,Z,.18,'Milk',9,1.76)
 orb(b,(.193,0,.522),.146,'Milk',9)
 b.bar((.272,0,.51),(.486,0,.483),.063,'Marigold',8,.011)
 for s in [-1,1]:
  orb(b,(.259,s*.126,.566),.026,'Ink',6)
  with b.at((-.071,s*.131,.333),axes=(B,C,A)):
   b.turned([(-.348,.023),(-.177,.074),(.079,.091),(.191,.031)],['Iron','Tin','Tin'],8)
 b.timber((-.17,0,.367),(-.492,0,.423),.054,.156,'Milk')
 out[96]=b
 b=part(97,'Wind rotor','Turn the four vanes about local Z on a mast or ventilator.','Axle centre')
 b.cyl((0,0,0),.176,.248,'Brass',10)
 b.cyl((0,0,-.41),.063,.782,'Iron',9)
 for a,x,y in circle(1.256,4):
  b.bar((0,0,0),(x,y,0),.038,'Oak')
  with b.at(rot=a):
   b.poly([(-.346,-1.231),(0,-1.263),(0,-.328),(-.168,-.516)],-.019,.038,'Sail')
   b.box((-.164,-1.082,0),(.344,.087,.052),'Tile')
 out[97]=b
 b=part(98,'Washing line','Hang towels behind a shop. The line spans 4.2 m.')
 for x in [-2.105,2.105]:
  b.cyl((x,0,1.267),.048,2.534,'Oak',7)
  b.cyl((x,0,.161),.166,.322,'Iron',8)
 c=lambda x:2.188+.067*x*x
 curve(b,[(j*.211,.0,c(j*.211)) for j in range(-10,11)],.018,'Rope')
 for i,(x,m,w,h) in enumerate([(-1.368,'Milk',.786,.821),(-.443,'Sea',.707,1.133),(.559,'Tile',.761,.941),(1.443,'Canvas',.622,.654)]):
  with b.at((x,0,c(x)),tilt=.157*i):
   b.box((0,0,-h*.5),(w,.037,h),m)
   b.box((0,0,-h*.884),(w,.047,.051),'Marigold' if m=='Milk' else 'Milk')
  for s in [-1,1]:
   t=x+s*w*.36
   b.box((t,.0,(c(t)+c(x))*.5),(.063,.091,.222),'Pinewood')
 out[98]=b
 b=part(99,'Glass nursery','A planted glasshouse with working benches visible through the panes.')
 b.box((0,0,.186),(3.764,2.524,.372),'Stone')
 for s in [-1,1]:
  for i in range(4):b.box(((i-1.5)*.93,s*1.22,1.377),(.922,.041,2.01),'Clear')
  for j in range(3):b.box((s*1.86,(j-1)*.807,1.376),(.043,.794,1.998),'Clear')
  b.timber((0,s*1.224,2.351),(0,0,3.168),.077,3.761,'Clear',A)
  for y in [-1.22,-.403,.403,1.22]:b.box((s*1.86,y,1.379),(.082,.084,2.122),'Sea')
  for x in [-1.86,-.93,0,.93,1.86]:
   b.box((x,s*1.223,1.393),(.081,.083,2.112),'Sea')
   b.timber((x,s*1.241,2.392),(x,0,3.21),.115,.092,'Sea',A)
  b.box((0,s*1.22,2.38),(3.901,.132,.159),'Sea')
  b.box((0,s*.791,.613),(3.412,.62,.653),'Oak')
  for i in range(6):
   orb(b,((i-2.5)*.53,s*.79,1.117),.24,'Fern' if i%2 else 'LeafLight',7,1.49)
   if i%2:flower(b,((i-2.5)*.53,s*.75,1.329),'Poppy' if s>0 else 'Marigold')
  with b.at((s*1.857,0,0),axes=(B,C,A)):b.poly([(-1.224,2.348),(1.224,2.348),(0,3.162)],-.027,.054,'Clear')
 b.box((0,0,3.212),(3.94,.142,.148),'Sea')
 out[99]=b
 b=part(100,'Brass telescope','Aim along local X over the water. Three spread feet.')
 for a,x,y in circle(.473,3):
  b.bar((x,y,.048),(0,0,1.373),.05,'Oak',7)
  b.cyl((x,y,.042),.068,.084,'Brass',7)
 b.cyl((0,0,1.37),.095,.319,'Sea',8)
 face(b,(0,0,1.468),.172,.29,'Tarnish',10)
 for a,d,r,m in [(-.714,-.512,.074,'Iron'),(-.551,-.168,.096,'Copper'),(-.199,.663,.127,'LightBrass'),(.601,.741,.164,'Dark'),(.733,.766,.128,'Glass')]:
  b.bar((a,0,1.518+.211*a),(d,0,1.518+.211*d),r,m,12)
 out[100]=b
 return out
