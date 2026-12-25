"""Street inlet, looking at both pavement returns in both formats."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
result={}
for glb in (False,True):
    w=with_studio('Roll-Call',glb)
    kind='GLB' if glb else 'Blend'
    for edge,x in [('Left',6),('Right',12)]:
        proof('Kerb-'+kind+'-'+edge,[(x,-2.819,-.02),(3 if x==6 else -3,-3,1.519),1.162,876,628],result,16)
save_json('Kerb-photos.json',result)
