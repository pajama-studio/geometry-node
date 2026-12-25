import bpy
from mathutils import Vector
from joinery import *
ctx=bpy.context
def paint(key):
 mat=bpy.data.materials.get('Bellwater / '+key)
 if mat:return mat
 mat=bpy.data.materials.new('Bellwater / '+key)
 mat.use_nodes=True
 spec=mat.node_tree.nodes['Principled BSDF']
 tone=rgb(key);metal=key in METAL
 def setval(k,v):spec.inputs[k].default_value=v
 setval('Base Color',(*tone,1.))
 rough=.357 if metal else .803 if key in FIBRE else .616
 setval('Roughness',rough);setval('Metallic',.415 if metal else 0.)
 if key in ('Rim','Sea','Teal','Paint'):setval('Coat Weight',.089)
 mat.diffuse_color=(*tone,1);mat.roughness=rough;mat.metallic=.415 if metal else 0.
 if key=='Glazing':
  setval('Alpha',.32);setval('Roughness',.193);mat.diffuse_color=(*tone,.32)
 return mat
def native_mesh(data,name):
 mesh=bpy.data.meshes.new(name+'/stock')
 mesh.from_pydata(data.v,[],data.f)
 colors=list(dict.fromkeys(data.codes));index={k:i for i,k in enumerate(colors)}
 for key in colors:mesh.materials.append(paint(key))
 mesh.polygons.foreach_set('material_index',[index[s]for s in data.codes])
 mesh.polygons.foreach_set('use_smooth',[bool(s)for s in data.smooth])
 mesh.update()
 assert not mesh.validate(),name
 return mesh
def drive(obj,key,expr,params,control,index=-1):
 d=(obj.driver_add(key,index)if index!=-1 else obj.driver_add(key)).driver
 d.type='SCRIPTED'
 for name,attr in params:
  v=d.variables.new();v.name=name;v.type='SINGLE_PROP'
  v.targets[0].id=control;v.targets[0].data_path='["'+attr+'"]'
 d.expression=expr
 return d
def addnumber(owner,key,val,lower,upper,note):
 owner[key]=float(val)
 owner.id_properties_ui(key).update(description=note,min=lower,max=upper,default=float(val),precision=4)
from controls import *
from finish import bitmap
def finish_material(md,m):
 groups=lookup(m)
 uvlist=[]
 needs=False
 for i,poly in enumerate(md.polygons):
  k=surface(m.codes[i])
  for j in poly.vertices:
   u,v=faceuv(m.v[j],poly.normal,k,groups[i]);uvlist.extend((u,1-v))
  if k in ('Timber','Cord'):needs=True
 if needs:
  tex=md.uv_layers.new(name='Stock')
  tex.data.foreach_set('uv',np.asarray(uvlist,dtype='float32'))
 for mat in md.materials:
  key=mat.name.split(' / ')[1];sub=surface(key)
  r,metal=PBR[sub];bs=mat.node_tree.nodes['Principled BSDF']
  mat.roughness=r;mat.metallic=metal;bs.inputs['Roughness'].default_value=r;bs.inputs['Metallic'].default_value=metal
  bs.inputs['Coat Weight'].default_value=0.
  if sub not in ('Timber','Cord') or bs.inputs['Base Color'].is_linked:continue
  label='QuarterSawn'if sub=='Timber'else'Canvas'
  img=bpy.data.images.get(label)
  if img is None:
   raw=bitmap(label);w,h=struct.unpack('>II',raw[16:24])
   img=bpy.data.images.new(label,width=w,height=h,alpha=False)
   img.source='FILE';img.filepath_raw='//'+label+'.png';img.colorspace_settings.name='sRGB'
   img.pack(data=raw,data_len=len(raw));assert img.packed_file and img.packed_file.size==len(raw)
   # Blender 5 keeps a fixed-width filename field. Fill unused bytes deterministically
   # before assigning the short relative name so allocator residue cannot enter a saved project.
   for part in img.packed_files:
    filename='//'+label+'.png'
    span=part.bl_rna.properties['filepath'].length_max
    part.filepath=filename.ljust(span-1,' ')
    part.filepath=filename
    assert part.filepath==filename
  nodes=mat.node_tree.nodes;links=mat.node_tree.links
  ref=nodes.new('ShaderNodeTexImage');ref.image=img;ref.location=(-880,326)
  mix=nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.
  mix.inputs[1].default_value=bs.inputs['Base Color'].default_value[:];mix.location=(-461,320)
  links.new(ref.outputs['Color'],mix.inputs[2]);links.new(mix.outputs[0],bs.inputs['Base Color'])
