"""Motion studies of the actual archived assets. No generated backgrounds or stock footage."""
from camera_roll import *
import numpy as np
from math import sqrt
FRAMES=W/'reel';width,height=1440,810
def smooth(x):x=min(1,max(x,0));return x*x*(3-2*x)
def shutter(folder,i,preview=False):
 sc=ctx.scene;sc.render.use_persistent_data=True
 sc.render.image_settings.color_mode='RGB';sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=98
 sc.cycles.samples=7;sc.cycles.use_adaptive_sampling=False
 sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2
 if os.environ.get('BOARD_CPU','0')!='1':
  try:
   pref=ctx.preferences.addons['cycles'].preferences
   pref.compute_device_type='METAL';pref.refresh_devices()
   for d in pref.devices:d.use=d.type=='METAL'
   if any(d.use for d in pref.devices):sc.cycles.device='GPU'
  except Exception:sc.cycles.device='CPU'
 if i is None:
  sc.render.filepath=str(folder/'####')
  sc.render.use_file_extension=True
  sc.render.use_overwrite=True
  sc.cycles.use_animated_seed=False
  bpy.ops.render.render(animation=True)
  return
 file=folder/('%04d.jpg'%i)
 sc.render.filepath=str(file)
 t=time.monotonic()
 bpy.ops.render.render(write_still=True)
 print('Shot',folder.name,i,round(time.monotonic()-t,2),flush=True)
def start(which,frames,pose,peek):
 folder=FRAMES/('check-'+which if peek else which)
 folder.mkdir(parents=True,exist_ok=True)
 sc=ctx.scene
 cs=sc.camera
 nodes=[o for o in sc.objects if o.type=='MESH' and o.get('Part')]
 probes=[]
 for o in nodes:
  v=np.empty(len(o.data.vertices)*3,'f')
  o.data.vertices.foreach_get('co',v)
  probes.append((o,v.reshape(-1,3)))
 vals=[]
 for i in range(frames):
  pose(i,i/(frames-1));ctx.view_layer.update()
  inv=cs.matrix_world.inverted()
  lo=np.array([1.,1.]);hi=np.array([-1.,-1.])
  for o,v in probes:
   m=np.array(inv@o.matrix_world)
   xy=v@m[:2,:3].T+m[:2,3]
   xy=xy/[cs.data.ortho_scale,cs.data.ortho_scale*height/width]+.5
   lo=np.minimum(lo,np.min(xy,axis=0));hi=np.maximum(hi,np.max(xy,axis=0))
  vals.append([i,lo.tolist(),hi.tolist()])
 low=min(min(v[1]) for v in vals);high=max(max(v[2]) for v in vals)
 print('Limits',which,low,high,flush=True)
 assert low>=.025 and high<=.975
 (folder/'frame-bounds.json').write_text(json.dumps(vals,indent=1))
 if not peek:
  sc.frame_start=1;sc.frame_end=frames;sc.render.fps=24
  if which!='roll':
   for j in range(frames):
    pose(j,j/(frames-1))
    for ob in nodes+list(roots().values())+[cs]:
     ob.keyframe_insert(data_path='location',frame=j+1)
     ob.keyframe_insert(data_path='rotation_euler' if ob.rotation_mode!='QUATERNION' else 'rotation_quaternion',frame=j+1)
  sc.frame_set(1)
  shutter(folder,None)
  assert len(list(folder.glob('*.jpg')))==frames
  return
 for i in [0,frames//2,frames-1]:
  pose(i,i/(frames-1));ctx.view_layer.update();shutter(folder,i,peek)
def turn(base,peek):
 ids=[1,19,23,46,93]
 lookup=isolate(base,ids,True);props=[]
 for j,n in enumerate(ids):
  item=lookup[n];top=board(BOOK[n-1]).bounds()[1][2]*.0005
  item.rotation_mode='XYZ'
  props.append((item,(j-2)*.365,top))
 studio((0,0,.21),(0,-.32,4),1.968,0,paper='Ceramic',w=width,h=height)
 def pose(i,t):
  for j,(item,x,z) in enumerate(props):
   u=smooth((t-j*.038-.04)/.77);a=pi+.046+u*(pi-.157)
   item.rotation_euler=(0,a,0)
   item.location=(x-z*sin(a),0,.205-z*cos(a))
 start('turn',72,pose,peek)
def parts_study(base,peek):
 group=isolate(base,[23],True);root=group[23];objects=parts(root)
 pos={k:o.location.copy() for k,o in objects.items()}
 studio((0,0,.134),(2.66,-1.15,1.37),1.32,-.237,paper='Ceramic',w=width,h=height)
 def pose(i,t):
  t1=smooth((t-.043)/.366)*(1-smooth((t-.57)/.39))
  t2=smooth((t-.157)/.372)*(1-smooth((t-.525)/.306))
  for k,o in objects.items():
   x,y,z=pos[k]
   z+=.037*t1
   if 'wheel' in k:x+=(-1 if x<0 else 1)*.147*t2
   if 'wheel' in k or 'truck' in k:z-=.168*t1
   elif 'bolts' in k:z+=.127*t1
   elif 'Guards'==k:z-=.060*t2
   o.location=(x,y,z)
  camera((0,0,.053),(2.66,-.65+.55*smooth(t),1.56),1.332,width,height)
 start('parts',72,pose,peek)
def run(base,peek):
 read(base/'Blender/Roll-Study.blend')
 camera((0,0,.071),(4.45,-.12,2.751),2.525,width,height)
 def pose(i,t):ctx.scene.frame_set(i+1)
 start('roll',49,pose,peek)
if __name__=='__main__':
 opts=sys.argv[sys.argv.index('--')+1:];base=Path(opts[0]);peek='peek' in opts
 for name,fn in [('turn',turn),('parts',parts_study),('roll',run)]:
  if name in opts:fn(base,peek)

