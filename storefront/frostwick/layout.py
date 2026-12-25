from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from measure import *
from shells import *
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

CAMS={'Carol-Square':((13.5,13.5,1.16),(29,-46,42),67.1),
 'Lantern-Lane':((13.5,13.5,1.32),(49,-26,51),69.4),
 'Paint-Bench':((0,-.12,.894),(1.36,-9.1,2.18),3.724),
 'Birdsong':((0,0,1.78),(4,-14,4.6),6.92),
 'Library':((11.6,9.65,1.13),(2.5,-17.1,53.99),46.)}
def prep(name):
    plan=PLANS[name]()
    roots=batch(plan,name=='Library')
    if name in BLOCKS:east_collection(roots)
    if name in ANIM:
        bpy.context.scene.frame_end=192
        keyed(roots)
    studio(*CAMS[name],-.346 if name in (*BLOCKS,'Library') else -.001,'Paper',1736,1350)
    setup_view()
    return plan,roots
if __name__=='__main__':
    out={}
    for name in PLANS:
        clean()
        plan,roots=prep(name)
        m=Measured(roots)
        clashes=list(conflicts(m,plan))
        print(name,m.count,m.unique,m.extents(),m.invalid,len(clashes),flush=True)
        for c in clashes[:14]:print(c,flush=True)
        out[name]=clashes
        if os.environ.get('PIC'):render(name,6,width=1024,height=798)
    (CHECK/'Layouts.json').write_text(json.dumps(out,indent=2))
