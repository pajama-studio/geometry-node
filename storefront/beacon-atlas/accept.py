"""Round trip every delivered model. Test saved collections as collection instances."""
from ship import *
from gltf import all_files
from collections import Counter
import numpy as np
from mathutils.bvhtree import BVHTree
args=sys.argv[sys.argv.index('--')+1:]
folder=Path(args[0]) if args else K
folder_proofs=W/('reopened' if folder!=K else 'trial');folder_proofs.mkdir(parents=True,exist_ok=True)
scenes=[];singles=[]
def groupmesh(group):
 return [o for o in group if o.type=='MESH' and o.name!='Paper floor']
def tri_count(objs):
 return sum(len(o.data.loop_triangles) for o in groupmesh(objs))
def extent_local(objs):
 ps=[p for o in groupmesh(objs) for p in o.bound_box]
 return np.array([np.min(ps,axis=0),np.max(ps,axis=0)])
def extent(objects):
 a=[];b=[]
 for o in groupmesh(objects):
  v=np.empty(len(o.data.vertices)*3,dtype=np.float32)
  o.data.vertices.foreach_get('co',v)
  m=np.array(o.matrix_world)
  p=v.reshape((-1,3))@m[:3,:3].T+m[:3,3]
  a.append(p.min(axis=0));b.append(p.max(axis=0))
 return np.array([np.min(a,axis=0),np.max(b,axis=0)])
def audited():
 objs=list(ctx.scene.objects)
 assert not bpy.data.libraries and not bpy.data.texts
 return dict(objects=len(objs),roots=sum(o.type=='EMPTY' and not o.parent for o in objs),meshes=len(groupmesh(objs)),triangles=tri_count(objs),world_bounds=extent(objs).tolist(),reused_meshes=len(set(o.data for o in groupmesh(objs))))
def read_glb(f):
 clean()
 r=bpy.ops.import_scene.gltf(filepath=str(f),import_shading='NORMALS',merge_vertices=False)
 assert r=={'FINISHED'}
 ctx.view_layer.update()
def roots_known():
 return {o.get('id'):o for o in ctx.scene.objects if o.type=='EMPTY' and o.get('id')}
