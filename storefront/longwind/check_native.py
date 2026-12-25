"""Reopen each delivered .blend and import every GLB in the user's target build.
CPU and no assumption of an installed plug-in. Run with a clean Blender process.
"""
from layout import *
import bpy,sys,time,json,os,hashlib
import numpy as np
from mathutils import Matrix,Vector
from mathutils.kdtree import KDTree
from pathlib import Path
root=Path(os.environ.get('UNPACK',K))
out=W/os.environ.get('NATIVE_EVIDENCE','native-evidence');out.mkdir(exist_ok=True)
def geom(objects,flat=None):
 ntri=nv=0;pts=[];ids=[]
 for o in objects:
  if o.type!='MESH' or o.hide_render or o.name=='Paper floor':continue
  if o.parent and o.parent.type=='EMPTY':
   assert min(o.scale)>0,(o.name,o.scale)
  m=o.data;mat=np.array(o.matrix_world)
  vertices=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',vertices)
  p=(vertices.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]).astype('f')
  assert np.isfinite(p).all()
  m.calc_loop_triangles();nt=len(m.loop_triangles)
  ntri+=nt;nv+=len(p);pts.append(p)
  if flat:
   ix=np.empty(nt*3,'i');m.loop_triangles.foreach_get('vertices',ix)
   raw=np.empty((nt,10),dtype=np.float32);raw[:,:9]=p[ix].reshape(-1,9)
   raw[:,9].view(np.uint32)[:]=len(ids);raw.tofile(flat)
  ids.append(o.name)
 assert len(pts)
 q=np.concatenate(pts)
 return dict(triangles=ntri,vertices=nv,layers=len(ids),bounds=[q.min(0).tolist(),q.max(0).tolist()]),q
def kd_error(cloud1,cloud2):
 # Bidirectional vertex-set distance tolerates normal splits in glTF.
 tree=KDTree(len(cloud1))
 for i,c in enumerate(cloud1.tolist()):tree.insert(c,i)
 tree.balance()
 return max(tree.find(c)[2] for c in cloud2.tolist())
def verify_size(expected,q,record,nt):
 assert record['triangles']==nt,(nt,record)
 a=np.asarray(expected,dtype='f')
 err=max(kd_error(a,q),kd_error(q,a))
 assert err<.000012,(err,record)
 return round(err,10)
def clear():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.context.scene.render.fps=24
def ticks(records,objects,span=True,start=1):
 motions={}
 for row in records:
  b=row['b']
  for key,v in b.axes.items():
   p=v.get('motion')
   if not p:continue
   name=row['tag']+' | '+key
   o=next((m for m in objects if m.name==name),None)
   if o is None:raise ValueError(str((name,[x.name for x in objects][:7])))
   centre=plus(row['at'],xf(v['at'],frame(row['ang'])))
   motions[name]=(o,angles(p),v['axis'],row['ang'],centre)
 worst=0;times=0;slerp=0.
 if motions:
  for pose in (range(193) if span else [0,29,52,76,96,128,169,192]):
   bpy.context.scene.frame_set(start+pose)
   for o,keys,axis,turn,centre in motions.values():
    angle=np.interp(pose/24.,*zip(*keys))
    # The Blender glTF add-on imports four LINEAR quaternion channels.
    # Estimate the resulting displacement in angle against the glTF SLERP rule.
    if start==0 and len(keys)==193:
     times_s,angles_rad=zip(*keys)
     c=np.interp(pose/24.,times_s,np.cos(.5*np.array(angles_rad)))
     s=np.interp(pose/24.,times_s,np.sin(.5*np.array(angles_rad)))
     delta=2.*np.arctan2(s,c)-angle
     delta=np.arctan2(np.sin(delta),np.cos(delta))
     slerp=max(slerp,abs(delta));angle+=delta
    m=Matrix.Translation(Vector(centre))@Matrix.Rotation(turn,4,'Z')@Matrix.Rotation(float(angle),4,axis)
    diff=float(np.abs(np.array(m)-np.array(o.matrix_world)).max())
    worst=max(worst,diff)
    assert diff<.00002,(pose,o.name,diff,tuple(o.location),o.rotation_mode,bpy.context.scene.render.fps)
    times+=1
  bpy.context.scene.frame_set(start)
 return dict(startFrame=start,slerpDeltaRad=round(float(slerp),10),mechanisms=list(motions),samples=times,maxMatrixDelta=round(worst,10))
def flatmeasure(name,objs):
 with (out/(name+'.flat')).open('wb')as f:return geom(objs,f)
def sample(sc):
 v=[];n=0
 for q in sc.rows:
  b=q['b']
  for d in b.layers.values():
   v.append(np.array(d.v)@np.array(frame(q['ang']))+np.asarray(q['at']))
   n+=d.triangles()
 return np.vstack(v),n
