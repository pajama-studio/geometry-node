"""Use the background Blender command in README.md. This modifies the process scene."""
from pathlib import Path
import bpy,sys
if not bpy.app.background or '--' not in sys.argv:
 raise SystemExit('Run in background mode with -- followed by model IDs.')
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from make_props import KITS,DEST,selection,timing
from native import *
def make_source(r,library=False):
 key=r['key']
 if not library:studio(key)
 b=KITS[key]().center();owner=assemble(b,library=library)
 fps=24;scene=ctx.scene
 count=round(timing(key)*fps)
 scene.render.fps=fps;scene.frame_start=1;scene.frame_end=count+1
 for i in range(count+1):
  for name,val in example(key,i/count).items():
   owner[name]=float(val)
   owner.keyframe_insert(data_path='["'+name+'"]',frame=1+i,group='Controls')
 action=owner.animation_data.action
 action.name=r['clip'];action.use_fake_user=True
 for layer in action.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    for fc in bag.fcurves:
     for pt in fc.keyframe_points:pt.interpolation='LINEAR'
 owner.animation_data.action=None
 for name,n in defs(key)[0].items():owner[name]=float(n['rest'])
 owner['Demo']='Select this root. In Action Editor choose '+r['clip']+' for playback. Unlink the action to adjust the sliders freely.'
 owner.update_tag();ctx.view_layer.update()
 if library:return owner,action
 store_native(key,owner,DEST/r['source'])

if __name__=='__main__':
 for entry in selection(sys.argv[sys.argv.index('--')+1:],('source',)):make_source(entry)
