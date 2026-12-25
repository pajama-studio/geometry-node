"""Blender Cycles contact sheets and product photography. Read only the exported GLBs."""
import sys,os,bpy,math,json,time
from mathutils import Vector
from pathlib import Path
from math import radians,sin,cos,pi
base=Path.cwd();stage=base/'build/shots'
def load_file(p,clear=True):
 if clear:bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx=bpy.context;s=ctx.scene
 s.render.fps=24
 old=set(s.objects)
 res=bpy.ops.import_scene.gltf(filepath=str(p),import_pack_images=True,import_select_created_objects=False,disable_bone_shape=True)
 assert res=={'FINISHED'}
 return s,[o for o in s.objects if o not in old]
def activate(s,objects,start=1):
 for o in objects:
  if o.animation_data and o.animation_data.action:
   print('Motion',o.name,o.animation_data.action.name,str(o.animation_data.action.frame_range)) if os.environ.get('PRINT_ACTIONS') else None
 s.frame_set(start)
def light(s,name,pos,target,watts,size,hue=(1.,1.,1.),kind='AREA'):
 data=bpy.data.lights.new(name,kind)
 data.energy=watts;data.color=hue
 if kind=='AREA':data.shape='DISK';data.size=size
 if kind=='POINT':data.shadow_soft_size=size
 o=bpy.data.objects.new(name,data)
 o.location=pos
 if target:o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 s.collection.objects.link(o)
 return o
def backdrop(s,z=0,ink=(.64,.624,.552),r=120):
 bpy.ops.mesh.primitive_plane_add(size=r,location=(0,0,z))
 o=bpy.context.object;o.name='Photo sweep'
 m=bpy.data.materials.new('Matte studio paper');m.diffuse_color=(*ink,1.)
 o.data.materials.append(m);return o
def camera(s,look,offset,span=3.78,crop=.0,perspective=0):
 data=bpy.data.cameras.new('Product portrait');ob=bpy.data.objects.new('Product portrait',data)
 data.type='ORTHO' if not perspective else 'PERSP'
 data.ortho_scale=span;data.shift_y=crop
 if perspective:
  data.lens=perspective
  offset=Vector(offset).normalized()*(span*perspective/36)
 ob.location=Vector(look)+Vector(offset)
 ob.rotation_euler=(Vector(look)-ob.location).to_track_quat('-Z','Y').to_euler()
 s.collection.objects.link(ob);s.camera=ob
def settings(s,dest,width=700,height=700,samples=8,sky=(.28,.304,.366),ambient=.48,ev=0,bg=False):
 s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples
 s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3;s.cycles.transparent_max_bounces=16
 s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=False;s.cycles.sample_clamp_indirect=7.0
 s.render.resolution_x=width;s.render.resolution_y=height;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if bg else 'RGB';s.render.film_transparent=bg
 s.render.filepath=str(dest);s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=ev
 world=bpy.data.worlds.new('Studio sky');world.use_nodes=True;s.world=world
 world.node_tree.nodes.get('Background').inputs[0].default_value=(*sky,1.)
 world.node_tree.nodes.get('Background').inputs[1].default_value=ambient
def scene1(s,obs,style='night',index=1,variant='front',span=None,stage_pos=None):
 for o in obs:
  if o.type=='LIGHT':
   print('Lamp',o.name,o.location[:],o.data.energy)
   o.data.energy=2.2 if 'Tank' in o.name else 28 if style=='night' else 12
   o.data.shadow_soft_size=.17;o.data.color=(1.,.50,.182) if 'Tank' not in o.name else (1.,.861,.71)
  if o.type=='MESH' and o.name.startswith('Glass'):o.visible_shadow=False
 # Fill below the sill for a more legible miniature.
 if style=='night':
  light(s,'Window bounce',(.024,.559,1.991),None,8.5,.289,(1.,.723,.43),'POINT')
  light(s,'Blue hour',(-3.8,-2.65,5.86),(0,0,1.5),266,4.55,(.53,.693,1.))
  light(s,'Street bounce',(3.81,-4.62,2.02),(0,0,1.5),109,4.87,(1.,.684,.43))
  light(s,'Roof line',(1.,2.87,4.93),(0,0,1.5),206,2.52,(.584,.72,1.))
 else:
  light(s,'Key',(-4.,-4.77,6.21),(0,0,1.5),667,5.74,(1.,.792,.578))
  light(s,'Window fill',(2.76,-3.,3.),(0,1,1.3),274,4.1,(.718,.822,1.))
  light(s,'Overhead',(2.,2.,5.),(0,0,1.5),666,3.1)
 opts={
 'front':((0,.28,1.496),(.54,-8.,.53),3.29,84),
 'straight':((0,.32,1.51),(0,-8.,0),3.03,0),
 'detail':((0,.54,1.529),(-1.28,-7.,.973),2.37,72),
 'macro':((0,.692,1.438),(.829,-7.,1.213),1.944,74),
 'side':((0,.98,1.5),(4.,-8.,2.98),4.08,0),
 'back':((0,.98,1.5),(-4.,7.,2.98),4.09,0),
 'cut':((0,1.013,1.36),(3.81,-7.,3.41),4.17,0),
 'model':((0,.859,1.5),(1.5,-8.,1.24),3.98,0),
 }
 if variant.startswith('actor'):
  for o in obs:
   if o.type=='MESH' and o.name not in ['Resident','Sleeves','Gaze','Grip','Goods']:o.hide_render=True
   if o.type=='LIGHT':o.hide_render=True
  backdrop(s,.133,(.52,.479,.4))
  light(s,'Hands',(-1.8,-1.74,3.86),(0,1.3,1.2),217.,3.43,(1.,.77,.55))
  light(s,'Shoulders',(1.4,3.18,2.92),(0,1.35,1.26),167.,3.,(.68,.827,1.))
  for label,v in zip(['front','rear','side','side2'],[(0,-5,.08),(.61,6,.81),(5,-.34,.37),(-5,-.48,.22)]):
   opts['actor'+label]=((0,1.32,1.185),v,2.19,0)
  opts['actorhand']=((.373,1.02,1.22),(3.1,-4.43,1.32),.63,67)
  opts['actorunder']=((.346,1.023,1.245),(.14,-4.,-3.541),.635,62)
 if variant=='cut':
  for o in obs:
   if o.name in ['Brickwork','Casement','Glass']:o.hide_render=True
 if variant in ['side','back','model','cut']:backdrop(s,z=.001,ink=(.061,.091,.122) if style=='night'else (.68,.64,.573))
 a,v,w,f=opts[variant];camera(s,stage_pos or a,v,span or w,perspective=f)
def render_one(p,dest,variant='front',frame=56,w=640,h=640,samples=8,style='night',span=None):
 s,objs=load_file(p)
 activate(s,objs,frame)
 settings(s,dest,w,h,samples,sky=(.23,.319,.508) if style=='night' else (.55,.642,.736),ambient=.37 if style=='night'else .62,ev=.02,bg=variant in ['front','straight','detail','macro'])
 scene1(s,objs,style,variant=variant,span=span)
 bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 options=json.loads(Path(sys.argv[sys.argv.index('--')+1]).read_text()) if '--'in sys.argv else []
 for opts in options:
  print('PHOTO',opts,flush=True)
  render_one(**opts)
