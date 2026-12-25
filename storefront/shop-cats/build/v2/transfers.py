from filing import *
from proof import deformed
import zlib
def openfile(path):
    fresh()
    if path.suffix=='.blend':
      bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    elif path.suffix=='.glb':
      bpy.ops.import_scene.gltf(filepath=str(path),import_pack_images=True,merge_vertices=False,guess_original_bind_pose=True)
    else:
      bpy.ops.import_scene.fbx(filepath=str(path),use_anim=True,use_image_search=False,automatic_bone_orientation=False,ignore_leaf_bones=False)
    ctx.view_layer.update()
    obs=[o for o in ctx.scene.objects if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)]
    root=[o for o in ctx.scene.objects if o.type=='ARMATURE'][0]
    return root,obs
def select_move(root,k,t):
    a=[a for a in bpy.data.actions if CLIPS[k][0] in a.name];assert len(a)==1,[o.name for o in bpy.data.actions]
    a=a[0];ad=assign(root,a)
    for tr in list(ad.nla_tracks):tr.mute=True
    f=a.frame_range[0]+t
    ctx.scene.frame_set(round(f))
    return a
def snapshot(root,obs,k,t):
    select_move(root,k,t)
    graph=ctx.evaluated_depsgraph_get();out={}
    for ob in obs:
     pts=deformed(ob,graph)
     m=np.array(ob.matrix_world)
     pos=pts@m[:3,:3].T+m[:3,3]
     out[ob.name]=pos
    return out
if __name__=='__main__':
 for path in map(Path,sys.argv[sys.argv.index('--')+1:]):
    root,obs=openfile(path)
    print('FILE',path.name,'ARM',root.name,len(root.data.bones),'OB',len(obs))
    print('Parts',[(o.name,len(o.data.vertices)) for o in obs])
    print('IMG',[(q.name,q.size[:],bool(q.packed_file)) for q in bpy.data.images if q.type=='IMAGE'])
    print('MOT',[(a.name,tuple(a.frame_range),len(a.slots)) for a in bpy.data.actions])
    for k,t in [(0,0),(0,94),(5,12),(11,52)]:
      d=snapshot(root,obs,k,t)
      x=np.vstack(list(d.values()))
      print('Shot',k,t,np.round(x.min(axis=0),5),np.round(x.max(axis=0),5))
