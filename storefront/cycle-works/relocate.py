from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
groups={'First-Ring':[[22],[23]],'Test-Loop':[[190],[201,202,203,204,205,206,207,208,209],[213,214],[241,242,243,244],[245]],'Hire-Row':[[237],[278]]}
for k,sets in groups.items():
 r=load_native(k);p=PLANS[k]();m=Measured(r);floor=m.pick(floor_ids(p),-.15,.08)
 for ids in sets:
    pts=[r[i-1].matrix_world@point for i in ids for nm,vecs in planted(p[i-1]) for point in vecs]
    def ok(x,y):
        for pt in pts:
            for a,b in ((0.,0.),(-.003,0.),(.003,0.),(0.,-.003),(0.,.003)):
                hit=floor.ray_cast((pt.x+x+a,pt.y+y+b,.05),(0,0,-1),.2)[0]
                if hit is None or abs(hit.z)>.00001:return False
        return True
    choices=sorted(((a*.004,b*.004) for a in range(-18,19) for b in range(-18,19)),key=lambda p:p[0]**2+p[1]**2)
    if ids[0]==201:choices=[p for p in choices if p[0]>=0]
    delta=next(((x,y) for x,y in choices if ok(x,y)),None)
    print('MOVE',k,ids,delta)

