from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
from join import ground_metrics
from mathutils.bvhtree import BVHTree
from tailoring import stirrup
def bounds(o):return [c.matrix_world@v.co for c in o.children for v in c.data.vertices if c.type=='MESH']
def verify(n,glb):
    roots=opened(n,glb)
    ctx.scene.frame_set(0 if glb else 1)
    only=lambda k:next(x for x in roots if x['fw_code']==k)
    track=[x for x in roots if x['fw_code'] in SURFACES]
    d,cells,roads=ground_metrics(track,'fw_code',SURFACES,-3,12)
    assert len(cells)==225 and len(roads)==104
    floor=d.pick(range(len(track)))
    result=dict(tiles=len(track),road_cells=len(roads),occupied_cells=len(cells),doorways={},boots=[])
    for k in SHOPS:
        o=only(k)
        t=select_geo(o,local=True)
        w=SHOPS[k][0]
        for offset in [-.62,-.29,0,.29,.62]:
            for z in (.272,1.14,2.19,2.401):
                assert t.ray_cast((w/2+offset,-.175,z),(0,1,0),6.35)[0] is None,(k,offset,z)
        roof=t.ray_cast((w/2,3,12),(0,0,-1),15)[0]
        deck=t.ray_cast((w/2,3,1.),(0,0,-1),2)[0]
        assert roof.z>4.5 and abs(deck.z-.24)<.001
        result['doorways'][k]=dict(roof_z=roof.z,through_rays=20,floor=deck.z)
    for i,k in enumerate(('Wren','Bram')):
        o=only(k)
        boot=select_geo(o,lambda l,m:l=='Footwear')
        for sign in (-1,1):
            x,y=stirrup(i,sign,i==0)
            q=o.matrix_world@Vector((x,y,.0))
            upper=boot.ray_cast(q+Vector((0,0,-.1)),(0,0,1),.2)[0]
            under=floor.ray_cast(q+Vector((0,0,.15)),(0,0,-1),.2)[0]
            assert upper is not None and under is not None and abs(under.z-upper.z)<.0011,(q,upper,under)
            result['boots'].append([k,sign,under.z-upper.z])
        prop=select_geo(o,lambda l,m:l==('Wet paint' if not i else 'Toy inspection'))
        for h in (['Right hand'] if not i else ['Left hand','Right hand']):
            assert prop.overlap(select_geo(o,lambda l,m:l==h))
    seated=only('Bram')
    seat=next(o for o in roots if o['fw_code']=='Seat' and (o.location-seated.location).length<.001)
    chair=select_geo(seat)
    trousers=select_geo(seated,lambda l,m:l=='Trousers')
    assert chair.overlap(trousers)
    result['seat_contact']=len(chair.overlap(trousers))
    c=only('Songbirds')
    radius=max(float(v.xy.length) for child in c.children for v in (x.co for x in child.data.vertices))
    nearest=100.
    for o in roots:
        if o['fw_code'] in SURFACES or o==c:continue
        # A separating plane for each mesh against the cylinder swept at its height.
        gap=100.
        for m in o.children:
            pts=np.array([m.matrix_world@Vector(p) for p in m.bound_box])
            axis=pts[:,:2].mean(axis=0)-np.array(c.location[:2])
            axis/=np.linalg.norm(axis)
            radial=(pts[:,:2]-np.array(c.location[:2]))@axis
            bottom,top=pts[:,2].min(),pts[:,2].max()
            clear=min(max(radial.min()-r,bottom-zmax,zmin-top) for r,zmin,zmax in [(2.24,0,.451),(2.46,.459,.721),(radius,.721,4.06)])
            if clear<=0:
                pts=np.array([m.matrix_world@v.co for v in m.data.vertices])
                radial=(pts[:,:2]-np.array(c.location[:2]))@axis
                clear=min(max(radial.min()-r,bottom-zmax,zmin-top) for r,zmin,zmax in [(2.24,0,.451),(2.46,.459,.721),(radius,.721,4.06)])
            gap=min(gap,clear)
        if gap<nearest:nearest=gap;which=o['fw_code']
    assert nearest>0,(n,nearest,which)
    result.update(swept_radius=radius,other_bounds_gap=nearest,nearest=which)
    return result
data={n+('.glb' if raw else '.blend'):verify(n,raw) for n in BLOCKS for raw in (True,False)}
save_json('Workshop.json',data)
print('Checks',list(data),flush=True)
# Dry fit one separately distributed accessory on the 3 m snow court.
roots=opened('Carol-Square',True)
floor=select_geo(next(o for o in roots if o['fw_code']==SNOW and abs(o.location.x-12)<.01 and abs(o.location.y)<.01))
p=BASE.parent/'016-Paw-Island/Paw-Island/GLB/008-FishLatch.glb'
other=import_glb(p,False)
def cloud():
    return np.array([m.matrix_world@Vector(v) for r in other for m in [r,*r.children_recursive] if m.type=='MESH' for v in m.bound_box])
ctx.scene.frame_set(0)
c=cloud()
group=put(col('Trial only'),'Local preview',None,(0,0,0))
for r in other:r.parent=group
group.location=Vector((13.5,1.5,0))-Vector((*((c.min(axis=0)+c.max(axis=0))*.5)[:2],c[:,2].min()))
series=[]
for t in (0,6,12,18,24,30,36,42,48):
    ctx.scene.frame_set(t)
    pts=cloud()
    lo,hi=pts.min(axis=0),pts.max(axis=0)
    assert lo[0]>12 and hi[0]<15 and lo[1]>0 and hi[1]<3 and lo[2]>-.001,(t,lo,hi)
    series.append((t,lo.tolist(),hi.tolist()))
assert floor.ray_cast((13.5,1.5,1),(0,0,-1),1.1)[0] is not None
save_json('Accessory.json',dict(source=p.name,sha=sha(p),bounds=series,included=False))