def assemble(b,offset=Z,library=False):
 b.center()
 controls,bindings=defs(b.root)
 place=bpy.data.collections.new(b.root)
 ctx.scene.collection.children.link(place)
 parts={}
 for key,n in b.nodes.items():
  md=native_mesh(b.layers[key],key) if key in b.layers else None
  if md:finish_material(md,b.layers[key])
  o=bpy.data.objects.new((b.root+' / ' if library and n['par']else '')+key,md)
  place.objects.link(o);parts[key]=o
  if n['par']:o.parent=parts[n['par']]
  o.location=n['p'] if n['par'] else offset
  o.rotation_mode='XYZ'
  if not md:
   o.empty_display_type='PLAIN_AXES'
   o.empty_display_size=.041 if n['par'] else .147
  if n['note']:o['Use']=n['note']
 owner=parts[b.root]
 for name,k in controls.items():addnumber(owner,name,k['rest'],k['min'],k['max'],k['help'])
 for rec in bindings:
  obj=parts[rec['node']]
  name=rec['control'];key=rec['field']
  channel={'position':'location','scale':'scale','rotation':'rotation_euler'}[key.split('.')[0]]
  index='xzy'.index(key[-1]);sign=-1 if key[-1]=='z'and channel!='scale'else 1
  base=getattr(obj,channel)[index];unit='u'
  if 'interval'in rec:
   lo,hi=rec['interval'];unit=f'min(1,max(0,(u-{lo})/{hi-lo}))'
  d=drive(obj,channel,f'{base:.9f}+({unit})*({sign*rec["gain"]:.10f})',[('u',name)],owner,index)
  assert d.is_simple_expression, d.expression
 owner['Guide']='Object Properties > Custom Properties. Sliders are in metres, radians or a normalized range. No script is needed.'
 owner.update_tag();ctx.view_layer.update()
 return owner
def studio(name):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx.preferences.filepaths.save_version=0
 s=ctx.scene;s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
 s.name='Paw Island / '+name;s.render.filepath='//Preview/'
def save(name,owner):
 ctx.view_layer.update()
 pts=[o.matrix_world@Vector(v) for o in ctx.scene.objects if o.type=='MESH' for v in o.bound_box]
 a,d=map(Vector,bounds(pts));center=(a+d)*.5
 for screen in bpy.data.screens:
  for area in screen.areas:
   for sp in area.spaces:
    if sp.type=='VIEW_3D':
     sp.region_3d.view_perspective='ORTHO';sp.region_3d.view_location=center
     sp.region_3d.view_distance=max(.5,(d-a).length*.97)
     sp.region_3d.view_rotation=Vector((-5.25,9.2,-5.2)).to_track_quat('-Z','Y')
     sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False
     sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
     sp.shading.cavity_type='BOTH';sp.shading.show_specular_highlight=True
    if sp.type=='PROPERTIES':sp.context='OBJECT'
    if sp.type=='FILE_BROWSER'and sp.params:
     try:sp.params.directory=b'//'
     except Exception:pass
 ctx.view_layer.objects.active=owner;owner.select_set(True)
 dest=HOME/'Source'/(name+'.blend');dest.parent.mkdir(parents=True,exist_ok=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 print('SAVED',dest,len(ctx.scene.objects),dest.stat().st_size)
if __name__=='__main__':
 from catalog import KITS,LAYOUT
 for key in sys.argv[sys.argv.index('--')+1:]:
  studio(key)
  if key=='PawIsland':
   objs=[assemble(KITS[k](),offset,True) for k,offset in LAYOUT.items()]
   save(key,objs[0])
  else:save(key,assemble(KITS[key]()))
