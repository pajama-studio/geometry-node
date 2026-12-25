"""Make unretouched inspection exports from a revised collection."""
import sys,os
from pathlib import Path
k=sys.argv[sys.argv.index('--')+1]
names=sys.argv[sys.argv.index('--')+2:]
sys.path.insert(0,str(Path(os.getenv('D'))/'revisions'/k))
from build import *
k=sys.argv[sys.argv.index("--")+1]
names=sys.argv[sys.argv.index("--")+2:]
from mathutils.bvhtree import BVHTree
from collections import Counter
D=Path(os.environ['WORKQC'])/'trial'/'actors'/k
D.mkdir(exist_ok=True,parents=True)
def analyse(ob):
    me=ob.data
    v=[v.co for v in me.vertices];f=[tuple(t.vertices) for t in me.loop_triangles]
    bm=bmesh.new();bm.from_mesh(me)
    vol=bm.calc_volume(signed=True)
    flat=sum(1 for t in me.loop_triangles if t.area<1e-12)
    nbad=sum(1 for e in bm.edges if not (e.is_manifold and e.is_contiguous))
    chi=len(bm.verts)-len(bm.edges)+len(bm.faces)
    bm.free()
    h=BVHTree.FromPolygons(v,f,all_triangles=True)
    bad=[(a,b) for a,b in h.overlap(h) if a<b and not set(f[a])&set(f[b])]
    return dict(tris=len(f),chi=chi,vol_l=round(vol*1000,3),bad_edges=nbad,flat=flat,cross=len(bad),examples=bad[:3])
if k in ('RT','LL','MD','MX'):
    clean()
    if not names:names=sorted(p.stem for p in (Path(os.environ['WORKQC'])/'before'/'actors'/k).glob('*.glb'))
    for a,p in zip(names,create([rec(a) for a in names],lighting=False)):
        for ob in p.children:
            layer=ob.name.split(' | ')[-1]
            if layer in ('Trousers','Sleeves'):
                print('CHECK',a,layer,analyse(ob))
        save_glb(D/(a+'.glb'),[p])

