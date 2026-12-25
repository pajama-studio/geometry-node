"""Native topology and mechanical contact audit. Preserve source indices."""
from pathlib import Path
import os,sys,hashlib,json,collections
import bpy,bmesh,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import defaultdict,Counter
class Groups:
    def __init__(self,size):self.group=list(range(size))
    def root(self,i):
        while self.group[i]!=i:
            self.group[i]=self.group[self.group[i]]
            i=self.group[i]
        return i
    def connect(self,i,j):
        a,b=self.root(i),self.root(j)
        if a!=b:self.group[b]=a
def at(p):return tuple(round(v,5) for v in p)
def tree(points,faces):
    return BVHTree.FromPolygons(points,faces,all_triangles=True)
def localdata(root):
    inv=root.matrix_world.inverted_safe()
    for o in root.children:
        if o.type=='MESH':yield (o.get('jl_layer',o.name),o.data,inv@o.matrix_world)
def rawdata(meshes):
    for name,data in meshes.items():
        yield (name,data,Matrix.Translation(data.get('jl_pivot',(0,0,0))))
class Audit:
    def __init__(self,source,quiet=True):
        points=self.pts=[];faces=self.fs=[];layers=self.lay=[];materials=self.mat=[]
        self.details={}
        bad=self.issues=[]
        for lay,me,tr in source:
            off=len(points)
            bm=bmesh.new()
            bm.from_mesh(me)
            edges=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
            self.details[lay]=dict(euler=len(me.vertices)-len(me.edges)+len(me.polygons),bad_edges=edges,
                                  triangles=len(me.loop_triangles),vertices=len(me.vertices))
            if edges:bad.append(lay+' open, nonmanifold or inconsistent edge')
            bm.free()
            points.extend(tr@v.co for v in me.vertices)
            keys=[m.name.split(' | ')[-1] for m in me.materials]
            for t in me.loop_triangles:
                faces.append(tuple(j+off for j in t.vertices));layers.append(lay)
                materials.append(keys[t.material_index])
                if t.area<1.e-14:bad.append(lay+' degenerate '+keys[t.material_index])
        assert points and faces
        a=np.asarray(points,dtype='float64');assert np.isfinite(a).all()
        self.world=a
        self.bounds=(at(a.min(0)),at(a.max(0)))
        sets=Groups(len(points))
        for u,v,w in faces:sets.connect(u,v);sets.connect(v,w)
        shells=self.ids=[sets.root(t[0]) for t in faces]
        self.single=set(shells)
        count=Counter()
        self.locators={}
        for i,sh in enumerate(shells):
            if sh not in self.locators:
                count[layers[i]]+=1
                self.locators[sh]=i
        for k in self.details:self.details[k]['shells']=count[k]
        sidx=np.array(shells,dtype=int)
        corners=a[np.array(faces)]-a[sidx].reshape((-1,1,3))
        vol=np.einsum('ij,ij->i',corners[:,0],np.cross(corners[:,1],corners[:,2]))/6
        volumes=np.bincount(sidx,weights=vol)
        for sh in self.single:
            if volumes[sh]<=1.e-16:bad.append('Nonpositive volume '+str(self.desc(self.locators[sh])))
        self.human=bool(count['Right hand'] or count['Left hand'])
        garments={'Right hand':1,'Left hand':1,'Sleeves':2,'Trousers':1} if self.human else {}
        for lay,n in garments.items():
            if count[lay]!=n or self.details[lay]['euler']!=2*n:
                bad.append(f'{lay} requires {n} closed connected anatomical surfaces')
        self.grid=tree(points,faces)
        self.crossed=Counter()
        self.hits=defaultdict(list)
        self.pairs=Counter()
        for i,j in self.grid.overlap(self.grid):
            if i>=j:continue
            p,q=shells[i],shells[j]
            if p!=q:sets.connect(p,q)
            if p==q or (layers[i] in garments and layers[j]==layers[i]):
                if set(faces[i]).isdisjoint(faces[j]):
                    if not quiet and not self.crossed[(layers[i],materials[i])]:print('Cross',self.desc(i),self.desc(j))
                    self.crossed[(layers[i],materials[i])]+=1
            elif layers[i]!=layers[j]:
                key=(layers[i],layers[j])
                self.hits[key].append((i,j))
                self.pairs[key]+=1
        if self.crossed:bad.append('Non-adjacent surface crossing '+str(self.crossed.most_common(5)))
        self.groups=defaultdict(list)
        for sh in self.single:self.groups[sets.root(sh)].append(sh)
        self.disconnected=[self.desc(self.locators[grp[0]]) for grp in sorted(self.groups.values(),key=len,reverse=True)[1:]]
        if self.human and self.disconnected:bad.append('Detached figure part')
        self.issues=sorted(set(bad))
        if not quiet and (self.issues or self.disconnected):print(self.issues,'Check supports',len(self.disconnected),self.disconnected[:12])
    def desc(self,i):
        return (self.lay[i],self.mat[i],at(self.pts[self.fs[i][0]]))
    def gather(self,fn,delta=None):
        f=[self.fs[i] for i,k in enumerate(self.lay) if fn(k,self.mat[i])]
        if not f:return None
        vs=self.pts if delta is None else [delta@p for p in self.pts]
        return tree(vs,f)
    def report(self):
        return dict(vertices=len(self.pts),triangles=len(self.fs),bounds=self.bounds,shells=len(self.single),contact_groups=len(self.groups),
            issues=self.issues,detached=self.disconnected,figure=self.human,parts=self.details)
    def collisions(self,other):
        return [(self.desc(i),other.desc(j)) for i,j in self.grid.overlap(other.grid)]
    def contact_summary(self):
        return {k:len(v) for k,v in self.hits.items()}
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()

