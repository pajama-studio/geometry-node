"""Match each oriented triangle in the native library to its GLB counterparts without welding seams."""
from pathlib import Path
import sys,hashlib,struct
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
def faces(layer,corrupt=False):
    m=layer.data
    n=len(m.loop_triangles)
    count=len(m.vertices)
    pts=np.empty(count*3,dtype=np.float32)
    m.vertices.foreach_get('co',pts)
    pts[pts==0]=0.0
    # Index by actual coordinates and material. Rotations ABC, BCA, CAB agree, ACB does not.
    pt=pts.view(dtype='V12')
    idx=np.empty(3*n,dtype=np.int32)
    m.loop_triangles.foreach_get('vertices',idx)
    idx=idx.reshape(n,3)
    if corrupt:idx[0,1],idx[0,2]=int(idx[0,2]),int(idx[0,1])
    colour=np.empty(n,np.int32)
    m.loop_triangles.foreach_get('material_index',colour)
    mats=[m.name.split(' | ')[-1].split('.')[0]+'::'+str(m.get('bw_pigment')) for m in m.materials]
    swatches=[hashlib.sha256(c.encode()).digest() for c in mats]
    points=[p.tobytes() for p in pt]
    rows=[]
    for (a,b,c),i in zip(idx,colour):
        p,q,r=points[a],points[b],points[c]
        assert p!=q and p!=r and q!=r
        rows.append(min(p+q+r,q+r+p,r+p+q)+swatches[i])
    return [n,hashlib.sha256(b''.join(sorted(rows))).hexdigest()]
def fingerprints(o):
    return {c['bw_layer']:faces(c) for c in o.children if c.type=='MESH'}
def match(name,want,actual):
    assert set(want)==set(actual),name
    for k in want:assert want[k]==actual[k],(name,k,want[k],actual[k])
if __name__=='__main__':
    full=native('Modules')
    key=next(c for r in full if r['bw_code']=='Inez' for c in r.children if c['bw_layer']=='Right hand')
    assert faces(key)!=faces(key,True)
    maps={o['bw_code']:fingerprints(o) for o in full}
    expected={k:sum(v[0] for v in m.values()) for k,m in maps.items()}
    tests={}
    for o in opened('Modules',True):
        k=o['bw_code']
        match(k,maps[k],fingerprints(o))
    for k in maps:
        obj,=opened(k,True,True)
        match(k,maps[k],fingerprints(obj))
        tests[k]=dict(triangles=expected[k],layers=len(maps[k]),sha256=sha(path_for(k,part=True)),matches=True)
    assert len(tests)==68
    print('Oriented triangle and pigment matches',len(tests),sum(expected.values()))
    save_json('Oriented-faces.json',dict(modules_blend=sha(path_for('Modules')),modules_glb=sha(path_for('Modules',True)),
      negative='Detected one reversed triangle in the crank hand without changing its positions.',count=len(tests),triangles=sum(expected.values()),
      method='Cyclic order of unrounded local triangle position triples plus material name and pigment, per layer. Separate GLB normals at hard edges remain separate.',
      library_and_individual_matches=tests))
