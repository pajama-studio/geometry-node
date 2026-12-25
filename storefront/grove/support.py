"""Blender BVH surface checks. Keep separate components separate."""
from binary import *
import sys,time
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from collections import Counter
wood={'Trunk','Bough','Shoot','Sprig','Rachis','Hanging shoot','Leader','Aerial root','Fruit stem','Fruit fork','Nut stem','Flower stalk'}
ornament={'Bark fleck','Bark streak','Leaf scar','Fruit scar','Midrib','Stamen','Cone scale','Calyx','Flower eye','Cone','Nut'}
blades={'Leaf','Needle','Fan leaf','Pinna','Leaflet','Petal'}
def components(ix):
 return np.concatenate([ix[:,0],ix[:,1],ix[:,2]])
def surface(path,parts):
 a,d=decode(path);pos=a['POSITION'];grid=a['INDICES'].astype('i4')
 return verify(pos,grid,parts)
def verify(pos,grid,parts):
 start=time.time()
 faces=np.repeat(np.arange(len(parts)),[f for k,t,j,f,solid in parts])
 names=np.array([p[0] for p in parts])
 assert len(faces)==len(grid)
 V=pos.tolist()
 def tree(keys):
  ids=np.where(np.isin(names,list(keys))[faces])[0]
  return BVHTree.FromPolygons(V,grid[ids].tolist(),all_triangles=True,epsilon=.000001),ids
 shapes=set(names)
 unexpected=shapes-wood-ornament-blades-{'Fruit'}
 assert not unexpected,unexpected
 sticks,S=tree(wood);leaves,L=tree(blades)
 # A crossing between two different leaves is allowed. Check only individual
 # surfaces and the explicit support graph. Repeated contacts are deduplicated.
 attached=set();nodes=set(np.unique(faces[S]));links={int(k):set() for k in nodes}
 wrong=set();fruitLeaf=set();berry=set();badStem=set()
 def self_check(a,b):
  ia,ib=faces[a],faces[b]
  if ia==ib:
   if a<b and not any(i in grid[b] for i in grid[a]):wrong.add(int(ia))
   return True
  return False
 for i,j in sticks.overlap(sticks):
  a,b=S[i],S[j]
  if self_check(a,b):continue
  if a>b:continue
  u,v=faces[a],faces[b]
  links[u].add(v);links[v].add(u)
 root=int(np.where(names=='Trunk')[0][0]);visited={root};pending=[root]
 while pending:
  u=pending.pop()
  for v in links[u]-visited:visited.add(v);pending.append(v)
 for u,v in sticks.overlap(leaves):
  if faces[S[u]] in visited:attached.add(faces[L[v]])
 loose=set(np.unique(faces[L]))-attached
 # A few blades meet the central cap exactly, without penetrating it.
 gaps={}
 foldset={tuple(p) for p in pos[np.unique(grid[np.where(names[faces]=='Fan leaf')[0]])]} if 'Fan leaf' in shapes else set()
 for id in loose:
  _,_,j,f,solid=parts[id];p=pos[int(grid[j:j+f].min())]
  if names[id]=='Leaflet' and tuple(p) in foldset:continue
  nearest=sticks.find_nearest(Vector(p))
  dist=nearest[3]
  if dist>2.e-5:gaps[int(id)]=round(dist,6)
 if 'Fruit' in shapes:
  fruits,F=tree(['Fruit'])
  for i,j in fruits.overlap(fruits):
   a,b=F[i],F[j]
   if not self_check(a,b) and a<b:berry.add(tuple(sorted((int(faces[a]),int(faces[b])))))
  for i,j in fruits.overlap(leaves):fruitLeaf.add((int(faces[F[i]]),int(faces[L[j]])))
  for i,j in fruits.overlap(sticks):
   if names[faces[S[j]]] not in ('Fruit stem','Fruit fork'):badStem.add((int(faces[F[i]]),int(faces[S[j]])))
 if len(ornament&shapes):
  rest,G=tree(ornament)
  for i,j in rest.overlap(rest):self_check(G[i],G[j])
 # Folded needle sheets and petals are topological fans. Each pair within a
 # fan shares an index. Test strips separately for non-adjacent crossings.
 if 'Pinna' in shapes or 'Fan leaf' in shapes:
  sheet,B=tree(['Pinna','Fan leaf'])
  for i,j in sheet.overlap(sheet):self_check(B[i],B[j])
 return {'surfaces':len(names),'stemCount':len(nodes),'unjoined':[(int(i),str(names[i])) for i in sorted(nodes-visited)],'blades':int(len(np.unique(faces[L]))),'gaps':[(i,str(names[i]),d) for i,d in gaps.items()],'self':[(i,str(names[i])) for i in sorted(wrong)],'fruitFruit':sorted(berry),'fruitWood':sorted(badStem),'fruitLeaf':sorted(fruitLeaf)}
def run(k):
 rec=json.loads(track(k).read_text())
 for level in (2,1,0):
  parts=rec['lower'][level] if level<2 else [(key,t,j,f,solid) for key,t,i,n,j,f,solid in rec['pieces']]
  check=surface(destination(k,level),parts)
  print(k,level,[(a,len(b),b[:2]) for a,b in check.items() if type(b)==list and len(b)],flush=True)
  write(W/'audit'/(code(k)+'-'+str(level)+'.json'),check)
if __name__=='__main__':
 for k in which(sys.argv):run(k)
