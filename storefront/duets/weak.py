import bpy,os
from pathlib import Path
from collections import Counter
w=Path(os.environ['DW'])
bpy.ops.wm.open_mainfile(filepath=str(w/'Pilot.blend'),use_scripts=False,load_ui=False)
types=[(k,r)for k in ['collections','objects','meshes','materials','actions','armatures']for r in list(getattr(bpy.data,k))if r.library_weak_reference]
print('SOURCES',Counter(k for k,r in types))
for k in sorted(set(k for k,r in types)):
    r=next(r for kind,r in types if kind==k)
    dst=r.copy()
    print(k,r.name,dst.library_weak_reference,r.library_weak_reference.is_property_readonly('filepath'))
print('Refs',len(bpy.utils.blend_paths(absolute=False)))

