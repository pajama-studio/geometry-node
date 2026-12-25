"""Read the saved scenes. Compare supports, installation and clearances in millimetres."""
from boardshop import *
from roundtrip import geo,read,roots,parts,bounds_error,validate,BVHTree,np
from collections import Counter
from bpy_extras.object_utils import world_to_camera_view
def combine(group):
 start=0;v=[];f=[]
 for o in group:
  q,t=geo(o,True);v.extend(q);f.extend(t+start);start+=len(q)
 return BVHTree.FromPolygons(v,f,all_triangles=True)
def probe(top,bottom,where,axis=(0,0,1)):
 # The first mesh is in the positive half-space about 'where'.
 d=Vector(axis)
 hits=[]
 for tree,sign in [(top,1),(bottom,-1)]:
  pt=tree.ray_cast(Vector(where)-d*sign*1.95,d*sign,3.9)[0]
  if pt is None:return 999
  hits.append((pt-Vector(where)).dot(d))
 return hits[0]-hits[1]
def run(base,native,strict=True):
 fixture,tags=parts_shop()
 read(base/('Blender/Boardwalk-Shop.blend' if native else 'Boardwalk-Shop.glb'))
 boards=roots();assert len(boards)==9
 room=bpy.data.objects['Boardwalk shop']
 fittings={o.name.split(' | ')[1]:o for o in room.children}
 assert set(fittings)==set(fixture.layers)
 actual={};skins={}
 for k,obj in fittings.items():
  v,t=geo(obj,True);w=fixture.layers[k].v
  dev=max(bounds_error(v,w),bounds_error(w,v))
  assert dev<.002 and len(t)==fixture.layers[k].triangles(),(k,len(t),dev)
  actual[k]=dict(error_mm=dev,triangles=len(t));skins[k]=combine([obj])
 r={'furniture':actual,'boards':{}}
 if native:
  r['assembly']=a=validate(BOOK[0],list(fittings.items()))
  a['id']='Room';a['design']='Boardwalk shop'
  print('Shell QA',a['groups'],len(a['unconnected']),list(a['unconnected'].values())[:3],flush=True)
  if strict:assert a['groups']==1
  assert not any(a[k] for k in ('nonmanifold','self_crossings','wrong_volume','flat'))
  # Orthographic frame check on the complete set, including the outlying cornice.
  c=ctx.scene.camera;inv=np.array(c.matrix_world.inverted())
  pts=np.vstack([geo(obj,True)[0] for obj in list(fittings.values())+[o for rt in boards.values() for o in rt.children]])*.001
  coords=pts@inv[:3,:3].T+inv[:3,3]
  screen=coords[:,:2]/[c.data.ortho_scale,c.data.ortho_scale*ctx.scene.render.resolution_y/ctx.scene.render.resolution_x]+.5
  r['frame']=[screen.min(axis=0).tolist(),screen.max(axis=0).tolist()]
  assert screen.max()<.97 and screen.min()>.03,r['frame']
 r['shop_triangles']=sum(len(obj.data.loop_triangles) for obj in ctx.scene.objects if obj.type=='MESH' and obj!=bpy.data.objects.get('Paper floor'))
 assert len(bpy.data.images)==18
 prev={};bad=[]
 for tag in tags:
  p=BOOK[tag['n']-1];obj=boards[p.ident];z=tag['height'];x,y,_=tag['pos']
  assert (obj.location*1000-Vector(tag['pos'])).length<.002
  pl=parts(obj);probe_list=[];types=Counter();joints=Counter()
  h=board(p);assert set(pl)==set(h.layers)
  for key,o in pl.items():
   v,t=geo(o);w=h.layers[key].v
   assert max(bounds_error(v,w),bounds_error(w,v))<.002 and len(t)==h.layers[key].triangles()
   tree=combine([o])
   for f,skin in skins.items():
    hits=tree.overlap(skin)
    if not hits:continue
    joints[key+' vs '+f]=len(hits)
    if tag['support']=='Twin cradle' and f=='Hangers' and (key.startswith('Front wheel') or key==('Rear truck' if p.thru else 'Deck')):continue
    if tag['support']=='Floor' and f=='Floor' and 'wheel' in key:continue
    if tag['support']=='Work blocks' and f=='Assembly bench' and key=='Deck':continue
    bad.append([p.ident,key,f,len(hits)])
  for k,other in prev.items():
   assert not other.overlap(combine(pl.values())),(k,p.ident,'collision')
  prev[p.ident]=combine(pl.values())
  if tag['support']=='Twin cradle':
   for role,o in pl.items():
    if role.startswith('Front wheel'):
     centre=o.matrix_world.translation*1000;tree=combine([o])
     for dx in (-2.1,0,2.1):
      probe_list.append(probe(tree,skins['Hangers'],(centre.x+dx,centre.y,z)))
     types['cradles']+=3
   plate=p.base+p.thick+(6 if p.thru else 0)
   rear=combine([pl['Rear truck' if p.thru else 'Deck']])
   for dx in (-3.1,0,3.1):
    probe_list.append(probe(skins['Hangers'],rear,(x+dx,y+plate,tag['pos'][2]+p.axley(-1)),(0,1,0)))
   types['felt buttons']+=3
  elif tag['support']=='Work blocks':
   for sign in (-1,1):
    for dx in (-5,0,5):
     probe_list.append(probe(combine([pl['Deck']]),skins['Assembly bench'],(x+p.centre(sign)+dx,y,z)))
     types['blocks']+=1
  else:
   for role,o in pl.items():
    if 'wheel' not in role:continue
    for dx in (-2.1,0,2.1):
     pt=o.matrix_world@Vector((dx*.001,0,0))*1000
     probe_list.append(probe(combine([o]),skins['Floor'],(pt.x,pt.y,z)))
     types['floor']+=1
  high=max(abs(a) for a in probe_list)
  print('Check',p.ident,round(high,5),types,dict(joints),flush=True)
  r['boards'][p.ident]={'support':tag['support'],'max_contact_error_mm':high,'signed_mm':probe_list,'tests':dict(types),'touching_triangles':dict(joints)}
  if strict:assert high<.008,(p.ident,probe_list)
  if high>.008:print('support mismatch',p.ident,probe_list)
 r['unexpected']=bad;print('EXTRA',bad,flush=True)
 if strict:assert not bad
 return r
if __name__=='__main__':
 options=sys.argv[sys.argv.index('--')+1:]
 base,output=map(Path,options[:2])
 result={label:run(base,isblend,'probe' not in options) for label,isblend in [('Native',True),('GLB',False)]}
 assert result['Native']['shop_triangles']==result['GLB']['shop_triangles']
 (output/'Shop.json').write_text(json.dumps(result,indent=2))

