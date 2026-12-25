import bpy,os,sys,json
from pathlib import Path
root=Path(os.environ['TW'])/'Readback/Town-at-Work'
actors=json.loads((root/'Catalogue.json').read_text())['roles']
for i in (13,45):
    p=actors[i-1]
    f=root/p['motion_file']
    bpy.ops.wm.open_mainfile(filepath=str(f),use_scripts=False,load_ui=False)
    print([c.name for c in bpy.data.collections])
    r=bpy.data.objects[p['code']]
    print('Rig',r.users_collection,r.rotation_mode,r.rotation_euler[:],len(r.children))
    a=r.animation_data.action
    curves=a.layers[0].strips[0].channelbags[0].fcurves
    print('Action',a.name,len(curves),set((round(c.range()[0],4),round(c.range()[1],4),len(c.keyframe_points),len(c.modifiers)) for c in curves))
    print('Curves',[(c.data_path[:35],c.array_index)for c in list(curves)[:4]])
    print('Widgets',set((b.custom_shape.name if b.custom_shape else '')for b in r.pose.bones))
    print('External',bpy.data.libraries.keys(),list(r.children)[2].users_collection)

