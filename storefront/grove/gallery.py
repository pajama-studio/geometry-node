"""Reopen the real file. Export the planted scene and an independent mesh probe."""
from native import *
import hashlib
def reopened(base=K):
 bpy.ops.wm.open_mainfile(filepath=str(base/'Blender'/NATIVE.name),load_ui=True,use_scripts=False)
 assert C.scene.name=='01 | Reading pool',C.scene.name
 assert len(bpy.data.scenes)==2
 lib=bpy.data.scenes['02 | Tree library']
 assert len([o for o in lib.objects if o.asset_data])==100
 assert len([o for o in C.scene.objects if o.get('tree_id')])==12
 return lib
def output(g,where,meshes,level,raw=False):
 # Store the exact object-space transform applied by Blender. IDs index labels.
 seq=[];names=[];ranges=[]
 C.view_layer.update()
 dep=C.evaluated_depsgraph_get()
 for o in meshes:
  ev=o if raw else o.evaluated_get(dep)
  me=ev.data
  n=len(me.vertices)
  vs=np.empty((n,3),dtype='f4');me.vertices.foreach_get('co',vs.ravel())
  M=np.array(o.matrix_world)
  if not raw:vs=vs.astype('f8')@M[:3,:3].T+M[:3,3]
  vs=vs[:,[0,2,1]].copy();vs[:,2]*=-1
  me.calc_loop_triangles()
  ix=np.empty((len(me.loop_triangles),3),dtype='i4')
  me.loop_triangles.foreach_get('vertices',ix.ravel())
  table=np.empty((len(ix),10),dtype='<f4')
  table[:,:9]=vs[ix].reshape(-1,9);table.view('<u4')[:,9]=len(names)
  seq.append(table)
  names.append(o.name);ranges.append(len(ix))
 pts=np.concatenate(seq)
 sig=hashlib.sha256(pts.tobytes()).hexdigest()[:24]
 where.mkdir(exist_ok=True,parents=True)
 f=where/(sig+'.flat')
 if not f.exists():pts.tofile(f)
 g.write(json.dumps(dict(id=sig,objects=names,faces=len(pts),ranges=ranges,aliases=[names[0]if raw else 'Reading pool'],level=level,source='Blender/Bellwater-Grove.blend'))+'\n')
