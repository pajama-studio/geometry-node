from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from photos import *
clean()
group=batch(service(-.289,-.411))
studio((.04,0,.751),(1.27,-8.2,4.61),7.734,-.00038,'Paper',1700,1350)
v=Vector((-.289,-.411,.024))
visible(group,lambda o,c:o['wh_code'] in (SEATCODE,OTIS,'Repair-mat'))
for k,t,d,span in [
 ('Seat',(-.932,-.355,.599),(-1.254,-1.71,.385),1.082),
 ('Cross',(-.944,-.311,.842),(-1.7,.813,.46),1.26),
 ('Side',(-.622,-.317,.663),(-.431,-2.512,.341),1.577),
 ('Boot',(-.435,-.353,.169),(.858,-.685,.286),.871),
 ('Knees',(-.73,-.294,.574),(1.541,.927,.577),1.287)]:
    shot('Sew-'+k,v+Vector(t),d,span,840,725,11)
visible(group,lambda o,c:o['wh_code'] in (MAE,'Repair-mat'))
shot('Sew-Shoe',v+Vector((1.063,.703,.162)),(.336,.89,.326),.853,840,725,11)

