"""Evaluate the manufactured shapes, not just nominal lengths."""
from pathlib import Path
import os,sys,json
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parent))
# Load the buyer's copy first when testing an extracted release.
sys.dont_write_bytecode=True
if os.environ.get("WH_TEST_KIT"):
    sys.path.insert(0,str(Path(os.environ["WH_TEST_KIT"])/"Add-on"))
    import wheelhouse
    assert Path(wheelhouse.__file__).read_bytes()==Path(__file__).with_name("wheelhouse.py").read_bytes()
from studio import *
from shells import *

def projected(g,lay,fn=lambda i:True):
    ids={v for i,x in enumerate(g.lay) if x==lay and fn(i) for v in g.fs[i]}
    return g.world[sorted(ids)] if ids else None
def review(s,g,c,spin=False,verbose=False):
    hits=Counter()
    for k,pairs in g.hits.items():
        a,b=k
        for i,j in pairs:
            f,h=g.mat[i],g.mat[j]
            should=False
            # Hub hardware intentionally captures the axle. Inspect moving surfaces beyond the flanges.
            if a in ('Rear wheel','Front wheel'):
                origin=Vector(c.origins[a])
                hot=max(hypot(g.pts[v].x-origin.x,g.pts[v].z-origin.z) for v in g.fs[i])
                if hot>.059: should=True
            if a in ('Front guard','Rear guard') and (b not in ('Steerer','Chassis','Drive','Rack','Carrier')):
                should=True
            if a in ('Front guard','Rear guard') and f not in ('Chrome','Gunmetal','Alloy','Hub'):
                should=True
            if b=='Rear load' and a not in ('Rack',):should=True
            if a=='Centre stand' and b not in ('Chassis',):should=True
            if b=='Centre stand' and a not in ('Chassis',):should=True
            if b=='Cargo box' and a!='Cargo deck':should=True
            if b=='Cargo deck' and a not in ('Chassis',):should=True
            if b=='Basket' and a!='Carrier':should=True
            if a=='Drive' and b!='Crankset' and f!='Gunmetal':should=True
            if b=='Drive' and a not in ('Rear wheel','Rear guard') and h!='Gunmetal':should=True
            if a=='Crankset' and b not in ('Chassis','Drive'):should=True
            if b=='Crankset' and a not in ('Chassis','Drive'):should=True
            if a=='Saddle' and b not in ('Chassis',):should=True
            if b=='Bell' and a!='Handlebar':should=True
            if a=='Bell':should=True
            if should:
                key=(a,b,f,h)
                if verbose and not hits[key]:print('Suspicious',k,f,h,g.desc(i)[2],g.desc(j)[2])
                hits[key]+=1
    def fail(t):hits[t]+=1
    data=dict(model=s.model,load=s.load,parameters=asdict(s),triangles=len(g.fs),wheels=[],issues=g.issues[:],groups=len(g.groups),bounds=g.bounds)
    # Every spoke starts in a flange and ends inside the metal rim.
    for n,(O,r) in enumerate([((0,c.R),c.R),((c.front,c.F),c.F)]):
        lay=('Rear wheel','Front wheel')[n]
        pts=projected(g,lay)
        radius=np.linalg.norm(pts[:,(0,2)]-np.array(O),axis=1)
        if abs(min(pts[:,2]))>1.e-5 or abs(max(radius)-r)>1.e-5:fail('Wheel height')
        ty=projected(g,lay,lambda i:g.mat[i] in ['Tread','Rubber'])
        d=ty[ty[:,2].argmin()]
        if abs(d[0]-O[0])>1.e-5 or abs(d[1])>.001:fail('Wheel contact')
        if s.fenders:
            guard=projected(g,lay.replace('wheel','guard'),lambda i:g.mat[i]==c.paint)
            g0=np.linalg.norm(guard[:,(0,2)]-np.array(O),axis=1).min()-r
            if g0<.009:fail('Guard gap')
        else:g0=None
        hubs=set();spokes=set();rims=set();misc=set()
        for sh,q in g.locators.items():
            if g.lay[q]!=lay:continue
            mat=g.mat[q]
            if mat=='Chrome':hubs.add(sh)
            if mat=='Silver':spokes.add(sh)
            if mat==('Gunmetal' if c.thin else 'Alloy'):rims.add(sh)
        spokepts=defaultdict(set)
        for i,sh in enumerate(g.ids):
            if sh in spokes:spokepts[sh].update(g.fs[i])
        needles=set()
        for sh,idx in spokepts.items():
            points=g.world[sorted(idx)]
            ds=np.linalg.norm(points[:,(0,2)]-np.array(O),axis=1)
            if ds.max()-ds.min()>.11:needles.add(sh)
        hubgrid=tree(g.pts,[g.fs[i] for i,sh in enumerate(g.ids) if sh in hubs])
        rimgrid=tree(g.pts,[g.fs[i] for i,sh in enumerate(g.ids) if sh in rims])
        ix=[i for i,sh in enumerate(g.ids) if sh in needles]
        sg=tree(g.pts,[g.fs[i] for i in ix])
        hfound={g.ids[ix[i]] for i,j in sg.overlap(hubgrid)}
        rfound={g.ids[ix[i]] for i,j in sg.overlap(rimgrid)}
        if len(hfound)!=c.spokes or len(rfound)!=c.spokes:fail(f'Spoke ends {len(hfound)} {len(rfound)}')
        data['wheels'].append(dict(name=lay,contact=at(d),guard_min_vertex_gap_mm=round(1000*g0,4) if s.fenders else None,
             hub_contacts=len(hfound),rim_contacts=len(rfound),radius_m=round(max(radius),6)))
    if s.stand:
        feet=projected(g,'Centre stand',lambda i:g.mat[i]=='Rubber')
        if any(abs(min(feet[feet[:,1]*signe>0,2]))>.00001 for signe in [-1,1]):fail('Stand height')
    if spin:
        for arm in ('Front wheel','Rear wheel','Crankset'):
            origin=Vector(c.origins[arm])
            if arm=='Crankset':
                wanted=lambda lay,m:lay in ('Centre stand','Rack','Rear load','Basket','Cargo box','Cargo deck','Front guard','Rear guard','Steerer','Lamp')
                extra=lambda i:False
            else:
                wanted=lambda lay,m:lay!=arm
                extra=lambda i: max(hypot(g.pts[q].x-origin.x,g.pts[q].z-origin.z) for q in g.fs[i])<.059
            others=g.gather(wanted)
            faces=[g.fs[i] for i,v in enumerate(g.lay) if v==arm and not extra(i)]
            # Reindex the animated part, never weld vertices between solids.
            vs=sorted({q for f in faces for q in f});table={p:i for i,p in enumerate(vs)}
            pts=g.world[vs];fs=[tuple(table[q] for q in f) for f in faces]
            minz=1.e6
            for i in range(36):
                rot=np.array(Matrix.Rotation(i*TAU/36,3,'Y'))
                ps=(pts-np.array(origin))@rot.T+np.array(origin)
                if arm=='Crankset':minz=min(minz,float(ps[:,2].min()))
                inter=tree(ps.tolist(),fs).overlap(others)
                if inter:
                    fail('Sweep '+arm+' '+str(i*10))
                    if verbose:print(arm,i*10,'obstruction',at(ps[fs[inter[0][0]][0]]))
                    break
            if arm=='Crankset':
                data['min_crank_z_m']=round(minz,6)
                if minz<.06:fail('Crank height')
    if len(g.groups)!=1:fail('Disconnected')
    if hits:data['issues']+=[str(m) for m,n in hits.items()]
    return data

