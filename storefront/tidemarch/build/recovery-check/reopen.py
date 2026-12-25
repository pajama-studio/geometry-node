"""Independent Blender re-open and import test of the files in a buyer archive."""
from assemble import *
from mathutils.bvhtree import BVHTree
from mathutils import Matrix,Vector
import struct,numpy as np
from studies import make_study,studytitles,studykeys,studyclip
SOURCE=Path(os.environ.get('AUDIT_ROOT',str(K)))
checkdir=Path(os.environ.get('AUDIT_OUT',str(W/'opened')));checkdir.mkdir(exist_ok=True)
ground=BVHTree.FromPolygons([(-140,-140,0),(140,-140,0),(140,140,0),(-140,140,0)],[(0,1,2,3)])
def asmatrix(p,q):
 return Matrix.LocRotScale(Vector(p),Quaternion(q),None)
def geom(ob):
 mesh=ob.data
 buf=np.empty(len(mesh.vertices)*3,dtype=np.float32)
 mesh.vertices.foreach_get('co',buf)
 return buf.reshape(-1,3)
def box(objs,ctx=None):
 def cloud(o):
  m=np.asarray(o.matrix_world)
  if ctx is not None:m=ctx@m
  return geom(o)@m[:3,:3].T+m[:3,3]
 p=np.concatenate([cloud(o) for o in objs if o.type=='MESH'])
 return np.asarray([p.min(axis=0),p.max(axis=0)])
def checkstill(nodes):
 worst=0.
 for k,pair in world(nodes).items():
  ob=bpy.data.objects[k]
  d=np.abs(np.asarray(asmatrix(*pair))-np.asarray(ob.matrix_world)).max()
  assert d<.0001,(k,d)
  worst=max(worst,d)
 return float(worst)
def checkmotion(label,offset,watch=False):
 solo=label=='Walker';reduced=label=='Tidemarch-Travel'
 s=ctx.scene
 soles=[]; nr=1 if solo else 6
 keys=['Footway_0%d_'%(i+1) for i in range(nr)]
 for k in keys:
  anchor=bpy.data.objects[k+'Shoe']
  ob=anchor if anchor.type=='MESH' else [m for m in anchor.children if m.type=='MESH'][0]
  pts=geom(ob);z=pts[:,2]
  pts=np.unique(pts[z<np.min(z)+.00001],axis=0)
  select=np.unique([np.argmax(pts[:,0]*cos(a)+pts[:,1]*sin(a)) for a in [pi*j/4 for j in range(8)]])
  assert len(select)>=6,(ob.name,len(select))
  soles.append((ob,[Vector(p) for p in pts[select]]))
 frames=0;minst=7;minheight=99.;rays=0;peak=0.;maxerror=0.;worstplant=0.;slide=0.;last={};edges={};rimshift=0.
 for i in range(97):
  s.frame_set(i+offset)
  predicted=rig(None if watch else i/96,solo)
  if watch:predicted[-1]['q']=yaw(TAU*i/96)
  maxerror=max(maxerror,checkstill(predicted));stance=0
  for j,(object,verts) in enumerate(soles):
   target=0. if watch else foot(i/96+.5*(j%2))[1]
   if target<.00002:stance+=1
   for index,pt in enumerate(verts):
    w=object.matrix_world@pt
    q,normal,poly,dist=ground.ray_cast(w+Vector((0,0,3)),Vector((0,0,-1)),6.)
    assert q is not None
    signed=float(w.z-q.z);rays+=1
    peak=max(peak,signed);minheight=min(minheight,signed)
    if target<.00002:worstplant=max(worstplant,abs(signed))
    assert abs(signed-target)<.00004,(object.name,i,signed,target)
    sample=(j,index)
    if target<.00002:
     if not watch:w.y-=STRIDE*i/96
     if sample in edges:rimshift=max(rimshift,(w-edges[sample]).length)
     edges[sample]=w
    else:edges.pop(sample,None)
   # Check both the centre and the outer contact patch.
   if target<.00002:
    p=bpy.data.objects[keys[j]+'Shoe'].matrix_world.translation.copy()
    if not watch:p.y-=STRIDE*i/96
    if j in last:slide=max(slide,(p-last[j]).length)
    last[j]=p
   else:last.pop(j,None)
  minst=min(minst,stance);frames+=1
 assert solo or minst>=3
 assert max(rimshift,slide)<.00004,(rimshift,slide)
 return dict(poses=frames,worldMax=maxerror,downwardRays=rays,minGrounded=minst,worstPlantedZ=worstplant,minZ=minheight,peakZ=peak,stanceCentreShift=slide,stanceRimShift=rimshift)
def prepare_watch(doc):
 rest=rig(None)
 for n in rest:
  ob=bpy.data.objects[n['name']]
  if ob.animation_data:ob.animation_data.action=None
  ob.location=n['at'];ob.rotation_mode='QUATERNION';ob.rotation_quaternion=n['q']
 ob=bpy.data.objects['Beacon_motor'];ac=bpy.data.actions['Watch']
 ob.animation_data.action=ac;ob.animation_data.action_slot=ac.slots[0]
 ctx.scene.frame_set(0)
