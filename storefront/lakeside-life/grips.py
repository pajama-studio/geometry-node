"""Inspect finger silhouettes, manifold topology and prop contacts on the miniature cast."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
from hands import zone,FINGERS

def connected(root):
    ps=[]
    fs=[]
    for obj in root.children:
        me=obj.data
        off=len(ps)
        ps += [obj.matrix_world@v.co for v in me.vertices]
        fs += [[off+i for i in t.vertices] for t in me.loop_triangles]
    parents=list(range(len(ps)))
    def find(i):
        if parents[i]!=i:parents[i]=find(parents[i])
        return parents[i]
    def join(a,b):
        i,j=find(a),find(b)
        if i!=j:parents[i]=j
    for a,b,c in fs:join(a,b); join(c,b)
    geo=BVHTree.FromPolygons(ps,fs,all_triangles=True)
    before=len({find(v) for v in parents})
    for i,j in geo.overlap(geo):
        if i<j:join(fs[i][0],fs[j][0])
    groups=defaultdict(list)
    for i,f in enumerate(fs): groups[find(f[0])].append(i)
    return dict(shells=before,connected_groups=len(groups),single_contact_network=len(groups)==1)

def in_hand(o,children):
    vs,t,hands=details(o)
    counts={}
    for label in ('Work clothes','Portrait','Sleeves'):
        counts[label]=len(hands.overlap(details(children[label])[2]))
    assert counts['Sleeves']>0 and not counts['Work clothes'] and not counts['Portrait'],counts
    expected=set(('Palm','Forearm',*FINGERS,'Nails'))
    assert set(o.vertex_groups.keys())==expected
    assignments=defaultdict(set)
    for v in o.data.vertices:
        for g in v.groups:
            if g.weight>.5:
                assignments[o.vertex_groups[g.group].name].add(v.index)
    nails=Counter()
    for p in o.data.polygons:
        label=zone(o.data,p.index)
        assert set(p.vertices).issubset(assignments[label])
        if p.material_index==1:
            assert set(p.vertices).issubset(assignments['Nails'])
            nails[label]+=1
    assert all(nails[k]==16 for k in FINGERS)
    return dict(sleeve_join_pairs=counts['Sleeves'],unwanted_outfit_intersections=counts['Work clothes']+counts['Portrait'],
                nail_patches=len(nails),vertex_group_counts={k:len(assignments[k]) for k in sorted(expected)})


def details(o):
    m=o.data
    xyz=[o.matrix_world@v.co for v in m.vertices]
    triangles=[list(t.vertices) for t in m.loop_triangles]
    return xyz,triangles,BVHTree.FromPolygons(xyz,triangles,all_triangles=True)
def check_hand(o,held,report=True):
    vs,tris,bvh=details(o)
    overlaps=[(a,b) for a,b in bvh.overlap(bvh) if a<b and not set(tris[a]).intersection(tris[b])]
    me=o.data
    b=bmesh.new()
    b.from_mesh(me)
    manifold=all(e.is_manifold and e.is_contiguous for e in b.edges)
    vol=b.calc_volume(signed=True)
    chi=len(b.verts)-len(b.edges)+len(b.faces)
    b.free()
    v2,t2,other=details(held)
    contacts=bvh.overlap(other)
    names=[m.name[5:] for m in held.data.materials]
    mats=[names[t.material_index] for t in held.data.loop_triangles]
    count=Counter(mats[k] for i,k in contacts)
    # Measure only the solids that the grip actually contacts. A surrounding
    # hollow paper cone can give a false sign if tested by nearest normal alone.
    groups=defaultdict(list)
    parent=list(range(len(v2)))
    def root(v):
        while v!=parent[v]:
            parent[v]=parent[parent[v]]
            v=parent[v]
        return v
    for f in t2:
        for vertex in f[1:]:parent[root(vertex)]=root(f[0])
    for i,tri in enumerate(t2):groups[root(tri[0])].append(i)
    active={root(t2[k][0]) for u,k in contacts}
    inside=defaultdict(list)
    vertices=np.asarray([list(p) for p in vs])
    rays=[Vector(q).normalized() for q in ((.3083,.5291,.4267),(-.911,-.227,.619),(.423,.173,-.728))]
    def odd_hits(v,ray,temp):
        p=v.copy()
        hits=0
        for _ in range(32):
            a,_,_,_=temp.ray_cast(p,ray,2)
            if a is None:break
            hits+=1
            p=a+ray*.000004
        return hits%2
    for group in active:
        triangles=[t2[t] for t in groups[group]]
        temp=BVHTree.FromPolygons(v2,triangles,all_triangles=True)
        box=np.asarray([list(v2[v]) for t in triangles for v in t])
        candidates=np.nonzero(np.all((vertices>=box.min(0))&(vertices<=box.max(0)),axis=1))[0]
        for i in candidates:
            v=vs[i]
            if sum(odd_hits(v,d,temp) for d in rays)>=2:
                distance=temp.find_nearest(v)[3]
                inside[mats[groups[group][0]]].append(distance)
    lengths=[other.find_nearest(v)[3] for v in vs]
    depth={m:round(1000*max(vals),2) for m,vals in inside.items() if vals}
    deltas=[((vs[tris[a][0]]+vs[tris[b][0]])/2) for a,b in overlaps]
    zones=defaultdict(list)
    for t,u in contacts:
        poly=me.loop_triangles[t].polygon_index
        tag=zone(me,poly).lower()
        zones[tag].append(mats[u])
    result=dict(closed=manifold,euler_characteristic=chi,signed_volume_ml=round(vol*1e6,2),triangles=len(tris),
                self_crossing_pairs=len(overlaps),intersection_at_materials=dict(count),nearest_prop_surface_mm=round(min(lengths)*1000,3) if contacts else None,
                estimated_contact_depth_mm=depth,contact_zones={k:sorted(set(v)) for k,v in zones.items()})
    if report:
        print(o.name, 'closed',manifold,'vol',round(vol*1e6),'self',len(overlaps),
            'contacts',list(zones),'depth',depth,'minD',round(1000*min(lengths),2),flush=True)
        if len(deltas):
            print('  self centres',np.mean([list(v) for v in deltas],0).round(4),flush=True)
    return result


def review(roots,report=True):
    data={}
    for ob in roots:
        k=ob['ll_code']
        if k not in NAMES:continue
        groups={c['ll_layer']:c for c in ob.children}
        assert len(groups)==6,(k,list(groups))
        row=connected(ob)
        row['hands']={}
        for side in ('Left hand','Right hand'):
            hand=groups[side]
            r=check_hand(hand,groups['Carried goods'],False)
            try:r.update(in_hand(hand,groups))
            except AssertionError as exc:
                print(k,side,'outfit issue',repr(exc))
                r['outfit_error']=str(exc)
            row['hands'][side]=r
        data[k]=row
        if report:
            print(k,row['connected_groups'],' '.join(side[0]+' '+str(r['self_crossing_pairs'])+' '+str(r['estimated_contact_depth_mm'])+' '+','.join(r['contact_zones']) for side,r in row['hands'].items()),flush=True)
    return data
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    clean()
    roots=create([rec(k,0,0) for k in NAMES if not args or k in args])
    data=review(roots)
    (WORK/'hands.json').write_text(json.dumps(data,indent=2))

def certify_people(roots,report=False):
    rows=review(roots,report)
    assert set(rows)==set(NAMES)
    for name,row in rows.items():
        assert row['single_contact_network'],(name,row)
        for side,q in row['hands'].items():
            assert q['signed_volume_ml']>0 and q['closed'] and q['euler_characteristic']==2
            assert q['self_crossing_pairs']==0
            assert not q.get('outfit_error') and q['nail_patches']==5 and q['sleeve_join_pairs']>0
            assert max(q['estimated_contact_depth_mm'].values(),default=0)<2.5
            k=POSES[NAMES.index(name)][0 if side.startswith('R') else 1][-1]
            if k in ('tray','crate'):assert 'palm' in q['contact_zones'],name
            if k=='basket':assert {'thumb','index','middle','ring'}<=set(q['contact_zones']),(name,q)
            if k in ('wave','cloth','paper'):assert not q['contact_zones']
    return rows
