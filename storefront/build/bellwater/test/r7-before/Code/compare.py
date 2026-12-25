"""Re-light the imported GLBs with the same released studio and the same projection."""
from pathlib import Path
import os,sys,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from mathutils.kdtree import KDTree
def cloud(p):
    return [v.co.copy() for v in p.data.vertices]
def one_side(q,t):
    ref=KDTree(len(t))
    for i,p in enumerate(t):ref.insert(p,i)
    ref.balance()
    return float(max(ref.find(p)[2] for p in q))
def layers(native,imported):
    pairs=0;worst_position=0.;worst_transform=0.;source_count=0;new_count=0;tested=set()
    for a,b in zip(native,imported):
        assert a['bw_code']==b['bw_code'] and a['bw_id']==b['bw_id']
        left={c['bw_layer']:c for c in a.children if c.type=='MESH'}
        right={c['bw_layer']:c for c in b.children if c.type=='MESH'}
        assert set(left)==set(right)
        for k,u in left.items():
            v=right[k]
            assert len(u.data.loop_triangles)==len(v.data.loop_triangles)
            worst_transform=max(worst_transform,float(np.abs(np.array(u.matrix_world)-np.array(v.matrix_world)).max()))
            pairs+=1
            key=u.data,v.data
            if key not in tested:
                tested.add(key)
                aa=cloud(u);bb=cloud(v)
                source_count+=len(aa);new_count+=len(bb)
                e=max(one_side(aa,bb),one_side(bb,aa))
                worst_position=max(worst_position,e)
                assert e<.000001,(a.name,k,e)
    assert worst_transform<.00002,worst_transform
    return dict(layer_instances=pairs,unique_mesh_pairs=len(tested),native_position_count=source_count,import_position_count=new_count,
          worst_bidirectional_local_vertex_gap_m=worst_position,largest_abs_matrix_difference=worst_transform)

def examine(key):
    roots=native(key)
    more=import_glb(path_for(key,True),reset=False)
    r=layers(roots,more)
    r.update(native_sha256=sha(path_for(key)),glb_sha256=sha(path_for(key,True)))
    print('LAYER MATCH',key,r['layer_instances'],r['worst_bidirectional_local_vertex_gap_m'],flush=True)
    return r
if __name__=='__main__':save_json('Layer-match.json',{key:examine(key) for key in PLANS})
