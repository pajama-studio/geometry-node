"""Geometric checks on built mesh data. No scene modifications."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lots import *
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
        all_v=[]
        all_t=[]
        off=0
        for i in ids:
            for v,t in self.parts[i]:
                if np.max(v[:,2])<z_low or np.min(v[:,2])>z_high:continue
                zz=v[t,2]
                tris=t[(zz.max(axis=1)>=z_low) & (zz.min(axis=1)<=z_high)]
                if len(tris):
                    all_v.append(v)
                    all_t.append(tris+off)
                    off+=len(v)
        return BVHTree.FromPolygons(np.concatenate(all_v).tolist(),np.concatenate(all_t).tolist(),all_triangles=True)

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

    def footing(self,i,lo,hi):
        code=self.roots[i]['ll_code']
        # Sample mesh extremities at the object's sole or base. The ground material
        # at a stone joint can be 4 mm lower than the top of the paver.
        test=[]
        for v,tri in self.parts[i]:
            bottom=v[v[:,2]<lo[2]+.0002]
            if len(bottom):
                test.extend(bottom[::max(1,len(bottom)//42),:2])
                # Wide shoes, rail buffers and wheels can span a narrower bearing.
                faces=tri[(v[tri,2]<lo[2]+.0002).sum(axis=1)>=2]
                for face in faces[::max(1,len(faces)//120)]:
                    edge=face[v[face,2]<lo[2]+.0002]
                    test.append(v[edge,:2].mean(axis=0))
                    if len(edge)==3:
                        test.extend((v[edge,:2]+v[np.roll(edge,1),:2])*.5)
        hood=((self.low[:,2]<=lo[2]+.01)&(self.high[:,2]>=lo[2]-.007)&
              (self.high[:,0]>=lo[0])&(self.low[:,0]<=hi[0])&(self.high[:,1]>=lo[1])&(self.low[:,1]<=hi[1]))
        hood[i]=False
        supports=np.flatnonzero(hood).tolist()
        supports.sort(key=lambda j:self.roots[j]['ll_code'] not in SURF)
        for j in supports:
            key=self.roots[j]['ll_code']
            for x,y in test:
                hit=self.tree(j).ray_cast((x,y,lo[2]+.008),(0,0,-1),.015)[0]
                if hit is not None and abs(hit.z-lo[2])<.0062:return key
        return None

    def inspect(self,gallery=False):
        found=[]
        above=[]
        contacts=[]
        supports=Counter()
        for i,(l,h) in self.boxes.items():
            ob=self.roots[i]
            code=ob['ll_code']
            if code in SURF:
                if not gallery:continue
            elif not gallery:
                base=self.footing(i,l,h)
                if not base:above.append([code,round(float(l[2]),5)])
                else:supports[base]+=1
            elif abs(l[2])>.005:above.append([code,round(float(l[2]),5)])
            intersects=np.minimum(h,self.high[:i])-np.maximum(l,self.low[:i])
            for j in np.flatnonzero(np.min(intersects,axis=1)>.0001).tolist():
                ob1=self.roots[j]
                n1=ob1['ll_code']
                if not gallery and n1 in SURF:continue
                a,c=self.boxes[j]
                overlap=np.minimum(h,c)-np.maximum(a,l)
                if any(overlap<.0001):continue
                hits=self.tree(i).overlap(self.tree(j))
                if hits:
                    insides=self.inward(i).overlap(self.inward(j))
                    if not insides:
                        contacts.append([i+1,code,j+1,n1,len(hits)])
                        continue
                    hits=insides
                if hits:
                    found.append([i,code,j,n1,len(hits),overlap.round(4).tolist()])
        return dict(intersections=found,foot_offsets=above,zero_area_faces=dict(self.invalid),
                    intentional_touching=contacts,resting_surfaces=dict(supports),
                    stored_triangles=self.unique,placed_triangles=self.count,
                    unique_meshes=len(self.cache),mesh_objects=self.objcount,
                    placements=len(self.roots))

    def extents(self):
        return [np.min([a for a,b in self.boxes.values()],axis=0).round(5).tolist(),
                np.max([b for a,b in self.boxes.values()],axis=0).round(5).tolist()]


if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    for theme in args or list(LOTS):
        clean()
        plan=LOTS[theme]()
        obs=create(plan)
        m=Measured(obs)
        proof=m.inspect()
        print(theme,m.extents(),len(obs),'parts',m.count,'triangles',proof['zero_area_faces'])
        for item in proof['intersections'][:32]:
            i,code,j,key,n,ol=item
            print('Overlap',i,plan[i],j,plan[j],n,ol)
        print('Footing warnings',proof['foot_offsets'],'Touching planes',len(proof['intentional_touching']),flush=True)
        (WORK/(theme+'-review.json')).write_text(json.dumps(proof,indent=2))
