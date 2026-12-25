from form import *
def machinery():
 out={}
 b=part(31,'Tide wheel','Sixteen teeth. Align the pinion 2.88 m from centre on local X.','Spindle centre')
 gear(b,Z,2.01,.31,'Brass',16,.195)
 b.tube(Z,.357,.446,.547,'Sea',16)
 for a,x,y in circle(.528,6):b.cyl((x,y,.172),.077,.131,'LightBrass',6)
 out[31]=b
 b=part(32,'Eight tooth pinion','Turn twice in reverse for each turn of 031.','Spindle centre')
 gear(b,Z,1.047,.31,'Copper',8,.24)
 b.tube(Z,.201,.289,.573,'LightBrass',10)
 out[32]=b
 b=part(33,'Spoked flywheel','Use the offset pin to drive a crank.','Spindle centre')
 b.tube(Z,1.021,1.271,.346,'Sea',24)
 b.tube(Z,1.198,1.29,.157,'LightBrass',24)
 b.tube(Z,.247,.422,.436,'Tarnish',16)
 for a,x,y in circle(.724,8):
  with b.at(rot=a):b.box((0,-.72,0),(.14,.761,.224),'Sea')
 b.cyl((0,.768,.225),.124,.401,'Brass',10)
 b.cyl((0,0,-.41),.239,1.113,'Tarnish',12)
 b.cyl((0,0,-.782),.436,.247,'Iron',12)
 b.cyl((0,0,.071),.262,.298,'Brass',12)
 out[33]=b
 b=part(34,'Steam elbow','Turn a 30 cm steam line through 90 degrees.','Inlet centre')
 curve(b,[(0,0,0),(0,0,.58),(.072,0,.77),(.23,0,.945),(.419,0,1),(1,0,1)],.147,'Copper',10)
 for x,z in [(0,.067),(0,.309)]:
  b.cyl((x,0,z),.217,.119,'Brass',12)
 b.bar((.87,0,1),(1,0,1),.226,'Brass',12)
 out[34]=b
 b=part(35,'Flanged pipe','Add a 3 m straight run between elbows.','Inlet centre')
 b.cyl((0,0,1.5),.147,3,'Copper',10)
 for z in [.072,1.5,2.928]:b.cyl((0,0,z),.221,.144,'Brass',12)
 for a,x,y in circle(.183,6):
  for z in [.156,2.845]:b.cyl((x,y,z),.024,.073,'Iron',6)
 out[35]=b
 b=part(36,'Pressure tank','Add a boiler vessel with a gauge and relief valve.')
 b.turned([(0,.983),(.196,.983),(.295,.862),(.56,.839),(.681,.892),(2.238,.892),(2.38,.871),(2.611,.73),(2.762,.39),(2.891,.235),(3.21,.235)],['Iron','Tarnish','Copper','Brass','Sea','Brass','Copper','Copper','Tarnish','Iron'],16)
 for z in [.78,2.153]:b.tube((0,0,z),.855,.921,.104,'LightBrass',16)
 face(b,(0,-.947,1.492),.428,.257,'Brass',16)
 face(b,(0,-1.091,1.492),.369,.077,'Milk',16)
 b.bar((0,-1.14,1.492),(.198,-1.14,1.708),.029,'Tile')
 bolt(b,(0,-1.152,1.492),.068,'Dark')
 b.cyl((0,0,3.201),.35,.151,'Brick',12)
 out[36]=b
 b=part(37,'Riveted plate','Join sheets with a reinforced overlap.','Back face centre')
 b.box((0,0,.064),(2.161,.819,.128),'Bottle',.061)
 for s in [-1,1]:
  for x in [-.85,-.439,0,.439,.85]:b.cyl((x,s*.242,.152),.074,.075,'Brass',7,.061)
 out[37]=b
 b=part(38,'Mushroom rivet','Secure an individual plate with the shank below the origin.','Underside of head')
 b.turned([(-.26,.087),(-.019,.087),(0,.156),(.047,.156),(.109,.1),(.13,.055)],['Tarnish','Tarnish','Brass','Brass','LightBrass'],12)
 out[38]=b
 b=part(39,'Stop valve','Fit a tank or a pipe with a red shutoff wheel.','Socket')
 b.cyl((0,0,.092),.17,.184,'Brass',12)
 b.cyl((0,0,.316),.077,.321,'Tarnish',10)
 b.tube((0,0,.406),.346,.438,.095,'Poppy',16)
 for a,x,y in circle(.368,5):b.bar((0,0,.399),(x,y,.399),.042,'Tile')
 b.cyl((0,0,.478),.103,.087,'LightBrass',6)
 out[39]=b
 b=part(40,'Gear frame','Mount wheels 031 and 032 on the two exposed shafts.','Big wheel axis on backing plate')
 b.box((1.014,0,-.53),(6.44,3.413,.387),'Iron',.17)
 for x,r in [(0,.333),(2.88,.187)]:
  b.cyl((x,0,-.383),r*1.793,.156,'Tarnish',12)
  b.cyl((x,0,.054),r,.861,'Steel',14)
  b.cyl((x,0,.44),r*1.193,.179,'Brass',8)
 for s in [-1,1]:
  b.box((1.014,1.46*s,-.292),(6.344,.147,.12),'Sea')
  for x in [-1.869,3.893]:b.cyl((x,1.451*s,-.221),.139,.208,'LightBrass',6)
 for x in [-1.381,1.916,3.327]:
  b.box((x,0,-1.922),(.347,2.664,2.665),'Bottle')
  b.box((x,.02,-2.413),(.418,2.755,.226),'Brass')
  b.timber((x,-1.262,-.561),(x,1.252,-3.179),.477,.213,'Copper',A)
 out[40]=b
 return out
