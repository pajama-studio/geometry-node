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
        code=self.roots[i]['md_code']
        if code in BOOTH:
            # The separate joint and installation test checks that these are attached.
            return 'mounting datum'
        # Sample mesh extremities at the object's sole or base. The ground material
        # at a stone joint can be 4 mm lower than the top of the paver.
        test=[]
        for v,tri in self.parts[i]:
            bottom=v[v[:,2]<lo[2]+.0002]
            if len(bottom):test.extend(bottom[::max(1,len(bottom)//42),:2])
        supports=[]
        for j,(a,b) in self.boxes.items():
            if j==i or a[2]>lo[2]+.01 or b[2]<lo[2]-.007:continue
            if b[0]<lo[0] or a[0]>hi[0] or b[1]<lo[1] or a[1]>hi[1]:continue
            supports.append(j)
        supports.sort(key=lambda j:self.roots[j]['md_code'] not in SURFACES)
        for j in supports:
            key=self.roots[j]['md_code']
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
            code=ob['md_code']
            if code in SURFACES:
                if not gallery:continue
            elif not gallery:
                base=self.footing(i,l,h)
                if not base:above.append([code,round(float(l[2]),5)])
                else:supports[base]+=1
            elif code not in BOOTH and abs(l[2])>.005:above.append([code,round(float(l[2]),5)])
            for j in range(i):
                ob1=self.roots[j]
                n1=ob1['md_code']
                if not gallery and n1 in SURFACES:continue
                a,c=self.boxes[j]
                overlap=np.minimum(h,c)-np.maximum(a,l)
                if any(overlap<.0001):continue
                hits=self.tree(i).overlap(self.tree(j))
                if hits and (code in BOOTH or n1 in BOOTH or 'Landing-stage' in (code,n1)):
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
        xs,ys=zip(*cells)
        assert len(cells)==(max(xs)-min(xs)+1)*(max(ys)-min(ys)+1)
        if name in BLOCKS or name=='Market-Town':
            high=25 if name=='Market-Town' else 12
            bands=(-3,-2,10,11,23,24) if high==25 else (-3,-2,10,11)
            assert set(cells)=={(x,y) for x in range(-3,high) for y in range(-3,high)}
            assert road_cells=={(x,y) for x,y in cells if x in bands or y in bands}
            q=deque([(-3,-3)])
            seen=set(q)
            while q:
                u,v=q.popleft()
                for adjacent in ((u-1,v),(u+1,v),(u,v-1),(u,v+1)):
                    if adjacent not in seen and adjacent in road_cells:
                        q.append(adjacent)
                        seen.add(adjacent)
            assert seen==road_cells
        count=0
        road_deltas=[]
        stone_deltas=[]
        curbs=[]
        wet_probes=0
        for a,c in cells:
            i=cells[a,c]
            for da,dc in ((0,1),(1,0)):
                if (a+da,c+dc) not in cells:continue
                j=cells[a+da,c+dc]
                for t in (.037,.184,.315,.508,.711,.832,.974):
                    z=[]
                    wet=False
                    for k,sign in ((i,-1),(j,1)):
                        x=a*3+(3+.001*sign if da else t*3)
                        y=c*3+(3+.001*sign if dc else t*3)
                        p=self.tree(k).ray_cast((x,y,2.),(0,0,-1),2.4)[0]
                        assert p,(x,y,name)
                        z.append(p.z)
                        code=self.roots[k]['md_code']
                        if code in WATER:
                            wet=True
                            wet_probes+=1
                            assert -.191<=p.z<=(1.53 if code==BRIDGE else .001)
                        else:
                            assert (-.135<p.z<-.111) if code in (CROSS,ROAD) else (-.024<p.z<.008),(name,x,y,p)
                        count+=1
                    if wet:continue
                    r0=(a,c) in road_cells
                    r1=(a+da,c+dc) in road_cells
                    (curbs if r0!=r1 else road_deltas if r0 else stone_deltas).append(abs(z[0]-z[1]))
        bridges=[]
        for i in ids:
            root=self.roots[i]
            if root['md_code']!=BRIDGE:continue
            levels=[]
            for u in np.linspace(.521,2.479,11):
                row=[]
                for v in [-.015,.0015]+[.049+k*.1 for k in range(60)]+[5.9985,6.015]:
                    x,y,_=root.matrix_world@Vector((u,v,0))
                    j=cells[math.floor(x/3),math.floor(y/3)]
                    p=self.tree(j).ray_cast((x,y,.88),(0,0,-1),1.3)[0]
                    assert p and -.007<p.z<.425,(name,x,y,p)
                    row.append(p.z)
                levels.append(row)
            levels=np.array(levels)
            joint=float(abs(np.diff(levels[:,[0,1,-2,-1]],axis=1))[:,[0,2]].max())
            assert joint<=.006
            bridges.append(dict(checked_width_m=1.958,span_m=6.,samples=int(levels.size),highest_end_delta_m=round(joint,6),
                 crown_m=round(float(levels.max()),5),missing_points=0))
        return dict(cells=len(cells),road_cells=len(road_cells),junctions=sum(1 for i in ids if self.roots[i]['md_code']==CROSS),
                    tile_count=len(ids),support_rays=count,unsupported=0,water_probes=wet_probes,bridges=bridges,
                    highest_road_edge_difference_m=round(max(road_deltas or [0]),5),
                    highest_walk_joint_difference_m=round(max(stone_deltas or [0]),5),
                    kerb_height_m=[round(min(curbs or [0]),5),round(max(curbs or [0]),5)])

    def walk(self,name):
        # Project visible obstacles from 2.10 m to 18 mm. Treat the whole canal
        # and jetty as non-routes except for the sampled bridge interior.
        large=name=='Market-Town'
        n=721 if large else 331
        obstacle=np.zeros((n,n),dtype=bool)
        def grid(x,y):return round(10*x+30),round(10*y+30)
        bridges=[]
        for k,o in enumerate(self.roots):
            code=o['md_code']
            if code in SURFACES and code not in WATER:continue
            lo,hi=self.boxes[k]
            if lo[2]>2.1:continue
            u,v=grid(*lo[:2]);a,c=grid(*hi[:2])
            if code in WATER:
                obstacle[max(0,u):a+1,max(0,v):c+1]=True
                if code==BRIDGE:bridges.append(k)
                continue
            tree=self.tree(k)
            for x in range(max(0,u),min(a+1,n)):
                for y in range(max(0,v),min(c+1,n)):
                    p=tree.ray_cast((x*.1-3,y*.1-3,2.1),(0,0,-1),2.082)[0]
                    if p is not None:obstacle[x,y]=True
        for k in bridges:
            root=self.roots[k]
            for j in range(61):
                for i in range(19):
                    x,y,z=root.matrix_world@Vector((.6+.1*i,.1*j,0))
                    obstacle[grid(x,y)]=False
        no=obstacle.copy()
        for a in range(-7,8):
            for c in range(-7,8):
                if a*a+c*c<=49:no|=np.roll(obstacle,(a,c),axis=(0,1))
        for pos in (no,no.T):
            pos[:7]=True
            pos[-7:]=True
        def points(key):
            outer=[(0,-1.2),(13.5,-1.2),(27,-1.2),(28.1,13.5),(28.1,28.1),(13.5,28.1),
                 (-1.2,28.1),(-1.2,13.5),(-1.2,-1.2)]
            local={
                'Hall-Square':[(13.5,3),(13.5,6),(13.5,12),(13.5,18),(9,19.5),(8.2,24.3),
                               (7.27,12),(19.5,13.5),(19.5,24.58),(1.5,8.1),(23.8,8.64)],
                'Open-Street':[(7.5,2.7),(18.1,2.5),(18.9,16.4),(12.84,7.18),(12,12.36),
                               (6.9,22.5),(9,22.5),(15,22.5),(19.49,22.5),(4.56,22.5),(2.97,7.3),(24,7.5)],
                'Honey-Gardens':[(13.5,.5),(13.5,3.3),(13.5,7.7),(13.5,9.61),(11.1,6.718),
                              (15.6,5.481),(18,25.11),(17.86,23.56),(4.6,17.711),(19.3,18.4),(7.143,16.133)],
                'Canal-Market':[(12.1,1.69),(7.96,3),(7.12,13.5),(9,13.5),(12,13.5),(15,13.5),(17.22,13.5),
                                (18.7,6.436),(20.62,10.636),(7.2,18.066),(7.2,21.3),(7.2,23.9),(11.91,25.7),(18.12,17.43)]}
            return outer+local[key]
        if large:
            anchors=[(x+dx,y+dy) for q,dx,dy in TOWN_QUARTERS for x,y in points(q)]
            anchors+=[(33,33),(33,12.1),(12.1,33),(33,55.2),(52.4,33)]
        else:anchors=points(name)
        q=deque([grid(*anchors[0])])
        seen=set(q)
        assert not no[q[0]],q[0]
        while q:
            i,j=q.popleft()
            for xy in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if xy in seen or no[xy]:continue
                q.append(xy)
                seen.add(xy)
        missing=[a for a in anchors if grid(*a) not in seen]
        if missing and os.getenv('MD_TRACE') and not large:
            with (WORK/(name+'-raster.txt')).open('w') as fp:
                for c in range(n-1,-1,-5):
                    print('%6.1f'%(c*.1-3),''.join('X' if obstacle[a,c] else '#' if no[a,c] else '.' if (a,c) in seen else ' ' for a in range(0,n,5)),file=fp)
                print('      ',''.join(str(int(.1*x-3)%10) if x%10==0 else ' ' for x in range(0,n,5)),file=fp)
                for item in missing:print(item,'blocked' if no[grid(*item)] else 'separate',file=fp)
        return dict(spacing_m=.1,exclusion_radius_m=.7,projected_height_m=[.018,2.1],
                    anchors=anchors,unreachable=missing,connected_grid_points=len(seen))
