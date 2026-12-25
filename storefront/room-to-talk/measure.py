"""Geometric checks on built mesh data. No scene modifications."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rooms import *
from mathutils.bvhtree import BVHTree
from collections import defaultdict,deque
import numpy as np

class Measured:
    def __init__(self,roots):
        self.roots=roots
        self.cache={}
        self.parts={}
        self.boxes={}
        self.trees={}
        self.contact_trees={}
        self.count=0
        self.invalid=Counter()
        self.objcount=0
        self.bad=[]
        for i,o in enumerate(roots):
            self.parts[i]=[]
            lo=np.array([1e9]*3)
            hi=-lo
            for c in o.children:
                if c.type=='LIGHT':continue
                assert c.type=='MESH' and c.data.materials and c.parent==o
                m=c.data
                if m not in self.cache:
                    v=np.empty(3*len(m.vertices),dtype=np.float32)
                    t=np.empty(3*len(m.loop_triangles),dtype=np.int32)
                    m.vertices.foreach_get('co',v)
                    m.loop_triangles.foreach_get('vertices',t)
                    assert np.isfinite(v).all()
                    v=v.reshape(-1,3).astype('float64')
                    t=t.reshape(-1,3)
                    a,b,d=v[t].transpose((1,0,2))
                    lengths=np.linalg.norm(np.cross(b-a,d-a),axis=1)
                    small=int((lengths<1e-11).sum())
                    if small:
                        self.invalid[m.name]+=small
                    self.cache[m]=(v,t)
                v,tri=self.cache[m]
                self.count+=len(tri)
                self.objcount+=1
                mat=np.array(c.matrix_world)
                pos=v@mat[:3,:3].T+mat[:3,3]
                self.parts[i].append((pos,tri))
                lo=np.minimum(lo,pos.min(axis=0))
                hi=np.maximum(hi,pos.max(axis=0))
            self.boxes[i]=(lo,hi)
        self.low,self.high=np.array(list(self.boxes.values())).transpose((1,0,2))
        self.unique=sum(len(t) for v,t in self.cache.values())

    def pick(self,ids,z_low=-10,z_high=20):
        art_v=[]
        art_t=[]
        off=0
        for i in ids:
            for v,t in self.parts[i]:
                if np.max(v[:,2])<z_low or np.min(v[:,2])>z_high:continue
                zz=v[t,2]
                tris=t[(zz.max(axis=1)>=z_low) & (zz.min(axis=1)<=z_high)]
                if len(tris):
                    art_v.append(v)
                    art_t.append(tris+off)
                    off+=len(v)
        return BVHTree.FromPolygons(np.concatenate(art_v).tolist(),np.concatenate(art_t).tolist(),all_triangles=True)

    def tree(self,i):
        if i not in self.trees:
            self.trees[i]=self.pick([i])
        return self.trees[i]

    def inward(self,i):
        # Test the interiors of touching components separately. Contract each continuous
        # shell by 0.025% about its own centre so planar rests and mitres are distinct
        # from actual crossings. The source geometry and export remain untouched.
        if i in self.contact_trees:return self.contact_trees[i]
        vs=[]; fs=[]; count=0
        for points,tri in self.parts[i]:
            parent=list(range(len(points)))
            def find(a):
                while parent[a]!=a:
                    parent[a]=parent[parent[a]]
                    a=parent[a]
                return a
            for a,b,c in tri.tolist():
                r=find(a)
                parent[find(b)]=r
                parent[find(c)]=r
            comps=defaultdict(list)
            for k in range(len(points)):comps[find(k)].append(k)
            inner=points.copy()
            for ids in comps.values():
                group=points[ids,:]
                inner[ids,:]=group+(group.mean(0)-group)*.00025
            vs.append(inner);fs.append(tri+count);count+=len(points)
        tree=BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist(),all_triangles=True)
        self.contact_trees[i]=tree
        return tree

    def extents(self):
        return [list(row.round(6)) for row in (self.low.min(0),self.high.max(0))]
