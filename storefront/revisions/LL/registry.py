"""Model registration, metric poses and linked instances for the nine collections."""
from studio import *
from surfaces import *
from hands import hand_groups
from collections import Counter,defaultdict,namedtuple
from functools import lru_cache
import numpy as np

# All eight programmes have their own architecture, people and object collections.
SETS=['Common','Railway','Post','Books','Glasshouse','Mill','Photo','Tailor','Inn']
THEMES=SETS[1:]
TITLES=['The Green','Clockwater Station','Parcel Post','Ink and Paper','Palm House',
        'Mill and Oven','Silverlight Studio','Needle and Thread','Lakeside Inn']
SHORT={'Common':'G','Railway':'R','Post':'P','Books':'B','Glasshouse':'V','Mill':'M','Photo':'F','Tailor':'T','Inn':'I'}
ROOT=Path(__file__).resolve().parent
Metadata=namedtuple('Metadata','set kind make note lot lights')
PARTS={}
def part(family,code,kind,description,lot=None,lights=()):
    def register(func):
        assert code not in PARTS and family in SETS and len(code)<32 and code.isascii()
        assert ' ' not in code
        PARTS[code]=Metadata(family,kind,func,description,lot,lights)
        return func
    return register

def suite(group):
    return lambda code,kind,desc,lot=None,lights=():part(group,code,kind,desc,lot,lights)
common,rail,postal,books,garden,mill,photo,tailor,inn=map(suite,SETS)
SURF=set()
def floor_tile(func):
    key=next(k for k,r in PARTS.items() if r.make==func)
    SURF.add(key)
    return func
for key,note in zip(SURFACES,('Road strip. Traffic runs along local X.','Corner with four painted crossings.',
    'Straight sidewalk. Kerb faces local south.','Corner sidewalk. Kerbs face south and west.','Flat stone paving for a foundation or plaza.')):
    floor_tile(common(key,'Ground',note,(6 if key==CROSS else 3,6 if key in (CROSS,ROAD) else 3))(lambda b,k=key:mesh_tile(b,k)))
Row=namedtuple('Row','code x y yaw z')
def rec(code,x=0,y=0,a=0,z=0):return Row(code,x,y,a,z)
def turned(r,x=0,y=0,a=0,z=0):
    t=radians(a)
    return rec(r.code,x+r.x*cos(t)-r.y*sin(t),y+r.x*sin(t)+r.y*cos(t),r.yaw+a,r.z+z)
def group(rows,x=0,y=0,a=0,z=0):return [turned(r,x,y,a,z) for r in rows]
def site(k,x,y,a=0,z=0):
    w,d=PARTS[k].lot
    assert a%90==0
    j=int(a/90)%4
    return rec(k,x+(0,d,w,0)[j],y+(0,0,d,w)[j],a,z)
def plane(x,y,n,m,k=SQUARE):return [rec(k,x+i*3,y+j*3) for j in range(m) for i in range(n)]

def make(k,grounded=True):
    b=Builder()
    r=PARTS[k]
    b.layer=r.kind
    r.make(b)
    if grounded and k not in SURF:
        z=min(q.z for vs,*_ in b.layers.values() for q in vs)
        assert abs(z)<.45,(k,z)
        for vs,*_ in b.layers.values():
            for v in vs:v.z-=z
    return b.pack(k)

def create(records,library=False,lighting=True):
    cache={}
    groups={}
    roots=[]
    for i,record in enumerate(records):
        code,x,y,a,z=record
        r=PARTS[code]
        category=r.set+' | '+r.kind
        if category not in groups:
            groups[category]=col('%02d '%SETS.index(r.set)+category)
        g=groups[category]
        if code not in cache:
            cache[code]=make(code)
            if library:
                group=bpy.data.collections.new('LL | '+code)
                group.use_fake_user=True
                asset=assemble(group,code,cache[code])
                asset['ll_code']=code
                asset['ll_family']=r.set
                if r.kind=='People':hand_groups(asset)
                group.asset_mark()
                group.asset_data.description=r.note
                group.asset_data.author='Pajama Miniatures'
                for tag in [r.set,r.kind]:group.asset_data.tags.new(tag)
        ob=assemble(g,code,cache[code],(x,y,z),radians(a))
        if r.kind=='People':hand_groups(ob)
        ob['ll_code']=code
        ob['ll_id']=i+1
        ob['ll_family']=r.set
        ob['ll_note']=r.note
        if lighting:
            for px,py,pz,energy in r.lights:
                point(g,(px,py,pz),energy,.54,(1.,.768,.527),ob)
        roots.append(ob)
    ctx.view_layer.update()
    return roots

def bounds_of(roots):
    pieces=[]
    for root in roots:
        for ob in root.children:
            if ob.type!='MESH':continue
            xyz=np.empty(len(ob.data.vertices)*3,dtype=np.float32)
            ob.data.vertices.foreach_get('co',xyz)
            M=np.array(ob.matrix_world)
            pieces.append(xyz.reshape((-1,3)) @ M[:3,:3].T + M[:3,3])
    return np.concatenate(pieces)
def framing(cloud,eye,aspect=1.25,margin=1.1):
    eye=Vector(eye).normalized()
    R=np.eye(3) if eye.x==eye.y==0 else np.array((-eye).to_track_quat('-Z','Y').to_matrix())
    view=cloud@R
    lo,hi=view.min(0),view.max(0)
    middle=(lo+hi)*.5@R.T
    span=float(max(hi[0]-lo[0],aspect*(hi[1]-lo[1]))*margin)
    return middle.tolist(),eye*(1.34*span),span

def studio_for(roots,eye=(.7,-1.31,.685),width=1680,height=1296,margin=1.121,paper='Paper',base=None):
    cloud=bounds_of(roots)
    target,delta,span=framing(cloud,eye,width/height,margin)
    if base is None:base=float(cloud[:,2].min())-.001
    return studio(target,delta,span,base,paper,w=width,h=height)

