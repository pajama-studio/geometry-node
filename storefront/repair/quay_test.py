"""Inspect native solids and the two figurines before engraving the portable delivery."""
from pathlib import Path
import json,os,sys,time
from collections import Counter,defaultdict
import bpy,bmesh
from mathutils.bvhtree import BVHTree
from mathutils import Vector
P=Path(os.environ['HB']) if os.getenv('HB') else Path(os.environ['D'])/'revisions'
sys.path.insert(0,str(P))
import quayside as q
old=q.Build.mesh
def record(self,m,pts,faces,smooth=False):
    s=len(self.v)
    fr=sys._getframe(1)
    chain1=[]
    for j in range(4):
        if not fr:break
        if fr.f_code.co_name in ['artisan','visitor','sculpt_hand','lower','head','shape_end'] or fr.f_code.co_filename.endswith('quayside.py'):
            chain1.append(fr.f_code.co_name+'#'+str(fr.f_lineno))
        fr=fr.f_back
    if s==0:self.guide=[]
    self.guide.extend([(s,m,'-'.join(chain1))]*len(pts))
    return old(self,m,pts,faces,smooth)
emit=q.Build.emit
def cap(self,*args,**kwargs):
    a=self.guide
    o=emit(self,*args,**kwargs)
    info[o.name]=a
    return o
q.Build.mesh=record
q.Build.emit=cap
bpy.ops.wm.read_factory_settings(use_empty=True)
b=q.Build(bpy.context,dict(palette='MARINA',lamps=False))
b.mats=q.swatches('MARINA')
info={}
b.artisan();b.zone("Away",(3,0,0));b.visitor()
bpy.context.view_layer.update()
points=[];tri=[];groups=[];base={};bounding=defaultdict(list)
B={};raw={};face_mat=[]
for o in b.col.objects:
    if o.type!='MESH':continue
    m=o.data
    i=len(points);points.extend([o.matrix_world@v.co for v in m.vertices])
    for f in m.loop_triangles:
        tri.append([i+v for v in f.vertices])
        s,c,fn=info[o.name][f.vertices[0]]
        face_mat.append(c)
        key=str(s+i)+' '+c+' '+fn
        groups.append(key)
        bounding[key].extend(tri[-1])
    bm=bmesh.new();bm.from_mesh(m)
    raw[o.name]=dict(triangles=len(m.loop_triangles),open=sum(not e.is_manifold for e in bm.edges),flat=sum(t.area<1e-13 for t in m.loop_triangles))
    bm.free()
    if any(x in o.name for x in ['Nell','Jules']):
        raw[o.name]['nail_facets']=sum('Nail' in m.materials[f.material_index].name for f in m.polygons)
parts=set(groups);names={k:k for k in parts}
def find(a):
    while names[a]!=a:
        names[a]=names[names[a]]
        a=names[a]
    return a
tree=BVHTree.FromPolygons(points,tri,all_triangles=True)
folds=Counter();hands=defaultdict(Counter)
for i,j in tree.overlap(tree):
    if i>=j:continue
    a,b=groups[i],groups[j]
    if a!=b:
        names[find(a)]=find(b)
        if 'sculpt_hand' in b:a,b=b,a
        if 'sculpt_hand' in a:hands[a][b.split(' ')[1]]+=1
    elif set(tri[i]).isdisjoint(tri[j]):folds[a]+=1
islands=defaultdict(list)
for key in parts:islands[find(key)].append(key)
def namepos(key):
    vs=bounding[key]
    return [key,[round(z,4)for z in sum((points[i]for i in vs),Vector())/len(vs)]]
loose=[namepos(k) for k,v in islands.items()if len(v)<5]
# Shell penetration on the lower half of the tender along the vertical.
def floor(x,y):
    t=x/.348
    dx=abs(y+.356)/(.102*(1-.88*t*t))
    if dx>1 or abs(t)>=1:return 10.
    profile=[(0,0),(.23,.003),(.62,.019),(.91,.062),(1,.109)]
    for (a,z),(c,h) in zip(profile,profile[1:]):
        if dx<=c:return 1.074+.045*t*t+z+(h-z)*(dx-a)/(c-a)
seats={}
for a in sorted(hands):
    if 'Honey' in a:
        coords=[points[i]for i in set(bounding[a])]
        seats[a]=round(min(floor(p.x,p.y)-p.z for p in coords)*1000,3)
print('FORMS',raw,flush=True)
print('FOLDS',str(folds.most_common())[:820])
print('HANDS',[(k[:15],v) for k,v in hands.items()],seats)
print('ISLANDS',len(islands),str(loose)[:750])
data=dict(components=sorted([len(v)for v in islands.values()],reverse=True),loose=loose,hand_clearance_mm=seats,hand_contacts=hands,folds=folds,forms=raw)
(Path(os.environ['R'])/'Reports/Quayside-contacts.json').write_text(json.dumps(data,indent=2))

