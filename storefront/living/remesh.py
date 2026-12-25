"""Retain each authored solid and each continuous loop in the editable Blender source."""
import bpy,numpy as np
from prep import coords,lookup,faceuv,rgb,surface
from functools import lru_cache
@lru_cache
def mapping(n):
 desc,records,fun=coords(n)
 return {i:(fun,story)for i,g,story in records}
def rebuild(n,i,obs):
 fun,story=mapping(n)[i];art=fun(i,story,0).center()
 objects={o['Part']:o for o in obs if o.type=='MESH'}
 assert set(objects)==set(art.layers),(set(objects),set(art.layers))
 for name,source in art.layers.items():
  o=objects[name];old=o.data;title=old.name
  mat={m.name.split('.')[0]:m for m in old.materials}
  mesh=bpy.data.meshes.new(title+' shape')
  mesh.from_pydata(source.v,[],source.f,shade_flat=True)
  mesh.update(calc_edges=True)
  assert not mesh.validate(verbose=False,clean_customdata=False)
  base=list(mat)
  for m in mat.values():mesh.materials.append(m)
  atom=lookup(source);surfaces=list(map(surface,source.codes))
  mesh.polygons.foreach_set('material_index',np.asarray([base.index(m)for m in surfaces],dtype=np.int32))
  mesh.polygons.foreach_set('use_smooth',np.asarray(source.smooth,dtype=np.bool_))
  uvs=mesh.uv_layers.new(name='SurfaceUV')if any(z in mat for z in ['Timber','Cord']) else None
  tones={k:(*rgb(k),1.)for k in set(source.codes)}
  colors=np.empty((len(mesh.loops),4),dtype='float32')
  if uvs:uvcoord=np.zeros((len(mesh.loops),2),dtype='float32')
  off=0
  for j,f in enumerate(source.f):
   colors[off:off+len(f)]=tones[source.codes[j]]
   if uvs and surfaces[j] in ['Timber','Cord']:
    no=tuple(mesh.polygons[j].normal)
    for k,v in enumerate(f):uvcoord[off+k]=faceuv(source.v[v],no,surfaces[j],atom[j])
   off+=len(f)
  if uvs:uvs.data.foreach_set('uv',uvcoord.ravel())
  col=mesh.color_attributes.new(name='Palette',type='BYTE_COLOR',domain='CORNER')
  col.data.foreach_set('color',colors.ravel());mesh.color_attributes.active_color_index=0;mesh.color_attributes.render_color_index=0
  mesh.update()
  o.data=mesh;bpy.data.meshes.remove(old);mesh.name=title
def rebuild_skin(n,i,obs):
 fun,story=mapping(n)[i];art=fun(i,story,0)
 rig,=[o for o in obs if o.type=='ARMATURE'];body,=[o for o in obs if o.type=='MESH']
 assert body.find_armature()==rig
 old=body.data;title=old.name
 verts=[];faces=[];smooth=[];codes=[];ids={}
 for name,source in art.layers.items():
  offset=len(verts);ids[name]=list(range(offset,offset+len(source.v)))
  verts.extend(source.v);faces.extend(tuple(q+offset for q in ring) for ring in source.f)
  smooth.extend(source.smooth);codes.extend(source.codes)
 mesh=bpy.data.meshes.new(title+' panels')
 mesh.from_pydata(verts,[],faces,shade_flat=True);mesh.update(calc_edges=True)
 assert not mesh.validate(verbose=False,clean_customdata=False)
 base=[m.name.split('.')[0]for m in old.materials]
 for m in old.materials:mesh.materials.append(m)
 mat=lambda k:surface(k) if surface(k)in (('Glass','Light','Brass')if n==10 else ('Glass','Light'))else 'Paint'
 mesh.polygons.foreach_set('material_index',np.asarray([base.index(mat(k))for k in codes],dtype=np.int32))
 mesh.polygons.foreach_set('use_smooth',np.asarray(smooth,dtype=np.bool_))
 codebook={k:(*rgb(k),1.)for k in set(codes)}
 colors=np.repeat(np.asarray([codebook[k]for k in codes],dtype=np.float32),[len(f)for f in faces],axis=0)
 col=mesh.color_attributes.new(name='Color',type='BYTE_COLOR',domain='CORNER')
 col.data.foreach_set('color',colors.ravel());mesh.color_attributes.active_color_index=0;mesh.color_attributes.render_color_index=0
 mesh.update();body.data=mesh;bpy.data.meshes.remove(old);mesh.name=title
 body.vertex_groups.clear()
 for name,vs in ids.items():
  assert name in rig.data.bones
  body.vertex_groups.new(name=name).add(vs,1.,'REPLACE')
 if n==10:
  for key in art.nodes:
   if key!=art.root and not body.vertex_groups.get(key):body.vertex_groups.new(name=key)
  groups={}
  for layer,table in art.weights.items():
   for idx,weights in table.items():
    v=ids[layer][idx];groups.setdefault((layer,0),[]).append(v)
    for key,value in weights:groups.setdefault((key,value),[]).append(v)
  for (key,value),verts in groups.items():
   if value==0:body.vertex_groups[key].remove(verts)
  for (key,value),verts in groups.items():
   if value:body.vertex_groups[key].add(verts,value/65535.,'REPLACE')
  assert all(abs(sum(g.weight for g in v.groups)-1)<.00001 for v in body.data.vertices)
 rig.data.name=rig.name+' joints';rig.data.display_type='STICK';rig.show_in_front=True
 rig['Binding']='FK segmented shells. Each vertex has one complete weight.'
 rig['Steps']='Enable overlays for the bones. Pose mode turns each body part about its named joint.'
 if n==10:
  rig['Binding']='Blended canvas and trim. Up to four neighbouring rib weights per vertex.'
  rig['Steps']='Use Pose Mode to adjust the wind ripple. The Frame bone holds the mount.'
 for p in rig.pose.bones:
  use=art.nodes[p.name]['note']
  if use:p['Use']=use
  p.bone.color.palette=('THEME04'if '.L'in p.name else 'THEME03'if '.R'in p.name else 'THEME09')
 assert len(rig.data.bones)==len(art.nodes)-1
 return body
