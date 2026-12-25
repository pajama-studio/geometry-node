"""Build the illustrated exercise from individual models, then check furniture contact in the two library editions."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
from proof_views import frame,proof
def yard():
    plan=[rec('Apron-3x3',x,y) for x in (0,3) for y in (0,3,6,9)]+[rec(BAY,0,3),rec('South-Sound',3,6,-90,.06)]+trolley(2.8,1.5,0)
    clean()
    roots=[]
    for i,p in enumerate(plan):
        r,=import_glb(path_for(p.code,True,True),False)
        assert r['bw_code']==p.code
        assert max(map(abs,r.location))<.00001 and abs(r.matrix_world.to_quaternion().angle)<1e-5
        r.location=(p.x,p.y,p.z)
        r.rotation_mode='XYZ'
        r.rotation_euler.z=radians(p.yaw)
        roots.append(r)
    ctx.view_layer.update()
    m=Measured(roots)
    assert not m.invalid
    hits=overlap(m,plan)
    test=support(m,plan)
    assert not test['issues']
    for i in range(8):
        lo,hi=m.boxes[i]
        assert max(abs(lo[:2]-[plan[i].x,plan[i].y]))<1.e-5
        assert max(abs(hi[:2]-lo[:2]-[3,3]))<1.e-5
    boat=[]
    for x in (-.49,.49):
        for dx in [-.028,0,.028]:
            p=Vector((2.8+x+dx,1.5,.461))
            a=m.tree(10).ray_cast(p+Vector((0,0,.05)),(0,0,-1),.1)[0]
            b=m.tree(11).ray_cast(p-Vector((0,0,.05)),(0,0,1),.1)[0]
            assert a and b
            boat.append(round((b.z-a.z)*1000,4))
    print('Trestles',boat,flush=True)
    assert all(-1.1<=v<=1.1 for v in boat)
    dims=m.extents()
    assert np.allclose(dims[0][:2],[0,0]) and np.allclose(dims[1][:2],[6,12])
    lenses={}
    if 'render' in sys.argv:
        studio((3,6,2),(4,-12,5),12,dims[0][2]-.0005,'Paper',1400,1110)
        for c in roots[8].children:
            if c.get('bw_layer','').startswith('Roof · '):c.hide_render=True
        proof('Tutorial',frame(roots,(.416,-1,.91),1450,1150,1.084),lenses,25)
    return dict(roots=len(roots),bounds_m=dims,apron_tiles=8,apparatus_support=test,interfaces=hits,keel_minus_cradle_mm=boat,
        plan=plan,lens=lenses,files={k:sha(path_for(k,True,True)) for k in {p.code for p in plan}})
def furniture(glb):
    inventory=opened('Modules',glb)
    groups={r['bw_code']:r for r in inventory}
    rows=[]
    desk=(1.817,.801)
    table=(1.863,1.032)
    chair=(.504,.48)
    work=(2.04,.696)
    def furniture_leg(code,tag,loc,ang,dims,feet=False):
        root=groups[code]
        pieces=select_geo(root,lambda k,m:k=='Room · '+tag,True)
        floor=select_geo(root,lambda k,m:k=='Floor and foundation',True)
        delta=pose(*loc,Z,radians(ang))
        dx,dy=dims if feet else (dims[0]*.422,dims[1]*.398)
        for a in (-1,1):
            for b in (-1,1):
                gaps=[]
                for sample in patch(a*dx,b*dy,.016):
                    start=delta@sample
                    above=pieces.ray_cast(start-Vector((0,0,.03)),(0,0,1),.057)[0]
                    slab=floor.ray_cast(start+Vector((0,0,.03)),(0,0,-1),.057)[0]
                    assert above is not None and slab is not None,(code,tag,a,b,start,above,slab)
                    gaps.append(round(1000*(above.z-slab.z),6))
                assert min(gaps)>-.02 and min(gaps)<.04 and max(gaps)<2.1,(tag,gaps)
                rows.append([code,tag,a,b,gaps])
    for i,(x,y,ang) in enumerate([(5.255,2.224,178),(6.116,2.134,199),(5.331,3.952,-7),(6.361,4.067,13)]):
        furniture_leg(MESS,'Seat '+str(i+1),(x,y),ang,chair)
    furniture_leg(MESS,'Table',(5.718,3.091),0,table)
    furniture_leg(TOWER,'Operator chair',(2.28,2.824),190,chair)
    furniture_leg(TOWER,'Dispatch',(2.379,3.598),180,desk)
    furniture_leg(TOWER,'Instrument table',(4.877,2.997),-90,work)
    furniture_leg(STORE,'Workbench',(5.227,4.863),0,work)
    furniture_leg(HALL,'Tool bench',(5.536,6.577),-90,work)
    furniture_leg(HALL,'Boot bench',(5.611,4.472),-90,(.638,.214),True)
    furniture_leg(HALL,'Field case',(6.373,4.163),90,(.309,.166),True)
    furniture_leg(MESS,'Window seat',(2.042,1.232),180,(.638,.214),True)
    furniture_leg(TOWER,'Files',(2.841,4.941),0,(.309,.166),True)
    return dict(source_sha256=sha(path_for('Modules',glb)),legs=len(rows),rays=len(rows)*5,best_contact_max_mm=max(abs(min(t[-1])) for t in rows),worst_grout_sample_mm=max(max(t[-1]) for t in rows),samples=rows)
if __name__=='__main__':
    test=yard()
    for fmt in ['Blend','GLB']:
        test[fmt]=entry=furniture(fmt=='GLB')
        print(fmt,entry['legs'],entry['rays'],entry['best_contact_max_mm'])
    save_json('Tutorial.json',test)
