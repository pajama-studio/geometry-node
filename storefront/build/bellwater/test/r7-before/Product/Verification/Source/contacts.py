"""Check contacts against actual native or imported surfaces."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
def patch(x,y,r):
    return [Vector((x+u,y+v,0)) for u,v in ((0,0),(r,0),(-r,0),(0,-r),(0,r))]
def rubber(x,y):
    return [Vector((x+u,y+v,0)) for u in (0.,.001,-.001) for v in (0.,-.054,.054)]
def planted(p):
    k=p.code
    if k in ACTORS:
        j=ACTORS.index(k)
        for s in (-1,1):
            x,y=tailoring.stirrup(j,s,j==0)
            a=pose(x,y,0,s*.147)
            yield 'Shoe '+str(s),[a@Vector((u,v,0)) for u in (-.047,0,.047) for v in (-.137,-.044,.046)]
    if k in TRUCKS:
        c=Fit(TRUCKS[k])
        for x in (0.,-c.wb):
            for s in (-1,1):yield 'Tyre %s %s'%(x,s),rubber(x,.808*s)
    if k=='Slip-trolley':
        for s in (-1,1):yield 'Tyre '+str(s),patch(-.216,s*.668,.0015)
        yield 'Fork',patch(1.367,0,.034)
    if k in ('Hose-dryer','Fence'):
        for s in (-1,1):yield 'Pier '+str(s),patch(s*(1.284 if k=='Hose-dryer' else 1.381),0,.072)
    if k in ('Park-bench','Field-chest','Winder','Barrier'):
        dx,dy,r={'Park-bench':(.638,.214,.03),'Field-chest':(.309,.166,.025),'Winder':(.286,.316,.032),'Barrier':(.721,.298,.032)}[k]
        for a in (-1,1):
            for d in (-1,1):yield 'Pad %d %d'%(a,d),patch(a*dx,d*dy,r)
def support(m,plan):
    aims=[];issues=[]
    floor=m.pick([i for i,v in enumerate(plan) if v.code in SURFACES],-.23,.06)
    garage={i:select_geo(m.roots[i],lambda k,c:k=='Floor and foundation') for i,p in enumerate(plan) if p.code in (HALL,BAY)}
    for i,p in enumerate(plan):
        if p.code in SURFACES:continue
        prior=floor
        if p.z==Z:
            rows=[j for j in garage if np.all(m.boxes[j][0][:2]<[p.x,p.y]) and np.all(m.boxes[j][1][:2]>[p.x,p.y])]
            assert len(rows)==1,(p,rows)
            prior=garage[rows[0]]
        for tag,coords in planted(p):
            profile=[]
            for sample in coords:
                origin=m.roots[i].matrix_world@sample
                a=m.tree(i).ray_cast(origin-Vector((0,0,.042)),(0,0,1),.081)[0]
                b=prior.ray_cast(origin+Vector((0,0,.044)),(0,0,-1),.227)[0]
                if a is None or b is None:
                    issues.append([i+1,p.code,tag,list(origin),'miss'])
                else:profile.append(round(1000*(a.z-b.z),5))
            if not profile:continue
            lo,hi=min(profile),max(profile)
            if lo<-.01 or lo>.04 or hi>4.28 or (p.code in ACTORS and hi>.01):
                issues.append([i+1,p.code,tag,lo,hi])
            aims.append([i+1,p.code,tag,len(profile),lo,hi])
    stats=dict(rays=sum(r[3] for r in aims),worst_contact_mm=max(abs(r[4]) for r in aims),highest_patch_mm=max(r[5] for r in aims),issues=issues,measurements=aims)
    if issues:print('SUPPORT ISSUES',issues,flush=True)
    return stats
def overlap(m,plan):
    allowed={frozenset(t) for t in [('Inez','Winder'),('Robin','Field-chest'),('Robin','Line-out'),('Winder','Line-out'),('Slip-trolley','Skiff')]}
    hits=list(conflicts(m,plan))
    for a,k,b,q,d,n in hits:
        assert frozenset((k,q)) in allowed,(a,k,b,q,d,n)
    return hits
def interaction(roots,glb):
    crew=next(i for i,o in enumerate(roots) if o['bw_code']=='Inez')
    obs={o['bw_code']:o for o in roots[crew:crew+5]}
    assert set(obs)==set(q[0] for q in scene_spec())
    evidence={}
    for name,arm,other,key,paint in [('Inez','Right hand','Winder','Crank','Hide'),
            ('Robin','Right hand','Line-out','Branch grip','Ink'),('Robin','Left hand','Line-out','Feed grip','Hose')]:
        hand=layer(obs[name],arm)
        target=select_geo(obs[other],lambda k,m:k==key and m==paint)
        values={}
        for tag in (['All finger surfaces'] if glb else ['Thumb','Index','Middle','Ring','Little']):
            measured=[]
            for v in hand.data.vertices:
                if not glb and hand.vertex_groups[tag].index not in [g.group for g in v.groups]:continue
                p=hand.matrix_world@v.co
                q,n,_,d=target.find_nearest(p)
                measured.append(1000*d*(1 if n.dot(p-q)>0 else -1))
            near=min(map(abs,measured));deep=min(measured)
            values[tag]=[round(near,5),round(deep,5)]
            assert near<.07 and deep>-.142,(name,key,tag,values)
        evidence[name+' / '+arm+' / '+key]=values
    gear=obs['Field-chest']
    seat=select_geo(gear)
    hips=select_geo(obs['Robin'],lambda k,m:k=='Trousers')
    gaps=[]
    for u in (-.095,-.057,0,.057,.095):
        for v in (-.082,-.048,0,.048):
            p=gear.matrix_world@Vector((u,v,SEAT))
            d=seat.ray_cast(p+Vector((0,0,.09)),(0,0,-1),.263)[0]
            a=hips.ray_cast(p-Vector((0,0,.09)),(0,0,1),.263)[0]
            assert a and d,(u,v,a,d)
            gaps.append(round((a.z-d.z)*1000,5))
    print('SEAT',min(gaps),max(gaps),sum(d<1 for d in gaps),flush=True)
    assert -.24<min(gaps)<.52 and sum(d<1 for d in gaps)>=4,gaps
    return {'grip_mm_nearest_vertex_and_min_signed_distance':evidence,'seat_gap_mm':gaps}
def plan_clearance(m,plan,step=.06,half=.28):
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
    assert not blocked[cell(-.98,-1.021)]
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
        candidates=[]
        for center,width,lo,hi,kind,count in slots(h,0):
            if kind not in ('entry','bay','open'):continue
            for dx in np.arange(-width/2+.45,width/2-.423,.048):
                u=center+dx
                steps=[v@Vector((u,k,0)) for k in (-.45,.01,.38,.76,.936,1.097)]
                if all(reachable(t.x,t.y) for t in steps):
                    candidates.append(round(float(u),4))
        entries[p.code]=[min(candidates),max(candidates)] if candidates else None
        if not candidates:failed.append(p.code)
    sides=[reachable(x,y) for x,y in ((13.5,-1.),(28.,13.5),(13.5,28.),(-1.,13.5),(-1.,28.),(28.,28.),(28.,-1.))]
    anchors=[(12.,18.),(19.,13.),(7.,15.78)] if any(v.code==HALL and v.yaw==0 for v in plan) else [(7.5,15.),(20.,15.),(8.,22.)]
    nodes=[(a,b,reachable(a,b)) for a,b in anchors]
    return dict(grid_m=step,footprint_m=2.*half,slab_m=[.133,2.01],entrance_sample_range_local_x=entries,all_sides=all(sides),
        sides=sides,failures=failed,reachable_cells=len(reach),courtyard=nodes,court_misses=sum(1 for _,_,v in nodes if not v))
if __name__=='__main__':
    for name in ['Last-Turn','First-Out',*BLOCKS]:
        roots=native(name)
        m=Measured(roots)
        print('CONTACTS',name,flush=True)
        plan=PLANS[name]()
        overlap(m,plan)
        s=support(m,plan)
        print('Support',s['rays'],s['worst_contact_mm'],s['highest_patch_mm'],flush=True)
        interaction(roots,False)
        if name in BLOCKS:print('WALK',name,plan_clearance(m,plan),flush=True)
