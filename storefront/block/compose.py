import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
from views import *
import json
center=(13.5,13.5,1.748)
overall=(center,(-32,-39,31),67.3)
other=(center,(37,28,34),67.3)
top=(center,(0,0,73),48.633)
def blockview(alt=False):
    cfg=plan(alt)
    obs=load_scene(cfg)
    prefix='Block-B' if alt else 'Block-A'
    g=world(*(other if alt else overall),name=prefix,floor_z=-.351)
    scene=ctx.scene
    for obj in obs:
        if obj['part_code'] in HOUSES:glow(obj)
    (D/(prefix+'.json')).write_text(json.dumps(cfg,indent=1))
    bpy.ops.wm.save_as_mainfile(filepath=str(D/(prefix+'.blend')),compress=True)
if __name__=='__main__':
    blockview(True)
    blockview()
    if os.getenv('QUICK'):
        render('Bird',overall,1360,968,7)
        render('Plan',top,878,878,5)
        render('Corner',((3.231,3.23,3.281),(-12,-16,6),14.691),1152,884,8)
        render('Garden',((13.5,13.5,1.49),(-7,-9,13.68),23.4),1024,790,8)

