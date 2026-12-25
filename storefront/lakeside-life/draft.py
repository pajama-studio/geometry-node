"""Camera proofs of the actual meshes during construction."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lots import *
args=sys.argv[sys.argv.index('--')+1:]
codes=[a for a in args if not a.startswith('--')]
out=WORK/'studies'
out.mkdir(exist_ok=True)
def preview(rows,label):
    clean()
    roots=create(rows)
    eye=(.777,-1.441,.639)
    studio_for(roots,eye,1188,952,1.086)
    cloud=bounds_of(roots)
    print('Bounds',label,cloud.min(0),cloud.max(0),flush=True)
    render(label,10,out)
    for name,view,hide in [('-back',(-.944,1.193,.737),False),('-open',(.213,-.734,1.68),True)]:
        if '--sides' not in args:break
        if hide and label=='Inn':
            for ob in ctx.scene.objects:
                if ob.get('ll_layer') in ('Roof','Ceiling lights','Trusses','Gables'):ob.hide_render=True
            camera((6,4.5,4.223),(2,-10,34),15.774,1188,952)
            render(label+'-rooms',10,out)
            for root in roots:
                if root.location.z>3:
                    for child in root.children:child.hide_render=True
        for ob in ctx.scene.objects:
            if hide and ob.get('ll_layer') in ('Roof','Upper floor','Ceiling lights','Trusses','Gables'):ob.hide_render=True
        cloud=bounds_of(roots)
        if hide and len(roots)==1:cloud=cloud[cloud[:,2]<4.01]
        camera(*framing(cloud,view,1188/952,1.101),1188,952)
        if hide and label=='Inn':camera((6,4.5,1.021),(2,-10,34),16.868,1188,952)
        render(label+name,9,out)
for k in codes:preview(LOTS[k]() if k in LOTS else [rec(k)],k)
