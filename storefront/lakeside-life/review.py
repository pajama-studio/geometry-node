"""Test active placements and send low-resolution contact views to the work directory."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
def check(key,plan,draw=False,margin=1.076):
    clean()
    obs=create(plan)
    m=Measured(obs)
    proof=m.inspect(gallery=(key==LIBRARY))
    print(key,m.extents(),len(obs),'parts',m.count,'triangles',proof['zero_area_faces'],flush=True)
    for i,code,j,n1,n,ol in proof['intersections'][:48]:print('Overlap',i,plan[i],j,plan[j],n,ol,flush=True)
    if proof['foot_offsets']:print(key,'Footing warnings',proof['foot_offsets'],flush=True)
    (WORK/(key+'-review.json')).write_text(json.dumps(proof,indent=2))
    if key.startswith('Block'):
        for i,(lo,hi) in m.boxes.items():
            if plan[i].code in (SQUARE,CROSS,ROAD,WALK,TURN) or plan[i].z<-.13:continue
            if min(lo[:2])<-.0001 or max(hi[:2])>27.0001:print('Edge',plan[i],lo.round(3),hi.round(3),flush=True)
    if draw:
        view=(.668,-1.461,1.281) if key.startswith('Block') or key in ('Common',MASTER,ALTERNATE) else (.687,-1.361,.725)
        studio_for(obs,view,1280,1024,margin)
        render(key,8,WORK/'studies')
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    draw='--photo' in args
    for k in args:
        if k=='--photo':continue
        if k in SETS:t=vignette(k)
        elif k in WALLS:t=address(k)
        elif k.startswith('Block'):t=block(k[5:])
        else:t=plans(k)
        check(k,t,draw)
