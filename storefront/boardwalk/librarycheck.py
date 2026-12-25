"""Exercise the saved cameras and make an all-board native/GLB proof at identical scale."""
from roundtrip import *
from bpy_extras.object_utils import world_to_camera_view
def camera_bounds(nodes):
 s=ctx.scene;cam=s.camera
 assert cam.data.type=='ORTHO'
 inv=np.array(cam.matrix_world.inverted())
 scale=np.array([cam.data.ortho_scale,cam.data.ortho_scale*s.render.resolution_y/s.render.resolution_x])
 points=np.vstack([geo(o,True)[0] for o in nodes])*.001
 xy=(points@inv[:2,:3].T+inv[:2,3])/scale+.5
 return [float(xy.min()),float(xy.max())]
def roll_cam(base):
 read(base/'Blender/Roll-Study.blend')
 found=roots();nodes=[o for root in found.values() for o in root.children]
 frames=[]
 for i in range(1,50):
  ctx.scene.frame_set(i);ctx.view_layer.update()
  frames.append(camera_bounds(nodes))
 print('Roll camera',min(a for a,b in frames),max(b for a,b in frames),flush=True)
 assert min(a for a,b in frames)>.025 and max(b for a,b in frames)<.975
 return frames
def library(base,folder):
 read(base/'Blender/Boardwalk-100.blend')
 found=roots();assert len(found)==100
 matrices={k:v.matrix_world.copy() for k,v in found.items()}
 nodes=[o for root in found.values() for o in root.children]
 size=camera_bounds(nodes);print('Library camera',size,flush=True)
 assert size[0]>.016 and size[1]<.984
 w,h=2750,2138
 render('Library-Blender',8,folder,width=w,height=h)
 for root in found.values():
  for child in list(root.children):bpy.data.objects.remove(child,do_unlink=True)
  bpy.data.objects.remove(root,do_unlink=True)
 bpy.ops.outliner.orphans_purge(do_recursive=True)
 ctx.view_layer.active_layer_collection=ctx.view_layer.layer_collection
 for p in BOOK:
  bpy.ops.import_scene.gltf(filepath=str(base/'Boards'/(p.slug+'.glb')),import_shading='NORMALS',merge_vertices=False)
 found=roots();assert len(found)==100
 for k,o in found.items():o.matrix_world=matrices[k]
 ctx.view_layer.update()
 nodes=[o for root in found.values() for o in root.children]
 again=camera_bounds(nodes)
 assert np.max(abs(np.array(size)-np.array(again)))<.0004
 assert sum(len(o.data.loop_triangles) for o in nodes)==2053880
 render('Library-Import',8,folder,width=w,height=h)
 return size
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:];base=Path(args[0]);folder=Path(args[1])
 d={'roll':roll_cam(base)}
 if 'geometry' not in args:d['library']=library(base,folder/'Matches')
 (folder/'Cameras.json').write_text(json.dumps(d,indent=1))

