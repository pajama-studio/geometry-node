"""Development assembly review, prior to export."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
from shells import Audit,rawdata,localdata
def conflicts(m,plan):
    for i,p in enumerate(plan):
        lo,hi=m.boxes[i]
        for j,q in enumerate(plan[i+1:],i+1):
            lb,hb=m.boxes[j]
            joined=np.minimum(hi,hb)-np.maximum(lo,lb)
            if np.min(joined)<.00003:continue
            if p.code in SURFACES or q.code in SURFACES:continue
            hits=m.tree(i).overlap(m.tree(j))
            if hits:
                yield [i+1,p.code,j+1,q.code,joined.round(4).tolist(),len(hits)]
def expose(k,roots):
    if k in BLOCKS:
        studio((13.5,13.5,.38),(27,-47,41),66.3,-.347,'Paper',1432,1087)
    elif k=='First-Ring':
        studio((.04,0,.751),(1.27,-8.2,4.61),7.734,-.347,'Paper',1153,919)
    elif k=='Open-Bay':
        studio((4.53,4.08,2.231),(4.658,-11.075,6.137),13.398,-.347,'Paper',1230,976)
    elif k=='Fleet':
        studio((1.027,0,.51),(3,-11,7.2),9.612,-.001,'Paper',1153,918)
    else:
        studio((17.55,13.7,.481),(1.136,-42,67),42.5,-.347,'Paper',1456,1116)
    render(k,7)
    if k=='First-Ring':
        camera((.0,-.307,.84),(.882,-6,1.629),3.912,1260,1000);render('t-cover',8)
    if k=='Test-Loop':
        camera((11.854,19.62,.866),(1.652,-7.26,2.35),4.418,1260,1000);render('t-site',8)
        camera((13.51,17.8,1.118),(5.693,-12.917,7.829),14.825,1250,958);render('t-hero',8)
    if k in BLOCKS:
        camera((13.5,13.5,.2),(0,0,63),47.769,1122,1122);render('Plan-'+k,6)
def examine(key,show=True):
    clean()
    print('LOAD',key,flush=True)
    p=PLANS[key]()
    r=batch(p)
    m=Measured(r)
    print('PLAN',key,len(p),m.count,m.unique,'bounds',m.extents(),'errors',m.invalid,flush=True)
    if key=='Modules':
        for o in r:
            g=Audit(localdata(o))
            if g.issues or g.disconnected:print('FORM',o.name,g.issues,len(g.groups),g.disconnected[:5],flush=True)
    for h in conflicts(m,p):print('PAIR',*h,flush=True)
    if show:expose(key,r)
if __name__=='__main__':
    for key in (sys.argv[sys.argv.index('--')+1:] or PLANS.keys()):
        examine(key,not os.environ.get('NORAW'))

