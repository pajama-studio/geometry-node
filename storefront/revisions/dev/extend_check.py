"""Exercise the guide with archived files in the release directory."""
from pathlib import Path
from mathutils import Vector
import sys,bpy,json
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base),str(base/'dev')]
import street_check as check
from street import LAYOUTS,WALL,GATE,DISPLAY,LEFT,RIGHT
out=Path(sys.argv[-1])
ctx=bpy.context
bpy.ops.wm.open_mainfile(filepath=str(out/'Quayside/Street/Street-A.blend'))
scene=ctx.scene
assert scene.objects.get("S3-Boathouse") and scene.objects.get('R-End')
for axis,name,cap in [(0,GATE,RIGHT),(1,DISPLAY,LEFT)]:
    which='X' if axis==0 else 'Y'
    move=[0,0,0]
    move[axis]=3
    bpy.ops.object.select_all(action='DESELECT')
    ob=scene.objects[cap]
    ctx.view_layer.objects.active=ob
    ob.select_set(True)
    assert 'FINISHED' in bpy.ops.transform.translate(value=move,orient_type='GLOBAL')
    ob.select_set(False)
    last=next(o for o in scene.objects if o.name.startswith(name) and o.location[axis]>(11.99 if axis else 8.99))
    ctx.view_layer.objects.active=last
    last.select_set(True)
    assert 'FINISHED' in bpy.ops.object.duplicate(linked=False)
    assert 'FINISHED' in bpy.ops.transform.translate(value=move,orient_type='GLOBAL')
    ctx.view_layer.update()
    print('DUPLICATED',which,ctx.active_object.location,flush=True)
LAYOUTS['Demo']=([WALL,DISPLAY,DISPLAY],[DISPLAY,GATE,GATE])
check.expected['Demo']=dict(meshes=9,triangles=check.expected['Street-A']['triangles']+check.expected[GATE]['triangles']+check.expected[DISPLAY]['triangles'],size_m=[17.14,17.14,4.374])
objects=[o for o in scene.objects if o.type=='MESH' and o.name!='Infinite paper']
result=check.examine('Demo',objects)
print('EXTENDED',result,flush=True)
(out/'Verification/Extended-in-memory.json').write_text(json.dumps(result,indent=2))

