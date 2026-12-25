"""Blender builder acceptance. No profile installation is needed for this pass."""
from pathlib import Path
import sys,os,itertools,importlib.util
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
from survey import tiles
src=KIT/'Add-on'/'lakeside_life.py'
spec=importlib.util.spec_from_file_location('ll_qa',src)
mod=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=mod
sys.dont_write_bytecode=True
spec.loader.exec_module(mod)
index=get('Build')
report=dict(blender=bpy.app.version_string)
library=path(LIBRARY,'blend')

def fresh():
    clean()
    wm=ctx.window_manager
    wm.ll_library=str(library)
    return wm

def verify_inputs():
    assert len(mod.MODULES)==len(PARTS)==400
    assert len(mod.ROOMS)==21 and len(mod.SMALL)==10
    invalid=['','0','LL1-', 'LL1-R','R0G0','LL1-R4','LL1-G00','LL1-!0R0',
        'LL1-T0V2R3P1','LL1-R0-B0-G0-I1','LL1-G1-P0M0','LL1-P2-',
        'LL1-X1','LL1-I0;Q1','LL1-R0--G0','LL1--G0']
    for key in invalid:
        try:mod.parse_layout(key)
        except ValueError:pass
        else:raise AssertionError(key)
    assert mod.parse_layout('  ll1-g2  ')==[[('G',2)]]
    for k,v in LAYOUTS.items():
        assert list(steps_for(k))==mod.location_steps('town',v)
    try:mod.location_steps('town',PRIMARY,omit_west=True)
    except ValueError:pass
    else:raise AssertionError('Should require a single block')
    report.update(rejected_codes=invalid,blocked_invalid_join=True,parsed_primary=PRIMARY,parsed_alternate=SECOND)

