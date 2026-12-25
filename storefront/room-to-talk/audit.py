"""Physical checks across individual assets and build-up scenes."""
from pathlib import Path
import sys,traceback
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
def check(key,rows=None,deep=True):
    clean()
    if rows is None:rows=plans(key)
    print('Testing',key,len(rows),len([k for k in PARTS if PARTS[k].set==key]),flush=True)
    roots=create(rows,lighting=False)
    metrics=Measured(roots)
    def name(i):return rows[i].code
    clashes=[];outside=[];floating=[]
    for i,o in enumerate(roots):
        lo,hi=metrics.boxes[i]
        if key in THEMES and i:
            if min(lo[0],lo[1])<-2.826 or max(hi[0],hi[1])>2.826 or hi[2]>WALLH+.0001:
                outside.append([name(i),lo.round(4).tolist(),hi.round(4).tolist()])
            if PARTS[name(i)].kind not in ('Print','Wall','Structure','Wing') and lo[2]>.002:
                support=any(abs(high[2]-lo[2])<.0035 and np.min(np.minimum(hi[:2],high[:2])-np.maximum(lo[:2],low[:2]))>.012 for low,high in metrics.boxes.values())
                samples=np.concatenate([v[abs(v[:,2]-lo[2])<.0007] for v,_ in metrics.parts[i]])
                nearby=[q for q,(a,b) in metrics.boxes.items() if q!=i and b[2]>=lo[2]-.0032 and a[2]<=lo[2]+.001 and np.min(np.minimum(hi[:2],b[:2])-np.maximum(lo[:2],a[:2]))>.0004]
                real=False
                for q in nearby:
                    tree=metrics.tree(q)
                    if any(tree.ray_cast((x,y,z+.001),(0,0,-1),.004)[0] is not None for x,y,z in samples[::max(1,len(samples)//75)]):
                        real=True;break
                if not real:floating.append([name(i),round(float(lo[2]),5)])
        if not deep: continue
        common=np.minimum(hi,metrics.high[:i])-np.maximum(lo,metrics.low[:i])
        for j in np.where(np.all(common>.00003,axis=1))[0]:
            edges=metrics.inward(int(j)).overlap(metrics.inward(i))
            if edges:
                clashes.append([name(j),name(i),len(edges),common[j].round(4).tolist()])
    data=dict(scene=key,placements=len(rows),unique_parts=len(set(r.code for r in rows)),objects=metrics.objcount,triangles=metrics.count,unique_triangles=metrics.unique,bounds=metrics.extents(),degenerate_triangles=dict(metrics.invalid),overlap_pairs=clashes,outside=outside,verify_support=floating)
    if metrics.invalid:print('DEGENERATE',metrics.invalid)
    if outside:print('OUTSIDE',outside)
    if floating:print('CHECK REST',floating)
    for c in clashes[:45]:print('JOIN',*c)
    print(key,'triangles',metrics.count,'crossings',len(clashes),'bounds',np.array(data['bounds']).round(3).tolist(),flush=True)
    return data
if __name__=='__main__':
    keys=sys.argv[sys.argv.index('--')+1:] or THEMES
    tests=[]
    for key in keys:
        try:tests.append(check(key))
        except Exception:
            traceback.print_exc()
            continue
    if len(tests)==len(keys):
        (WORK/'joins.json').write_text(json.dumps(tests,indent=2))
    else:raise AssertionError('Incomplete tests')
