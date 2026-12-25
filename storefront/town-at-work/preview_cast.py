from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
from town_at_work import cast
from rig_check import checkroot
from inspect_model import inspect
clean()
for j,(num,face,hair,coat,leg,tool)in enumerate([(11,3,13,2,4,28),(1,54,29,17,92,73),(21,18,38,19,15,100),(6,66,74,68,44,96)]):
    ctx.scene.cursor.location=((j-1.5)*1.21,0,0)
    root=cast(ctx,KIT,num,face,hair,coat,leg,tool)
    print(root.name,root['tw_recipe'],checkroot(root,False))
    d=inspect(root,True)
    print(d['loose'][:2],d['folds'],d['grip'])
    for o in root.children:
        if o['tw_layer'] in ['Sleeves','Trousers','Shoes','Left hand']:print(o.name,[m.get('tw_key')for m in o.data.materials])
    print('SUCCESS',j,flush=True)
print('Sources',[(x.name,x.users,len(x.users_id))for x in bpy.data.libraries],flush=True)
assert all(o.library is None and o.data.library is None for o in ctx.scene.objects)
path=WORK/'proof/Mixture.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(path))
print('Reopened sources',[(x.name,x.users,len(x.users_id))for x in bpy.data.libraries])
assert not bpy.data.libraries
studio((0,-.106,.948),(0,-7.36,1.841),4.66,-.0004,'Parchment',1700,891,5.8)
render('Mix-preview',12,WORK/'proof')

