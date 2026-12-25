"""Independent geometry-based site acceptance, including transport and open thresholds."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
import houses,glasshouse
from collections import deque
ACTIVE={RACE,TRACK,LAKE,JETTY}
WALK_PARTS={TURN,WALK}
ROADS={ROAD,CROSS}
def flood(mask,start):
    # Four-neighbour connectivity. Mark rows of adjacent open samples in one pass.
    todo=deque(start)
    seen=np.zeros_like(mask)
    limit,top=mask.shape
    while todo:
        u,v=todo.popleft()
        if not (0<=u<limit and 0<=v<top) or mask[u,v] or seen[u,v]:continue
        l,h=u,u
        while l>0 and not mask[l-1,v] and not seen[l-1,v]:l-=1
        while h+1<limit and not mask[h+1,v] and not seen[h+1,v]:h+=1
        seen[l:h+1,v]=True
        for b in (v-1,v+1):
            if not 0<=b<top:continue
            allowed=~(seen[l:h+1,b]|mask[l:h+1,b])
            left=allowed.copy()
            left[1:]&=~allowed[:-1]
            for a in np.flatnonzero(left).tolist():todo.append((a+l,b))
    return seen
def connected(cells):
    seen={next(iter(cells))}
    todo=deque(seen)
    while todo:
        x,y=todo.popleft()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if p in cells and p not in seen:seen.add(p);todo.append(p)
    return seen==cells

def tiles(name,plan,m):
    cells={}
    road=set()
    pavements=set()
    bridges=[]
    links=[]
    station=[]
    placed=0
    for i,r in enumerate(plan):
        lo,hi=m.boxes[i]
        if r.code in HOUSE_IDS:
            w,d=PARTS[r.code].lot
            locs=np.array([list(m.roots[i].matrix_world@Vector((u,v,0))) for u in (0,w) for v in (0,d)])
            assert abs(r.yaw%90)<1e-5 and max(abs(x/3-round(x/3)) for x in (r.x,r.y))<1e-5,(name,r)
            assert np.all(lo[:2]>locs.min(0)[:2]-.0001) and np.all(hi[:2]<locs.max(0)[:2]+.0001),(name,r)
        if r.code=='Leat-Bridge':bridges.append(i)
        if r.code not in SURF:continue
        placed+=1
        p=np.array([*lo[:2],*hi[:2]])
        base=(p/3).round().astype(int)
        assert max(abs(3*base-p))<.00004 and abs(lo[2]+.345)<.00001,(r,p,lo)
        x,y,a,b=base.tolist()
        assert abs(r.yaw%90)<.00001 and abs(r.z)<.00001
        for xx in range(x,a):
            for yy in range(y,b):
                pos=(xx,yy)
                assert pos not in cells,(r,pos)
                cells[pos]=i
                if r.code in ROADS:road.add(pos)
                if r.code in WALK_PARTS:pavements.add(pos)
    xs,ys=zip(*cells)
    u,v=min(xs),min(ys)
    w,h=max(xs)-u+1,max(ys)-v+1
    assert len(cells)==w*h
    nx,ny=(w-2)//13,(h-2)//13
    if road:
        assert (u,v)==(-3,-3) and w==nx*13+2 and h==ny*13+2 and connected(road)
        assert {(x,y) for x,y in cells if (x+3)%13 in (0,1) or (y+3)%13 in (0,1)}==road
        assert {(x,y) for x,y in set(cells)-road if (x+3)%13 in (2,12) or (y+3)%13 in (2,12)}==pavements
        for a in range(nx):
            for b in range(ny):
                ring={(x,y) for x,y in pavements if a*13-1<=x<=a*13+9 and b*13-1<=y<=b*13+9}
                assert connected(ring) and len(ring)==40
    joints=Counter()
    delta=defaultdict(list)
    for (x,y),i in cells.items():
        for dx,dy in ((1,0),(0,1)):
            j=cells.get((x+dx,y+dy))
            if j is None:continue
            pair=[plan[i].code,plan[j].code]
            category='special' if set(pair)&ACTIVE else ('road' if set(pair)<=ROADS else 'kerb' if set(pair)&ROADS else 'paths')
            for t in (.032,.161,.268,.411,.529,.623,.804,.973):
                z=[]
                for k,s in ((i,-1),(j,1)):
                    px=3*x+(3+.0012*s if dx else t*3)
                    py=3*y+(3+.0012*s if dy else t*3)
                    hit=m.tree(k).ray_cast((px,py,1.),(0,0,-1),1.4)[0]
                    assert hit is not None,(name,k,x,y,px,py)
                    c=plan[k].code
                    assert -.177<hit.z<.35,(name,c,hit)
                    if c in ROADS:assert -.135<hit.z<-.101,(name,c,hit)
                    if c not in (ACTIVE|ROADS):assert -.024<hit.z<.008,(name,c,hit)
                    z.append(hit.z)
                delta[category].append(abs(z[0]-z[1]))
                joints[category]+=1
    for category,vals in delta.items():
        if category in ('road','paths'):assert max(vals)<.021,(category,max(vals))
        if category=='kerb':assert .092<min(vals)<max(vals)<.151,(min(vals),max(vals))
    # Track heights are sampled at both rails on both sides of each joint.
    track_ids=[i for i,r in enumerate(plan) if r.code==TRACK]
    for i in track_ids:
        rail=[]
        for x in (.007,.801,1.513,2.477,2.993):
            for y in (.794,2.206):
                point=m.roots[i].matrix_world@Vector((x,y,.45))
                hit=m.tree(i).ray_cast(point,(0,0,-1),.39)[0]
                assert hit and abs(hit.z-.166)<.0001
                rail.append(round(hit.z,6))
        station.extend(rail)
    for i in bridges:
        # Check each plank across the usable section. Exclude the deliberate 4 mm joints.
        sea=[]
        for j in range(12):
            for y in np.linspace(.836,2.164,11):
                pt=m.roots[i].matrix_world@Vector((.125+j*.25,y,.53))
                hit=m.tree(i).ray_cast(pt,(0,0,-1),.439)[0]
                assert hit and abs(hit.z-.211)<.0001
                sea.append(round(hit.z,5))
        links.append(dict(planks=12,probes=len(sea),checked_width_m=1.328,deck_level_m=max(sea)))
    return dict(cells=len(cells),road_cells=len(road),sidewalk_cells=len(pavements),junctions=sum(r.code==CROSS for r in plan),
        placed_ground=placed,footprint_m=[w*3,h*3],missing=0,duplicates=0,road_connected=bool(road),
        complete_sidewalk_loops=nx*ny if road else 0,edge_probes=2*sum(joints.values()),edge_categories=dict(joints),
        maximum_level_change_m={c:round(max(v),6) for c,v in delta.items() if c!='special'},
        track_height_tests=len(station),bridges=links),cells

@lru_cache(None)
def portals(key):
    entries=[]
    original=houses.opening
    def record(b,slot,*args,**kw):
        if slot.kind in ('passage','door'):entries.append((b.matrix.copy(),slot.x,slot.width,slot.kind))
        return original(b,slot,*args,**kw)
    try:
        houses.opening=glasshouse.opening=record
        PARTS[key].make(Builder())
    finally:
        houses.opening=glasshouse.opening=original
    assert entries,key
    return entries
def walk(name,plan,m,cells,show=False):
    xs,ys=zip(*cells)
    left,bottom=min(xs)*3,min(ys)*3
    W,H=(max(xs)+1)*3-left,(max(ys)+1)*3-bottom
    no=np.zeros((10*W,10*H),dtype=bool)
    def xy(x,y):return math.floor((x-left)*10),math.floor((y-bottom)*10)
    wet=[]
    transit=[]
    count=0
    for k,r in enumerate(plan):
        if r.code in SURF and r.code not in ACTIVE:continue
        lo,hi=m.boxes[k]
        if lo[2]>2.025 or hi[2]<.155:continue
        x0,y0=xy(*lo[:2])
        x1,y1=xy(*hi[:2])
        if r.code in ACTIVE:wet.append(k);continue
        if r.code=='Leat-Bridge':transit.append(k)
        tree=m.tree(k)
        for x in range(max(x0,0),min(x1+1,no.shape[0])):
            for y in range(max(y0,0),min(y1+1,no.shape[1])):
                p=tree.ray_cast((left+x*.1+.05,bottom+y*.1+.05,2.025),(0,0,-1),1.870)[0]
                if p is not None:no[x,y]=True
                count+=1
    for (a,b),i in cells.items():
        if plan[i].code in (LAKE,JETTY,RACE,TRACK):
            x,y=xy(3*a,3*b)
            no[x:x+30,y:y+30]=True
    for k in transit:
        for x in range(30):
            for y in range(7,23):
                p=m.roots[k].matrix_world@Vector((x*.1+.05,y*.1+.05,0))
                no[xy(*p[:2])]=False
    blocked=no.copy()
    for x in range(-3,4):
        for y in range(-3,4):
            if x*x+y*y<=9:blocked |= np.roll(no,(x,y),axis=(0,1))
    edge=[(x,y) for x in range(no.shape[0]) for y in (1,no.shape[1]-2)]
    edge.extend([(x,y) for y in range(no.shape[1]) for x in (1,no.shape[0]-2)])
    reachable=flood(blocked,edge)
    checks=[]
    doors=0
    failed=[]
    for k,r in enumerate(plan):
        if r.code not in BUILDINGS:continue
        target=[]
        for mx,u,width,typ in portals(r.code):
            mat=m.roots[k].matrix_world@mx
            clear=[]
            # Look through the open leaf and at a point well inside the room.
            for y in (.63,1.188):
                pts=[xy(*(mat@Vector((u+v,y,0)))[:2]) for v in np.arange(-width/2+.29,width/2-.29,.045)]
                open_pts=[(x,b) for x,b in pts if reachable[x,b]]
                clear.append(bool(open_pts))
            center=mat@Vector((u,.63,0))
            if all(clear):doors+=1
            else:
                failed.append([k,r.code,round(center.x,3),round(center.y,3),clear])
            target.append(all(clear))
        checks.append(dict(index=k+1,code=r.code,openings=len(target),reachable=sum(target)))
    if failed:print('Access',name,failed,flush=True)
    blocked_homes=[item for item in checks if not item['reachable']]
    if not show:assert not failed and not blocked_homes,(name,failed,blocked_homes)
    return dict(buildings=len(checks),opening_tests=sum(item['openings'] for item in checks),connected=doors,
        failed=failed,unreached=blocked_homes,grid_m=.1,expansion_m=.3,projection_range_m=[.155,2.025],
        probes=count,entrances=checks)

def stairs(plan,m):
    results=[]
    for i,r in enumerate(plan):
        if r.code!='Lakeside-Inn':continue
        o=m.roots[i]
        bounding=m.boxes[i]
        ids=[j for j,(a,b) in m.boxes.items() if all(np.minimum(b,bounding[1])-np.maximum(a,bounding[0])>.0001)]
        tree=m.pick(ids)
        top=[]
        for j in range(20):
            y=1.414+.272*(j+.5)
            z=.129+(3.713-.129)*(j+1)/20
            for x in (10.239,10.541,10.889):
                point=o.matrix_world@Vector((x,y,z+.06))
                hit=tree.ray_cast(point,(0,0,-1),.122)[0]
                assert hit and abs(z-hit.z)<.0001,(r,hit,x,y,z)
                clearance=tree.ray_cast(point,(0,0,1),1.958)[0]
                assert clearance is None,(r,clearance)
                top.append(hit.z)
        doors=[]
        for x in (3.759,7.751):
            for y in (5.48,5.969,6.483,6.864):
                for dx in (-.23,0,.23):
                    point=o.matrix_world@Vector((x+dx,y,3.713+.011))
                    hit=tree.ray_cast(point,(0,0,1),1.98)[0]
                    assert hit is None,(point,hit)
                    doors.append(True)
        results.append(dict(treads=20,probe_count=len(top),highest_step_m=round(max(top),5),room_thresholds=2,passage_rays=len(doors)))
    return results

def inspect_location(name,plan,data,show=False):
    info,cells=tiles(name,plan,data)
    print(name,info['cells'],'cells',info['edge_probes'],'height samples',flush=True)
    info['routes']=walk(name,plan,data,cells,show)
    info['inn_stair']=stairs(plan,data)
    return info
if __name__=='__main__':
    for k in sys.argv[sys.argv.index('--')+1:]:
        clean()
        p=block(k[5:]) if k.startswith('Block') else plans(k)
        m=Measured(create(p))
        test=inspect_location(k,p,m,True)
        print(k,'homes',test['routes']['buildings'],'openings',test['routes']['opening_tests'],'failed',len(test['routes']['failed']),flush=True)
        (WORK/('Access-'+k+'.json')).write_text(json.dumps(test,indent=1))

