"""Stepped display benches. Broad raised back shelves leave the front pieces readable."""
from platforms import *
from mending import *
BENCHES=[('Horizon',2.058,1.369,'Hull','TeaGreen','Beech'),('Ward',2.28,1.279,'Whistle','Celery','Linden'),('SeaDesk',2.403,1.62,'LakePaint','Cast','Beech'),('Seam',2.018,1.277,'EnamelBlue','Cherry','Beech')]
def bench(b,w,d,base,felt,grain,j):
 # The bottom edge of each foot is at zero, the front felt at .757, the shelf at .934.
 W=w*.5;D=d*.5
 for x in [-W+.114,W-.114]:
  for y in [-D+.098,D-.098]:
   b.chamfer((x,y,.352),(.104,.103,.697),base,.023,.01)
   b.chamfer((x,y,.028),(.114,.114,.056),'Tarnish',.024,.006)
   b.chamfer((x,y,.568),(.112,.111,.032),'Brass',.019,.004)
  b.plate((x,0,.261),(.058,d-.191,.083),grain,.013,.004)
  b.plate((x,0,.59),(.069,d-.19,.173),base,.014,.006)
 b.chamfer(vz(.248),(w-.15,d-.237,.038),'Walnut',.024,.006)
 b.chamfer(vz(.652),(w-.138,d-.149,.068),'Walnut',.042,.009)
 # Five shallow labelled parts drawers. Knobs are on the finished front.
 n=j%2+3;dx=(w-.369)/n
 b.plate((0,-D+.232,.558),(w-.194,.258,.14),'Snuff',.008,.004)
 b.plate((0,D-.097,.564),(w-.188,.062,.134),base,.014,.004)
 for i in range(n):
  x=dx*(i-(n-1)/2);y=-D+.101
  b.plate((x,y,.559),(dx-.011,.048,.145),grain,.016,.006)
  b.plate((x,y-.026,.577),(.119,.009,.053),'Tarnish',.009,.002)
  b.plate((x,y-.031,.577),(.093,.005,.034),'Ermine',.006,.001)
  b.plate((x-.018,y-.034,.578),(.037+i*.007,.002,.005),base,.002,.0007)
  b.rodcurve([(x-.068,y-.021,.531),(x-.068,y-.085,.525),(x+.068,y-.085,.525),(x+.068,y-.021,.531)],.008,'Brass',11)
 b.chamfer(vz(.707),(w,d,.074),grain,.047,.013)
 b.chamfer(vz(.747),(w-.061,d-.064,.02),felt,.039,.004)
 # Solid raised rear ledge, from the centreline towards the back.
 b.chamfer((0,D*.48+.019,.831),(w-.138,D-.031,.16),'Walnut',.023,.007)
 b.chamfer((0,D*.48+.019,.905),(w-.103,D-.024,.048),grain,.02,.006)
 b.chamfer((0,D*.48+.019,.927),(w-.132,D-.05,.014),felt,.019,.003)
 for k in SIDES:
  b.plate((k*(W-.083),.0,.832),(.026,.038,.16),'CopperLeaf',.006,.002)
  b.pin((k*(W-.083),-.019,.882),.009)
 for idx in range(9):
  x=(idx-4)*.031
  b.plate((x,-D,.705),(.003,.004,.024 if idx%4==0 else .014),'Tarnish',.001,.0005)
 b.spill((-.14,-D,.722),.047)
def build():
 for j,(name,w,d,*hues)in enumerate(BENCHES):
  b=Mend(name,0);bench(b,w,d,*hues,j)
  emit(9,name,b)

