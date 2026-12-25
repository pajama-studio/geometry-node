"""Check evaluated shots against the re-opened private takes, not unposed rigs."""
from stories import *
from spotcheck import Geo
from itertools import combinations
from bpy_extras.object_utils import world_to_camera_view
def result(key,fast=False):
    s=loadshoot(key);s.frame_set(1)
    cameras=[o for o in s.objects if o.type=='CAMERA']
    print('REOPEN',key,len(cameras),'angles',s.frame_end,'frames',flush=True)
    subjects=[o for o in s.objects if o.type=='MESH' and o.get('Cast')]
    actors={o.get('Cast') for o in subjects}
    passes=[]
    for o in s.objects:
        if o.type=='ARMATURE':
            assert len(o.data.bones)==46
            passes.append(dict(name=o.name,number=o['Cast number'],action=o['Performance'],start=o['At'],rate=o['Rate'],offset=o['Offset']))
    assert len(subjects)==len(actors)*12
    other=[o for o in s.objects if o.type=='MESH' and not o.get('Cast') and not o.hide_render]
    print('CAST',passes,'sets',len(other),flush=True)
    nodes={o.name:Geo(o)for o in other+subjects}
    measured=defaultdict(list);at={};miss=defaultdict(list)
    movers=[o for o in s.objects if o.type=='MESH' and (o.get('Cast') or (o.animation_data and o.animation_data.action) or o.parent or o.data.shape_keys)]
    outer=[(a,b) for a,b in combinations(list(nodes.values()),2)if (a.o.get('Cast') or b.o.get('Cast')) and a.o.get('Cast')!=b.o.get('Cast')]
    props=[(a,b) for a,b in combinations(list(nodes.values()),2) if not (a.o.get('Cast') or b.o.get('Cast')) and (a.o in movers or b.o in movers or a.o.get('Source prop') or b.o.get('Source prop'))]
    views={};lowest=defaultdict(list);contacts={};paws=defaultdict(list)
    frms=sorted({1,s.frame_end,*[o['Frame'] for o in cameras],*range(1,s.frame_end,7)}) if fast else range(1,s.frame_end+1)
    for f in frms:
        s.frame_set(f);ctx.view_layer.update()
        for o in movers:nodes[o.name].refresh()
        for a,b in outer+props:
            if f!=1 and a.o not in movers and b.o not in movers:continue
            contact=a.check(b,tol=.000024)
            if contact:
                label=a.o.name+' ↔ '+b.o.name
                measured[label].append([f,len(contact)])
                if label not in at:
                    aa,bb=contact[0]
                    at[label]=[np.round(q.xyz[list(q.faces[h])].mean(0)*1000,3).tolist() for q,h in ((a,aa),(b,bb))]
        for name in actors:
            obs=[o for o in subjects if o['Cast']==name]
            v=np.concatenate([nodes[o.name].xyz for o in obs])
            lowest[name].append(round(float(np.min(v[:,2]))*1000,4))
            assert np.isfinite(v).all()
            for c in cameras:
                master=(c.name==key)
                if not master and f!=c['Frame']:continue
                r=1/c['Aspect']
                transform=c.matrix_world.inverted()
                m=np.array(transform);v1=v@m[:3,:3].T+m[:3,3]
                xy=v1[:,:2]*np.array([1,1/r])[None,:]*c.data.lens/c.data.sensor_width/(-v1[:,2,None])+.5
                bounds=[*xy.min(axis=0),*xy.max(axis=0)]
                if c['Section']=='master' and min(*bounds[:2],1.-bounds[2],1.-bounds[3])<.0:miss[c.name+' '+name].append(f)
                if f==c['Frame']:views.setdefault(c.name,{})[name]=np.round(bounds,5).tolist()
    print('LIMITS',views,flush=True);print('OFFSCREEN',[(k,len(v),v[0],v[-1])for k,v in miss.items()],flush=True)
    print('HITS',[(k,len(v),v[0],v[-1])for k,v in measured.items()],flush=True)
    print('BASE',[(k,min(v),max(v))for k,v in lowest.items()],flush=True)
    put(ST/'qa'/(key+('-draft'if fast else '')+'.json'),dict(stage=key,frames=len(frms),nominalFrames=s.frame_end,players=passes,cast=sorted(actors),otherObjects=len(other),crossings=measured,firstTriangleCentersMM=at,lowMM=lowest,views=views,offscreen=miss))
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for key in args[1:] or TAKES:result(key,args[0]=='fast')

