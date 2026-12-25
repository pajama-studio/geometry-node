"""Make the dusk render camera and practical lighting available to customers."""
from pathlib import Path
import os,sys,json,zipfile,hashlib,shutil
sys.path.insert(0,str(Path(__file__).parent))
from market_views import *
Q=P.parent
a=Q/'After-Hours';a.mkdir(exist_ok=True)
dst=a/'Block-A-Evening.blend'
s=open_scene('Block-A')
s.render.use_persistent_data=False
light(s,'dusk')
eye(s.camera,(3.96,3.44,3.34),(-13,-20,10.5),18.35)
s.render.resolution_x=1260
s.render.resolution_y=1000
s.cycles.samples=32
s.render.filepath='//Render/Front-dusk.png'
s.camera.name='Evening | Corner'
s.cycles.device='CPU'
def addview(name,loc,delta,width):
    c=s.camera.copy()
    c.data=s.camera.data.copy()
    c.name=name
    s.camera.users_collection[0].objects.link(c)
    eye(c,loc,delta,width)
    return c
addview('Evening | Whole block',(13.5,13.5,.557),(-31,-42,45.1),64.667)
addview('Evening | Fountain',(13.5,13.5,1.61),(-7,-9,17.801),24.991)
addview('Evening | Sail',(3.,3.,3.36),(-16,-19,9.62),12.05)
ctx.view_layer.update()
ctx.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(dst),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(dst),load_ui=False,use_scripts=False)
s=ctx.scene
assert not bpy.data.libraries and not bpy.data.texts and not any(im.filepath and im.source=='FILE' for im in bpy.data.images)
assert sum(bool(o.get('part_code')) for o in s.objects)==246
c=[o.name for o in s.objects if o.type=='CAMERA']
assert len(c)==4 and s.camera.name=='Evening | Corner' and s.render.resolution_x==1260
gpu(s)
s.render.resolution_percentage=50;s.cycles.samples=9
s.render.filepath=str(P/'Evening-verified.png')
bpy.ops.render.render(write_still=True)
shutil.copyfile(Path(os.environ['BLOCK'])/'Launch/ART-LICENCE.txt',a/'ART-LICENCE.txt')
(a/'OPEN-ME.txt').write_text("""QUAYSIDE     /     AFTER HOURS
An extra lighting setup for Model Boat Works & Town Block

1. Extract this folder and open Block-A-Evening.blend in Blender 5.0.1.
2. Press F12 to render the corner. No other downloads or add-ons are needed.
3. For a different view, select a camera in the Studio collection. Use
   View > Cameras > Set Active Object as Camera, then press F12 again.

Camera views
    Evening | Corner       Boat Works at sunset, framed for 1260 x 1000
    Evening | Whole block  The complete 45 m square and its four roads
    Evening | Fountain     A walk through the courtyard
    Evening | Sail         A closer look at Jules outside the shop

This is Layout A with a low sun, cool skylight and brighter interior lamps.
The buildings are the same editable assemblies. The extra cameras have the
same aspect ratio. Select a building's parent in the Outliner to move its
windows, rooms and interior lights together. The taller roof pieces have
their own mesh layers. Change the Sun and the World to adjust the time of day.

The camera lights and room lights use Blender's Cycles renderer. This file
defaults to CPU rendering so it can open without a particular GPU. Use GPU
Compute if your device supports it. Small grain differences between devices
are normal. Lighting and cameras are specific to this Blender scene.

The main Quayside-Block archive contains the original daytime layouts,
separate buildings, GLBs, street examples and illustrated guide.
The included art licence applies to this lighting example.
""")
z=Q/'Quayside-After-Hours.zip'
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as f:
    for p in (dst,a/'ART-LICENCE.txt',a/'OPEN-ME.txt'):f.write(p,'Quayside-After-Hours/'+p.name)
with zipfile.ZipFile(z) as f:
    assert len(f.namelist())==3 and f.testzip() is None
(P/'Evening-check.json').write_text(json.dumps({'bytes':z.stat().st_size,'sha256':hashlib.sha256(z.read_bytes()).hexdigest(),'reopened':True,'assemblies':246,'cameras':c,'version':bpy.app.version_string},indent=2))
print('VERIFIED',z,flush=True)
