"""Inspect finger silhouettes, manifold topology and prop contacts on the miniature cast."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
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

def run():
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    final='final' in args
    out=CHECK/'Details' if final else WORK/'hands'
    out.mkdir(exist_ok=True)
    frames=[('offer',(.213,-.54,1.119),(-1.35,-1.974,1.012),.411),
            ('offer-side',(.219,-.546,1.138),(2.676,-1.234,.461),.4),
            ('receive',(-.23,-.471,1.035),(-1.101,-2.232,2.781),.409),
            ('basket',(.441,-.102,.748),(1.454,-1.717,.597),.529),
            ('towel',(-.244,-.278,.791),(-1.242,-1.195,.561),.521),
            ('flowers',(-.028,-.384,1.104),(.848,-2.968,1.415),.872),
            ('flowers-side',(.01,-.363,.944),(-2.024,-2.487,.054),.627),
            ('carry',(.0,-.369,.967),(.063,-3.379,1.017),1.037),
            ('grip',(.256,-.386,.924),(1.807,-1.254,-.862),.475)]
    targets={'offer':0,'offer-side':0,'towel':0,'receive':1,'basket':1,'flowers':2,'flowers-side':2,'carry':3,'grip':3}
    frames.extend([('comb',(0,-.428,1.033),(.562,-2.154,.316),1.088),
       ('pail',(.467,-.178,.721),(.747,-1.596,.388),.942),
       ('hello',(-.494,-.23,1.486),(-.477,-2.318,.559),.47),
       ('tray',(-.171,-.498,1.084),(-1.824,-1.74,-.411),.889),
       ('brush',(.048,-.446,1.163),(.204,-2.714,.7),.769)])
    targets.update(comb=4,pail=5,hello=5,tray=6,brush=7)
    stats={}
    connectivity={}
    for i,code in enumerate(PEOPLE):
        clean()
        if final:
            with bpy.data.libraries.load(str(KIT/'Scenes'/'Modules.blend'),link=False) as (src,dst):
                dst.collections=['MD | '+code]
            ctx.scene.collection.children.link(dst.collections[0])
            ctx.view_layer.update()
            root=next(o for o in ctx.scene.objects if o.get('md_code'))
        else:
            root=create([rec(code)])[0]
        children={o['md_layer']:o for o in root.children}
        connectivity[code]=connected(root)
        assert connectivity[code]['single_contact_network'],connectivity
        for hand in ('Left hand','Right hand'):
            key=code+' | '+hand
            stats[key]=check_hand(children[hand],children['Carried goods'])
            stats[key].update(in_hand(children[hand],children))
            stats[key]['held_contact_expected']=not (code in (THEO,ELI) and hand=='Right hand')
            assert bool(stats[key]['contact_zones'])==stats[key]['held_contact_expected']
            assert max(stats[key]['estimated_contact_depth_mm'].values(),default=0.)<2.5
            assert not any(material=='Chive' for material in stats[key]['intersection_at_materials'])
        studio((.0,-.28,.991),(0,-3,1),1.576,paper='WarmPaper',lightsize=3.612)
        for label,aim,vec,span in frames:
            if targets[label]!=i or (args and not final and label not in args) or 'stats' in args:
                continue
            camera(aim,vec,span,1160 if final else 650,862 if final else 486)
            render(label,22 if final else 7,out)
        if code==THEO and 'stats' not in args and (not args or final or 'diagram' in args):
            # This is a guide diagram only. Work on a copy and leave the asset unmodified.
            model=children['Right hand']
            model.data=model.data.copy()
            for label,ob in children.items():
                if ob!=model:ob.hide_render=True
            key={'Thumb':'Delft','Index':'Poppy','Middle':'Maize','Ring':'Jade','Little':'Berry','Palm':'Oat','Forearm':'Linen'}
            original=model.data
            for color in key.values():
                original.materials.append(pigment(color))
            for p in original.polygons:
                p.material_index=2+list(key.keys()).index(zone(original,p.index))
            camera((-.233,-.468,1.035),(-.172,-1.201,3.128),.357,1170 if final else 690,837 if final else 494)
            render('diagram',24 if final else 7,out)
    clean()
    if final:
        bpy.ops.wm.open_mainfile(filepath=str(KIT/'Scenes'/'First-Sale.blend'),load_ui=False,use_scripts=False)
        offset=.243
    else:
        create(exchange(0,.243))
        studio((0,0,1),(0,-3,1),3.689,paper='WarmPaper')
        offset=.243
    ctx.view_layer.update()
    a=next(o for o in ctx.scene.objects if o.get('md_code')==ADA)
    t=next(o for o in ctx.scene.objects if o.get('md_code')==THEO)
    offer=next(o for o in a.children if o.get('md_layer')=='Left hand')
    receive=next(o for o in t.children if o.get('md_layer')=='Right hand')
    pts,_,bvh=details(offer)
    _,_,other=details(receive)
    gap=min(other.find_nearest(p)[3] for p in pts)
    print('Space between hands (mm)',round(gap*1000,2),len(bvh.overlap(other)),'intersections')
    if 'stats' not in args and (not args or final or 'both' in args):
        camera((.006,-1.313+offset,1.099),(-.412,-1.895,1.327),.767,1512 if final else 920,932 if final else 601)
        render('handoff',24 if final else 9,out)
        camera((.009,-1.31+offset,1.287),(.274,-3.42,1.068),2.238,1632 if final else 920,1024 if final else 601)
        render('story',24 if final else 9,out)
    if final:
        assert all(d['closed'] and d['signed_volume_ml']>0 and d['euler_characteristic']==2 and not d['self_crossing_pairs'] for d in stats.values())
        assert not bvh.overlap(other)
        (CHECK/'Hands.json').write_text(json.dumps(dict(geometry=stats,handoff_gap_mm=round(gap*1000,2),crossing_pairs=len(bvh.overlap(other)),
            figures=connectivity,notes='Distance is the minimum sampled offering-hand vertex to receiving surface. Depth estimates use hand vertices inside individual prop solids with three ray-parity votes. Shells touch or intersect within a figure. These are static assemblies, not a single welded print.'),indent=2))

if __name__=='__main__':run()
