"""Make shop photography from the shipped GLBs and editable native library."""
import bpy
from photo import *
from native import route,test
def batch():
 n=1;job,doc,m=route(n)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 save=stage/'show';save.mkdir(exist_ok=True,parents=True)
 def f(i,l=0):return job/m['items'][i-1]['files'][str(l)]['path']
 def view(j,suffix,w,h,k=9,cam='front',l=0,t=60,style='night',span=None):
  dest=save/(suffix+'.png')
  if dest.exists()and os.environ.get('SKIP'):return
  render_one(f(j,l),dest,cam,t,w,h,k,style,span)
 def multi(title,tag,nx,ny,day,w,h,samples=7,t=42,tilt=.0):
  dest=save/(tag+'.png')
  if dest.exists()and os.environ.get('SKIP'):return
  s,obs=load_file(job/f'Examples/{title}.glb')
  activate(s,obs,t)
  settings(s,dest,w,h,samples,sky=(.232,.29,.511)if not day else(.691,.793,.953),ambient=.37 if not day else .592)
  for o in obs:
   if o.type=='LIGHT':
    if o.data.type=='SUN':
     o.data.energy=1.21 if day else .12;o.data.angle=.27;continue
    if 'RoomLight' in o.name:
     o.data.energy=27 if not day else 12;o.data.shadow_soft_size=.171;o.data.color=(1.,.49,.172)
     v=o.parent.matrix_world.translation if o.parent else o.matrix_world.translation
     light(s,'Bounce',(v.x+.012,.55,v.z+1.958),None,6.668,.25,(1.,.71,.36),'POINT')
    else:o.data.energy=1.26;o.data.shadow_soft_size=.13
   if 'Glass' in o.name:o.visible_shadow=False
  x0=1.5*(nx-1);z0=1.5*ny
  light(s,'Porch',(-1.2,-3.,ny*3+1.9),(x0,.02,z0),645 if not day else 1674,5.47,(.519,.745,1.)if not day else (1.,.92,.767))
  light(s,'Below',(nx*3,-3.6,z0-.051),(x0,0,z0),377 if not day else 944,5.74,(.842,.612,.434) if not day else(.72,.83,.95))
  camera(s,(x0,.2,z0),(tilt,-12.,.0),max(nx*3+.044,(ny*3+.04)*w/h))
  bpy.ops.render.render(write_still=True)
 def native():
  data=json.loads((doc/'Native.json').read_text())
  bpy.ops.wm.open_mainfile(filepath=str(job/data['file']),load_ui=False,use_scripts=False)
  s=bpy.context.scene
  s.frame_set(53);s.render.resolution_x=1650;s.render.resolution_y=661;s.cycles.samples=8
  s.render.filepath=str(save/'native.png')
  bpy.ops.render.render(write_still=True)
  bpy.ops.wm.read_factory_settings(use_empty=True)
 def animate():
  s,obs=load_file(f(1));dd=save/'Sequence';dd.mkdir(exist_ok=True)
  settings(s,dd/'frame',614,461,5,sky=(.234,.317,.508),ambient=.375)
  scene1(s,obs,'night',variant='macro',span=2.304,stage_pos=(0,.624,1.47))
  s.render.use_persistent_data=True;s.frame_start=0;s.frame_end=143;s.frame_step=3
  s.render.image_settings.compression=20
  bpy.ops.render.render(animation=True)
 cases=sys.argv[sys.argv.index('--')+1:]
 if 'base' in cases:
  multi('Quay-at-twilight','quay',3,2,False,1710,1140,10,100)
  native()
  multi('The-night-shift','late',4,3,False,1800,1350,8,31)
  multi('Day-shift','day',4,1,True,1800,450,8,50)
  view(1,'cat',1580,1060,15,'macro',t=60,span=2.279)
  view(11,'baker',1280,976,11,'detail',t=45,span=2.109)
  view(51,'flowers',1280,976,11,'detail',t=19,span=2.218)
 if 'proof' in cases:
  for j in [0,1,2]:view(1,'level'+str(j),646,646,8,'front',j)
  for variant in ('side','cut','back'):view(1,variant,729,729,8,variant,0,60,'day')
  view(1,'noon',862,862,8,'front',0,60,'day')
  view(1,'night',862,862,8,'front',0,60,'night')
  for i,t in [(1,60),(5,28),(11,67),(34,66),(38,64),(51,20),(62,53),(70,58),(81,44),(93,37)]:
   view(i,'story'+str(i),724,588,8,'detail',t=t)
 if 'gif' in cases:animate()
batch()