def native(spec):
 report=[]
 for p in sorted((SOURCE/'Blender').glob('*.blend')):
  bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
  s=ctx.scene
  assert not bpy.data.libraries and not [o for o in bpy.data.images if o.source=='FILE' and o.filepath and not o.packed_file]
  assert s.camera is not None and s.unit_settings.system=='METRIC'
  data=dict(name=p.name,objects=len(s.objects),meshData=len(bpy.data.meshes),keys=len(bpy.data.actions),frames=s.frame_end)
  if p.stem=='Assembly-Studies':
   outcomes={}
   assert sorted(s.name for s in bpy.data.scenes)==sorted(studytitles)
   for i,key in enumerate(studytitles):
    ctx.window.scene=s=bpy.data.scenes[key]
    assert s.camera and 3.5<s.camera.data.ortho_scale<50,(s.name,s.camera.data.ortho_scale)
    states=[]
    for f in [1,2]:
     s.frame_set(f)
     states.append(checkstill(make_study(i,0,f==2)))
     for ob in s.objects:
      if ob.type!='MESH' or ob.name.startswith('Paper floor'):continue
      for x in ob.bound_box:
       from bpy_extras.object_utils import world_to_camera_view
       q=world_to_camera_view(s,s.camera,ob.matrix_world@Vector(x))
       # A rotated bounding box can put an empty corner outside the photograph.
       if min(q.x,q.y,1-q.x,1-q.y)<.018:
        samples=[world_to_camera_view(s,s.camera,ob.matrix_world@v.co) for v in ob.data.vertices]
        assert min(min(z.x,z.y,1-z.x,1-z.y) for z in samples)>.018,(key,ob.name)
        break
    outcomes[key]=states
   data['diagrams']=outcomes
  elif p.stem=='Tidemarch-Parts':
   g=[z for z in bpy.data.collections if z.asset_data]
   assert len(g)==100
   m=0.;dims=[]
   for e in spec:
    z=bpy.data.collections[Path(e['path']).stem]
    assert len(z.asset_data.tags)>=2 and z.asset_data.catalog_id and z.preview.image_size[0]>0,z.name
    dims.append(list(z.preview.image_size))
    real=box(z.objects,np.asarray(Matrix.Translation(-z.instance_offset)))
    gap=np.abs(np.asarray([e['min'],e['max']])-real).max()
    assert gap<.00002,(z.name,gap)
    m=max(m,gap)
   data.update(assets=len(g),previewResolutions=sorted(set(tuple(d) for d in dims)),originBoundMax=float(m))
  elif p.stem=='Low-Water-Wharf':data['placed']=checkstill(quay_layout())
  else:
   data.update(checkmotion(p.stem,1,p.stem=='Night-Watch'))
   if p.stem!='Walker':data['placed']=checkstill(rig(1. if p.stem=='Tidemarch' else None)+layout())
  print('Reopened',data,flush=True);report.append(data)
 assert len(report)==6
 return report
def imported(spec):
 get={Path(r['path']).name:r for r in spec};report=[]
 for p in sorted((SOURCE/'GLB').rglob('*.glb'),key=lambda p:(p.parent.name,p.name)):
  clean();s=ctx.scene;s.render.fps=24
  assert bpy.ops.import_scene.gltf(filepath=str(p))=={'FINISHED'}
  s.frame_set(0);ctx.view_layer.update()
  parts=[o for o in s.objects if o.type=='MESH']
  assert parts and not bpy.data.libraries
  count=sum(len(o.data.polygons) for o in parts)
  assert all(o.data.color_attributes and len(o.data.materials)>0 for o in parts)
  data=dict(name=p.name,meshes=len(parts),triangles=count,actions=[a.name for a in bpy.data.actions])
  if p.name in get:
   r=get[p.name];assert r['triangles']==count
   diff=float(np.abs(box(parts)-np.asarray([r['min'],r['max']])).max())
   assert diff<.00002,(p.name,diff)
   data['extentError']=diff
  elif p.stem in studykeys:
   i=studykeys.index(p.stem)
   assert data['actions']==([studyclip[i]] if studyclip[i] else [])
   dev=0.
   for f in range(97 if studyclip[i] else 1):
    s.frame_set(f);dev=max(dev,checkstill(make_study(i,f/96)))
   data['placed']=dev
  elif p.stem=='Low-Water-Wharf':data['placed']=checkstill(quay_layout())
  elif p.stem=='Tidemarch-Parked':
   assert count>150000
   data['bounds']=box(parts).tolist()
  else:
   data['tread']=checkmotion(p.stem,0)
   if p.stem!='Walker':
    prepare_watch(None)
    data['watch']=checkmotion(p.stem,0,True)
    if p.stem=='Tidemarch':data['placed']=checkstill(rig(None)+layout())
  report.append(data)
  print('Imported',data,flush=True)
 assert len(report)==108
 tris={i['name']:i['triangles'] for i in report}
 assert tris['Tidemarch.glb']==tris['Tidemarch-Parked.glb']
 return report
if __name__=='__main__':
 s=json.loads((SOURCE/'Parts.json').read_text());assert len(s)==100
 for k in sys.argv[sys.argv.index('--')+1:]:
  result={'native':native,'imported':imported}[k](s)
  (checkdir/(k+'.json')).write_text(json.dumps(result,indent=1)+'\n')
