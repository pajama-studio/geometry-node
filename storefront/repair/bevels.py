import sys,os
from pathlib import Path
import bpy,bmesh
from collections import Counter
p=Path(os.getenv('D'))/'revisions'
sys.path.insert(0,str(p))
import quayside as q
q.register()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.quay.preset(key='MARINA')
bpy.ops.quay.build()
graph=bpy.context.evaluated_depsgraph_get()
def inspect(o):
    me=o.evaluated_get(graph).data
    bad=[t for t in me.loop_triangles if t.area<1e-12]
    return len(bad),Counter(me.materials[t.material_index].name for t in bad).most_common(3)
for o in bpy.context.scene.objects:
    if o.type!='MESH':continue
    val=inspect(o)
    if not val[0]:continue
    print(o.name,val)
    if len(o.modifiers):
        m=o.modifiers[0]
        w=m.width
        for scale in [.95,.88,.757,.654,.5,.334,.25,.2,.133,.1,.08]:
            m.width=w*scale
            bpy.context.view_layer.update()
            print(scale,inspect(o))

