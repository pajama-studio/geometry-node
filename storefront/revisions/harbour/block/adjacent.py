import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compose import *
from check import data,Counter,np
# Adjacent-grid build check. The single-block scenes stay independent.
def exercise():
    a,b=plan(False),plan(True)
    blocks=[]
    for cat,key,(x,y,z),angle in b:
        if key in (ROAD,JUNCTION):
            width=3 if key==ROAD else 6
            xx=[x+round(u*cos(radians(angle))-v*sin(radians(angle))) for u in (0,width) for v in (0,6)]
            if min(xx)==-9:continue
        blocks.append((cat,key,(x+39,y,z),angle))
    assert len(blocks)==233
    roots=load_scene(a+blocks)
    cache={}
    coverage=Counter()
    roads=set()
    for i,obj in enumerate(roots):
        name=obj['part_code']
        xyz=np.concatenate([data(c,cache)[0] for c in obj.children if c.type=='MESH'])
        lo,hi=xyz.min(0),xyz.max(0)
        if name in SURFACES:
            for u in range(round(lo[0]/3),round(hi[0]/3)):
                for v in range(round(lo[1]/3),round(hi[1]/3)):
                    coverage[(u,v)]+=1
                    if name in (ROAD,JUNCTION):roads.add((u,v))
        elif i<len(a):assert hi[0]<33
        else:assert lo[0]>33
    assert set(coverage.values())=={1} and len(coverage)==28*15
    assert all((u,v) in roads for u in (10,11) for v in range(-3,12))
    report=dict(offset_m=39,placements=len(roots),shared_road_modules=13,
           ground_cells=len(coverage),road_cells=len(roads),duplicates=0,lots=sum(r['part_code'] in HOUSES for r in roots))
    (D/'adjacent.json').write_text(json.dumps(report,indent=2))
    print('ADJACENT OK',report,flush=True)
    cam=((33,13.5,1.024),(-18,-52,47),96.676)
    world(*cam,name='Joined view',floor_z=-.351)
    for ob in roots:
        if ob['part_code'] in HOUSES:glow(ob)
    render('37-Shared-street',cam,2112,1160,16)
if __name__=='__main__':exercise()
