"""Read every GLB without a 3D importer, then test the same checks against deliberate faults."""
import os,struct,csv,json,math,hashlib,subprocess,re
from pathlib import Path
from collections import Counter
import numpy as np
K=Path(os.environ["K"])
R=Path(os.environ['O'])/'Verification'
COMPONENT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}
WIDTH={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def path(p):return p.relative_to(K).as_posix()
def closely_equal(a,b,limit):return np.abs(a-b).max()<limit
def read(data):
    magic,version,size=struct.unpack_from('<4sII',data)
    assert magic==b'glTF' and size==len(data) and version==2,'file length or header'
    n,typ=struct.unpack_from('<I4s',data,12)
    assert typ==b'JSON' and n%4==0
    doc=json.loads(data[20:20+n])
    base=28+n
    n,typ=struct.unpack_from('<I4s',data,base-8)
    assert typ==b'BIN\0' and n%4==0 and n+base==len(data)
    assert len(doc['buffers'])==1 and 'uri' not in doc['buffers'][0] and n-3<=doc['buffers'][0]['byteLength']<=n
    assert not doc.get('images') and not doc.get('textures')
    def accessor(index):
        d=doc['accessors'][index]
        bw=doc['bufferViews'][d['bufferView']]
        start=bw.get('byteOffset',0)
        assert bw.get('buffer',0)==0 and start+bw['byteLength']<=n
        w=WIDTH[d['type']];count=d['count']
        dt=np.dtype(COMPONENT[d['componentType']])
        stride=bw.get('byteStride',w*dt.itemsize)
        offset=d.get('byteOffset',0)
        assert count>0 and (count-1)*stride+w*dt.itemsize+offset<=bw['byteLength']
        return np.ndarray(shape=(count,w),buffer=data,offset=base+start+offset,strides=(stride,dt.itemsize),dtype=dt)
    return doc,accessor
def check(data,file):
    doc,ac=read(data)
    all_tris=0;smallest=math.inf
    materials=doc['materials'];mesh_count=len(doc['meshes'])
    palette=[]
    for m in materials:
        col=m['pbrMetallicRoughness'].get('baseColorFactor',[1.,1.,1.,1.])
        assert max(col[:3])-min(col[:3])<.00001 and col[3]==1.,'non-neutral material'
        palette.append(m['name'])
    nodes=doc['nodes']
    for n in nodes:
        for typ in ['translation','rotation','scale','matrix']:
            if typ in n:assert all(math.isfinite(v) for v in n[typ])
    actor=bool(doc.get('skins'))
    if actor:
        assert mesh_count==1 and len(materials)==1 and palette==['Graphite']
        assert len(doc['skins'])==1
        skin=doc['skins'][0];joints=skin['joints']
        assert len(set(joints))==65
        mats=ac(skin['inverseBindMatrices'])
        assert mats.shape==(65,16) and np.isfinite(mats).all()
        assert np.min(np.abs(np.linalg.det(mats.reshape(-1,4,4))))>.98
        names=[nodes[i]['name'] for i in joints]
        name=file.stem.split('-')[0]
        hierarchy=list(csv.DictReader((K/'Data'/'Runners'/(name+'-Skeleton.csv')).open()))
        assert set(names)=={b['Joint'] for b in hierarchy}
        parent={child:p for p,n in enumerate(nodes) for child in n.get('children',[])}
        for b in hierarchy:
            if b['Parent']:assert nodes[parent[joints[names.index(b['Joint'])]]]['name']==b['Parent']
        used=set()
    for mesh in doc['meshes']:
        for prim in mesh['primitives']:
            assert prim.get('mode',4)==4 and prim['material']<len(materials)
            attrs=prim['attributes']
            v=ac(attrs['POSITION']);norm=ac(attrs['NORMAL'])
            assert np.isfinite(v).all() and np.isfinite(norm).all() and len(norm)==len(v)
            assert closely_equal(np.linalg.norm(norm,axis=1),1.,.0002),'normal length'
            idx=ac(prim['indices']).reshape(-1,3)
            assert idx.max()<len(v) and idx.min()>=0,'mesh index'
            tv=v[idx].astype('f8')
            area=np.linalg.norm(np.cross(tv[:,1]-tv[:,0],tv[:,2]-tv[:,0]),axis=1)/2
            smallest=min(smallest,float(area.min()))
            assert area.min()>1e-10,'triangle area'
            all_tris+=len(idx)
            if actor:
                j=ac(attrs['JOINTS_0']);w=ac(attrs['WEIGHTS_0'])
                assert w.shape==j.shape==(len(v),4) and 'JOINTS_1' not in attrs
                assert j.min()>=0 and j.max()<len(joints),'joint index'
                assert np.isfinite(w).all() and w.min()>=0. and w.max()<=1.00001 and closely_equal(w.sum(axis=1),1.,.00001),'weight sum'
                used.update(names[q] for q in np.unique(j[w>0.]))
    stats=dict(meshes=mesh_count,unique_mesh_triangles=all_tris,min_area_m2=smallest,materials=palette)
    if not actor:return stats
    assert len(used)==52 and used=={b['Joint'] for b in hierarchy if b['Type']=='Skin'}
    assert all_tris==9418
    clips=doc.get('animations',[])
    expected={'Ready':90,'Walk':28,'Run':18,'Crouch':60,'Sneak':28,'Jump':21,'Fall':30,'Land':9,'Signal':72}
    if file.stem.endswith('-Bind'):assert not clips
    else:assert [c['name'] for c in clips]==list(expected)
    stats.update(joints=len(joints),weighted=len(used),clips={})
    for clip in clips:
        ends=[];labels=set()
        for ch in clip['channels']:
            sm=clip['samplers'][ch['sampler']]
            target=ch['target'];key=target['path']
            assert target['node'] in joints and key in ('translation','rotation','scale')
            times=ac(sm['input'])[:,0]
            values=ac(sm['output'])
            assert np.isfinite(times).all() and np.isfinite(values).all() and len(times)==len(values)
            assert np.min(times)>=0. and np.all(np.diff(times)>0.),'key order'
            if key=='rotation':assert closely_equal(np.linalg.norm(values,axis=1),1.,.00005),'rotation length'
            label=(target['node'],key)
            assert label not in labels
            labels.add(label)
            ends.append(float(times[-1]))
        assert abs(max(ends)-expected[clip['name']]/30)<.00001
        stats['clips'][clip['name']]=len(labels)
    return stats
def faulty(file):
    cases=[]
    for issue,attr in [('joint index','JOINTS_0'),('weight sum','WEIGHTS_0'),('normal length','NORMAL')]:
        data=bytearray(file.read_bytes());doc,ac=read(data)
        stream=doc['meshes'][0]['primitives'][0]['attributes'][attr]
        ac(stream)[0,:]=200 if attr=='JOINTS_0' else 0
        try:check(data,file)
        except AssertionError as exc:
            assert str(exc)==issue,exc
            cases.append(issue)
    assert len(cases)==3
    return cases
def run():
    files=sorted(K.rglob('*.glb'));assert len(files)==138
    results={}
    for p in files:
        try:results[path(p)]=check(p.read_bytes(),p)
        except:print('Review',path(p),flush=True);raise
    issues=faulty(K/'Godot/Assets/Runners/Pace.glb')
    info=json.loads((K/'Data/Modules.json').read_text())
    assert len(info)==121 and sum(bool(o['collision']) for o in info)==109
    for o in info:assert results['Godot/Assets/Parts/'+o['key']+'.glb']['unique_mesh_triangles']==o['triangles']
    reports=dict(models=len(files),runners=6,all_neutral=True,rejected_faults=issues,assets=results)
    (R/'GLB-audit.json').write_text(json.dumps(reports,indent=2))
    print('Direct GLB audit passed',len(files),'Negative controls',issues,flush=True)
if __name__=='__main__':run()

