"""Match the orthographic plan renders with a per-pixel ray-cast module index."""
import base64,struct,sys,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
SOURCE=Path(os.environ.get('WH_TEST_KIT',str(KIT)))
N=1320
SPAN=47.392
def bake(key):
    r=load_native(key,SOURCE)
    m=Measured(r)
    tree=m.pick(range(len(r)))
    owners=np.concatenate([np.full(len(tri),i+1,dtype=np.uint16) for i,rows in m.parts.items() for v,tri in rows])
    assert len(owners)==m.count
    axis=[13.5+SPAN*((j+.5)/N-.5) for j in range(N)]
    # The image and its picking grid use the same camera, centre and projection.
    def hit(x,y):
        idx=tree.ray_cast((x,y,17.),(0,0,-1),20.)[2]
        return owners[idx] if idx is not None else 0
    a=np.fromiter((hit(x,y) for y in reversed(axis) for x in axis),np.uint16,count=N*N)
    assert not a.reshape(N,N)[:15].any()
    assert int(a.max())<=len(r)
    unique,pixel_count=np.unique(a,return_counts=True)
    ids=set(map(int,unique))
    starts=np.concatenate(([0],np.flatnonzero(a[1:]!=a[:-1])+1))
    counts=np.diff(np.append(starts,len(a)))
    assert max(counts)<65536
    out=np.stack((counts,a[starts]),1).astype('<u2').tobytes()
    sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
    groups={int(i):int(n) for i,n in zip(unique,pixel_count)}
    print('PICK',key,'pixels',a.size,'groups',len(ids)-1,'hidden',len(r)+1-len(ids),'bytes',len(out),flush=True)
    stats={'name':key,'span_m':SPAN,'centre_m':[13.5,13.5],'edge':N,'pixels':a.size,'instances':len(r),
       'sha256':sha(SOURCE/'Scenes'/(key+'.blend')),'ids_with_pixels':len(ids)-1,
       'hidden_ids':[i for i in range(1,len(r)+1) if not groups.get(i)],'counts':groups}
    (WORK/'checks'/(key+'-rle.txt')).write_text(base64.b64encode(out).decode('ascii'))
    return stats
if __name__=='__main__':
    reports=[bake(k) for k in BLOCKS]
    (CHECK/'Plan-picking.json').write_text(json.dumps(reports,indent=1))

