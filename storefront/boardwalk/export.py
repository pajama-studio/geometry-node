"""Ship model library and animation example."""
from studio import *
NATIVE=K/'Blender'
BOARDS=K/'Boards'
for folder in (NATIVE,BOARDS,W/'exports',W/'thumbnails'):folder.mkdir(exist_ok=True,parents=True)
def glb(path,selection=False,animation=False):
 ctx.view_layer.update()
 kwargs={}
 if animation:kwargs=dict(export_animation_mode='SCENE',export_anim_scene_split_object=False,export_anim_slide_to_zero=True,export_frame_range=True,export_force_sampling=True,export_optimize_animation_size=False)
 start=time.monotonic()
 r=bpy.ops.export_scene.gltf(filepath=str(path),check_existing=False,export_format='GLB',export_yup=True,
   use_selection=selection,export_animations=animation,export_extras=True,export_cameras=False,
   export_lights=False,export_texcoords=True,export_normals=True,export_materials='EXPORT',export_image_format='AUTO',
   export_skins=False,export_morph=False,export_tangents=False,export_attributes=False,**kwargs)
 assert r=={'FINISHED'},r
 print('Exported',path.name,path.stat().st_size,round(time.monotonic()-start,2),flush=True)
def save(path,title):
 s=ctx.scene;s.name=title
 s.cycles.device='CPU';s.cycles.samples=32
 s.render.filepath='//Render/'+path.stem+'.png';s.render.image_settings.file_format='PNG'
 setup_view()
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    v=area.spaces.active
    v.region_3d.view_rotation=s.camera.rotation_euler.to_quaternion()
    v.region_3d.view_camera_zoom=12
    v.clip_start=.002;v.clip_end=120
    v.overlay.show_cursor=False
    v.shading.color_type='TEXTURE'
    if hasattr(v.shading,'show_shadows'):v.shading.show_shadows=True
 for obj in s.objects:
  if obj.type=='CAMERA':obj.hide_select=True
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,copy=True,relative_remap=False)
 print('Saved',path.name,path.stat().st_size,'bytes',flush=True)
def selection(objects):
 for ob in list(ctx.selected_objects):ob.select_set(False)
 for ob in objects:ob.select_set(True)
 ctx.view_layer.objects.active=objects[0] if objects else None
def check():
 for p in BOOK[:5]:
  clean();g=col(p.label)
  root=install(board(p),g)
  glb(W/'exports'/(p.slug+'.glb'))
  studio((0,0,.07),(0,-.7,1.6),.95,0,w=1000,h=940)
  save(W/'exports'/(p.slug+'.blend'),p.label)
def cat_id(kind):
 return str(uuid.uuid5(uuid.NAMESPACE_DNS,'studio.pajama.boardwalk.v1.'+kind))
def cats():
 names=set(['Boards']+['Boards/'+p.use for p in BOOK])
 (NATIVE/'blender_assets.cats.txt').write_text('# Asset Catalog Definition File\nVERSION 1\n\n'+''.join(f"{cat_id(k)}:{k}:{k.replace('/', ' - ')}\n" for k in sorted(names)))
def mark(g,p):
 g.asset_mark()
 g.asset_data.author='Pajama Miniatures'
 g.asset_data.description=f'{p.name}. {p.cut}. {p.L} x {p.W} mm, {p.dia} mm wheels. {p.note}.'
 g.asset_data.catalog_id=cat_id('Boards/'+p.use)
 for key in ('Boardwalk',p.cut,p.use,p.series,p.gear,p.treatment):g.asset_data.tags.new(key)
 thumb=W/'thumbnails'/(p.ident+'.png')
 assert thumb.is_file(),thumb
 with ctx.temp_override(id=g):
  assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumb))=={'FINISHED'}
def scoot():
 # A straight, 1 m glide. Each wheel is driven at the correct angular speed
 # for its radius. No scripted drivers or runtime dependencies.
 clean()
 s=ctx.scene;s.frame_start=1;s.frame_end=49;s.render.fps=24
 group=col('01 | Rolling stock')
 for p,x in zip([BOOK[0],BOOK[69],BOOK[89]],[.43,.065,-.395]):
  root=install(board(p),group,(x,-.5,0))
  # Sample the angle on the relative X axis. Mirrored wheels need the opposite sign.
  for i in range(49):
   t=i/48;f=i+1
   root.location.y=-.5+t
   root.keyframe_insert(data_path='location',frame=f)
   for child in root.children:
    if child.get('Spin'):
     child.rotation_euler.x=-2000*t/p.dia*child['Spin']
     child.keyframe_insert(data_path='rotation_euler',frame=f)
 for action in bpy.data.actions:
  for layer in action.layers:
   for strip in layer.strips:
    for bag in strip.channelbags:
     for curve in bag.fcurves:
      for k in curve.keyframe_points:k.interpolation='LINEAR'
 s.frame_set(1);glb(K/'Roll-Study.glb',False,True)
 studio((0,0,.074),(2.73,-.42,3.5),2.47,base=-.00014,paper='Paper',w=1820,h=1220)
 s['Travel']='1 metre along world +Y in two seconds, frames 1 to 49 at 24 fps. Reset at the end.'
 save(NATIVE/'Roll-Study.blend','Roll study')
def main(want):
 clean();cats()
 meta=[];assemblies=[]
 for p in BOOK:
  h=board(p)
  g=col(p.slug)
  root=install(h,g)
  ctx.view_layer.update()
  # Scene components, indexing and GLB use metres. Original geometry specs use mm.
  h.info.update(Distinct_meshes=len(set(o.data for o in g.objects if o.type=='MESH')))
  sp=h.spec()
  sp['id']=p.ident;sp['slug']=p.slug;sp['rank']=p.n
  if 'catalog' in want:mark(g,p)
  meta.append(sp);assemblies.append((g,p,root))
 if 'files' in want:
  for g,p,root in assemblies:
   selection(list(g.objects))
   glb(BOARDS/(p.slug+'.glb'),True)
  selection([])
 (W/'model-counts.json').write_text(json.dumps(meta,indent=1))
 if 'catalog' not in want:return
 for g,p,root in assemblies:
  j=p.n-1
  x=(9.5-j%20)*.435;y=(2-j//20)*1.36
  root.location=(x,y,0);g.instance_offset=(x,y,0)
 studio((0,0,.066),(0,0,-11),9.05,base=.405,paper='Ceramic',w=2200,h=1710,lightsize=7.25)
 for o in ctx.scene.objects:
  if o.type=='LIGHT':
   o.location.z=.132-o.location.z
   o.location.x=-o.location.x
   o.rotation_euler=(Vector((0,0,.066))-o.location).to_track_quat('-Z','Y').to_euler()
  elif o.name=='Paper floor':
   o.hide_set(True)
 ctx.scene.camera.rotation_euler=(0,pi,0)
 ctx.scene['Browse']='Prints face the camera. All wheeled boards stand at Z = 0. Choose the numbered circle to move a whole setup.'
 ctx.scene['Library']='Register this Blender folder under Preferences > File Paths > Asset Libraries to browse all 100 collection assets.'
 save(NATIVE/'Boardwalk-100.blend','The board library')
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['files','catalog','roll']
 if 'roll' in args:scoot()
 if 'files' in args or 'catalog' in args:main(args)

