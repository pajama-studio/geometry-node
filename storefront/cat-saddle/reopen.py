"""Independently load both files, including images, node origins, editable controls and flat contacts."""
from master import *
import os
def signature(file):
 if file.suffix=='.blend':
  bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
  assert ctx.scene.unit_settings.system=='METRIC' and ctx.scene.unit_settings.scale_length==1.
 else:
  bpy.ops.wm.read_factory_settings(use_empty=True)
  assert bpy.ops.import_scene.gltf(filepath=str(file))=={'FINISHED'}
 ctx.view_layer.update()
 wanted=build_model();names=set(wanted.nodes)
 actual=set(bpy.data.objects.keys());assert names==actual,actual.symmetric_difference(names)
 assert not bpy.data.libraries and not bpy.data.texts and not bpy.data.actions and not bpy.data.cameras
 assert all(t.type in ('MESH','EMPTY') for t in bpy.data.objects)
 graph={};count=0
 root=bpy.data.objects[MAIN]
 for name,node in wanted.nodes.items():
  o=bpy.data.objects[name]
  assert (o.parent.name if o.parent else None)==node['par'],name
  assert (o.matrix_world.translation-Vector(wanted.origins[name])).length<.000001,(o.name,o.matrix_world.translation,wanted.origins[name])
  assert (o.scale-Vector((1.,1.,1.))).length<.000001
  assert max(abs(v)for v in o.rotation_euler)<.000001
  if not o.data:continue
  m=o.data
  assert not m.validate(verbose=True),name
  m.calc_loop_triangles()
  assert not any(p.area<1.e-13 for p in m.polygons)
  assert len(m.loop_triangles)==wanted.layers[name].triangles(),name
  count+=len(m.loop_triangles)
  smooth=m.uv_layers.active if m.uv_layers else None
  if material(GROUPS[name]):
   assert smooth and len(smooth.data)==len(m.loops),name
   assert all(any(x.type=='TEX_IMAGE'and x.image is not None for x in mat.node_tree.nodes)for mat in m.materials),name
  if file.suffix=='.glb':
   assert len(m.color_attributes)>=1
  array=np.array([o.matrix_world@v.co for v in m.vertices],float)
  graph[name]=np.unique(np.round(array,6),axis=0)
 assert count==wanted.ntri()
 pics=[v for v in bpy.data.images if v.type!='RENDER_RESULT'and v.name!='Viewer Node']
 assert len(pics)==2,[v.name for v in pics]
 dims=[]
 for img in pics:
  assert img.packed_file and img.packed_file.size>0,(img.name,img.filepath)
  w,h=img.size[:];dims.append((w,h))
  pixels=np.empty(w*h*4,dtype='f');img.pixels.foreach_get(pixels)
  assert .01 < np.std(pixels[::4])<.3 and pixels[::4].min()>.1,(img.name,pixels.min(),pixels.max())
 assert sorted(dims)==[(128,128),(256,128)],dims
 # Simulate an artist lifting the removable cushion. The piping and sockets follow, the teak and copper stay.
 before={obj.name:obj.matrix_world.copy()for obj in bpy.data.objects}
 cushion=bpy.data.objects['Cushion']
 cushion.location.z+=.08;ctx.view_layer.update()
 for obj in bpy.data.objects:
  expected=.08 if obj.name in ['Cushion','Piping','TailExit','PawPlane']else 0.
  assert abs(obj.matrix_world.translation.z-before[obj.name].translation.z-expected)<1.e-6
 cushion.location.z-=.08;ctx.view_layer.update()
 # Check an installed unit on a rotated parent, preserving the foot origin.
 root.rotation_euler=(.095,-.154,.832)
 root.location=(1.121,.72,.416)
 ctx.view_layer.update()
 foot=root.matrix_world.inverted()@bpy.data.objects['PawPlane'].matrix_world.translation
 assert (foot-Vector((0,0,TOP))).length<1e-6
 print(file.name,len(names),'names',count,'triangles',dims,'packed')
 return graph
def inspect():
 directory=Path(os.environ.get('CHECK_MODEL',M))
 vals=[signature(directory/(NAME+e))for e in ('.blend','.glb')]
 peak=0.
 for name,x in vals[0].items():
  y=vals[1][name]
  # Identical workshop vertices can be split in GLB along material and shading borders.
  def match(u,v):
   return max(float(np.sqrt(np.min(np.sum((a[:,None]-v[None])**2,axis=2),axis=1)).max())for a in np.array_split(u,1+len(u)//56))
  peak=max(peak,match(x,y),match(y,x))
 assert peak<.000003,peak
 result=dict(blender=bpy.app.version_string,loadedSource=True,reimportedGLB=True,externalDependencies=0,
             packedMaps=['Teak 256 by 128','Canvas 128 by 128'],maxVertexDeltaAfterMicronRounding=peak,
             meshNodes=len(vals[0]),allNodes=len(bpy.data.objects),removablePadTest=True,rotatedParentTest=True)
 (W/'reopened.json').write_text(json.dumps(result,indent=2)+'\n')
 print('Reopen passed',peak)
if __name__=='__main__':inspect()
