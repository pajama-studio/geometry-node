"""Low-sample composition tests, rendered from actual edited meshes."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
for name in sys.argv[sys.argv.index('--')+1:]:
    clean()
    roots=create(PLANS[name]())
    fit=Measured(roots)
    cloud=np.concatenate([v for i in fit.parts for v,t in fit.parts[i]])
    eye=Vector({'Honey-Kiosk':(.496,-1.147,.661),'Ferry-Landing':(.34,-1.28,1.33),
        'Tea-Lane':(.82,-1.313,.68),'Kiln-Yard':(.431,-1.356,.546),'Modules':(.06,-1.12,2.123)}.get(name,(.66,-1.09,1.006)))
    aspect=1.26
    rot=np.array((-eye).to_track_quat('-Z','Y').to_matrix())
    view=cloud@rot
    mid=((view.min(0)+view.max(0))*.5)@rot.T
    w,h,d=view.max(0)-view.min(0)
    span=float(max(w,h*aspect)*1.067)
    studio(mid,eye*span,span,-.347,paper='Parchment',w=1260,h=1000)
    render(name,7,WORK/'studies')
    print(name,fit.count,flush=True)
