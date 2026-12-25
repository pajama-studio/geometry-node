"""Build and exercise editable libraries from the exact GLB deliveries."""
import bpy,sys,math,os,json,hashlib,re,struct,traceback
import numpy as np
from pathlib import Path
from mathutils import Vector,Quaternion
from photo import camera,light,settings
def route(n):
 main=Path(os.environ.get('BELL',Path.cwd()/'build/stage'))
 root=next(main.glob('LW%02d-*'%n));job=root/root.name[5:]
 return job,root/'Verification',json.loads((root/'Verification/Index.json').read_text())
def marker(doc):
 raw=doc.read_bytes();n=struct.unpack_from('<I',raw,12)[0];return json.loads(raw[20:20+n])
def key(prefix,text):return f'{prefix}  {text}'
def setfolder(s,name):
 s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS';s.unit_settings.scale_length=1.
 s.render.fps=24;s.frame_start=0;s.frame_end=143;s.frame_preview_end=143;s.frame_set(0)
 s.name=name
def notes(s,title):
 t=bpy.data.texts.new('READ FIRST')
 t.write(title+'   /   Pajama Miniatures\n\nScenes are grouped by chapter. Use the scene menu to change the display.\nSelect a numbered collection to inspect a model and its action. Move its top object to move all its parts.\nAppend the numbered collection to reuse one whole piece. Lights for the studio are kept outside the numbered collections.\nUse Material Preview or render a frame to see surface colours. Spacebar plays the timeline in the default Blender keymap.\nThe source clip includes a closing key. Playback omits that final duplicate frame.\nSee START.html and the illustrated guide next to the library for placement and export details.\n')
 t.use_fake_user=True
def nice(s,title,n,layout):
 # Layout includes the active chapter in the same axes used for placement.
 locs=np.array(layout,float)
 hi=locs.max(axis=0);lo=locs.min(axis=0)
 if n==1:
  ctr=(.5*(hi[0]+lo[0]),.57,(hi[2]+lo[2])*.5+1.475)
  span=max(hi[0]-lo[0]+3.38,(hi[2]-lo[2]+3.24)*16/9)
 else:
  ctr=((hi[0]+lo[0])/2,(hi[1]+lo[1])/2,(hi[2]+lo[2])/2+.57)
  span=max(hi[0]-lo[0]+3.1,(hi[1]-lo[1]+2.24)*1.54)
 if n==10:
  ctr=((lo[0]+hi[0])/2.,0.,hi[2]*.477)
  span=max(hi[0]-lo[0]+.944,hi[2]*1.819+1.972)
 if n==6:
  ctr=(ctr[0],ctr[1],.108)
  span=max(hi[0]-lo[0]+.982,(hi[1]-lo[1]+.912)*1.724)
 if n==9:
  ctr=(ctr[0],ctr[1],.225)
  span=max(hi[0]-lo[0]+1.27,(hi[1]-lo[1]+1.357)*1.661)
 if n==8:
  ctr=(ctr[0],0.,1.194)
  span=max(hi[0]-lo[0]+3.343,5.754)
 if n==7:
  ctr=(ctr[0],0.,{'Crossings and levels':1.788,'Houses by the water':2.871}.get(title,1.334))
  span=max(hi[0]-lo[0]+7.473,18.478)
 if n==5:
  # X is the centre of each foundation here. Keep the five widths within the camera.
  ctr=(ctr[0],0.,{'The skyline':2.67,'Rides on the water':1.32,'The penny arcade':1.59,'Along the promenade':1.366}.get(title,1.24))
  span=max(hi[0]-lo[0]+6.68,11.881)
 if n==4:
  corner=np.asarray(layout)
  ctr=(ctr[0],0.,.342 if title=='At your service' else .235)
  span=max(hi[0]-lo[0]+1.478,2.457)
 if n==3:
  ctr=(ctr[0],ctr[1],.226)
  span=max(hi[0]-lo[0]+1.64,(hi[1]-lo[1]+1.2)*1.638)
 settings(s,'//Proof/',1500,844,12,sky=(.25,.29,.41)if n==1 else(.65,.73,.86),ambient=.43)
 if n==1:
  camera(s,ctr,(0,-14.,.43),span)
  light(s,'Street light',(-2.,-7.,8.),ctr,1461.,10.,(.533,.71,1.))
  light(s,'Bounce',(14.,-5.5,3.3),ctr,1033.,9.,(1.,.733,.48))
 else:
  camera(s,ctr,(1.71,-22.,8.4) if n in (5,7,8,10) else (.55,-10.,4.86)if n==4 else (.232,-8.,13.0)if n==6 else (.66,-10.,8.26)if n==3 else (1.45,-10.,7.42),span)
  light(s,'Workshop softbox',(ctr[0]-3.,ctr[1]-4.,8.),ctr,1711,8.,(1.,.794,.61))
  light(s,'Workshop fill',(ctr[0]+4.,ctr[1]+1.,6.4),ctr,1181,7.,(.688,.812,1.))
 for ob in s.objects:
  if hasattr(ob,'visible_camera')and ob.type=='LIGHT':ob.show_in_front=False
 s.frame_set(0)