def reopen(path):
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 bpy.context.scene.frame_set(1);bpy.context.view_layer.update()
 assert not len(bpy.data.libraries)
 assert not [i for i in bpy.data.images if i.filepath and i.source=='FILE' and i.packed_file is None]
def native():
 result=[];lib=root/'Blender/Longwind-Library.blend'
 reopen(lib)
 cards=[c for c in bpy.data.collections if c.asset_data]
 assert len(cards)==100,len(cards)
 assert len({c.asset_data.catalog_id for c in cards})==5
 tabs={c.name:c for c in cards};count=0
 for n in range(1,101):
  c=tabs[slug(n)];pr=c.preview
  assert c.asset_data.author=='Pajama Miniatures'
  assert pr and min(pr.image_size)>0,c.name
  assert len(c.all_objects)==len(item(n,0).layers)+1
  assert c.instance_offset.length<1.e-7
  count+=1
 print('Marked collection previews',count,flush=True)
 # A new file is required to exercise an actual Append from a library.
 clear()
 with bpy.data.libraries.load(str(lib),link=False,assets_only=True)as (source,destination):
  destination.collections=list(sorted(source.collections))
 assert len(destination.collections)==100
 for c in destination.collections:bpy.context.scene.collection.children.link(c)
 bpy.context.scene.frame_set(1);bpy.context.view_layer.update()
 for n,c in enumerate(destination.collections,1):
  b=item(n,0)
  assert c.name==b.name
  anchor=next(o for o in c.all_objects if not o.parent)
  assert anchor.type=='EMPTY' and anchor.matrix_world.translation.length<1.e-7
  record,q=flatmeasure('collection-%03d'%n,c.all_objects)
  record['error']=verify_size([p for d in b.layers.values()for p in d.v],q,record,b.ntri())
  result.append(dict(asset=c.name,**record))
 assert len(result)==100
 files=[]
 for j in range(5):
  path=root/'Blender'/(file_name(j)+'.blend');reopen(path)
  sc=Display(j);s=bpy.context.scene
  assert s.camera and s.frame_start==1 and s.frame_end==192 and s.render.fps==24
  record,q=flatmeasure('blender-scene-%02d'%(j+1),s.objects)
  p,n=sample(sc);record['error']=verify_size(p,q,record,n)
  record['motion']=ticks(sc.rows,s.objects)
  record.update(file=path.name,camera=s.camera.name,lights=len([o for o in s.objects if o.type=='LIGHT']))
  files.append(record)
  print(path.name,record['triangles'],record['error'],record['motion']['samples'],flush=True)
  item.cache_clear()
 (out/'blender.json').write_text(json.dumps(dict(version=bpy.app.version_string,marked=count,appended=result,scenes=files),indent=1))
def imported():
 records=[];tic=time.time();clear()
 model_files=[(n,l,partpath(n,l))for n in range(1,101)for l in range(3)]
 scenes=[(0,l,'GLB/Displays/'+LEVELS[l]+'/'+file_name(j)+'.glb')for j in range(5)for l in range(3)]
 for idx,(n,l,f) in enumerate(model_files+scenes):
  if os.environ.get('TRIAL') and n not in (0,1,21,41,62,70,86,90,95):continue
  if idx%24==0:clear()
  scene=bpy.context.scene
  scene.render.fps=24;scene.frame_set(0)
  ok=bpy.ops.import_scene.gltf(filepath=str(root/f),import_pack_images=True)
  assert ok=={'FINISHED'},(f,ok)
  scene.frame_set(0);bpy.context.view_layer.update()
  record,q=flatmeasure('import-%03d'%idx,scene.objects)
  if n:
   b=item(n,l)
   rows=[dict(b=b,tag=b.name,ang=0.,at=Z)]
   p=[v for d in b.layers.values()for v in d.v];nt=b.ntri()
  else:
   sc=Display((idx-300)//3,l);p,nt=sample(sc);rows=sc.rows
  record['error']=verify_size(p,q,record,nt)
  record['motion']=ticks(rows,scene.objects,True,0)
  record['file']=f
  records.append(record)
  print('%03d'%idx,f,record['error'],record['motion']['samples'],round(time.time()-tic,2),flush=True)
  bpy.data.batch_remove(ids=[*list(bpy.data.objects),*list(bpy.data.meshes),*list(bpy.data.actions),*list(bpy.data.materials)])
  item.cache_clear()
 (out/'imports.json').write_text(json.dumps(dict(version=bpy.app.version_string,rows=records),indent=1))
if __name__=='__main__':
 task=sys.argv[sys.argv.index('--')+1]if '--'in sys.argv else 'both'
 if task!='import':native()
 if task!='native':imported()