def test_edges():
    samples=[c+str(t) for c in SHORT.values() for t in range(4)]
    roads={k:PARTS[k].lot for k in SURF}
    tested=0
    def occupied(rows):
        cells={}
        for p in rows:
            if p.code not in roads:continue
            w,h=roads[p.code]
            a=round(p.yaw/90)%4
            u=round(p.x)-(0,h,w,0)[a]
            v=round(p.y)-(0,0,h,w)[a]
            if a%2:w,h=h,w
            assert not u%3 and not v%3
            for x in range(u//3,(u+w)//3):
                for y in range(v//3,(v+h)//3):
                    assert (x,y) not in cells
                    cells[x,y]=p.code
        return cells
    for a in samples:
        plan=mod.location_steps('town','LL1-'+a)
        assert len(occupied(plan))==225
        assert len(plan)-len(mod.location_steps('town','LL1-'+a,omit_west=True))==13
        # Actual bounds constrain the entire plot, including foliage and traffic.
        # Adjacent lanes are separated by the road centreline at -6 or 33.
        for n,x,y,d,z,plot,zone in plan:
            if n in roads:continue
            meta=index['library'][n]
            ang=math.radians(d)
            for u,v in itertools.product(*zip(meta['minimum'][:2],meta['maximum'][:2])):
                xx=x+u*math.cos(ang)-v*math.sin(ang)
                yy=y+u*math.sin(ang)+v*math.cos(ang)
                low,high=(-6,33) if zone=='Traffic' else (-3,30)
                assert low<=xx<=high and low<=yy<=high,(n,xx,yy)
    for axis in (0,1):
        wanted={(i,j) for i in range(-3,25 if not axis else 12) for j in range(-3,25 if axis else 12)}
        for a,b in itertools.product(samples,repeat=2):
            key='LL1-'+a+('-' if axis else '')+b
            cells=occupied(mod.location_steps('town',key))
            assert set(cells)==wanted,key
            assert len([v for v in cells.values() if v in (ROAD,CROSS)])==178
            for loc,k in cells.items():
                if loc[axis] in (10,11):assert k in (ROAD,CROSS)
            tested+=1
    report['surface_pairings']=dict(orientations=len(samples),adjacencies=tested,cells_per_pair=420,road_cells_per_pair=178,
        axes=2,automatic_shared_road=True,isolated_west_road_omissions=13)
    print('Checked',tested,'adjacent district pairs',flush=True)

def test_search():
    wm=fresh()
    assert len(mod.prototypes(library,set(PARTS)))==400
    traced=[]
    for i,(name,title,desc) in enumerate(mod.MODULES):
        assert name in PARTS
        wm.ll_turn=str(i%4)
        pos=(i%18*13.+.157,i//18*9.-.406,.252)
        ctx.scene.cursor.location=pos
        assert bpy.ops.mesh.ll_part(part=name)=={'FINISHED'}
        obj=ctx.active_object
        assert obj['ll_code']==name and obj.select_get() and not obj.parent
        assert np.max(np.abs(np.array(obj.matrix_world)-np.array(pose(*pos,radians(i%4*90)))))<.00003
        row=index['library'][name]
        assert sorted(o['ll_layer'] for o in obj.children)==row['layers']
        assert sum(len(o.data.loop_triangles) for o in obj.children)==row['triangles']
        traced.append(name)
        if not (i+1)%50:print('Part operator',i+1,flush=True)
    person=PEOPLE[0]
    a=next(o for o in ctx.scene.objects if o.get('ll_code')==person)
    assert bpy.ops.mesh.ll_part(part=person)=={'FINISHED'}
    b=ctx.active_object
    wm.ll_own=True
    assert bpy.ops.mesh.ll_part(part=person)=={'FINISHED'}
    c=ctx.active_object
    meshes=lambda o:{p.data for p in o.children}
    assert meshes(a)==meshes(b) and not meshes(a)&meshes(c)
    assert all(len(o.vertex_groups)==8 for o in c.children if 'hand' in o['ll_layer'])
    report.update(placed_parts=traced,independent_mesh=True,shared_default=True)

def check_anchor(parent,rows,angle,name,point):
    obs=sorted(parent.children,key=lambda obj:obj['ll_id'])
    assert len(obs)==len(rows)
    assert parent.select_get() and (parent.location-Vector(point)).length<.00005
    dmax=0
    for r,ob in zip(rows,obs):
        assert r.code==ob['ll_code'] and r.zone==ob['ll_zone']
        mat=pose(*point,radians(angle))@pose(r.x,r.y,r.z,radians(r.yaw))
        dmax=max(dmax,float(abs(np.array(mat)-np.array(ob.matrix_world)).max()))
    assert dmax<.00006,(name,dmax)
    measured=Measured(obs)
    return obs,measured,dict(placements=len(obs),triangles=measured.count,pose_error_m=dmax)

def small_assemblies():
    wm=fresh()
    data={}
    mod.prototypes(library,set(PARTS))
    for mode,keys in (('rooms',mod.ROOMS),('sets',mod.SMALL)):
        for i,(code,title,note) in enumerate(keys):
            angle=90*(i%4)
            wm.ll_turn=str(i%4)
            origin=((i%5)*36.,(i//5)*36.+(219 if mode=='sets' else 0),0)
            if code=='H':origin=(220.,234.,0.)
            ctx.scene.cursor.location=origin
            if mode=='rooms':
                wm.ll_room=code
                assert bpy.ops.mesh.ll_room()=={'FINISHED'}
            else:
                wm.ll_scene=code
                assert bpy.ops.mesh.ll_scene()=={'FINISHED'}
            steps=mod.location_steps(mode,code)
            obs,m,stats=check_anchor(ctx.active_object,steps,angle,title,origin)
            case=m.inspect()
            if mode=='rooms':
                assert all(key in HOUSE_IDS for key,z in case['foot_offsets']), (code,case['foot_offsets'])
                assert len(case['foot_offsets'])==1,(code,case['foot_offsets'])
            else:
                assert not case['foot_offsets']
                key=HARBOUR if code=='H' else next(k for k in SETS if SHORT[k]==code)
                assert stats['triangles']==index[key]['placed_triangles']
            assert not case['intersections'],(code,case['intersections'])
            assert not case['zero_area_faces']
            data[mode+' / '+code]=stats
            print('Checked',mode,code,stats['placements'],flush=True)
    report['smaller_presets']=data

def test_towns():
    data={}
    for name,people,traffic,edge in ((PRIMARY,True,True,False),(SECOND,True,True,False),
            ('LL1-T1T2T3',False,False,False),('LL1-P2-I3-R1',False,True,False),
            ('LL1-V1M3-P3B0-T2F3',True,False,False),('LL1-G2',True,True,True)):
        wm=fresh()
        wm.ll_code=name
        wm.ll_people=people
        wm.ll_cars=traffic
        wm.ll_west=edge
        wm.ll_turn='2'
        assert bpy.ops.mesh.ll_town()=={'FINISHED'}
        steps=mod.location_steps('town',name,people,traffic,edge)
        obs,m,stats=check_anchor(ctx.active_object,steps,0,name,(0,0,0))
        if not people:assert not any(r.code in PEOPLE for r in steps)
        if not traffic:assert not any(r.zone=='Traffic' for r in steps)
        if name in LAYOUTS.values():
            k=next(k for k,v in LAYOUTS.items() if v==name)
            assert m.count==index[k]['placed_triangles'] and m.unique==index[k]['stored_triangles']
        plan=[Row(*r[:5]) for r in steps]
        proof=m.inspect()
        assert not proof['zero_area_faces'] and not proof['intersections'] and not proof['foot_offsets'],(name,proof['intersections'],proof['foot_offsets'])
        if not edge:stats['grid']=tiles(name,plan,m)[0]
        stats.update(figures=sum(r.code in PEOPLE for r in steps),traffic=sum(r.zone=='Traffic' for r in steps),
                     omit_west=edge,triangles_stored=m.unique,overlaps=0)
        print('Builder',name,stats['placements'],stats['triangles'],flush=True)
        data[name]=stats
        del obs,m
    report['towns']=data

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    mod.register()
    try:
        verify_inputs()
        for name,fn in (('Edges',test_edges),('Search',test_search),('Small',small_assemblies),('Towns',test_towns)):
            if not args or name in args:fn()
        if not args:dump(report,'Builder-tests')
        else:(WORK/('Test-'+'-'.join(args)+'.json')).write_text(json.dumps(report,indent=1))
    finally:mod.unregister()
