"""Geometric checks on built mesh data. No scene modifications."""
from district import *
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

    def inspect(self,gallery=False):
        found=[]
        above=[]
        for i,(l,h) in self.boxes.items():
            ob=self.roots[i]
            code=ob['md_code']
            if code in SURFACES:
                if not gallery:continue
            elif abs(l[2])>.005:
                above.append([code,round(float(l[2]),5)])
            for j in range(i):
                ob1=self.roots[j]
                n1=ob1['md_code']
                if not gallery and n1 in SURFACES:continue
                a,c=self.boxes[j]
                overlap=np.minimum(h,c)-np.maximum(a,l)
                if any(overlap<.0001):continue
                hits=self.tree(i).overlap(self.tree(j))
                if hits:
                    found.append([i,code,j,n1,len(hits),overlap.round(4).tolist()])
        return dict(intersections=found,foot_offsets=above,zero_area_faces=dict(self.invalid),
                    stored_triangles=self.unique,placed_triangles=self.count,
                    unique_meshes=len(self.cache),mesh_objects=self.objcount,
                    placements=len(self.roots))

    def extents(self):
        return [np.min([a for a,b in self.boxes.values()],axis=0).round(5).tolist(),
                np.max([b for a,b in self.boxes.values()],axis=0).round(5).tolist()]

    def grid(self,name):
        cells={}
        road_cells=set()
        ids=[]
        for i,(lo,hi) in self.boxes.items():
            key=self.roots[i]['md_code']
            if key not in SURFACES:
                if key in BUILDINGS:
                    r=self.roots[i]
                    assert all(abs(x/3-round(x/3))<1e-5 for x in r.location[:2])
                    xx,yy=PARTS[key][-1]
                    v=np.array([list(r.matrix_world@Vector((a,c,0))) for a in (0,xx) for c in (0,yy)])
                    assert np.all(lo[:2]>v.min(0)[:2]-.0001) and np.all(hi[:2]<v.max(0)[:2]+.0001),(key,lo,hi,v)
                continue
            ids.append(i)
            x0,y0,x1,y1=[round(a/3) for a in [*lo[:2],*hi[:2]]]
            assert np.allclose([x0*3,y0*3,x1*3,y1*3],[*lo[:2],*hi[:2]],atol=.00002)
            assert abs(lo[2]+.345)<.00001
            for x in range(x0,x1):
                for y in range(y0,y1):
                    assert (x,y) not in cells,(key,x,y)
                    cells[x,y]=i
                    if key in (CROSS,ROAD):
                        road_cells.add((x,y))
        if name in ('Hall-Square','Open-Street'):
            assert set(cells)=={(x,y) for x in range(-3,12) for y in range(-3,12)}
            assert road_cells=={(x,y) for x,y in cells if x in (-3,-2,10,11) or y in (-3,-2,10,11)}
        count=0
        road_deltas=[]
        stone_deltas=[]
        curbs=[]
        maximum={'road':[-100,100],'pedestrian':[-100,100]}
        for a,c in cells:
            i=cells[a,c]
            for da,dc in ((0,1),(1,0)):
                if (a+da,c+dc) not in cells:continue
                j=cells[a+da,c+dc]
                for t in (.037,.184,.315,.508,.711,.832,.974):
                    z=[]
                    for k,sign in ((i,-1),(j,1)):
                        x=a*3+(3+.001*sign if da else t*3)
                        y=c*3+(3+.001*sign if dc else t*3)
                        p,_,_,_=self.tree(k).ray_cast((x,y,1),(0,0,-1),2)
                        assert p,(x,y,name)
                        z.append(p.z)
                        isroad=self.roots[k]['md_code'] in (CROSS,ROAD)
                        ext=maximum['road' if isroad else 'pedestrian']
                        ext[:]=[max(ext[0],p.z),min(ext[1],p.z)]
                        assert (-.135<p.z<-.111) if isroad else (-.024<p.z<.008),(name,x,y,p)
                        count+=1
                    r0=(a,c) in road_cells
                    r1=(a+da,c+dc) in road_cells
                    (curbs if r0!=r1 else road_deltas if r0 else stone_deltas).append(abs(z[0]-z[1]))
        return dict(cells=len(cells),road_cells=len(road_cells),junctions=sum(1 for i in ids if self.roots[i]['md_code']==CROSS),
                    tile_count=len(ids),support_rays=count,unsupported=0,
                    highest_road_edge_difference_m=round(max(road_deltas or [0]),5),
                    highest_walk_joint_difference_m=round(max(stone_deltas or [0]),5),
                    kerb_height_m=[round(min(curbs or [0]),5),round(max(curbs or [0]),5)])

    def walk(self,name):
        # Project real triangles onto a 10 cm grid, from 2.10 m to 2 cm above the flags.
        # Dilate by 0.70 m with a small allowance for raster rounding. Test connected routes.
        ids=[i for i,o in enumerate(self.roots) if o['md_code'] not in SURFACES]
        bvh=self.pick(ids,.018,2.1)
        obstacle=np.zeros((331,331),dtype=bool)
        for i in range(331):
            for j in range(331):
                p=bvh.ray_cast((i*.1-3,j*.1-3,2.1),(0,0,-1),2.082)[0]
                if p is not None:obstacle[i,j]=True
        no=obstacle.copy()
        for a in range(-7,8):
            for c in range(-7,8):
                if a*a+c*c<=49:
                    no|=np.roll(obstacle,(a,c),axis=(0,1))
        for pos in (no,no.T):
            pos[:7]=True
            pos[-7:]=True
        anchors=[(0,-1.2),(13.5,-1.2),(27,-1.2),(28.1,13.5),(28.1,28.1),(13.5,28.1),
                 (-1.2,28.1),(-1.2,13.5),(-1.2,-1.2)]
        if name=='Hall-Square':
            anchors += [(13.5,3),(13.5,6),(13.5,12),(13.5,18),(9,19.5),(8.2,24.3),
                        (7.27,12),(19.5,13.5),(19.5,24.58),(1.5,8.1),(23.8,8.64)]
        else:
            anchors += [(7.5,2.7),(18.1,2.5),(18.9,16.4),(12.84,7.18),(12,12.36),
                        (6.9,22.5),(9,22.5),(15,22.5),(19.49,22.5),(4.56,22.5),(2.97,7.3),(24,7.5)]
        grid=lambda x,y:(round(10*x+30),round(10*y+30))
        q=deque([grid(*anchors[0])])
        seen=set(q)
        while q:
            i,j=q.popleft()
            for xy in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if xy in seen or no[xy]:continue
                q.append(xy)
                seen.add(xy)
        missing=[a for a in anchors if grid(*a) not in seen]
        return dict(spacing_m=.1,exclusion_radius_m=.7,projected_height_m=[.018,2.1],
                    anchors=anchors,unreachable=missing,connected_grid_points=len(seen))
