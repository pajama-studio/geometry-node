"""Geometry envelopes and driving lines. Measurement checks, not a dynamics simulation."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
from envelope import dims
from shells import *
from contacts import rubber
def limits(samples,a,b,C,low,high,radius):
    vfloor=30.;side=30.;conflicts=[]
    for label,xyz,tri in samples:
        if xyz[:,1].max()<a or xyz[:,1].min()>b:continue
        q=xyz[tri];L,H=q.min(1),q.max(1)
        window=(H[:,1]>a)&(L[:,1]<b)&(H[:,2]>low)
        xgap=np.maximum(C-H[:,0],L[:,0]-C)
        side=min(side,float(xgap[window&(L[:,2]<high)].min(initial=30)))
        vfloor=min(vfloor,float(L[:,2][window&(xgap<radius)].min(initial=30)))
        blocked=window&(L[:,2]<high)&(xgap<radius)
        if blocked.any():conflicts.append((label,int(blocked.sum())))
    return side-radius,vfloor-high,conflicts
def obstacles(roots,basis):
    T=np.array(basis)
    for o in roots:
        for layername,mesh,tr in surfaces(o):
            if layername=='Floor and foundation':continue
            pos=np.empty(len(mesh.vertices)*3,dtype='float32')
            inds=np.empty(len(mesh.loop_triangles)*3,dtype='int32')
            mesh.vertices.foreach_get('co',pos);mesh.loop_triangles.foreach_get('vertices',inds)
            u=T@np.array(tr)
            yield (o['bw_code']+' / '+layername,pos.reshape((-1,3))@u[:3,:3].T+u[:3,3],inds.reshape((-1,3)))
def bay_probes(o):
    note=[]
    k=o['bw_code']
    h=HOUSES[k]
    rc=list(obstacles([o],o.matrix_world.inverted_safe()))
    assert len(rc)>4
    f=select_geo(o,lambda layername,c:layername=='Floor and foundation',True)
    for x in h.bays:
        side,over,issues=limits(rc,-.1,h.d+.1,x,.064,Z+2.962423,1.2385)
        assert not issues and side>.01 and over>.42,(k,side,over,issues)
        # Trace wheel centres, both edges of the approach and the parking strips.
        stripes=[]
        for shift in (-1.189,-.848,.848,1.189):
            heights=[]
            for y in np.linspace(.032,h.d-.032,603):
                hit=f.ray_cast((x+shift,y,.2),(0,0,-1),.32)[0]
                assert hit and -.00001<hit.z<Z+.0036
                heights.append(hit.z)
            stripes.append(round(1000*float(np.max(np.abs(np.diff(heights)))),4))
            if stripes[-1]>6:
                r=int(np.argmax(np.abs(np.diff(heights))))
                print('Floor change',x,shift,r,round(.032+r*(h.d-.064)/602,5),heights[max(r-2,0):r+3],flush=True)
        assert max(stripes)<6.,stripes
        # Check every valid parking step. A wheel spans several tread bands.
        results=[]
        for axle,wb in BASES.items():
            samples=[]
            for v in range(170,391,5):
                for u in (v*.01,v*.01+wb):
                    for tire in (-.808,.808):
                        gaps=[]
                        for dx in (-.054,0,.054):
                            r=f.ray_cast((x+tire+dx,u,.18),(0,0,-1),.3)[0]
                            assert r
                            gaps.append(round(1000*(Z-r.z),6))
                        samples.append(gaps)
            results.append([axle,len(samples),min(min(r) for r in samples),max(min(r) for r in samples)])
        print('BAY',k,x,side,over,stripes,results,flush=True)
        note.append(dict(lane_x=x,min_side_m=round(side,6),min_top_m=round(over,6),threshold_steps_mm=stripes,parking_contact_range_mm=results))
    return note
def travel(key,roots):
    # Hold a constant, conservative section along a complete straight approach.
    # A vehicle already in that lane is removed for this geometric test.
    sites=[o for o in roots if o['bw_code'] not in SURFACES]
    rows=[]
    for o in sites:
        k=o['bw_code']
        if k not in (HALL,BAY):continue
        u=o.matrix_world.inverted_safe()
        approach={('Roll-Call',HALL):(-9,10),('Roll-Call',BAY):(-3,12),
           ('Through-Shift',HALL):(-12,21),('Through-Shift',BAY):(-3,10),('First-Out',HALL):(-6,9)}[(key,k)]
        for x in HOUSES[k].bays:
            off=[q for q in sites if q['bw_code'] in TRUCKS and abs((u@q.matrix_world.translation).x-x)<.55]
            obstacles_in_scene=[q for q in sites if q not in off]
            side,over,blocking=limits(obstacles(obstacles_in_scene,u),*approach,x,.064,Z+2.962423,1.2385)
            print('ROUTE',key,k,x,round(side,3),round(over,3),[q['bw_code'] for q in off],blocking[:8],flush=True)
            assert not blocking and side>.12 and over>.42 and len(off)==1,(key,k,x,side,over,blocking)
            rows.append(dict(building=k,lane_x=x,local_y_range_m=approach,side_margin_m=round(side,6),top_margin_m=round(over,6),
                                  moved_for_test=[q['bw_code'] for q in off],issues=blocking))
    return rows
def variant_check():
    clean()
    values=[]
    for i,key in enumerate(MODELS):
        for j,ax in enumerate(BASES):
            for lights,guard in [(True,True),(True,False),(False,True),(False,False)]:
                s=replace(Spec.preset(key),number=1 if guard else 99,beacon=lights,bullbar=guard,base=ax,paint=list(PAINTS)[(i+j)%8])
                a,b=dims(s)
                d=float(abs(a-b).max())
                assert d<.000002 and a[5]<2.963 and a[3]-a[0]<6. and a[4]-a[1]<2.478,(key,d)
                row=dict(config=asdict(s),actual_bounds_m=list(a.round(7)),maximum_deviation_mm=round(1000*d,7))
                if lights==guard:
                    obj=create_vehicle(s,col('Fleet'))
                    ctx.view_layer.update()
                    g=Audit(localdata(obj))
                    assert not g.issues and len(g.groups)==1,(key,g.issues,g.disconnected)
                    layers={c['bw_layer'] for c in obj.children}
                    assert ('Warning lights' in layers)==lights and ('Brush guard' in layers)==guard
                    assert len([q for q in layers if ' wheel ' in q])==4
                    row.update(connected=len(g.groups),shells=len(g.single),triangles=len(g.fs))
                    del g
                values.append(row)
            print('FLEET',key,ax,'ok',flush=True)
    return values
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    obj={}
    for glb in ((False,) if 'native' in args else (False,True)):
        kind='Imported' if glb else 'Native'
        rows=obj[kind]={}
        roots=opened('Modules',glb)
        rows['bays']={o['bw_code']:bay_probes(o) for o in roots if o['bw_code'] in (HALL,BAY)}
        for key in (*BLOCKS,'First-Out'):
            roots=opened(key,glb)
            rows[key]=travel(key,roots)
    if not args:
        obj['extremes']=variant_check()
        save_json('Bay-fit.json',obj)