def test(base,probe=False):
 lib=reopened(base)
 trees=[o for o in lib.objects if o.asset_data]
 ordered=sorted(trees,key=lambda o:o['tree_id'])
 results=[]
 assert not bpy.data.libraries and not [x for x in bpy.data.images if x.source=='FILE' and x.filepath]
 assert not any(s.get('Breeze')for s in bpy.data.scenes)
 field=C.scene
 data=field.collection.children['Reading pool']
 models=sorted([o for o in data.all_objects if o.type=='MESH'],key=lambda o:o.name)
 if probe:
  directory=Path(os.environ['SURFACE'])
  file=(directory/'native-trees.jsonl').open('w')
  for t in [1,25,49,73,97,121,145,169,193]:
   field.frame_set(t)
   output(file,directory/'meshes',models,'Garden '+str(t))
  field.frame_set(1)
 for k,o in enumerate(ordered,start=1):
  assert o.name==title(k) and o['tree_id']==code(k) and tuple(o.scale)==(1,1,1)
  assert o.asset_data.author=='Pajama Miniatures'
  if not o.preview or not o.preview.image_size[0]:raise RuntimeError(o.name+' missing preview')
  o.data.calc_loop_triangles()
  a=decode(base/'GLB'/'Near'/(code(k)+'.glb'))[0]
  m=o.data;n=len(m.vertices)
  v=np.empty((n,3),dtype='f4');m.vertices.foreach_get('co',v.ravel());v=v[:,[0,2,1]].copy();v[:,2]*=-1
  ix=np.empty((len(m.loop_triangles),3),dtype='i4');m.loop_triangles.foreach_get('vertices',ix.ravel())
  assert np.array_equal(v,a['POSITION']) and np.array_equal(ix,a['INDICES']),o.name
  assert not m.validate(verbose=False,clean_customdata=False)
  for attr in ['Color','wind','detail','offset']:assert m.attributes[attr].domain=='POINT'
  assert 'Wind' in o.vertex_groups and 'Leaves' in o.vertex_groups and 'Wood' in o.vertex_groups
  assert len(o.modifiers)==1 and o.modifiers[0].node_group.is_modifier
  results.append([o.name,len(v),len(ix),list(o.preview.image_size)])
  if probe:output(file,directory/'meshes',[o],'Library '+code(k),True)
 if probe:file.close()
 pos={}
 for frame in [1,25,49,73,97,121,145,169,193]:
  field.frame_set(frame);C.view_layer.update()
  g=C.evaluated_depsgraph_get()
  for o in models:
   if not o.get('tree_id'):continue
   e=o.evaluated_get(g);m=e.data
   v=np.empty((len(m.vertices),3),dtype='f4');m.vertices.foreach_get('co',v.ravel())
   assert np.isfinite(v).all()
   key=o['tree_id'];idx=int(key)-1
   assert o.data==ordered[idx].data and not o.asset_data
   pos.setdefault(key,[]).append(v)
 shift={}
 for key,frames in pos.items():
  a=frames[0];b=frames[-1]
  delta=float(np.linalg.norm(a-b,axis=1).max())
  pad=np.where(abs(a[:,2])<1.e-6)[0]
  assert len(pad)>=3 and all(np.array_equal(a[pad],x[pad])for x in frames)
  spread=max(float(np.linalg.norm(a-x,axis=1).max())for x in frames[1:])
  assert delta<2e-6 and spread>.025,(key,delta,spread)
  shift[key]=dict(rootVertices=len(pad),movement=spread,loopError=delta)
 print('Validated',len(results),'native objects and previews',len(pos),'plants',max(d['loopError']for d in shift.values()),flush=True)
 write(W/'reopened'/('native-check.json'if base==K else 'archive-check.json'),dict(library=results,animation=shift,objects=len(models)))
 field.frame_set(1);C.view_layer.update()
def export():
 reopened()
 g=C.scene.collection.children['Reading pool']
 objs=sorted([o for o in g.all_objects if o.type=='MESH'],key=lambda o:o.name)
 # Send only the rest meshes to glTF. Keep paint, split normals and tree attributes.
 m=bpy.data.materials.new('Garden | Vertex colour');m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.836;bs.inputs['Base Color'].default_value=(1,1,1,1)
 m.use_backface_culling=False
 bpy.ops.object.select_all(action='DESELECT')
 for o in objs:
  o.select_set(True)
  o.modifiers.clear()
  o.data.materials[0]=m
  if o.get('tree_id'):
   codeid=int(o['tree_id'])
   st=portable(decode(destination(codeid))[0]);me=o.data
   x=me.attributes.new(name='_FLEX',type='FLOAT_VECTOR',domain='POINT')
   x.data.foreach_set('vector',st['_FLEX'].ravel())
   x=me.attributes.new(name='_BUD',type='FLOAT_VECTOR',domain='POINT')
   x.data.foreach_set('vector',st['_BUD'].ravel())
 C.view_layer.objects.active=objs[0]
 C.view_layer.update()
 dst=K/'Examples'/'Reading-Pool.glb';dst.parent.mkdir(exist_ok=True,parents=True)
 ok=bpy.ops.export_scene.gltf(filepath=str(dst),check_existing=False,export_format='GLB',export_yup=True,use_selection=True,use_active_scene=True,export_animations=False,export_extras=False,export_cameras=False,export_lights=False,export_texcoords=False,export_normals=True,export_materials='EXPORT',export_skins=False,export_morph=False,export_tangents=False,export_attributes=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_active_vertex_color_when_no_material=True)
 if ok!={'FINISHED'}:raise RuntimeError(str(ok))
 print('EXPORTED',len(objs),dst.stat().st_size)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['test']
 if 'test'in args:test(K,'probe'in args)
 if 'export'in args:export()
 if 'archive'in args:test(Path(os.environ['EXTRACT']),'probe'in args)
