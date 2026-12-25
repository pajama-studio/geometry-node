"""Studio Blender source, motion and final GLB re-import photographs."""
from publish_local import *
from native import *
from preview import stage,camera
from reopen import test,V
from mathutils import Matrix
from mathutils import Vector
VIEWS={'ScratchTree':((6.67,-9.47,6.4),.759),'SlidePad':((5.3,-7.86,8.5),.285),'Hammock':((5.37,-10.61,5.6),.185),'SpringBoard':((7.34,-6.2,5.85),.125),'RopePost':((3.7,-10.1,3.99),0)}
def make_source(r):
 key=r['key'];studio(key);b=KITS[key]().center();owner=assemble(b)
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
 save(key,owner)
 dest=DEST/r['source'];dest.parent.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(HOME/'Source'/(key+'.blend'),dest)
 bpy.ops.wm.open_mainfile(filepath=str(dest),load_ui=False,use_scripts=False)
 stat=test(key,False);assert r['clip']in bpy.data.actions
 owner=bpy.data.objects[key]
 owner.animation_data_create();owner.animation_data.action=bpy.data.actions[r['clip']]
 if owner.animation_data.action_slot is None:owner.animation_data.action_slot=owner.animation_data.action.slots[0]
 for frame in (1,count//3+1,count*2//3+1,count+1):
  ctx.scene.frame_set(frame)
  for tag,v in example(key,(frame-1)/count).items():
   assert abs(owner[tag]-v)<2.e-5,(key,frame,tag,v,owner[tag])
 stat.update(action=r['clip'],sourceSHA256=digest(dest))
 save_json(W/'checks'/(key+'-blend.json'),stat)
def save_json(p,obj):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,indent=2))
def open_glb(path):
 bpy.ops.wm.read_factory_settings(use_empty=True);ctx.scene.render.fps=24
 assert bpy.ops.import_scene.gltf(filepath=str(path))=={'FINISHED'}
 ctx.view_layer.update()
def compare(r,tag):
 key=r['key'];path=DEST/r[tag];b=KITS[key](tag=='lite').center()
 open_glb(path)
 assert len(bpy.data.actions)>0
 real=sum(len(me.polygons) for me in bpy.data.meshes)
 assert real==b.ntri(),(key,real,b.ntri())
 mats=[];index=round(timing(key)*24)
 for frame in [0,index//6,index//3,index//2,3*index//4,index]:
  ctx.scene.frame_set(frame);ctx.view_layer.update()
  goal=matrices(b,example(key,frame/index))
  for k,m in goal.items():
   ob=bpy.data.objects.get(k);assert ob,k
   err=float(np.max(abs(V@np.asarray(ob.matrix_world)@V.T-m)))
   if err>3e-4:raise AssertionError((key,frame,k,err))
   mats.append(err)
 return dict(variant=tag,sha256=digest(path),triangles=real,maxTransformDifference=max(mats),poseCount=6)
def photograph(row,back=False):
 key=row['key']
 eye,t=EYES.get(key,VIEWS.get(key,((5.6,-9.74,5.69),.38)))
 if back:eye=(-eye[0],-eye[1],eye[2]*.62);t=.69 if t<.5 else .168
 frame=round(t*round(timing(key)*24));ctx.scene.frame_set(frame);ctx.view_layer.update()
 view=Vector(eye).normalized();q=(-view).to_track_quat('-Z','Y');rot=np.array(q.to_matrix())
 points=[]
 for ob in ctx.scene.objects:
  if ob.type!='MESH':continue
  v=np.empty(len(ob.data.vertices)*3,dtype='float32')
  ob.data.vertices.foreach_get('co',v)
  a=np.asarray(ob.matrix_world)
  points.append(v.reshape(-1,3)@a[:3,:3].T+a[:3,3])
 cloud=np.vstack(points);local=cloud@rot
 lo=local.min(axis=0);hi=local.max(axis=0)
 target=(lo+hi)*.5@rot.T;diameter=max((hi-lo)[:2])*1.205
 stage()
 s=ctx.scene
 camera(target,eye,diameter,460 if back else 896,460 if back else 896)
 s.cycles.samples=4 if back else 12
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
 dst=(W/'back'/Path(row['preview']).name if back else DEST/row['preview'])
 dst.parent.mkdir(parents=True,exist_ok=True)
 s.render.filepath=str(dst);bpy.ops.render.render(write_still=True)
 return dict(previewSha=digest(dst),previewFrame=frame,dimensions=[s.render.resolution_x,s.render.resolution_y])
def validate(row,just=False):
 key=row['key'];stat={}
 stat['lite']=compare(row,'lite')
 stat['file']=compare(row,'file')
 if not just:stat.update(photograph(row))
 save_json(W/'checks'/(key+'-glb.json'),stat)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for r in args_subset(args[1:]):
  if args[0]in ['all','blend']:make_source(r)
  if args[0]in ['all','still','glb']:validate(r,args[0]=='glb')
  if args[0]=='back':open_glb(DEST/r['lite']);photograph(r,True)
  print('FINISHED',args[0],r['key'],flush=True)