def anchor(scene_tag):
 roots=roots_known()
 assert len(roots)==100
 plans=json.loads((W/'map.json').read_text())
 houses=[o for o in ctx.scene.objects if o.parent==None and o.get('kind')=='House']
 ships=[o for o in ctx.scene.objects if o.parent==None and o.get('kind')=='Boat']
 assert len(houses)==len(plans['lots'])-100
 assert len(ships)==len(moorings())
 ledges={o.name:o for o in ctx.scene.objects if o.type=='EMPTY' and o.name.startswith('Pad ')}
 assert len(ledges)==len(plans['lots'])
 max_anchor=max_angle=max_pad=max_grade=0.;actuals=[];bounds=[]
 for i,p in enumerate(plans['lots']):
  k=p['id'];root=roots.get(k) if k<=100 else min(houses,key=lambda o:(o.matrix_world.translation-Vector(p['anchor'])).length)
  ledge=ledges['Pad '+str(k)]
  ao=(root.matrix_world.translation-Vector(p['anchor'])).length
  po=(ledge.matrix_world.translation-Vector(p['loc'])).length
  ang=abs((root.matrix_world.to_euler().z-p['rot']+pi)%(2*pi)-pi)
  max_anchor=max(max_anchor,ao);max_angle=max(max_angle,ang);max_pad=max(max_pad,po)
  a,b=extent(root.children)
  h=abs(a[2]-p['loc'][2]);max_grade=max(max_grade,h)
  assert h<.00004 and ang<.00001 and ao<.00003 and po<.00003,(root.name,ang,h,ao,po)
  actuals.append(root.name)
  # Verify the entire horizontal model envelope on the correct landing, using the local axes.
  inv=ledge.matrix_world.inverted()
  u,v=extent_local(root.children)
  corners=[inv@(root.matrix_world@Vector((x,y,0))) for x in (u[0],v[0]) for y in (u[1],v[1])]
  gap=min(min(p['w']/2-abs(q.x),p['d']/2-abs(q.y)) for q in corners)
  assert gap>.275,(root.name,gap)
  bounds.append(gap)
 assert len(set(actuals))==len(plans['lots'])
 report=dict(buildings=len(plans['lots']),lighthouses=len(roots),houses=len(houses),boats=len(ships),pad_count=len(ledges),min_pad_margin=min(bounds),max_anchor_error=max_anchor,max_pad_placement_error=max_pad,max_heading_error=max_angle,max_grade_error=max_grade)
 # Test boats against jetties and exposed rocks as well as against one another.
 def geometry(root):
  v=[];faces=[]
  for o in groupmesh(root.children):
   offset=len(v);v.extend(o.matrix_world@p.co for p in o.data.vertices)
   faces.extend(tuple(i+offset for i in f.vertices) for f in o.data.polygons)
  return BVHTree.FromPolygons(v,faces)
 hulls=[geometry(o) for o in ships]
 obstacles=[o for o in ctx.scene.objects if o.type=='EMPTY' and (o.name in ('West Jetty','East Jetty','Boatyard','Packet Pier') or o.name.startswith('Passenger Wharf') or o.name.startswith('Crag ') and o.location.y<0 and o.location.z<.85)]
 obstacles.extend(ledges['Pad '+str(p['id'])] for p in plans['lots'] if p['ocean'])
 contacts=[]
 for o in obstacles:
  bv=geometry(o)
  for j,k in enumerate(hulls):
   hits=k.overlap(bv)
   if hits:contacts.append([o.name,ships[j].name,len(hits)])
 for i,m in enumerate(hulls):
  for j2,other in enumerate(hulls[:i]):
   if other.overlap(m):contacts.append([ships[i].name,ships[j2].name,'ships'])
 report['shore_obstacles']=len(obstacles);report['vessel_contacts']=contacts
 print('ASSEMBLY',scene_tag,report,flush=True)
 return report
def verify_library(series):
 fn=folder/'Blender'/(series+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(fn),load_ui=False,use_scripts=False)
 ctx.view_layer.update()
 report=audited();report['file']=fn.name
 groups=[g for g in bpy.data.collections if g.asset_data]
 specs=json.loads((W/('models.json' if series=='Lighthouses' else 'harbour.json')).read_text())
 assert len(specs)==len(groups)
 known={g.name:g for g in groups};checks=[]
 for spec in specs:
  label=spec['label'];g=known[label]
  assert g.asset_data.author=='Pajama Miniatures'
  assert str(g.asset_data.catalog_id)==cat_id(spec['category'])
  assert g.preview and min(g.preview.image_size)>0,(g.name,g.preview)
  parent=next(o for o in g.objects if o.type=='EMPTY')
  assert (parent.location-g.instance_offset).length<1e-5
  assert tri_count(g.objects)==spec['triangles']
  inst=bpy.data.objects.new('Check '+label,None);inst.instance_type='COLLECTION';inst.instance_collection=g
  ctx.scene.collection.objects.link(inst)
  checks.append((inst,spec))
 ctx.view_layer.update()
 instance_objects=Counter();worst=0
 for h in ctx.evaluated_depsgraph_get().object_instances:
  if not h.is_instance or h.object.type!='EMPTY':continue
  if h.parent and h.parent.name.startswith('Check '):
   instance_objects[h.parent.name]+=1
   worst=max(worst,h.matrix_world.translation.length)
 assert sum(instance_objects.values())==len(specs) and worst<.00001,(instance_objects,worst)
 report.update(asset_previews=len(groups),created_collection_instances=len(instance_objects),max_instance_origin_error=worst)
 scenes.append(report);print('LIBRARY',series,report,flush=True)
