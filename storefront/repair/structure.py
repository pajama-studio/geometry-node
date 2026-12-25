"""Attribute possible within-shell self intersections to individual construction
calls before glTF splits vertex normals or welds touching solids. No design edits."""
import sys,os,inspect,traceback
from pathlib import Path
from collections import defaultdict,Counter
selector=sys.argv[sys.argv.index('--')+1]
previous=os.environ.get('PREVIOUS')
roots={'RT':'room-to-talk','LL':'lakeside-life','MD':'market','MX':'market-1.1'}
sys.path.insert(0,str(Path(os.getenv('D'))/(roots[selector] if previous else 'revisions/'+selector)))
from build import *
from mathutils.bvhtree import BVHTree
import numpy as np
import json,bmesh
selector=sys.argv[sys.argv.index('--')+1]
names=sys.argv[sys.argv.index('--')+2:]
R=Path(os.environ['R'])
original=Builder.geometry
def track(b,mat,vs,fs,smooth=False):
    result=original(b,mat,vs,fs,smooth)
    layer=getattr(b,'merged',None) or b.layer
    total=len(b.layers[layer][0])
    fr=sys._getframe(1);position=[]
    for i in range(5):
        if not fr:break
        position.append(fr.f_code.co_filename.split('/')[-1].split('.')[0]+'.'+fr.f_code.co_name+'#'+str(fr.f_lineno))
        fr=fr.f_back
    b.__dict__.setdefault('_audit',{}).setdefault(layer,[]).append((total-len(vs),total,mat,position))
    return result
def check_asset(key):
    obj=Builder()
    if selector in ('RT','LL'):
        obj.layer=PARTS[key].kind
        PARTS[key].make(obj)
    else:
        obj.layer=PARTS[key][2]
        PARTS[key][1](obj)
    stats=[]
    count=0; defects={}
    packed=obj.pack(key)
    for layer,me in packed.items():
        V=[v.co for v in me.vertices]
        F=[tuple(t.vertices) for t in me.loop_triangles]
        count+=len(F)
        bm=bmesh.new();bm.from_mesh(me)
        broken=sum(1 for e in bm.edges if not e.is_manifold or not e.is_contiguous)
        bm.free()
        if broken:
            defects[layer]=broken;print('BOUNDARY',key,layer,broken,flush=True)
        sections=obj.__dict__.get('_audit',{}).get(layer,[])
        groups=np.full(len(V),-1,dtype=np.int32)
        for i,(lo,hi,_,_) in enumerate(sections):groups[lo:hi]=i
        trigs=[int(groups[t[0]]) for t in F]
        for i,t in enumerate(F):
            q=trigs[i]
            if q!=-1 and (groups[t[1]]!=q or groups[t[2]]!=q):trigs[i]=-1
        T=BVHTree.FromPolygons(V,F,all_triangles=True)
        bins=defaultdict(list)
        for a,b in T.overlap(T):
            if a>=b or trigs[a]!=trigs[b] or not set(F[a]).isdisjoint(F[b]):continue
            bins[trigs[a]].append((a,b))
        for r,hits in bins.items():
            lo,hi,c,loc=sections[r] if r!=-1 else (0,0,'merged',['untracked'])
            q=np.array([tuple(V[j]) for a,b in hits for j in F[a]+F[b]])
            stats.append(dict(mat=c,layer=layer,pairs=len(hits),calls=loc,low=q.min(0).round(6).tolist(),high=q.max(0).round(6).tolist(),triangles=[[list(F[a]),list(F[b])] for a,b in hits[:2]]))
        bpy.data.meshes.remove(me)
    return dict(crossings=stats,triangles=count,bad_edges=defects)
def main():
    clean(); Builder.geometry=track
    cases=names or list(PARTS)
    results={}
    errors={}
    for i,code in enumerate(cases):
        try:
            data=check_asset(code)
            results[code]=data
            if data['crossings']:print('FLAG',selector,code,len(data['crossings']),sum(v['pairs'] for v in data['crossings']),flush=True)
        except Exception as e:
            errors[code]=str(e)
            traceback.print_exc()
    if not names:
        (R/'Reports'/f'{"before" if previous else "fit"}-{selector}-native.json' ).write_text(json.dumps(dict(errors=errors,records=results),indent=1))
    else:
        for key,record in results.items():
            for j in record['crossings'][:8]:print(key,j)
    print('COMPLETE',selector,len(results),len(errors),flush=True)
if __name__=='__main__':main()
