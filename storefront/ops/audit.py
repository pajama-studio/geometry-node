from pathlib import Path
import bpy,os,json
bpy.ops.wm.open_mainfile(filepath=str(Path(os.environ['BLOCK'])/'Quayside-Block/Scenes/Modules.blend'),load_ui=False,use_scripts=False)
for r in bpy.context.scene.objects:
    if not r.get('part_code'):continue
    print(r['part_code'],', '.join(c.get('layer','?') for c in r.children if c.type=='MESH'), len([c for c in r.children if c.type=='LIGHT']))
for r in bpy.context.scene.objects:
    if r.type=='LIGHT' and not r.parent:print(r.name,[round(x,2) for x in r.location],r.data.energy,r.data.size if r.data.type=='AREA' else 'sun')
