"""Exercise every search result, orthogonal road pairing and the guide's town codes."""
from pathlib import Path
import sys,os,itertools,importlib.util
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *

src=KIT/'Add-on'/'market_day.py'
spec=importlib.util.spec_from_file_location('kit_planner',src)
mod=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=mod
spec.loader.exec_module(mod)
lib=KIT/'Scenes'/'Modules.blend'
summary={'blender':bpy.app.version_string}

def fresh():
    clean()
    ctx.window_manager.market_day_library=str(lib)

def search_tests():
    fresh()
    inventory=json.loads((CHECK/'Build.json').read_text())['library']
    assert {a:b for b,keys in mod.CATALOGUE.items() for a in keys}=={k:r['group'] for k,r in inventory.items()}
    assert len(mod.PART_OPTIONS)==len(PARTS)==256
    samples=[]
    # Test actual single placements, including nonzero cursor and quarter turns.
    for i,(key,title,desc) in enumerate(mod.PART_OPTIONS):
        a=i%4
        point=(i%16*20.+.173,i//16*20.-.539,.357)
        ctx.scene.cursor.location=point
        assert bpy.ops.mesh.market_day_part(part=key,turns=str(a))=={'FINISHED'}
        root=ctx.active_object
        assert root.get('md_code')==key and not root.parent and root.select_get()
        assert np.max(np.abs(np.array(root.matrix_world)-np.array(pose(*point,radians(a*90)))))<.00003
        row=inventory[key]
        assert sorted(o['md_layer'] for o in root.children)==row['layers']
        assert sum(len(o.data.loop_triangles) for o in root.children)==row['triangles']
        samples.append(dict(key=key,angle=90*a,verified_layers=len(root.children)))
        if not (i+1)%32:print('Search results placed',i+1,flush=True)
    key='Rosa-Apiarist'
    a=next(o for o in ctx.scene.objects if o.get('md_code')==key)
    assert bpy.ops.mesh.market_day_part(part=key)=={'FINISHED'}
    b=ctx.active_object
    assert bpy.ops.mesh.market_day_part(part=key,separate=True)=={'FINISHED'}
    c=ctx.active_object
    meshes=lambda o:{ch.data for ch in o.children}
    assert meshes(a)==meshes(b) and not meshes(b)&meshes(c)
    assert all(len(ch.vertex_groups)==8 for ch in c.children if 'hand' in ch['md_layer'])
    summary['search']=dict(choices=samples,same_mesh_by_default=True,independent_copy_passed=True)

def edge_tests():
    # Check all possible pairs of oriented blocks along both axes using each
    # ground component's real transform from the supplied CSV placements.
    def ground(k,r,dx=0,dy=0):
        cells={}
        for key,x,y,z,a in mod.read_district(lib,mod.LETTERS[k],r):
            if key not in mod.TILE_LOTS:continue
            group=mod.lot_cells(key,pose(x+dx,y+dy,z,radians(a)))
            for p in group:
                assert p not in cells
                cells[p]=(key,group)
        assert len(cells)==225
        return cells
    choices=list(itertools.product(mod.LETTERS,range(4)))
    counters={}
    originals={k:ground(*k) for k in choices}
    for dx,dy in ((39,0),(0,39)):
        shifted={k:ground(*k,dx,dy) for k in choices}
        n=0
        for a,b in itertools.product(choices,repeat=2):
            first,second=originals[a],shifted[b]
            common=set(first)&set(second)
            shared=set(first[key] for key in common)
            assert len(common)==30 and len(shared)==13 and len(set(first)|set(second))==420
            assert all(first[key]==second[key] and first[key][0] in mod.SHARE_ROAD for key in common)
            n+=1
        counters['east' if dx else 'north']=n
    summary['edges']=dict(**counters,cells_per_join=30,shared_pieces_per_join=13,combined_cells=420)
    print('Matched all pairs',counters,flush=True)

def town_tests():
    fresh()
    bad=['','H0','Z0-S2-G0-H3','h5-s2-g0-h3','h1-b3-g0-s2','H0-C0-G0-S0-H0','H1-G3--S0','+0-C0-G1-S1','A - a']
    for code in bad:
        try:mod.town_steps(lib,code)
        except ValueError:pass
        else:raise AssertionError(code)
    assert not ctx.scene.objects
    summary['rejected_invalid_codes']=len(bad)
    # Verify the printed recipes and the repeated-basin example, including a
    # full object-level overlap, support, grid and angle check in the actual scene.
    cases={}
    for code,people in [('H0-C0-G0-S0',True),('C1-S2-G0-H3',True),('G3-C2-C0-S1',True),('C0-C1-C3-C2',False)]:
        fresh()
        rows,count=mod.town_steps(lib,code,people)
        assert count==51 and len(rows)>870
        assert bpy.ops.mesh.market_day_town(code='  '+code.lower()+' ',people=people)=={'FINISHED'}
        town=ctx.active_object
        assert town['town_code']==code and town['shared_road_pieces']==count
        roots=sorted(list(town.children),key=lambda x:x['md_piece'])
        assert len(roots)==len(rows)==town['md_placements']
        for root,(key,x,y,z,a) in zip(roots,rows):
            assert root['md_code']==key
            assert np.abs(np.array(root.matrix_world)-np.array(pose(x,y,z,radians(a)))).max()<.00003
        figures=[k for k,*_ in rows if k in PEOPLE]
        assert len(figures)==len(set(figures)) and bool(figures)==people
        if code=='H0-C0-G0-S0':
            native=PLANS['Market-Town']()
            assert len(native)==len(rows)+10
            # The composed plan purposely omits ten curated street placements.
            for r,(k,x,y,z,a) in zip(native[:-10],rows):
                assert r.code==k and max(abs(r.x-x),abs(r.y-y),abs(r.z-z),abs(r.yaw-a))<.00000501,(r,k,x,y,z,a)
        measured=Measured(roots)
        survey=measured.inspect()
        grid=measured.grid('Market-Town')
        assert not survey['intersections'] and not survey['zero_area_faces'] and not survey['foot_offsets']
        assert grid['cells']==784 and grid['junctions']==9 and grid['road_cells']==300
        cases[code]=dict(placements=len(roots),figures=figures,grid=grid,geometry=survey)
        print('Planner build passed',code,len(rows),'parts',flush=True)
        del measured
    summary['recipes']=cases

clean()
mod.register()
edge_tests()
town_tests()
search_tests()
mod.unregister()
assert not hasattr(bpy.types.WindowManager,'market_day_code')
(CHECK/'Planner-tests.json').write_text(json.dumps(summary,indent=2))
print('Tested every part name and district boundary pair.',flush=True)
