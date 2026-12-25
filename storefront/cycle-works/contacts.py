"""Ray-cast actual shoes and planted equipment against their intended world surfaces."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
from town_lab import conflicts

def load_native(name,path=None):
    f=(path or KIT)/'Scenes'/(name+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=True,use_scripts=False)
    ctx.view_layer.update()
    return sorted((o for o in ctx.scene.objects if 'wh_id' in o),key=lambda o:o['wh_id'])

def floor_ids(plan):
    return [i for i,p in enumerate(plan) if p.code in SURFACES]
def planted(p):
    code=p.code
    if code in ACTORS:
        j=ACTORS.index(code)
        for s in (-1,1):
            x,y=tailoring.stirrup(j,s,j==0)
            a=pose(x,y,0,s*.147)
            yield 'Shoe '+str(s),[a@Vector((u,v,0)) for u in (-.047,0,.047) for v in (-.137,-.044,.046)]
    elif code==STAND:
        for j,(x,y) in enumerate([(.26,-.121),(-.26,-.121),(.276,.141),(-.276,.141)]):
            yield 'Post stand foot '+str(j),patch(x,y,.022)
    elif code==SEATCODE:
        for j,(u,v) in enumerate(ring(4)):yield 'Stool foot '+str(j),patch(.199*u,.199*v,.019)
    elif code in BIKES:
        c=Fit(BIKES[code])
        for x,ax in ((0.,'Rear tyre'),(c.front,'Front tyre')):
            yield ax,tyre(x,0)
        if c.s.stand:
            for s in (-1,1):yield 'Centre stand '+str(s),patch(c.B.x-.255,s*.171,.013)
    elif code=='Delivery-trailer':
        for s in (-1,1):yield 'Trailer tyre '+str(s),tyre(.035,.382*s)
        yield 'Drawbar foot',patch(.351,.25,.015)
    elif code=='Paint-cart':
        for s in (-1,1):
            for k in (-1,1):yield 'Trolley wheel %d %d'%(s,k),tyre(.331*s,.182*k)
    elif code in ('Club-chair','Beech-bench',SHED,'Open-sign'):
        points={'Club-chair':(.213,.212,.012),'Beech-bench':(1.043,.29,.036),SHED:(1.336,1.26,.081),'Open-sign':(.327,.304,.022)}
        x,y,r=points[code]
        origin=1.5 if code==SHED else 0.
        for s in (-1,1):
            for k in (-1,1):yield 'Foot %d %d'%(s,k),patch(origin+s*x,origin+k*y,r)
    elif code=='Loop-gate':
        for s in (-1,1):yield 'Gate foot '+str(s),patch(s*1.341,0,.071)

def patch(x,y,r):
    return [Vector((x+u,y+v,0)) for u,v in ((0,0),(r,0),(-r,0),(0,-r),(0,r))]
def tyre(x,y):return [Vector((x+u,y+v,0)) for u,v in ((0,0),(.0015,0),(-.0015,0),(0,-.0015),(0,.0015))]
def raycheck(m,plan):
    issues=[];records=[]
    floor=m.pick(floor_ids(plan),-.15,.08)
    mat=m.tree(next(i for i,v in enumerate(plan) if v.code=='Repair-mat'))
    for i,p in enumerate(plan):
        ob=m.roots[i]
        for name,pts in planted(p):
            support=mat if p.code in (*ACTORS,SEATCODE,STAND) else floor
            clearance=[]
            for pt in pts:
                where=ob.matrix_world@pt
                a=m.tree(i).ray_cast(where-Vector((0,0,.054)),(0,0,1),.085)[0]
                b=support.ray_cast(where+Vector((0,0,.054)),(0,0,-1),.25)[0]
                if a is None or b is None:
                    issues.append((i+1,p.code,name,tuple(where),'ray miss',bool(a),bool(b)))
                else:clearance.append(round((a.z-b.z)*1000,5))
            if not clearance:continue
            mn,mx=min(clearance),max(clearance)
            if mn<-.01 or mn>.36 or mx>4.25 or (p.code in ACTORS and mx>.01):
                issues.append((i+1,p.code,name,tuple(round(x,5) for x in where),mn,mx))
            records.append([i+1,p.code,name,len(clearance),mn,mx])
    return dict(issues=issues,rows=records,supports=len(records),rays=sum(r[3] for r in records),min_mm=min(r[4] for r in records),
                highest_patch_mm=max(r[5] for r in records),worst_contact_mm=max(r[4] for r in records))

def plan_clearance(m,plan,step=.06,half=.32):
    # Expand every triangle crossing the travel slab by a square footprint.
    # Project full triangle AABBs, conservative at diagonals and raised edges.
    corner=-3.; N=round(33/step)+1
    grid=np.zeros((N+1,N+1),dtype=np.int32)
    for i,rows in m.parts.items():
        if plan[i].code in SURFACES:continue
        for v,t in rows:
            if np.min(v[:,2])>2.01 or np.max(v[:,2])<.133:continue
            z=v[t,2]
            tri=v[t[(z.max(1)>.133)&(z.min(1)<2.01)],:2]
            if not len(tri):continue
            a,b=np.ceil((tri.min(1)-half-corner)/step).astype(int).clip(0,N).T
            c,d=(np.floor((tri.max(1)+half-corner)/step).astype(int)+1).clip(0,N).T
            for x,y,w in ((a,b,1),(a,d,-1),(c,b,-1),(c,d,1)):np.add.at(grid,(x,y),w)
    blocked=grid.cumsum(0).cumsum(1)>0
    def cell(x,y):return int(round((x-corner)/step)),int(round((y-corner)/step))
    def walk(start):
        origin=cell(*start)
        seen={origin:0}
        q=deque([origin])
        while q:
            x,y=q.popleft()
            for k in [(x+1,y),(x-1,y),(x,y-1),(x,y+1)]:
                if k in seen or min(k)<5 or max(k)>=N-5 or blocked[k]:continue
                q.append(k);seen[k]=seen[(x,y)]+1
        return seen
    reach=walk((-.98,-1.021))
    def reachable(x,y):
        v=cell(x,y)
        return v in reach
    entries={}
    failed=[]
    for n,p in enumerate(plan):
        if p.code not in HOUSES:continue
        h=HOUSES[p.code]
        v=m.roots[n].matrix_world
        steps=[v@Vector((h.w/2,k,0)) for k in (-.457,.404,1.297,2.051)]
        flags=[reachable(t.x,t.y) for t in steps]
        entries[p.code]=flags
        if not all(flags):failed.append((p.code,flags))
    sides=[reachable(x,y) for x,y in ((13.5,-1.),(28.,13.5),(13.5,28.),(-1.,13.5),(-1.,28.),(28.,28.),(28.,-1.))]
    travel=[]
    if any(p.code=='Cycle-lane' for p in plan):
        # A clear central two-way route through the north and south kerb ramps.
        travel=[(13.5+s*.552,y) for y in np.arange(-2.48,29.49,.035) for s in (-1,1)]
    else:
        for y in (13.5-LANE,13.5+LANE):travel.extend((x,y) for x in np.arange(12.,15.,.035))
        for k in (-1,1):
            travel.extend(((12 if k<0 else 15)+k*LANE*cos(a),13.5+LANE*sin(a)) for a in np.linspace(-pi/2,pi/2,343))
    misses=[(round(float(x),3),round(float(y),3)) for x,y in travel if not reachable(x,y)]
    return dict(grid_m=step,footprint_m=2.*half,slab_m=[.133,2.01],entrances=entries,all_sides=all(sides),sides=sides,failures=failed,
                lane_positions=len(travel),lane_misses=len(misses),first_lane_misses=misses[:5])
def plans(key,m,plan):
    if key not in ('First-Ring','Open-Bay',*BLOCKS):return {}
    return dict(supports=raycheck(m,plan),movement=plan_clearance(m,plan) if key in BLOCKS else None)
if __name__=='__main__':
    for key in (sys.argv[sys.argv.index('--')+1:] or ('First-Ring','Open-Bay',*BLOCKS)):
        r=load_native(key);m=Measured(r);p=PLANS[key]()
        checks=plans(key,m,p)
        print('SUPPORT',key,{k:v for k,v in checks['supports'].items() if k not in ('rows','issues')},flush=True)
        for issue in checks['supports']['issues']:print('ISSUE',*issue,flush=True)
        print('WALK',key,checks['movement'],flush=True)
        (WORK/'checks'/(key+'-support.json')).write_text(json.dumps(checks,indent=2))
