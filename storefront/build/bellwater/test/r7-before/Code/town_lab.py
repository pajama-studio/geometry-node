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

def fit_cam(roots,name,width=1220,height=899):
    t=Measured(roots)
    locs={ 'Roll-Call':((13.5,13.5,2.1),(24,-47,40),66.0),
           'Through-Shift':((13.5,13.5,2.1),(-37,-29,47),66.0),
           'Last-Turn':((0,0,.81),(.34,-5,2.1),4.85),
           'First-Out':((6,6,1.9),(3.1,-11.9,5.2),21),
           'Fleet':((0,0,1.3),(2.91,-11.4,7.53),23),
           'Modules':((23,16,1.14),(1.73,-31,61),51)}
    target,delta,span=locs[name]
    studio(target,delta,span,t.extents()[0][2]-.001,'Paper',width,height)
    cam=ctx.scene.camera
    ctx.view_layer.update()
    inv=cam.matrix_world.inverted()
    p=np.array([list(inv@obj.matrix_world@Vector(v)) for obj in ctx.scene.objects if obj.type=='MESH' and obj.name!='Paper floor' for v in obj.bound_box])
    lo,hi=p.min(0),p.max(0)
    cam.location+=cam.rotation_euler.to_matrix()@Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0))
    cam.data.ortho_scale=float(1.055*max(hi[0]-lo[0],(hi[1]-lo[1])*width/height))
    ctx.view_layer.update()
    setup_view()
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    print('Parts',len(PARTS))
    for name in [k for k in args if k in PLANS] or PLANS:
        clean()
        plan=PLANS[name]()
        roots=batch(plan)
        m=Measured(roots)
        print(name,len(plan),m.count,m.unique,m.extents(),m.invalid,flush=True)
        for clash in conflicts(m,plan):print('check',clash,flush=True)
        if 'no' not in args:
            fit_cam(roots,name)
            render('test_'+name,7)
        if 'hero' in args and name=='First-Out':
            camera((5.79,2.752,2.31),(2.333,-11,3.798),11.61,1260,1000)
            render('test_Hero1',12)
            camera((4.914,2.773,1.424),(2.333,-11,3.798),7.221,1260,1000)
            render('test_Hero2',12)
