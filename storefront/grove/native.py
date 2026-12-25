"""The plant library and a working garden in one native file. Blender 5.0.1."""
from garden import *
from breeze import bind
import uuid
P=K/'Blender'
NATIVE=P/'Bellwater-Grove.blend'
def catalog():
 prefix='Bellwater Grove'
 ids={}
 lines=['# Catalogue for the hundred plant assets.','VERSION 1','']
 for name in [prefix]+FAMILIES:
  key=uuid.uuid5(uuid.NAMESPACE_URL,'https://pajama.studio/collection/grove/'+name)
  ids[name]=str(key)
  label=(prefix if name==prefix else prefix+'/'+name)
  lines.append(str(key)+':'+label+':'+name)
 (P/'blender_assets.cats.txt').write_text('\n'.join(lines)+'\n')
 return ids
def scene_defaults(sc):
 sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
 sc.render.fps=24;sc.frame_start=1;sc.frame_end=192
 sc.frame_set(1)
 sc.render.filepath='//Render/Grove.png'
 sc.cycles.samples=32;sc.cycles.device='CPU'
 for o in sc.objects:
  if o.type in ('LIGHT','CAMERA'):o.hide_select=True
def viewport():
 s=C.scene;C.view_layer.update()
 bpy.ops.object.select_all(action='DESELECT');C.view_layer.objects.active=None
 for screen in bpy.data.screens:
  for area in screen.areas:
   for sp in area.spaces:
    if sp.type=='FILE_BROWSER' and sp.params:
     sp.params.directory=b'//'+b' '*1020;sp.params.directory=b'//'
   if area.type=='VIEW_3D':
    v=area.spaces.active
    v.overlay.show_floor=False;v.overlay.show_axis_x=False;v.overlay.show_axis_y=False
    v.overlay.show_relationship_lines=False;v.overlay.show_extras=False;v.overlay.show_cursor=False
    v.shading.type='SOLID';v.shading.light='STUDIO';v.shading.color_type='VERTEX'
    v.shading.show_cavity=True;v.shading.cavity_type='BOTH';v.shading.show_object_outline=False
    v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=17
    v.region_3d.view_distance=s.camera.data.ortho_scale*.83
    v.region_3d.view_location=Vector(s.camera['aim'])
def save():
 clean();P.mkdir(exist_ok=True,parents=True)
 collection=C.scene;collection.name='02 | Tree library'
 ids=catalog();samples={}
 trees=col('Library | 001 to 100')
 for family,group in enumerate(FAMILIES):
  g=col(str(family+1).zfill(2)+' | '+group,trees)
  for j in range(10):
   k=family*10+j+1;d=spec(k)
   o=tree(k,g,2,(7.1*(j-4.5),7.1*(4.5-family),0.),True)
   bind(o,d['h'])
   o.asset_mark()
   o.asset_data.author='Pajama Miniatures';o.asset_data.catalog_id=ids[group]
   o.asset_data.description=title(k)+' | '+group+' | %.2f m tall. Root at origin. Set Grove breeze strength above zero to animate.'%d['h']
   for tag in ['Grove',group,'Tree',d['title'],code(k)]:o.asset_data.tags.new(tag)
   f=W/'portraits'/(code(k)+'-2.png')
   with C.temp_override(id=o):
    ok=bpy.ops.ed.lib_id_load_custom_preview(filepath=str(f))
    if ok!={'FINISHED'}:raise RuntimeError(str(ok))
   samples[k]=o
  print('Marked',group,flush=True)
 setup(10,False,True,10.8)
 fit((0,0,2.43),(0,-30,85),77,2300,2250)
 scene_defaults(collection);viewport()
 study=bpy.data.scenes.new('01 | Reading pool');C.window.scene=study
 deco=garden(samples,1920,1400,26)
 stage=sorted([o for o in deco.all_objects if o.get('tree_id')],key=lambda o:o['tree_id'])
 assert len(stage)==len(PLANT)
 for o in stage:
  a=o.location.x;b=o.location.y;z=o.rotation_euler.z
  bind(o,float(o['height_m']),.805,(1.3+.391*a+.302*b)%(2*math.pi))
  # Align all twelve bends with the same travelling gust.
 scene_defaults(study);viewport()
 assert sum(bool(o.asset_data)for o in bpy.data.objects)==100
 guide=bpy.data.texts.new('Read me')
 guide.write('''Bellwater Grove  /  Pajama Miniatures

Press Space in the Reading pool scene for an eight-second loop at 24 fps.
To pose a still tree, select it and set Strength to zero in the Grove breeze modifier.
Use the scene menu at the top right to switch to 02 | Tree library.
The ten rows run from 001 to 100. Roots sit on Z = 0. The library copies have no active sway.
Every item has its own mesh. The twelve trees in the garden share those meshes.
Use Object > Relations > Make Single User > Object & Data before isolating edits.
The Color attribute holds paint. The Wind vertex group is a paintable reference.
The native loop uses position and original height to keep adjoining leaf surfaces together.
Use START.html outside this file for the 3D viewer, custom exports and level guide.
''')
 bpy.ops.wm.save_as_mainfile(filepath=str(NATIVE),compress=True,relative_remap=False)
 print('NATIVE',NATIVE.stat().st_size,flush=True)
if __name__=='__main__':save()
