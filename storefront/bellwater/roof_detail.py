"""Eave crown and downpipe / flue details at actual scale."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
trial='trial' in sys.argv
result={}
for glb in ([False] if trial else [False,True]):
    mode='Trial' if trial else 'GLB' if glb else 'Blend'
    if trial:
        clean()
        roots=batch([rec(MESS),rec(TOWER,12,0)])
        studio((3,3,2),(-4,-14,8),10,-.001,'Paper',1080,934)
    else:roots=with_studio('Modules',glb)
    for root in roots:
        if root['bw_code'] not in (MESS,TOWER):
            for c in root.children:c.hide_render=True
    for house,key,focus,delta,span in [
      (MESS,'Front-corner',(.63,.82,3.226),(-2.682,-2.894,2.431),2.64),
      (MESS,'Flue',(6.276,3.69,4.764),(3.111,6.684,4.69),4.095),
      (MESS,'Folds',(2.06,1.433,4.13),(-2.843,-5.324,4.54),4.385),
      (TOWER,'Tower-corner',(5.506,.727,3.714),(2.413,-2.446,1.336),2.421)]:
        r=next(o for o in roots if o['bw_code']==house)
        pt=r.matrix_world@Vector(focus)
        proof('Edge-'+mode+'-'+key,[pt,delta,span,980,754],result,13 if not trial else 8)
if not trial:save_json('Edge-photos.json',result)
