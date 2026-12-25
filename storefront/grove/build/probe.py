import bpy,os,numpy as np
from binary import *
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.environ['K']+'/GLB/Near/013.glb',merge_vertices=False)
o=bpy.context.object;me=o.data
v=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',v)
a=decode(os.environ['K']+'/GLB/Near/013.glb')[0]
print('TREE',o.name,len(me.vertices),len(me.polygons),me.color_attributes.active_color.name)
print([(a.name,a.data_type,a.domain) for a in me.attributes])
print(v[:6],a['POSITION'][:2],a['COLOR_0'][:2],list(me.color_attributes[0].data[0].color),a['_BUD'][:2])
print([m.name for m in me.materials],list(me.polygons[0].vertices),a['INDICES'][0])
