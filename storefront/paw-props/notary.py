"""Test the actual compressed native projects with no auto-running scripts.
Read the controller action back from disk, compare every pose and frame to the exported transform plan.
"""
import bpy,json,sys,os
from publish_local import *
from reopen import test,V
from mathutils import Matrix
ctx=bpy.context
def action_pass(base,dest,rows):
 dest.mkdir(exist_ok=True,parents=True)
 for r in rows:
  f=base/r['source'];k=r['key'];b=KITS[k]().center()
  bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
  assert not list(bpy.data.texts) and not list(bpy.data.libraries)
  assert ctx.scene.unit_settings.system=='METRIC'and ctx.scene.unit_settings.scale_length==1
  assert all(im.filepath.startswith('//')and im.packed_file for im in bpy.data.images if im.source=='FILE')
  details=test(k,False)
  for key,m in b.layers.items():
   sh=bpy.data.objects[key].data.materials
   codes=list(dict.fromkeys(m.codes));assert len(sh)==len(codes)
   for shade,tone in zip(sh,codes):
    assert np.max(abs(np.asarray(shade.diffuse_color[:3])-rgb(tone)))<1e-6,(k,key,tone)
  scene=ctx.scene;owner=bpy.data.objects[k]
  assert scene.render.fps==24 and scene.frame_start==1
  n=round(timing(k)*24)
  assert scene.frame_end==n+1
  owner.animation_data_create()
  assert owner.animation_data.action is None
  owner.animation_data.action=bpy.data.actions[r['clip']]
  if owner.animation_data.action_slot is None:owner.animation_data.action_slot=owner.animation_data.action.slots[0]
  errors=[0.,0.,0.];peak=None;channels=0
  for i in range(n+1):
   scene.frame_set(i+1);ctx.view_layer.update()
   v=example(k,i/n);mx=matrices(b,v)
   for c,value in v.items():
    err=abs(owner[c]-value)
    errors[0]=max(errors[0],err)
   for o,t in mx.items():
    ob=bpy.data.objects[o]
    m=V@np.array(ob.matrix_world)@V.T
    err=float(np.max(abs(m-t)));pos=float(np.linalg.norm(t[:3,3]-m[:3,3]))
    channels+=1
    if err>errors[1]:peak=dict(node=o,frame=i+1,delta=err)
    errors[1]=max(errors[1],err);errors[2]=max(errors[2],pos)
  details.update(sourceSHA256=digest(f),clip=r['clip'],frames=n+1,matrices=channels,propMax=errors[0],matrixMax=errors[1],positionMaxM=errors[2],peak=peak)
  print('MOTION',k,n+1,channels,*['%.8g'%x for x in errors],peak,flush=True)
  if errors[0]>1e-5 or errors[1]>1e-5:print('CHECK',k,peak,errors,flush=True)
  save(dest/(k+'.json'),json.dumps(details,indent=2))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 action_pass(Path(args[0]).resolve(),Path(args[1]).resolve(),args_subset(args[2:]))
