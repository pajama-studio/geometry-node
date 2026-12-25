"""Produce a transparent Quayside streetscape for the itch.io profile masthead.
Work in memory on the approved scene. No source or product files are saved.
"""
import bpy,sys,os
from mathutils import Vector
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
src=Path(args[0]);out=Path(args[1]);out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
s=bpy.context.scene
s.render.engine='CYCLES'
try:
 p=bpy.context.preferences.addons['cycles'].preferences
 p.compute_device_type='METAL'
 p.get_devices()
 for dev in p.devices:dev.use=dev.type=='METAL'
 if any(d.use for d in p.devices):s.cycles.device='GPU'
except Exception:pass
s.cycles.use_denoising=True;s.render.film_transparent=True
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.render.use_stamp_filename=False;s.render.use_stamp=False;s.render.resolution_percentage=100
for obj in s.objects:
 if obj.type=='LIGHT' and obj.data.type=='SUN':
  obj.rotation_euler=Vector((-.515,1,-1.465)).to_track_quat('-Z','Y').to_euler()
  obj.data.angle=.164
 if obj.name=='Infinite paper':obj.hide_render=True
nodes=[k for k in s.objects if k.get('part_code') and not k.parent]
print('LAYOUT',[(o.name,tuple(round(a,1) for a in o.location)) for o in nodes if o.get('category') in ['Buildings','People']],flush=True)
def frame(name,target,delta,scale,x,y,samples):
 s.camera.location=Vector(target)+Vector(delta)
 s.camera.rotation_euler=(-Vector(delta)).to_track_quat('-Z','Y').to_euler()
 s.camera.data.type='ORTHO';s.camera.data.ortho_scale=scale
 s.render.resolution_x=x;s.render.resolution_y=y;s.cycles.samples=samples
 s.render.filepath=str(out/(name+'.png'))
 bpy.ops.render.render(write_still=True)
def crop():
 for k in nodes:
  group=k.get('category');x,y,z=k.location
  visible=(group=='Pavements' and ((y==-3) or (x in [-3,30] and y in [0,3,6]))) or (group=='Buildings' and y==0) or (group=='Ground' and x<27 and (y<6 or (9<=x<18 and y<15))) or (group in ['Trees','Street furniture','People'] and -3<=y<5)
  if group=='Street furniture' and k.get('part_code')=='Mooring-post':visible=False
  for a in k.children_recursive:a.hide_render=not visible
  k.hide_render=not visible
  if visible and group in ['Trees','Street furniture']:print('KEEP',k.name,tuple(k.location))
 if 'clock' in args:
  for k in nodes:
   if k.get('part_code')=='02-Clock-House':
    k.location=(10.5,6.6,0);k.rotation_euler.z=0
    k.hide_render=False
    for a in k.children_recursive:a.hide_render=False
 bpy.context.view_layer.update()
if 'test' in args:
 frame('a',(13.5,3.04,4.38),(0,-39,5.5),35.4,1238,530,8)
crop()
if 'test' in args:
 frame('d',(13.5,1.6,5.5),(-3.2,-40,5.4),35.4,1238,555,8)
 frame('e',(13.5,1.6,5.5),(0,-39,3.66),34,1238,555,8)
if 'full' in args:
 frame('street',(13.5,1.6,6.22),(0,-39,3.66),34,2780,1340,45)