def verify_city():
 f=folder/'Blender'/'Beacon-Hill.blend'
 bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
 ctx.view_layer.update();base=audited();base.update(file=f.name)
 base.update(anchor('native'))
 s=ctx.scene
 for frame in (1,2,1):
  s.frame_set(frame);ctx.view_layer.update();e=bpy.data.objects['Early sun'].data.energy
  assert (frame==1)==(e>1) and len([o for o in s.objects if 'Gallery light' in o.name and o.type=='LIGHT' and o.data.energy>0])==(100 if frame==2 else 0)
 base['tested_frames']=[1,2,1];scenes.append(base)
 if 'pictures' in args:
  for i,j in [(1,'Native'),(2,'Lanterns')]:
   s.frame_set(i);camera((0,17,16),(103,-566,417),548,1420,984)
   render(j,7,folder_proofs)
 read_glb(folder/'Beacon-Hill.glb')
 other=audited();other.update(file='Beacon-Hill.glb');other.update(anchor('glb'))
 assert base['triangles']==other['triangles'] and base['meshes']==other['meshes'] and base['roots']==other['roots']
 assert np.allclose(base['world_bounds'],other['world_bounds'],atol=.000025)
 if 'pictures' in args:
  citylight();camera((0,17,16),(103,-566,417),548,1420,984)
  render('GLB',7,folder_proofs)
 scenes.append(other)
def check_one(i,spec,f):
 read_glb(f);obs=list(ctx.scene.objects);roots=[o for o in obs if not o.parent]
 assert len(roots)==1 and roots[0].name==f.stem and roots[0].location.length<.000001
 assert len(groupmesh(obs))==len(spec['layers'])
 actual=extent(obs)
 delta=float(np.max(abs(actual-np.asarray([spec['min'],spec['max']]))))
 assert tri_count(obs)==spec['triangles'] and delta<.000025,(i,delta)
 if i<=100:
  assert bpy.data.materials.get('BA | Clear')
  assert roots[0].get('id')==i
 singles.append(dict(file=f.name,meshes=len(groupmesh(obs)),triangles=tri_count(obs),bounds_error=delta,origin_length=roots[0].location.length))
 if 'pictures' in args:
  from check import pose
  b=make(catalog()[i-1]) if i<=100 else list(maritime())[i-101][1]
  w,h=(530,630) if i<=100 else (469,432)
  delta=(4 if i not in (40,62,68,76,78,100,69) else -4,-8,3.42) if i<=100 else (4,-7,6.84) if i==123 else (5,-7,4.692) if 116<i<=122 else (4,-8,3.79)
  target,v,span=pose(b,w,h,delta,.083 if i<=100 else .097)
  studio(target,v,span,base=-.001 if i<=100 else b.bounds()[0][2]-.018,paper='CoolPaper',w=w,h=h)
  render(f.stem,10 if i<=100 else 7,folder_proofs)
  if "reverse" in args:
   away=(-delta[0],abs(delta[1]),2.75 if i<=116 else 4.6)
   w,h=(352,414) if i<=100 else (352,313)
   target,v,span=pose(b,w,h,away,.081)
   folder_back=folder_proofs/'Reverse'
   folder_back.mkdir(exist_ok=True)
   camera(target,v,span,w,h)
   render(f.stem,5,folder_back)
def main():
 for n in ('Lighthouses','Harbour'):verify_library(n)
 verify_city()
 for i,s,p in all_files(folder):
  if 'few' in args and i not in (1,2,3,100,105,130,150):continue
  check_one(i,s,p)
 assert not any(s.get('vessel_contacts') for s in scenes)
 print('CHECKS PASSED',len(scenes),len(singles))
 (folder_proofs/'Roundtrip.json').write_text(json.dumps(dict(version=bpy.app.version_string,scenes=scenes,standalone=singles),indent=1))
if __name__=='__main__':main()
