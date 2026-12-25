"""Street inlet, looking at both pavement returns in both formats."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
result={}
for glb in (False,True):
    w=with_studio('Roll-Call',glb)
    kind='GLB' if glb else 'Blend'
    south=sorted(round(o.location.x,4) for o in w if o.get('bw_code')=='Bay-ramp-3x3' and abs(o.location.y+3)<1e-5)
    assert south==[6,9,12,15]
    for edge,x in [('Left',south[0]),('Right',south[-1]+3)]:
        proof('Kerb-'+kind+'-'+edge,[(x,-2.769,-.042),(3 if edge=='Left' else -3,-3,1.519),1.398,876,628],result,16)
save_json('Kerb-photos.json',result)
