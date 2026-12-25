"""Native, linked production files and catalogued parts."""
from assemble import *
import uuid
from collections import defaultdict
def animate(live,mode):
 s=ctx.scene;s.render.fps=RATE;s.render.fps_base=1
 s.frame_start=1;s.frame_end=96
 static=rig(None,mode=='leg')
 sequence=[rig(i/96,mode=='leg') for i in range(97)]
 ctx.preferences.edit.keyframe_new_interpolation_type='LINEAR'
 for rest,*frames in zip(static,*sequence):
  name=rest['name'];ob=live[name]
  for data,field in [('location','at'),('rotation_quaternion','q')]:
   if mode=='night' and name!='Beacon_motor':continue
   curve=[f[field] for f in frames]
   if all(all(abs(a-d)<1e-8 for a,d in zip(c,rest[field])) for c in curve):continue
   was=None
   for i,raw in enumerate(curve):
    if data=='rotation_quaternion':
     raw=Quaternion(raw)
     if was and raw.dot(was)<0.:raw.negate()
     was=raw.copy()
    setattr(ob,data,raw)
    ob.keyframe_insert(data_path=data,frame=i+1,group='Machine')
  if ob.animation_data and ob.animation_data.action:ob.animation_data.action.name=('Watch' if mode=='night' else 'Tread')+' | '+name
 for label,frame in ([('Bearing north',1),('Quarter turn',25),('Half turn',49),('Return',73)] if mode=='night' else [('Tripod A',1),('Pass',28),('Tripod B',49),('Pass',76)]):s.timeline_markers.new(label,frame=frame)
 s.frame_set(1);ctx.view_layer.update()
def save(label):
 folder=K/'Blender'
 p=folder/(label+'.blend')
 scene=ctx.scene;scene.name=label;scene.cycles.device='CPU';scene.cycles.samples=40
 scene.render.filepath='//Render/'+label+'.png'
 scene.render.image_settings.file_format='PNG'
 setup_view()
 for sc in bpy.data.screens:
  for a in sc.areas:
   if a.type=='VIEW_3D':
    s=a.spaces.active;s.region_3d.view_rotation=scene.camera.rotation_euler.to_quaternion()
    s.region_3d.view_camera_zoom=10;s.clip_start=.014;s.clip_end=3500
    s.overlay.show_cursor=False
    if hasattr(s.shading,'show_shadows'):s.shading.show_shadows=True
 for ob in scene.objects:
  if ob.type=='CAMERA':ob.hide_select=True
 ctx.view_layer.update()
 res=bpy.ops.wm.save_as_mainfile(filepath=str(p),compress=True,copy=True,relative_remap=False)
 assert res=={'FINISHED'}
 print('Saved',p.name,p.stat().st_size,'objects',len(scene.objects),'frames',scene.frame_end,flush=True)
def native(edition):
 lib,live=town_setup(edition)
 scene=ctx.scene
 if edition!='dock':animate(live,edition)
 else:scene.frame_end=1
 scene['Read me']='Open START.html beside the Blender folder for pivots and assembly. Objects share mesh data. Make single user before editing only one copy.'
 if edition in ['leg','day']:scene['Movement']='One loop has 96 frames at 24 fps. The repeated closure key is at 97. Move the parent 6.4 m along Blender -Y per cycle to match flat-ground stance.'
 if edition=='night':scene['Movement']='Watch keeps the shoes planted and turns only the main lens. Nodes are rigid and keyed in quaternion rotation.'
 if edition=='dock':
  camera((0,1.09,3.499),(12,-23,12),22.8,1720,1210)
 if edition=='leg':
  camera((4.5,0,6.565),(8.134,-26.7,7.1),23.412,1540,1232)
 if edition in ('day','night'):
  camera((0,0,18.72),(54,-65,32),86.67,1920,1440)
 save(dict(day='Tidemarch',leg='Walker',dock='Low-Water-Wharf',night='Night-Watch')[edition])
def catalog(k):return str(uuid.uuid5(uuid.NAMESPACE_URL,'pajama-miniatures:tidemarch:parts:'+k))
def library():
 clean();lib=models()
 (K/'Blender'/'blender_assets.cats.txt').write_text('# Asset Catalog Definition File\nVERSION 1\n\n'+''.join(f'{catalog(k)}:{k}:{k}\n' for k in ['Tidemarch']+['Tidemarch/'+g for g in GROUPS]))
 pending=[];groups={}
 for i,b in lib.items():
  kind=b.info['group'];path='Tidemarch/'+kind
  if kind not in groups:groups[kind]=col('%02d | '%(len(groups)+1)+kind)
  g=col(b.name,groups[kind]);root=install(b,g,tag=b.name)
  g.asset_mark();g.asset_data.author='Pajama Miniatures';g.asset_data.catalog_id=catalog(path)
  g.asset_data.description=b.info['use']+' Origin • '+b.info['pivot']+'.'
  for v in ('Tidemarch',kind):g.asset_data.tags.new(v)
  p=W/'portraits'/('%03d.png'%i);assert p.exists()
  with ctx.temp_override(id=g):assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(p))=={'FINISHED'}
  pending.append((i,b,g,root))
 # Rows at true size with room to orbit. Offsets cancel when an asset is instantiated.
 rowh=[];cols=[]
 for j in range(10):
  widths=[];heights=[]
  for i in range(10*j+1,10*j+11):
   a,z=lib[i].bounds();d=sub(z,a)
   widths.append(max(5.,d[0]+2.15));heights.append(max(5.,d[1]+d[2]*.584+2.23))
  rowh.append(max(heights));cols.append(widths)
 h=sum(rowh);span=max(max(sum(a) for a in cols),h)
 slots=[]
 for i,b,g,root in pending:
  a,z=b.bounds();r,c=divmod(i-1,10)
  x=sum(cols[r][:c])+.5*(cols[r][c]-sum(cols[r]))
  y=.5*h-sum(rowh[:r])-.5*rowh[r]
  p=(x-(a[0]+z[0])*.5,y-(a[1]+z[1])*.5,-a[2])
  root.location=p;g.instance_offset=p
  slots.append(dict(id=i,collection=g.name,offset=p))
 (W/'slots.json').write_text(json.dumps(slots))
 studio((0,0,2),(0,-84,216),span*1.147,base=-.007,w=1480,h=1436)
 ctx.scene.frame_end=1
 ctx.scene['Use']='100 marked collection assets. Browse Current File or add this folder as an Asset Library. Instance offsets are the functional origins. The contact sheet in the guide fits each thumbnail separately.'
 save('Tidemarch-Parts')
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['day','night','leg','dock','library']
 for a in args:
  if a=='library':library()
  else:native(a)