def clean_image(im):
 name=re.sub(r'\.\d{3}$','',im.name)
 im.name=name
 path='//'+name+('.png' if '.png'not in name else '')
 im.filepath_raw=path.ljust(1023,' ');im.filepath_raw=path
 if not im.packed_file:im.pack()
 for part in im.packed_files:
  limit=part.bl_rna.properties['filepath'].length_max
  part.filepath=path.ljust(limit-1,' ')
  part.filepath=path
 assert im.packed_file and im.packed_file.size>0
def children(obj):
 yield obj
 for ch in obj.children:yield from children(ch)
def primitive(o):
 return sum(p.loop_total-2 for p in o.data.polygons) if o.type=='MESH'else 0
def import_one(path,group,meta,n,i,xyz,canonical):
 ctx=bpy.context
 sc=ctx.scene;doc=marker(path)
 assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['files']['0']['sha256']
 pref=('%03d'%i)
 label=key(pref,meta['title'])
 co=bpy.data.collections.new(label);group.children.link(co)
 old=set(sc.objects);before=set(bpy.data.materials)
 ret=bpy.ops.import_scene.gltf(filepath=str(path),disable_bone_shape=True,merge_vertices=False,import_pack_images=True,import_select_created_objects=False,loglevel=50,import_scene_as_collection=False)
 assert ret=={'FINISHED'}
 things=sorted(set(sc.objects)-old,key=lambda x:x.name)
 roots=[o for o in things if not o.parent]
 assert len(roots)==1,(meta['title'],roots)
 root=roots[0]
 for m in set(bpy.data.materials)-before:
  tag=re.sub(r'\.\d{3}$','',m.name)
  if tag in canonical:m.user_remap(canonical[tag]);bpy.data.materials.remove(m)
  else:canonical[tag]=m
 for o in things:
  co.objects.link(o)
  for g in list(o.users_collection):
   if g!=co:g.objects.unlink(o)
  base=re.sub(r'\.\d{3}$','',o.name)
  o.name=key(pref,base)if o!=root else pref+'  '+meta['root']
  o['Part']=base
  if o.type=='EMPTY':o.empty_display_size=.054 if o is not root else .143
  if o.type=='MESH':
   o.data.name=o.name
   if base in ('Glass','Water'):o.visible_shadow=False
  if o.type=='LIGHT':
   o.data.name=o.name
   # Physical imports carry nominal photometric values. Stage the library for Cycles.
   o.data.energy={'RoomLight':27.,'LensLight':1.13,'TankLight':2.04,'BookLight':1.89}.get(base,max(.43,o.data.energy*62))
   o.data.shadow_soft_size=.133 if base=='RoomLight'else .055

  if o.animation_data and o.animation_data.action:
   a=o.animation_data.action
   if not a.name.startswith(pref):a.name=key(pref,meta['clip'])
 if not any(o.type=='ARMATURE'for o in things):
  from remesh import rebuild
  rebuild(n,i,things)
 elif n in (6,10):
  from remesh import rebuild_skin
  rebuild_skin(n,i,things)
 root.location=xyz;root['Title']=meta['title'];root['ID']=i;root['Action note']=meta['story']
 if n==1:
  k=bpy.data.lights.new(pref+'  Window bounce','POINT')
  k.energy=7.2;k.shadow_soft_size=.288;k.color=(1.,.68,.359)
  bounce=bpy.data.objects.new(k.name,k);co.objects.link(bounce);bounce.parent=root;bounce.location=(.026,.522,1.939)
  bounce['Studio fill']=True
 faces=sum(primitive(o) for o in things)
 assert faces==meta['files']['0']['triangles'],(meta['title'],faces,meta['files']['0']['triangles'])
 return dict(id=i,collection=co.name,root=root.name,meshFaces=faces,objects=len(things),clip=meta['clip'],sourceSHA=meta['files']['0']['sha256'],at=list(xyz))
