"""A single editable mechanism, with standard property drivers only."""
import bpy
from mathutils import Vector
from build import *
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
def source():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx.preferences.filepaths.save_version=0
 sc=ctx.scene;sc.name='Bellwater | Cat lift'
 sc.render.fps=FPS;sc.render.fps_base=1
 sc.render.filepath='//Preview/Bellwater.png'
 sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
 sc.frame_start=1;sc.frame_end=FRAMES+1
 a,q=create()
 parts={};collections={}
 for place in ['01  Lift','02  Timber and steel','03  Wicker and slings','04  Tackle','05  Brake and knot','06  Ladder states','07  Sockets']:
  g=bpy.data.collections.new(place)
  sc.collection.children.link(g);collections[place[:2]]=g
 for kit in [a,q]:
  for k,node in kit.nodes.items():
   par=node['par']
   if k=='LadderDown':par='LadderSocket'
   data=native_mesh(kit.layers[k],k)if k in kit.layers else None
   grp='06'if k.startswith('Ladder')or k=='FootStep'else'01'if k==a.root else'02'if k in ['Gantry','Runners','WallBracket','Bearings']else'03'if k in ['Basket','Wicker','Sling']else'05'if k in ['Brake','PullKnot','TripCord']else '07'if not data else '04'
   obj=bpy.data.objects.new(k,data)
   parts[k]=obj
   collections[grp].objects.link(obj)
   if par:obj.parent=parts[par]
   obj.location=node['p'];obj.rotation_mode='XYZ'
   if not data:
    obj.empty_display_type='PLAIN_AXES'
    obj.empty_display_size=.054 if par else .195
    if par:obj.hide_select=True
   if node['note']:obj['Purpose']=node['note']
 root=parts[a.root]
 addnumber(root,'Travel',RISE,0.,MAX_LIFT,'Target rise in metres. The lower boarding surface is 96 mm above the yard.')
 addnumber(root,'Progress',0.,0.,1.,'Lower stop 0. Upper stop 1. Keyed in the sample action.')
 addnumber(root,'Release',0.,0.,1.,'Red pull cord and brake. 1 pulls down 68 mm.')
 root['Unroll']=False
 root.id_properties_ui('Unroll').update(description='Show the hanging ladder instead of its rolled form.',default=False)
 root['How to pose']='Use frames 1 to 109. Change Travel and Unroll here. Unlink the sample action before manual posing.'
 for i in range(FRAMES+1):
  d,s=sample(i)
  root['Progress']=d/RISE
  root['Release']=s/STROKE
  for prop in ['Progress','Release']:
   root.keyframe_insert(data_path='["'+prop+'"]',frame=i+1,group='One ride')
 action=root.animation_data.action;action.name='LiftOnce'
 for layer in action.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    for fc in bag.fcurves:
     for pt in fc.keyframe_points:pt.interpolation='LINEAR'
 for fr,name in [(1,'Board'),(4,'Pull'),(15,'Lift'),(94,'Arrive'),(105,'Seat brake')]:
  sc.timeline_markers.new(name,frame=fr)
 motion_vars=[('t','Travel'),('u','Progress')];press=[('p','Release')];trigger=[('drop','Unroll')]
 drivers=[]
 for name,prop,idx,expr in [
  ('Basket','location',2,'t*u'),('Counterweight','location',2,f'{HIGH_PIN}-t*u'),
  ('PulleyLoad','rotation_euler',1,f't*u/{PR}'),('PulleyReturn','rotation_euler',1,f't*u/{PR}'),
  ('LoadLine','scale',2,f'{PC}-{LOW_PIN}-t*u'),('BalanceLine','scale',2,f'{PC}-{HIGH_PIN}+t*u')]:
  drivers.append(drive(parts[name],prop,expr,motion_vars,root,idx))
 for name,prop,idx,expr in [
  ('Brake','rotation_euler',1,f'-asin(p*{STROKE}/{ARM})'),
  ('PullKnot','location',0,f'{PIVOT[0]}-sqrt({ARM}*{ARM}-p*p*{STROKE}*{STROKE})'),
  ('PullKnot','location',2,f'{KNOT}-p*{STROKE}')]:
  drivers.append(drive(parts[name],prop,expr,press,root,idx))
 for name,expr in [('LadderRolled','drop'),('LadderDown','1-drop'),('LadderPull','drop'),('FootStep','1-drop')]:
  for key in ['hide_viewport','hide_render']:drivers.append(drive(parts[name],key,expr,trigger,root))
 for screen in bpy.data.screens:
  for ar in screen.areas:
   for sp in ar.spaces:
    if sp.type=='VIEW_3D':
     sp.region_3d.view_perspective='ORTHO';sp.region_3d.view_location=(0.,0.,2.)
     sp.region_3d.view_distance=5.76
     sp.region_3d.view_rotation=Vector((-3.6,9.7,-2.9)).to_track_quat('-Z','Y')
     sp.overlay.show_extras=False
     sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
     sp.shading.show_specular_highlight=True
    if sp.type=='PROPERTIES':sp.context='OBJECT'
    if sp.type=='FILE_BROWSER'and sp.params:
     try:sp.params.directory=b'//'
     except Exception:pass
 ctx.view_layer.objects.active=root
 root.select_set(True)
 sc.frame_set(1);ctx.view_layer.update()
 assert all(d.is_valid and d.is_simple_expression for d in drivers)
 for f in [1,14,47,94,109]:
  sc.frame_set(f);ctx.view_layer.update()
  co=a.table(*sample(f-1))
  for k,v in co.items():
   e=(parts[k].matrix_world.translation-Vector(v['at'])).length
   assert e<.00001,(f,k,e)
  assert parts['LadderDown'].hide_render and not parts['LadderRolled'].hide_render
 sc.frame_set(1);ctx.view_layer.update()
 bpy.ops.wm.save_as_mainfile(filepath=str(M/'Bellwater-Cat-Lift.blend'),compress=True)
 print('Saved',len(parts),'objects',len(drivers),'simple drivers')
if __name__=='__main__':source()
