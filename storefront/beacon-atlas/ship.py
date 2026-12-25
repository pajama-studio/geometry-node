"""Build editable, appendable collections and matching GLB files."""
from town import *
from life import *
from streets import fitting
import uuid,hashlib
from collections import Counter
TOWERS=K/'Lighthouses';TOWN=K/'Harbour';NATIVE=K/'Blender'
for f in (TOWERS,TOWN,NATIVE,K/'Guide',W/'harbour',W/'towers'):f.mkdir(exist_ok=True,parents=True)
def glb(path,selection=False):
 ctx.view_layer.update()
 start=time.monotonic()
 r=bpy.ops.export_scene.gltf(filepath=str(path),check_existing=False,export_format='GLB',export_yup=True,
   use_selection=selection,export_animations=False,export_extras=True,export_cameras=False,
   export_lights=False,export_texcoords=False,export_normals=True,export_materials='EXPORT',
   export_skins=False,export_morph=False,export_tangents=False,export_attributes=False)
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
    v.clip_start=.03;v.clip_end=3000
    v.overlay.show_cursor=False
    if hasattr(v.shading,'show_shadows'):v.shading.show_shadows=True
 for obj in s.objects:
  if obj.type=='CAMERA':obj.hide_select=True
  if obj.type=='MESH' and any(m.name in ('BA | Glass','BA | Clear') for m in obj.data.materials):
   obj.show_transparent=True
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,copy=True,relative_remap=False)
 print('Saved',path.name,path.stat().st_size,'bytes',flush=True)
def selection(objects):
 for ob in list(ctx.selected_objects):ob.select_set(False)
 for ob in objects:ob.select_set(True)
 ctx.view_layer.objects.active=objects[0] if objects else None
def smallname(i,b):
 return 'H%02d-'%(i+1)+b.name.replace(' ','-')
def maritime():
 for i in range(16):yield 'Houses',home(i)
 for i in range(6):yield 'Boats',vessel(i)
 yield 'Pier',harbor()
 for i in range(15):
  b=tree(i);b.name=['Spruce','Cypress','Rowan','Bay','Hedge'][i//3]+' '+['Small','Medium','Large'][i%3]
  yield 'Plants',b
 for i in range(6):
  b=crag(i);b.name='Crag %02d'%(i+1)
  yield 'Rocks',b
 for i in range(6):yield 'Street',fitting(i)
def cat_id(kind):
 return str(uuid.uuid5(uuid.NAMESPACE_DNS,'org.pajamaminiatures.beaconatlas.'+kind))
def cats():
 names=['Lighthouses/'+d.family for d in catalog()]+['Harbour/'+k for k,b in maritime()]+['Lighthouses','Harbour']
 (NATIVE/'blender_assets.cats.txt').write_text('# Asset Catalog Definition File\nVERSION 1\n\n'+''.join(f"{cat_id(k)}:{k}:{k.replace('/', ' - ')}\n" for k in sorted(set(names))))
def mark(g,kind,description,thumb):
 g.asset_mark()
 g.asset_data.author='Pajama Miniatures'
 g.asset_data.description=description
 g.asset_data.catalog_id=cat_id(kind)
 g.asset_data.tags.new('Beacon Atlas')
 g.asset_data.tags.new(kind.split('/')[-1])
 if thumb.exists():
  with ctx.temp_override(id=g):
   assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumb))=={'FINISHED'}
 else:raise RuntimeError(thumb)
def library(harbour=False,test=False):
 clean();cats()
 if harbour:
  nm='Harbour Pieces'
  pile=[(smallname(i,b),b,'Harbour/'+k,b.name) for i,(k,b) in enumerate(maritime())]
  folder=TOWN;photos=W/'harbour'
 else:
  nm='The Lighthouse Library'
  pile=[(d.file,make(d),'Lighthouses/'+d.family,d.detail) for d in catalog()]
  folder=TOWERS;photos=W/'towers'
 if test:pile=pile[:2]
 refs=[]
 for j,(label,b,kind,cue) in enumerate(pile):
  g=col(label)
  root=install(b,g,tag=label)
  root['Item']=label
  mark(g,kind,cue,photos/(label+'.png'))
  refs.append((b,g,root,label,kind))
 ctx.view_layer.update()
 for j,(b,g,root,label,kind) in enumerate(refs):
  selection(list(g.objects));glb((W if test else folder)/(label+'.glb'),True)
  if harbour:
   if j<16:pos=((j%8-3.5)*12,14*(j//8)+6,0)
   elif j<22:pos=(((j-16)%6-2.5)*11,41,0)
   elif j==22:pos=(0,0,.004)
   else:
    i=j-23;pos=((i%7-3)*7.425,61+(i//7)*8,0)
    if j>=44:pos=(-33.579,-33.03+(j-44)*7.968,0)
   pos=(*pos[:2],-b.bounds()[0][2])
  else:
   l,v=b.bounds();pos=((j%10-4.5)*21-(l[0]+v[0])*.5,(j//10-4.5)*25.8-(l[1]+v[1])*.5,0)
  root.location=pos;g.instance_offset=pos
 selection([])
 if harbour:studio((0,17,2),(34,-132,179),173,-.016,paper='CoolPaper',w=1600,h=1450,lightsize=116)
 else:studio((0,0,7),(22,-213,280),295,base=-.017,paper='CoolPaper',w=1800,h=1660,lightsize=203)
 if not test:
  (W/('harbour.json' if harbour else 'models.json')).write_text(json.dumps([dict(b.spec(),label=label,category=kind,offset=root.location[:]) for b,g,root,label,kind in refs],indent=1))
 save((W if test else NATIVE)/(('Harbour' if harbour else 'Lighthouses')+'.blend'),nm)
def island(test=False):
 a=json.loads((W/'map.json').read_text());city(a,True)
 folder=W if test else K
 ctx.view_layer.update()
 # The GLB is a static scene. Export before adding lights and camera equipment.
 glb(folder/'Beacon-Hill.glb')
 g=citylight();camera((0,16,15),(103,-566,417),548,2160,1496)
 from lighting import variant
 variant(a)
 s=ctx.scene;s['Title']='Beacon Hill';s['Units']='metres';s['Location']='A fictional island'
 s['Read me']='Use the numbered empty to move a whole lighthouse. Pads and terrain are separate.'
 save((W if test else NATIVE)/'Beacon-Hill.blend','Beacon Hill')
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 check='test' in args
 if 'catalog' in args:library(False,check)
 if 'harbour' in args:library(True,check)
 if 'island' in args:island(check)
