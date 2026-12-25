"""Check actual door clearance, view depth and indoor stall swaps on the supplied geometry."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
from architecture import SIDES
def module(code):
    clean()
    with bpy.data.libraries.load(str(KIT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (s,d):
        d.collections=['MD | '+code]
    ctx.scene.collection.children.link(d.collections[0])
    ctx.view_layer.update()
    return next(o for o in ctx.scene.objects if o.get('md_code')==code)
def intervals(points,step):
    if not points:return []
    groups=[[points[0]]]
    for x in points[1:]:
        if x-groups[-1][-1]>step*1.1:groups.append([])
        groups[-1].append(x)
    return sorted([[round(g[0],4),round(g[-1],4),round(g[-1]-g[0],4)] for g in groups],key=lambda t:-t[-1])
def inspect_shop(code,door):
    root=module(code)
    solids=Measured([root])
    tree=solids.tree(0)
    labels=[]
    for ob in root.children:
        if ob.type=='MESH':
            labels.extend(ob.data.materials[t.material_index].name[5:] for t in ob.data.loop_triangles)
    assert len(labels)==solids.count
    step=.01
    free=[]
    for i in range(-105,106):
        x=door+i*step
        if all(tree.ray_cast((x,-.04,.137+j*.05),(0,1,0),1.54)[0] is None for j in range(39)):
            free.append(x)
    widths=intervals(free,step)
    floors=[]
    if widths:
        centre=(widths[0][0]+widths[0][1])*.5
        for i in range(1,15):
            x=centre+.0019
            hit=tree.ray_cast((x,.1*i,.31),(0,0,-1),.35)[0]
            floors.append(round(hit.z,5) if hit else None)
    views={}
    for k,(ox,oy,a) in enumerate(SIDES):
        rot=pose(ox,oy,0,a)
        normal=rot.to_3x3()@Vector((0,1,0))
        samples=[]
        for i in range(61):
            x=.611+i*.079
            for j in range(19):
                p=rot@Vector((x,-.05,.779+.083*j))
                v,n,t,d=tree.ray_cast(p,normal,1)
                if v is None or labels[t] not in ('Pane','Clear'):continue
                origin=v+.039*normal
                r,_,_,dist=tree.ray_cast(origin,normal,6)
                if r is not None:samples.append(dist+.039)
        views[('south','east','north','west')[k]]=dict(through_pane_probes=len(samples),
            depth_gt_1m=sum(x>1. for x in samples),max_inside_m=round(max(samples,default=0.),3))
    # Place a real figure at the example in the guide and check the fit.
    location={CIDER:2.92,DAIRY:1.69,BLOOM:3.06,OVEN:4.64,HONEY:3.06,TEA:3.074,POTS:1.74,COFFEE:4.536,FISH:3.}[code]
    y=2.40 if code==BLOOM else 1.956 if code in DOORS else 1.20
    with bpy.data.libraries.load(str(KIT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (s,d):
        d.collections=['MD | '+worker for worker in PEOPLE]
    actors={}
    for group in d.collections:
        ctx.scene.collection.children.link(group)
        actor=next(ob for ob in group.objects if ob.get('md_code') in PEOPLE)
        actors[actor['md_code']]=actor
    assert set(actors)==set(PEOPLE)
    ctx.view_layer.update()
    all_actors=Measured(list(actors.values()))
    footprints={}
    for i,worker in enumerate(actors):
        shapes=all_actors.parts[i]
        vertices=[]
        triangles=[]
        offset=0
        for v,t in shapes:
            vertices.append(v);triangles.append(t+offset)
            offset+=len(v)
        footprints[worker]=(np.concatenate(vertices),np.concatenate(triangles).tolist())
    fits={}
    house_layers=[c['md_layer'] for c in root.children if c.type=='MESH' for _ in c.data.loop_triangles]
    candidates=[(location,y)]+[(round(location+dx,3),round(v,3)) for v in (1.365,1.718,1.961,2.214,2.501,2.767,3.07)
             for dx in (0,.144,-.119,.243,-.231,.412,-.411,.662,-.681)]
    for px,py in candidates:
        checks={}
        for worker in (ELI,MARA,THEO,NOOR,ROSA,ADA,VIO,TOM):
            pts,tri=footprints[worker]
            actor_tree=BVHTree.FromPolygons((pts+np.array([px,py,.105])).tolist(),tri,all_triangles=True)
            joins=actor_tree.overlap(tree)
            at_floor=[(i,j) for i,j in joins if house_layers[j]=='Foundation']
            if not at_floor or len(at_floor)!=len(joins):break
            checks[worker]=dict(sole_to_floor_pairs=len(at_floor),other_intersections=len(joins)-len(at_floor))
        if len(checks)==len(PEOPLE):
            fits=checks
            location,y=px,py
            break
    assert len(fits)==len(PEOPLE),(code,'No shared floor position found')
    r=dict(entrance_intervals_m=widths,threshold_and_floor_samples_m=floors,window_views=views,example_position=[location,y,.105],figure_tests=fits)
    print(code,r,flush=True)
    assert widths and widths[0][2]>=.61 and all(z is not None and .06<=z<=.125 for z in floors)
    assert sum(v['depth_gt_1m']>0 for v in views.values())>=3
    return r
def pitches():
    hall_root=module(HALL)
    data=Measured([hall_root])
    enclosure=data.tree(0)
    results=[]
    for key in PRESETS:
        options={**standard(key),'width':2.53,'count':4,'stocked':1.,'reach':1.,'weigh':True}
        seller=generate(options,ctx.scene.collection,Vector((0,0,0)))
        tests=[]
        for plan in indoors(rec(HALL)):
            seller.location=(plan.x,plan.y,0.)
            seller.rotation_euler.z=radians(plan.yaw)
            ctx.view_layer.update()
            t=Measured([seller])
            tests.append(len(enclosure.overlap(t.tree(0))))
        print(key,tests,flush=True)
        results.append(dict(preset=key,span_m=options['width'],intersections_by_pitch=tests))
        assert not any(tests)
    return results

rooms={key:inspect_shop(key,x) for key,x in GATES.items()}
swaps=pitches()
report=dict(rooms=rooms,indoor_stands=swaps,
    method='Open-entrance probes every 10 mm across the door and 50 mm high, at Z 0.137 to 2.037 m, from Y -0.04 to 1.50 m. Floor heights at 0.10 m intervals through this route. Horizontal window rays include only a transparent first pane with a later surface. Twelve maximum-stock 2.53 m stand variants checked against the actual empty hall in each of its eight pitches.')
(CHECK/'Rooms-and-pitches.json').write_text(json.dumps(report,indent=2))
print('Passed all shop and stall placement tests.',flush=True)
