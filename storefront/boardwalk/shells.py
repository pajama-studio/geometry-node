"""Connected shell QA before welding seams. Test real intersections with Blender's BVH."""
from studio import *
import bmesh,collections,numpy as np
from mathutils.bvhtree import BVHTree
class Join:
 def __init__(self,n):self.groups=list(range(n))
 def key(self,i):
  group=self.groups
  while group[i]!=i:group[i]=group[group[i]];i=group[i]
  return i
 def link(self,i,j):
  a,b=self.key(i),self.key(j)
  if a!=b:self.groups[b]=a
def structure(verts,tris,layers):
 graph=Join(len(verts))
 for a,b,c in tris:graph.link(a,b);graph.link(b,c)
 shells=[graph.key(t[0]) for t in tris]
 names={k:m for k,m in zip(shells,layers)}
 tree=BVHTree.FromPolygons(verts,tris,all_triangles=True)
 crossings=collections.Counter();joins=collections.Counter();spots=[];stray=[]
 for i,j in tree.overlap(tree):
  if i>=j:continue
  if shells[i]==shells[j]:
   if set(tris[i]).isdisjoint(tris[j]):
    crossings[layers[i]]+=1
    if len(spots)<4:spots.append([layers[i],list(verts[tris[i][0]]),list(verts[tris[j][0]])])
  else:
   if layers[i]!=layers[j]:
    pair=tuple(sorted([layers[i],layers[j]]));joins[' + '.join(pair)]+=1
    if 'Deck' in pair and 'wheel' in str(pair):stray.append(str(pair))
   graph.link(shells[i],shells[j])
 groups=collections.defaultdict(list)
 for i in names:groups[graph.key(i)].append(i)
 clusters=sorted(groups.values(),key=len,reverse=True)
 lost={str(s):[names[s],list(verts[s])] for group in clusters[1:] for s in group}
 a=np.array(verts,'f8')[np.asarray(tris)]
 signed=np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2]))/6
 areas=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)*.5
 volumes=np.bincount(shells,weights=signed)
 negative=[(names[i],round(float(volumes[i]),5),list(verts[i])) for i in names if volumes[i]<=0]
 return dict(shells=len(names),groups=len(clusters),unconnected=lost,wrong_volume=negative,
  collisions=len(stray),self_crossings=dict(crossings),spots=spots,interfaces=dict(joins),min_area_mm2=round(float(areas.min()),9),flat=int(sum(areas<1e-7)))
def validate(p,objs,source=False):
 vertices=[];faces=[];layers=[];nonmanifold=[];layercounts={}
 for key,data in objs:
  if source:
   mesh=bpy.data.meshes.new('audit')
   mesh.from_pydata(data.v,[],data.f)
   pts=[v.co.copy() for v in mesh.vertices]
  else:
   mesh=data.data
   trans=data.parent.matrix_world.inverted_safe()@data.matrix_world
   pts=[trans@v.co*1000 for v in mesh.vertices]
  bm=bmesh.new();bm.from_mesh(mesh)
  bad=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
  if bad:nonmanifold.append([key,bad])
  bm.free()
  n=len(vertices)
  vertices+=pts
  layercounts[key]=[len(pts),len(mesh.loop_triangles)]
  for t in mesh.loop_triangles:
   faces.append(tuple(int(i)+n for i in t.vertices));layers.append(key)
  if source:bpy.data.meshes.remove(mesh)
 r=structure(vertices,faces,layers);r['nonmanifold']=nonmanifold;r['layers']=layercounts
 r['id']=p.ident;r['design']=p.name
 return r
def basic(names):
 clean()
 rows=[]
 for p in BOOK:
  if names and str(p.n) not in names:continue
  h=board(p);r=validate(p,h.layers.items(),True);rows.append(r)
  print(p.ident,r['groups'],r['shells'],r['self_crossings'],len(r['wrong_volume']),r['flat'],r['nonmanifold'],r['collisions'],flush=True)
 (W/'prescan.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':basic(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
