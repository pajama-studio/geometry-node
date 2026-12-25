"""Parse the GLB independently of the importer and check every written primitive."""
import os,sys,json,struct,hashlib,re,collections
from pathlib import Path
import numpy as np
base=Path(os.environ['O'])
target=Path(os.environ.get('BW_TEST_KIT',str(base/'Bellwater')))
evidence=base/'Verification'
def read(b):
    magic,version,size,n,tag=struct.unpack_from('<4sIII4s',b,0)
    assert (magic,version,size,tag)==(b'glTF',2,len(b),b'JSON')
    doc=json.loads(b[20:20+n].decode('utf-8'))
    length,typ=struct.unpack_from('<I4s',b,20+n)
    assert typ==b'BIN\0' and n%4==0 and length%4==0 and length+n+28==len(b)
    assert len(doc['buffers'])==1 and 0<=length-doc['buffers'][0]['byteLength']<4
    return doc,memoryview(b)[28+n:]
def inspect(b):
    doc,raw=read(b)
    assert doc['asset']['version']=='2.0'
    assert not any(doc.get(k) for k in ('animations','skins','textures','images','cameras','extensionsRequired'))
    assert 'uri' not in doc['buffers'][0]
    assert not re.search('[\u3040-\u30ff\u3400-\u9fff]',json.dumps(doc,ensure_ascii=False))
    def numbers(x):
        if isinstance(x,dict):
            for v in x.values():numbers(v)
        elif isinstance(x,list):
            for v in x:numbers(v)
        elif isinstance(x,float):assert np.isfinite(x)
    numbers(doc)
    views=doc['bufferViews']
    lines=[]
    for v in views:
        assert v['buffer']==0 and v['byteLength']>0 and not v.get('byteStride')
        assert v.get('byteOffset',0)%4==0 and v.get('byteOffset',0)+v['byteLength']<=len(raw)
    for a in doc['accessors']:
        assert a['count']>0 and not a.get('sparse')
        dtype,n={('VEC3',5126):('<f4',3),('SCALAR',5123):('<u2',1),('SCALAR',5125):('<u4',1)}[(a['type'],a['componentType'])]
        v=views[a['bufferView']]
        linear=v.get('byteOffset',0)+a.get('byteOffset',0)
        assert linear%np.dtype(dtype).itemsize==0
        assert a.get('byteOffset',0)+a['count']*n*np.dtype(dtype).itemsize<=v['byteLength']
        ar=np.frombuffer(raw,dtype=dtype,count=n*a['count'],offset=linear).reshape(-1,n)
        if dtype=='<f4':assert np.isfinite(ar).all()
        if 'min' in a:assert np.allclose(ar.min(0),a['min'],atol=1.e-6)
        if 'max' in a:assert np.allclose(ar.max(0),a['max'],atol=1.e-6)
        lines.append(ar)
    shaders=doc['materials'];used=set();glass={}
    for mat in shaders:
        if mat['name'] in ('BW | Pane','BW | Clear','BW | GreenGlass'):
            assert mat.get('alphaMode')=='BLEND'
            alpha=mat['pbrMetallicRoughness']['baseColorFactor'][3]
            assert .02<alpha<.64
            glass[mat['name']]=round(alpha,4)
    primitives=0;minarea=1e9;max_error=0;counts=[];nv=0
    for mesh in doc['meshes']:
        tris=0
        for p in mesh['primitives']:
            assert p.get('mode',4)==4 and not p.get('targets')
            assert 0<=p['material']<len(shaders)
            used.add(p['material'])
            attrs=p['attributes']
            assert set(attrs)=={'POSITION','NORMAL'} and 'indices' in p
            pos=lines[attrs['POSITION']].astype('float64');ns=lines[attrs['NORMAL']].astype('float64')
            assert ns.shape==pos.shape and ns.shape[1]==3
            max_error=max(max_error,float(np.abs(np.linalg.norm(ns,axis=1)-1).max()))
            ids=lines[p['indices']].reshape(-1,3)
            assert ids.max()<len(pos)
            a,c,d=pos[ids].transpose((1,0,2));minarea=min(minarea,float(np.linalg.norm(np.cross(c-a,d-a),axis=1).min()/2))
            primitives+=1;tris+=len(ids);nv+=len(pos)
        counts.append(tris)
    assert len(used)==len(shaders) and max_error<1e-4 and minarea>1e-14,(len(used),len(shaders),max_error,minarea)
    nodes=doc['nodes'];visited=set();total=0;unique=set()
    def visit(i):
        nonlocal total
        assert i not in visited and 0<=i<len(nodes)
        item=nodes[i];visited.add(i)
        if 'rotation' in item:assert abs(np.linalg.norm(item['rotation'])-1)<.0001
        if 'scale' in item:assert np.allclose(item['scale'],1.)
        for j in item.get('children',[]):visit(j)
        if 'mesh' in item:
            unique.add(item['mesh']);total+=counts[item['mesh']]
    scene=doc['scenes'][doc['scene']]
    for k in scene['nodes']:visit(k)
    assert len(visited)==len(nodes) and len(unique)==len(counts)
    return dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),materials=len(used),nodes=len(nodes),primitives=primitives,
       unique_meshes=len(counts),stored_triangles=sum(counts),placed_triangles=total,encoded_vertices=nv,min_area_m2=minarea,
       largest_normal_length_error=max_error,glass=glass,optional_extensions=doc.get('extensionsUsed',[]))
def run():
    files=sorted((target/'GLB').rglob('*.glb'))
    results={}
    for file in files:
        result=inspect(file.read_bytes());results[file.relative_to(target).as_posix()]=result
    assert len(files)==74
    data=bytearray(files[0].read_bytes());doc,raw=read(data)
    acc=doc['accessors'][doc['meshes'][0]['primitives'][0]['indices']]
    v=doc['bufferViews'][acc['bufferView']]
    loc=v.get('byteOffset',0)+acc.get('byteOffset',0)
    raw[loc:loc+6]=b'\0'*6
    try:inspect(data)
    except AssertionError:pass
    else:raise AssertionError('Corrupted triangle escaped detection')
    (evidence/'GLB-data.json').write_text(json.dumps(dict(files=results,downloads={p.name:inspect(p.read_bytes()) for p in sorted((Path(os.environ['W'])/'downloads').glob('*.glb'))},negative_sample='Rejected duplicate indices producing a degenerate triangle'),indent=1))
    print(len(files),min(r['min_area_m2'] for r in results.values()),max(r['largest_normal_length_error'] for r in results.values()))
if __name__=='__main__':run()

