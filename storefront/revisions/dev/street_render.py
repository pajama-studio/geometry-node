import bpy,sys,os
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(P),str(P/'dev')]
from studio import gpu
for key in os.environ.get('VIEWS','Street-A Street-B Modules').split():
    bpy.ops.wm.open_mainfile(filepath=str(P/'build/Street'/(key+'.blend')))
    scene=bpy.context.scene
    gpu(scene)
    if os.getenv('BACK'):
        cam=scene.camera
        aim=Vector((3.53,3.53,1.82))
        cam.location=aim+Vector((24,24,10))
        cam.rotation_euler=(aim-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
        key+='-Rear'
    fast=bool(os.getenv('FAST'))
    scene.render.resolution_percentage=48 if fast else 100
    scene.cycles.samples=7 if fast else 32
    scene.render.filepath=str(P/'build/Street'/(key+'.png'))
    bpy.ops.render.render(write_still=True)
    print('RENDERED',key,flush=True)