def inspect(s,spin=False,verbose=False):
    b,c=compose(s)
    meshes=anchored(b,c.name)
    g=Audit(rawdata(meshes),not verbose)
    row=review(s,g,c,spin,verbose)
    for m in meshes.values():bpy.data.meshes.remove(m)
    if row['issues']:print('FIX',s.model,s.load,s.reach,s.rubber,s.post,s.rise,'groups',len(g.groups),row['issues'],flush=True)
    else:print('OK',s.model,s.load,s.reach,s.rubber,s.post,s.rise,flush=True)
    return row

def run(arg):
    from itertools import product
    cases=[]
    for k in MODELS:
        s=Spec.preset(k)
        if arg=='full':
            # Every corner of the four controls, for every valid load. Exercise
            # the eight switch states at neutral size with a rotating palette.
            for load in LOADS[k]:
                stock=replace(s,load=load)
                for r in product(*RANGES.values()):
                    cases.append(replace(stock,**dict(zip(RANGES,r)),fenders=True,stand=True,bell=True))
                for colour,(f,st,b) in zip(PAINTS,product((True,False),repeat=3)):
                    cases.append(replace(stock,paint=colour,fenders=f,stand=st,bell=b))
                for fractions in ((.15,.71,.17,.79),(.49,.39,.62,.53),(.94,.19,.91,.11)):
                    cases.append(replace(stock,**{key:lo+x*(hi-lo) for (key,(lo,hi)),x in zip(RANGES.items(),fractions)}))
        cases.append(s)
        if arg!='quick':
            for load in LOADS[k]:
                for scale in [0,1]:
                    cases.append(replace(s,load=load,fenders=True,bell=True,**{k:v[scale] for k,v in RANGES.items()}))
                if arg=='full':
                    cases.append(replace(s,load=load,fenders=False,stand=False,bell=False))
                    for sign in (0,1):
                        cases.append(replace(s,load=load,fenders=True,rubber=RANGES['rubber'][sign],rise=RANGES['rise'][1-sign],
                                           reach=RANGES['reach'][1-sign],post=RANGES['post'][sign]))
            if arg=='full':
                for r in product(*RANGES.values()):cases.append(replace(s,**dict(zip(RANGES,r))))
    rows=[inspect(s,arg=='full' and (s.model in MODELS and (s==Spec.preset(s.model) or s.rubber>1 and s.reach<0)),arg!='full') for s in dict.fromkeys(cases)]
    path=(CHECK if arg=='full' else WORK/'checks')/('Wheel-checks-'+arg+'.json')
    path.write_text(json.dumps(rows,indent=1))
    print('Cases',len(rows),'Failed',sum(bool(v['issues']) for v in rows),flush=True)
    if any(r['issues'] for r in rows):raise ValueError('Mechanical issues remain')
if __name__=='__main__':run(sys.argv[-1])