def bake(n,limit=None):
 job,dest,m=route(n)
 if os.environ.get('READER'):job=Path(os.environ.get('READER'))
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx=bpy.context;ctx.preferences.filepaths.save_version=0
 notes(ctx.scene,m['name'])
 items=m['items'][:limit]if limit else m['items']
 rec=[];canonical={};scene0=None
 for j,g in enumerate(m['groups']):
  members=[x for x in items if x['group']==j]
  if not members:continue
  sc=bpy.data.scenes.new(g)if scene0 else ctx.scene
  if not scene0:scene0=sc
  ctx.window.scene=sc
  setfolder(sc,key(f'{j+1:02d}',g))
  positions=[]
  for k,meta in enumerate(members):
   origin=(3*(k%5),0.,3*(1-k//5)) if n==1 else ((k%5)*m.get('step',2.41),(1-k//5)*m.get('step',2.41),0.)
   if n==9:origin=((k%5)*(1.31 if j==9 else 1.021),(1-k//5)*1.05,0.)
   if n==8:origin=(k*2.4,0.,0.)
   if n in (4,5,7,10):
    head=0
    for a,b in zip(members[:k],members[1:k+1]):head+=a['files']['0']['sweep'][1][0]-b['files']['0']['sweep'][0][0]+(.47 if n==10 else .51 if n==7 else .412 if n==5 else .131)
    origin=(head,0,0)
   rec.append(import_one(job/meta['files']['0']['path'],sc.collection,meta,n,meta['id'],origin,canonical))
   if n==10:
    low,high=meta['files']['0']['sweep'];positions.extend([(origin[0]+low[0],0,0),(origin[0]+high[0],0,high[1])])
   else:positions.append(origin)
   print('BUILT',meta['id'],rec[-1]['objects'],flush=True)
  sc.frame_end=round(max(i['files']['0']['seconds']for i in members)*24)-1
  nice(sc,g,n,positions);bpy.ops.object.select_all(action='DESELECT')
  if n==9:
   for frame,name in [(0,'Broken'),(36,'Separated'),(72,'Repaired'),(108,'Take apart'),(144,'Return')]:sc.timeline_markers.new(name,frame=frame)
   sc.frame_set(72)
  else:sc.frame_set(0)
 ctx.window.scene=scene0
 for im in list(bpy.data.images):
  if im.users==0:bpy.data.images.remove(im)
  elif im.source=='FILE':clean_image(im)
 for scr in bpy.data.screens:
  for area in scr.areas:
   for sp in area.spaces:
    if sp.type=='FILE_BROWSER' and sp.params:
     sp.params.directory=b'//'+b' '*1020
     sp.params.directory=b'//'
   if area.type=='VIEW_3D':
    sd=area.spaces.active;sd.overlay.show_overlays=False
    sd.region_3d.view_perspective='CAMERA';sd.region_3d.view_camera_zoom=6
    sd.shading.type='SOLID';sd.shading.color_type='VERTEX';sd.shading.light='STUDIO'
    sd.shading.show_cavity=True;sd.shading.cavity_type='WORLD'
    sd.shading.show_specular_highlight=True
 ctx.window.scene.camera=scene0.camera
 title='Source/'+job.name+'.blend'
 target=job/title if not limit else Path.cwd()/'build/temp'/'Library-quick.blend'
 target.parent.mkdir(parents=True,exist_ok=True)
 print('Saving',target,len(rec),flush=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,relative_remap=False)
 data=dict(file=title,version=bpy.app.version_string,bytes=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),assets=rec)
 (dest/'Native.json' if not limit else Path.cwd()/'build/temp/Quick.json').write_text(json.dumps(data,indent=2))
 return target
def test(n,target=None):
 job,dest,m=route(n)
 if os.environ.get('READER'):job=Path(os.environ.get('READER'))
 info=json.loads((dest/'Native.json' if target is None else Path.cwd()/'build/temp/Quick.json').read_text())
 p=target or job/info['file']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==info['sha256']
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
 checks=[];inputs={x['id']:x for x in m['items']}
 for sc in bpy.data.scenes:
  bpy.context.window.scene=sc
  assert sc.camera and sc.camera.type=='CAMERA'
  reg={x['id']:x for x in info['assets'] if x['root'] in sc.objects}
  assert reg
  samples=[0,sc.frame_end//4,sc.frame_end//2,sc.frame_end*3//4,sc.frame_end+1]
  if n==9:
   samples=[0,36,72,108,144]
   assert [sc.timeline_markers[key].frame for key in ('Broken','Separated','Repaired')]==[0,36,72]
  series={i:[]for i in reg}
  for f in samples:
   sc.frame_set(f)
   for i,w in reg.items():
    root=sc.objects[w['root']]
    assert list(root.location)==w['at'] or np.allclose(list(root.location),w['at'],atol=1.e-5)
    objects=list(children(root))
    if f==0:
     assert sum(primitive(o) for o in objects)==w['meshFaces']
     assert root.users_collection[0].name==w['collection']
    series[i].append(np.asarray([np.asarray(o.matrix_world)for o in objects]+[np.asarray(z.matrix)for o in objects if o.type=='ARMATURE'for z in o.pose.bones]))
  for i,v in series.items():
   a=np.asarray(v);loop=float(abs(a[-1]-a[0]).max());span=float(abs(a-a[0]).max())
   tracks=inputs[i]['files']['0']['tracks']
   assert np.all(np.isfinite(a)) and loop<.0002 and (span>.00001 or not tracks),(i,span,loop)
   checks.append(dict(id=i,scene=sc.name,loop=loop,range=span,frames=samples))
 for im in bpy.data.images:
  if im.source=='FILE':assert im.packed_file and im.filepath.startswith('//'),im.filepath
 assert len(info['assets'])==len(checks)
 summary=dict(version=bpy.app.version_string,sha256=info['sha256'],scenes=len(bpy.data.scenes),objects=len(bpy.data.objects),faces=sum(x['meshFaces']for x in info['assets']),actions=len(bpy.data.actions),tests=checks,missingFiles=list(bpy.utils.blend_paths(absolute=False,packed=False,local=True)))
 assert not summary['missingFiles']
 (dest/'Reopen.json'if not target else Path.cwd()/'build/temp/QuickTest.json').write_text(json.dumps(summary,indent=2))
 print('REOPEN',len(checks),summary['scenes'],summary['actions'],summary['faces'])
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:];cmd=args[0];n=int(args[1])
 if cmd=='quick':
  p=bake(n,int(args[2]));test(n,p)
 if cmd=='save':bake(n)
 if cmd=='test':test(n)
 if cmd=='make':bake(n);test(n)
