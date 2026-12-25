"""Inventory check on the actual delivery GLBs, independent of the construction functions."""
from pathlib import Path
import sys,os,struct,hashlib,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from mathutils import Matrix,Vector,Quaternion
from atlas import read,save,KIT,hashfile

def load_points(path):
    binary=path.read_bytes()
    magic,v,total,n,tag=struct.unpack('<4sIII4s',binary[:20])
    assert magic==b'glTF' and total==len(binary) and tag==b'JSON' and v==2
    doc=json.loads(binary[20:20+n])
    vectors=[]
    def node(idx,parent):
        ob=doc['nodes'][idx]
        if 'matrix' in ob:
            mat=Matrix(np.array(ob['matrix']).reshape(4,4).T.tolist())
        else:
            x,y,z,w=ob.get('rotation',[0,0,0,1])
            mat=Matrix.LocRotScale(Vector(ob.get('translation',[0,0,0])),Quaternion((w,x,y,z)),Vector(ob.get('scale',[1,1,1])))
        mat=parent@mat
        if 'mesh' in ob:
            tr=np.array(mat)
            for p in doc['meshes'][ob['mesh']]['primitives']:
                a=doc['accessors'][p['attributes']['POSITION']]
                assert a['componentType']==5126 and a['type']=='VEC3'
                view=doc['bufferViews'][a['bufferView']]
                off=28+n+view.get('byteOffset',0)+a.get('byteOffset',0)
                data=np.ndarray(shape=(a['count'],3),dtype='<f4',buffer=binary,offset=off,strides=(view.get('byteStride',12),4))
                vectors.append(data@tr[:3,:3].T+tr[:3,3])
        for child in ob.get('children',[]):node(child,mat)
    for item in doc['scenes'][doc.get('scene',0)]['nodes']:node(item,Matrix.Identity(4))
    return np.unique(np.round(np.concatenate(vectors)*1e5).astype('<i4'),axis=0)
def profile(path):
    a=load_points(path)
    a-=a.min(axis=0)
    distances=np.sort(np.linalg.norm(a-a.mean(axis=0),axis=1))
    return dict(points=len(a),world_shape=hashlib.sha256(a.tobytes()).hexdigest(),
           file_sha256=hashfile(path)),distances/distances[-1]
def run():
    current={};radii={};same_profiles=[]
    from collections import defaultdict
    for key,item in read('Build')['library'].items():
        current[key],radii[key]=profile(KIT/item['path'])
    assert len({r['world_shape'] for r in current.values()})==len(current)==400
    buckets=defaultdict(list)
    for name,vec in radii.items():
        for other in buckets[len(vec)]:
            if np.max(np.abs(vec-radii[other]))<.0001:same_profiles.append([name,other])
        buckets[len(vec)].append(name)
    legacy={};shared={};close={}
    if os.environ.get('M1'):
        p=Path(os.environ['M1'])/'Market-Day/GLB/Parts'
        legacy['Market Day']=[(f.stem,f) for f in sorted(p.rglob('*.glb'))]
        assert len(legacy['Market Day'])==47
    if os.environ.get('Q_ORIGINAL'):
        p=Path(os.environ['Q_ORIGINAL'])/'Quayside-Block/GLB'
        legacy['Quayside']=[(f.stem,f) for d in ('Pieces','Houses') for f in sorted((p/d).glob('*.glb'))]
    for title,pairs in legacy.items():
        shared[title]=[];close[title]=[]
        for name,path in pairs:
            old,vec=profile(path)
            for k in buckets[len(vec)]:
                if current[k]['world_shape']==old['world_shape']:shared[title].append((name,k))
                elif np.max(np.abs(vec-radii[k]))<.001:close[title].append((name,k))
    print('Position signatures',len(current),'radial matches',same_profiles,'across packs',shared,'near',close,flush=True)
    save('Inventory-audit',dict(parts=current,shapes=len(current),radial_candidates=same_profiles,
         other_part_counts={k:len(v) for k,v in legacy.items()},same_points=shared,similar_radial_profile=close))
if __name__=='__main__':run()
