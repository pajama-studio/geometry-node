"""Original, measured GLB photography. The floor and studio lights are presentation only."""
from photo import *
from native import route
import hashlib
from mathutils import Matrix
from math import radians
import importlib
def bounds_of(s,obs,times):
 pieces=[]
 for t in times:
  s.frame_set(t)
  for o in obs:
   if o.type=='MESH':
    obj=o.evaluated_get(bpy.context.evaluated_depsgraph_get()) if o.find_armature()else o
    pieces.extend([obj.matrix_world@Vector(v) for v in obj.bound_box])
 lo=Vector([min(p[i]for p in pieces) for i in range(3)])
 hi=Vector([max(p[i]for p in pieces) for i in range(3)])
 return pieces,lo,hi
def shoot(path,dest,w=470,h=470,frame=62,view=(3.7,-9.6,4),samples=5,paper=(.631,.61,.553),temperature=(1.,.81,.614),sky=(.671,.756,.896),ambient=.59,span=None,aim=None,margin=1.124,motion=False,high=False,focusframes=None,bias=-.532):
 s,obs=load_file(path)
 ps,lo,hi=bounds_of(s,obs,focusframes or ([0,20,39,56,72,91,117,128]if motion else [frame]))
 assert ps
 front=Vector(view).normalized();rot=(-front).to_track_quat('-Z','Y').to_matrix()
 fit=[rot.transposed()@p for p in ps]
 bot=Vector([min(p[i]for p in fit)for i in range(3)])
 top=Vector([max(p[i]for p in fit)for i in range(3)])
 target=Vector(aim) if aim else rot@((bot+top)*.5)
 sc=span or (max((top.x-bot.x)*max(1,h/w),(top.y-bot.y)*max(1,w/h))*margin)
 key=max(.43,min(sc,max(hi-lo)));ctr=(lo+hi)*.5
 for o in obs:
  if o.type=='LIGHT':
   o.data.energy=2.83 if o.data.type=='POINT' else .42
   if o.data.type=='POINT':o.data.shadow_soft_size=.17
  if o.type=='MESH'and all(z.material and z.material.name.split('.')[0]in ('Glass','Water') for z in o.material_slots):o.visible_shadow=False
 s.frame_set(frame)
 settings(s,dest,w,h,samples,sky=sky,ambient=ambient,ev=bias,bg=paper is None)
 if paper is not None:
  sheet=backdrop(s,z=-.0016,ink=paper)
  mat=sheet.data.materials[0];mat.use_nodes=True
  shader=mat.node_tree.nodes.get('Principled BSDF')
  shader.inputs['Base Color'].default_value=(*paper,1.);shader.inputs['Roughness'].default_value=.94
 # Illuminate every catalogue subject at the same relative scale.
 light(s,'Morning',ctr+Vector((-.86,-1.15,1.63))*key,ctr,126*key**2,key*1.06,temperature)
 light(s,'Paper bounce',ctr+Vector((1.12,-.76,.65))*key,ctr,32*key**2,key*1.44,(.66,.84,1.))
 light(s,'Window rim',ctr+Vector((.5,.92,1.26))*key,ctr,69*key**2,key*.97,(.997,.831,.712))
 camera(s,target,front*max(7,(hi-lo).length*1.9),sc)
 if motion:
  dest.parent.mkdir(exist_ok=True,parents=True);s.render.use_persistent_data=True;s.frame_start=0;s.frame_end=143;s.frame_step=3
  s.render.image_settings.compression=14
  bpy.ops.render.render(animation=True)
 else:bpy.ops.render.render(write_still=True)
def build(n,argv):
 job,doc,m=route(n);root=stage/f'set{n}';root.mkdir(exist_ok=True,parents=True)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 style=importlib.import_module('camera'+str(n))
 def one(id,name=None,l=0,**params):
  if isinstance(id,int):
   rec=m['items'][id-1];assert rec['id']==id
   path=job/rec['files'][str(l)]['path']
  else:path=job/'Examples'/(id+'.glb')
  piece=name or f'{id:03}'
  motion=params.get('motion',False)
  dest=root/(piece+'/frame'if motion else piece+'.png')
  sigfile=root/(piece+'.sig')
  code=hashlib.sha256(path.read_bytes()+str(params).encode()+Path(__file__).read_bytes()).hexdigest()
  exists=(dest.is_file() if not motion else len(list(dest.parent.glob('frame*.png')))==48)
  if exists and sigfile.exists()and sigfile.read_text()==code and not os.environ.get('REDO'):return
  print('SHOOT',piece,path.name,flush=True)
  shoot(path,dest,**params);sigfile.write_text(code)
 if 'cards' in argv:
  ids=os.environ.get('PIECES','')
  for r in m['items']:
   i=r['id']
   if ids and str(i)not in ids.split(','):continue
   one(i,**style.card(i))
 if 'plates'in argv:style.plates(one)
 if 'loop'in argv:style.loop(one)
 if 'native'in argv:
  data=json.loads((doc/'Native.json').read_text())
  bpy.ops.wm.open_mainfile(filepath=str(job/data['file']),load_ui=False,use_scripts=False)
  s=bpy.context.scene;s.frame_set(58)
  s.render.resolution_x=1740;s.render.resolution_y=round(s.render.resolution_x*getattr(style,'chapter_ratio',.49));s.cycles.samples=8
  s.render.filepath=str(root/'native.png');bpy.ops.render.render(write_still=True)
args=sys.argv[sys.argv.index('--')+1:]
build(int(args[0]),args[1:])
