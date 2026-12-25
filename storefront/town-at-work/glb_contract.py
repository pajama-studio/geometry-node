"""Inspect the binary data in the buyer's extracted assets. Requires NumPy."""
import sys,os,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from catalogue import *
def check(path,actor):
    blob=path.read_bytes();d=parse(blob)
    n=struct.unpack_from('<I',blob,12)[0]
    assert len(d['buffers'])==1 and 'uri' not in d['buffers'][0]
    assert struct.unpack_from('<I',blob,24+n)[0]==5130562
    binary=memoryview(blob)[n+28:]
    arrays=[]
    for a in d['accessors']:
        view=d['bufferViews'][a['bufferView']]
        dt={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        size={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]
        assert 'byteStride' not in view
        count=a['count']*size;start=view.get('byteOffset',0)+a.get('byteOffset',0)
        v=np.frombuffer(binary,dtype=dt,count=count,offset=start).reshape(-1,size)
        assert v.nbytes<=view['byteLength'] and np.isfinite(v).all()
        if 'max'in a:assert np.allclose(v.max(axis=0),a['max'])
        if 'min'in a:assert np.allclose(v.min(axis=0),a['min'])
        arrays.append(v)
    vcount=tcount=0
    min_area=1e9
    weight=0
    for m in d['meshes']:
        for primitive in m['primitives']:
            assert primitive.get('mode',4)==4 and primitive['material']<len(d['materials'])
            attrs={k:arrays[i] for k,i in primitive['attributes'].items()}
            pts=attrs['POSITION'].astype(float);ix=arrays[primitive['indices']].reshape(-1,3).astype('i8')
            assert ix.max()<len(pts)and ix.min()>=0
            assert np.max(abs(np.linalg.norm(attrs['NORMAL'],axis=1)-1))<.001
            area=.5*np.linalg.norm(np.cross(pts[ix[:,1]]-pts[ix[:,0]],pts[ix[:,2]]-pts[ix[:,0]]),axis=1)
            assert area.min()>1e-10
            min_area=min(min_area,float(area.min()))
            tcount+=len(ix);vcount+=len(pts)
            if actor:
                assert attrs['JOINTS_0'].max()<57
                w=attrs['WEIGHTS_0']
                assert w.shape==(len(pts),4)and w.min()>=0 and w.max()<=1
                weight=max(weight,float(np.max(abs(w.sum(axis=1)-1.))))
                assert weight<.00001
            else:assert 'WEIGHTS_0'not in attrs
    if actor:
        assert len(d['animations'])==2 and len(d['meshes'])==10 and len(d['skins'][0]['joints'])==57
        for a,k in zip(d['animations'],(97,33)):
            assert a['channels']and len(a['channels'])==len(a['samplers'])
            for ch in a['channels']:
                assert ch['target']['node']in d['skins'][0]['joints']
                s=a['samplers'][ch['sampler']];t,v=arrays[s['input']],arrays[s['output']]
                assert len(t)==len(v)==k and np.max(abs(t[:,0]-np.arange(k)/24))<1e-6
                assert np.array_equal(v[0],v[-1])and s['interpolation']=='LINEAR'
                if ch['target']['path']=='rotation':assert np.max(abs(np.linalg.norm(v,axis=1)-1))<1e-5
    else:assert not d.get('skins') and not d.get('animations') and len(d['meshes'])==1
    return dict(sha256=digest(path),triangles=tcount,vertices=vcount,min_area_sq_m=min_area,weight_error=weight)
if __name__=='__main__':
    root=WORK/'Readback/Town-at-Work';reports={}
    for file in sorted(root.rglob('*.glb')):reports[file.relative_to(root).as_posix()]=check(file,file.parent.name=='Characters')
    assert len(reports)==200
    write(CHECK/'GLB-buffers.json',reports)
    for k in ('Characters','Equipment'):
        data=[s for name,s in reports.items()if name.startswith(k)]
        print(k,len(data),sum(s['triangles']for s in data),sum(s['vertices']for s in data),min(s['min_area_sq_m']for s in data),max(s['weight_error']for s in data))

