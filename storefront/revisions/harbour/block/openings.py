import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from houses_test import *
def scan(name,glb=False):
    if glb:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(GLB/(name+'.glb')))
    else:
        bpy.ops.wm.open_mainfile(filepath=str(D/(name+'.blend')))
    ctx.view_layer.update()
    groups={o.name.split(' / ')[-1]:o for o in ctx.scene.objects if o.type=='MESH' and o.parent}
    opaque=trees([o for k,o in groups.items() if 'glass' not in k.lower()])
    panel=trees([o for k,o in groups.items() if 'glass' in k.lower()])
    idx=HOUSES.index(name)
    floors=['Ground room']+(['Upper room'] if idx in (1,2,5,7) else [])
    hits={}
    for k in floors:
        vv,ff=data(groups[k],{})
        h=.205 if k=='Ground room' else 3.532
        assert len(vv)>700 and vv[:,2].max()>h+.72
        tree=trees([groups[k]])
        if k=='Upper room':
            # Clear upper stairwell at waist level, continuous landing and planks.
            assert tree.ray_cast((4.91,3.4,3.778),(0,0,-1),.56)[0] is None
            assert tree.ray_cast((4.91,4.791,3.778),(0,0,-1),.56)[0]
        hits[k]=len(ff)
    # Reference panes per floor, each viewed straight through the glass.
    targets=[(3.49+.34 if idx==5 else 1.693+.34,1.844)] if idx in (5,7) else (
             [(1.226,1.913)] if idx in (1,2) else ([(3.22,2.694)] if idx==6 else [(2.846,2.234)]))
    if len(floors)==2:
        targets.extend([(x,4.799) for x in ((1.074,2.66,4.246) if idx!=7 else (1.53,3.79))])
    targets=[(.34+x,z) for x,z in targets]
    results=[]
    for x,z in targets:
        depths=[]
        for dx in [i*.043 for i in range(-6,7)]:
            for dz in [i*.057 for i in range(-3,4)]:
                p=(x+.0143+dx,-.91,z+dz)
                g=panel.ray_cast(p,(0,1,0),1.4)[0]
                a=opaque.ray_cast(p,(0,1,0),7)[0]
                if g:depths.append(min(5.32,a.y-g.y) if a else 5.32)
        n=sum(d>.82 for d in depths)
        assert n>0,(name,x,z,len(depths),max(depths) if depths else 0)
        results.append(dict(x=x,z=z,clear_rays=n,max_depth_m=round(max(depths),3)))
    if idx==5:
        interior=trees([groups['Upper room']])
        for j,(x,z) in enumerate(targets[1:]):
            evidence=[]
            # Through one pane in the actual three-window camera direction.
            d=Vector((8,15,-2.289)).normalized()
            for u in range(-20,21):
                for v in range(-29,30):
                    p=Vector((x+u*.021,.25,4.85+v*.027))-d*.33
                    a=opaque.ray_cast(p,d,7)[0]
                    b=interior.ray_cast(p,d,7)[0]
                    g=panel.ray_cast(p,d,.56)[0]
                    if a and b and g and (a-b).length<.002 and (a-g).length>.29:evidence.append((a-g).length)
            results[j+1]['visible_upper_furnishing_hits']=len(evidence)
            assert evidence,(name,j)
    return dict(room_triangles=hits,through_panes=results)
reports={}
for name in HOUSES[1:]:
    a=scan(name)
    b=scan(name,True)
    print(name,a,b,flush=True)
    assert a['room_triangles']==b['room_triangles']
    reports[name]=dict(blend=a,glb=b)
(D/'window-report.json').write_text(json.dumps(reports,indent=2))
print("WINDOWS OK",flush=True)

