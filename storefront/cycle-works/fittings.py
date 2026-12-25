"""Exercise the real snap points and sight lines using appended and imported parts."""
from pathlib import Path
import sys,os,json,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from houses import walls,bays,SIDENAMES
from mathutils.bvhtree import BVHTree

NEED=list(HOUSES)+list(BIKES)+[SHED,'Front-dock','Delivery-trailer','Service-wheel','Truing-jig','Beech-bench','Keeper']
def populate(mode):
    clean()
    if mode=='Blender':
        with bpy.data.libraries.load(str(ROOT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (src,dst):
            dst.collections=['WH | '+k for k in NEED]
        for g in dst.collections:ctx.scene.collection.children.link(g)
    else:
        for code in NEED:
            path=ROOT/build['library'][code]['path']
            assert bpy.ops.import_scene.gltf(filepath=str(path),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    records={o['wh_code']:o for o in ctx.scene.objects if o.get('wh_code')}
    assert set(records)==set(NEED)
    assert all(o.location.length<.00001 for o in records.values())
    return records

def group_tree(root,keep):
    vs=[];fs=[]
    for ob in root.children:
        if ob.type!='MESH' or not keep(ob.get('wh_layer','')):continue
        off=len(vs)
        vs.extend((ob.matrix_world@v.co) for v in ob.data.vertices)
        fs.extend(tuple(off+i for i in t.vertices) for t in ob.data.loop_triangles)
    assert fs
    return BVHTree.FromPolygons(vs,fs,all_triangles=True)
def building_checks(o,damaged=False):
    key=o['wh_code'];h=HOUSES[key]
    shell=group_tree(o,lambda k:not k.startswith(('Room','Roof')) and k not in ('Glazing','Door glass'))
    roof=group_tree(o,lambda k:k.startswith('Roof'))
    flooring=group_tree(o,lambda k:k=='Floor and foundation')
    if damaged:roof=flooring
    pane=group_tree(o,lambda k:k=='Glazing')
    stock=group_tree(o,lambda k:k.startswith('Room'))
    measure=Measured([o])
    whole=measure.tree(0)
    low,top=measure.extents()
    assert min(low)>=-.00002 and top[0]<=h.w and top[1]<=h.d
    def hit(t,p,d,limit):return t.ray_cast(p,d,limit)[0]
    samples=0
    for x in np.arange(.692,h.w-.67,.0553):
        for y in np.arange(.695,h.d-.669,.0551):
            pos=(float(x),float(y),.9)
            q=hit(roof,pos,(0,0,1),9)
            assert q and q.z>h.h-1.1,('Missing cover',key,pos)
            f=hit(flooring,pos,(0,0,-1),.94)
            assert f and .088<f.z<.102,('Floor',key,pos,f)
            samples+=1
    report={};widths=[];thicknesses=[];inside=0;through=0;outside=0
    for s,(x,y,az,L) in enumerate(walls(h)):
        xf=pose(x,y,0,az)
        zray=xf.to_3x3()@Vector((0,1,0))
        for a,w,z0,z1,cols in bays(h,s,L):
            if cols==0:continue
            b=report.setdefault(SIDENAMES[s],{'openings':0,'through':0,'furniture':0,'clear_columns':0})
            b['openings']+=1
            for k in range(cols):
                seen=False
                for t in (.27,.51,.829):
                    p=xf@Vector((a+((k+.5)/cols-.5)*w,-.031,z0+(z1-z0)*t))
                    q=hit(pane,p,zray,.75)
                    r=hit(pane,p+zray*.85,-zray,.68)
                    assert q and r and .00895<(r-q).length<.00905,(key,s,a,p,q,r)
                    thicknesses.append((r-q).length)
                    front=hit(shell,p,zray,.783)
                    if front:
                        outside+=1
                        continue
                    seen=True
                    assert hit(shell,p+zray*.787,(0,0,-1),5),(key,p)
                    through+=1;b['through']+=1
                    reach=(h.w if s%2 else h.d)-1.32
                    # A high side sash looks over the bench. Include downward
                    # viewing angles from the same pane aperture.
                    for slope in (0,.22,.53,.89):
                        Look=zray-Vector((0,0,slope))
                        if hit(shell,q-Look*.26,Look.normalized(),.405*Look.length):continue
                        if hit(stock,q+Look*.135,Look.normalized(),reach*Look.length):
                            b['furniture']+=1;inside+=1
                            break
                b['clear_columns']+=int(seen)
                assert seen,(key,s,a,k,'blind column')
            widths.append(round(w,3))
    assert through>0 and inside>0,(key,report)
    # Use three heights in the public entrance and a strip along the floor.
    clear=0
    for x in np.linspace(h.w/2-.36,h.w/2+.36,9):
        for z in (.145,.847,1.97):
            obstacle=hit(whole,(float(x),-.067,z),(0,1,0),1.64)
            assert not obstacle,('Entry blocked',key,x,z,obstacle)
            clear+=1
    rear=next(b for b in bays(h,2,h.w) if not b[4])
    assert hit(whole,(h.w-rear[0],h.d+.011,.519),(0,-1,0),.82)
    section=[]
    for y in np.linspace(.018,1.384,294):
        p=hit(whole,(h.w/2,y,.211),(0,0,-1),.281)
        assert p and -.001<p.z<.104,(key,y,p)
        section.append(p.z)
    worst=max(abs(b-a) for a,b in zip(section,section[1:]))
    assert worst<.026 and .092<=section[-1]<=.096,(key,worst,section[-1])
    print('SIGHTLINES',key,samples,len(widths),through,outside,inside,flush=True)
    return dict(plot_m=[h.w,h.d],roof_and_floor_sites=samples,sash_openings=len(widths),within_panes=len(thicknesses),
        clear_to_interior=through,trim_or_outside_obstructions=outside,hit_room_furniture=inside,facades=report,
        pane_mm=[round(min(thicknesses)*1000,5),round(max(thicknesses)*1000,5)],
        public_opening_probes=clear,closed_rear_confirmed=True,threshold_samples=len(section),worst_ramp_sample_change_mm=round(worst*1000,5))
def arrangements(masters):
    def group(plan):
        placed=[]
        for p in plan:
            o=masters[p.code].copy()
            o.location=(p.x,p.y,p.z)
            o.rotation_mode='XYZ'
            o.rotation_euler=(0,0,radians(p.yaw))
            ctx.scene.collection.objects.link(o)
            for c in masters[p.code].children:
                child=c.copy()
                child.parent=o
                ctx.scene.collection.objects.link(child)
            placed.append(o)
        ctx.view_layer.update()
        return Measured(placed)
    trials=[]
    for names,turn in [((BELL,BELL,BELL),0),((FOLD,PORTER,RIDGE),90),((RIDGE,SPRINT,FOLD),-90)]:
        plan=dock_plan(0,0,turn,True,names)
        m=group(plan)
        assert not list(conflicts(m,plan)),list(conflicts(m,plan))
        align=[]
        for j,k in enumerate(names):
            w=next(c for c in m.roots[j+2].children if c.get('wh_layer')=='Front wheel')
            s=m.roots[0].matrix_world.inverted()@w.matrix_world.translation
            delta=(s-Vector(((j-1)*.916,0,Fit(BIKES[k]).F))).length
            assert delta<.00001
            align.append(delta)
        trials.append(dict(frames=names,turn=turn,largest_slot_error_mm=max(align)*1000))
    # The correction test plants a tyre through the dock's steel tube.
    folded=dock_plan(0,0,0,False,(None,BELL,None))
    folded=[folded[0],folded[1]._replace(x=.088)]
    assert list(conflicts(group(folded),folded)),'Misaligned front wheel escaped'
    hitch=[rec(BELL),rec('Delivery-trailer',-1.043,0)]
    truck=group(hitch)
    assert list(conflicts(truck,hitch))
    arm=group_tree(truck.roots[1],lambda k:k=='Drawbar')
    axle=group_tree(truck.roots[0],lambda k:k in ('Rear wheel','Chassis','Drive'))
    assert arm.overlap(axle),'Hitch contact missing'
    test=group_tree(truck.roots[0],lambda k:k not in ('Rear wheel','Chassis','Drive'))
    assert not arm.overlap(test)
    bench=[rec('Beech-bench'),rec('Truing-jig',0,0,0,.914),rec('Service-wheel',0,0,0,1.025)]
    fixture=group(bench)
    table=fixture.tree(0).ray_cast((0.,0.,1.01),(0,0,-1),.23)[0]
    assert abs(table.z-.914)<.0001
    wheel=next(o for o in fixture.roots[-1].children if o.get('wh_layer')=='Wheel')
    assert (wheel.matrix_world.translation-Vector((0,0,1.375))).length<.00001
    assert fixture.tree(1).overlap(fixture.tree(2)) and not fixture.tree(0).overlap(fixture.tree(2))
    turn=group([rec(WORKS,6,0,90)])
    lo,hi=turn.extents()
    assert min(lo) >= -.00001 and hi[0]<=6 and hi[1]<=9
    return dict(dock=trials,negative='Rejected a wheel shifted into the support.',drawbar_contact=True,
          truing_axle_m=1.375,bench_contact_m=table.z,rotated_plot_bounds_m=[lo,hi])
def main():
    output={}
    for mode in ('Blender','GLB'):
        masters=populate(mode)
        try:building_checks(masters[WORKS],True)
        except AssertionError as e:
            assert e.args[0][0]=='Missing cover',str(e)
        else:raise AssertionError('Empty roof escaped')
        output[mode]=dict(buildings={k:building_checks(masters[k]) for k in HOUSES},snap=arrangements(masters),negative='Rejected missing roof.')
    (CHECK/'Assembly-and-glazing.json').write_text(json.dumps(output,indent=2)+'\n')
    print('Entrances, roof coverage, glass, interiors and snap recipes passed.')
if __name__=='__main__':main()

