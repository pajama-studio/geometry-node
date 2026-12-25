"""Editable clean studio object. No ship, performer, external assets or scene logic."""
import bpy
from mathutils import Vector,Matrix
from deliver import *
from native import native_mesh
ctx=bpy.context
def weave(md,key,shape):
 label=material(GROUPS[key])
 if not label:return
 img=bpy.data.images.get('Studio / '+label)
 if not img:
  payload=bitmap(label)
  width,height=struct.unpack('>II',payload[16:24])
  img=bpy.data.images.new('Studio / '+label,width=width,height=height,alpha=False)
  img.source='FILE';img.filepath_raw='//'+label+'.png'
  img.colorspace_settings.name='sRGB'
  img.pack(data=payload,data_len=len(payload))
  assert img.packed_file and img.packed_file.size==len(payload)
 tex=md.uv_layers.new(name='Fabric'if label=='Canvas'else'Saw')
 values=[]
 for loop in md.loops:
  u,v=uv(key,plus(shape.origins[key],shape.layers[key].v[loop.vertex_index]))
  values.extend((u,1.-v))
 tex.data.foreach_set('uv',np.asarray(values,dtype='float32'))
 for mat in md.materials:
  nodes=mat.node_tree.nodes;links=mat.node_tree.links
  bs=nodes.get('Principled BSDF')
  if bs.inputs['Base Color'].is_linked:continue
  tone=bs.inputs['Base Color'].default_value[:]
  ref=nodes.new('ShaderNodeTexImage');ref.image=img;ref.label=label;ref.location=(-861,386)
  mix=nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.
  mix.inputs[1].default_value=tone;mix.location=(-460,382)
  links.new(ref.outputs['Color'],mix.inputs[2]);links.new(mix.outputs[0],bs.inputs['Base Color'])
def source():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx.preferences.filepaths.save_version=0
 spec=build_model()
 s=ctx.scene
 s.name='Bellwater | Cat saddle'
 s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
 s.render.filepath='//Saddle'
 store={};bins={}
 for i in ['01 Mount','02 Teak','03 Canvas','04 Fastening','05 Sockets']:
  g=bpy.data.collections.new(i);s.collection.children.link(g);bins[i[:2]]=g
 for key,src in spec.nodes.items():
  md=native_mesh(spec.layers[key],key) if key in spec.layers else None
  obj=bpy.data.objects.new(key,md)
  tag=GROUPS.get(key)
  kind='01'if key==MAIN else'05'if md is None else'02'if tag=='Teak'else'03'if tag in ('Cloth','Piping')else'04'
  bins[kind].objects.link(obj)
  if src['par']:obj.parent=store[src['par']]
  obj.location=src['p']
  obj['Purpose']=src['note']
  if not md:
   obj.empty_display_type='PLAIN_AXES'
   obj.empty_display_size=.058 if key==MAIN else .021
  else:
   label,r,m=PBR[tag]
   for mat in md.materials:
    bs=mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=r
    bs.inputs['Metallic'].default_value=m
    mat.roughness=r;mat.metallic=m
    if tag=='Teak':bs.inputs['Coat Weight'].default_value=.082
    if tag in ('Piping','Cloth','Tape'):bs.inputs['Sheen Weight'].default_value=.067
   weave(md,key,spec)
  store[key]=obj
 for screen in bpy.data.screens:
  for area in screen.areas:
   for sp in area.spaces:
    if sp.type=='VIEW_3D':
     sp.region_3d.view_perspective='ORTHO';sp.region_3d.view_location=(0,0,.074)
     sp.region_3d.view_distance=1.14;sp.region_3d.view_rotation=Vector((-5.7,8.8,-5.65)).to_track_quat('-Z','Y')
     sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False
     sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
     sp.shading.cavity_type='BOTH';sp.shading.show_specular_highlight=True
    if sp.type=='PROPERTIES':sp.context='OBJECT'
    if sp.type=='FILE_BROWSER'and sp.params:
     try:sp.params.directory=b'//'
     except Exception:pass
 root=store[MAIN];ctx.view_layer.objects.active=root;root.select_set(True);ctx.view_layer.update()
 bpy.ops.wm.save_as_mainfile(filepath=str(M/(NAME+'.blend')),compress=True)
 print('Saved',len(store),'nodes')
if __name__=='__main__':source()

