from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
from grips import connected
def examine():
    selected=sys.argv[sys.argv.index('--')+1:]
    index={}
    roots=create([rec(k) for k in PARTS if not selected or PARTS[k].set in selected or k in selected],lighting=False)
    data=Measured(roots)
    print('Individual assets',len(roots),'triangles',data.unique,'bad triangles',data.invalid)
    digests=defaultdict(list)
    other=set()
    if os.environ.get('PREVIOUS'):
        other=set(f['signature'] for f in json.loads(Path(os.environ['PREVIOUS']).read_text())['library'].values())
    for i,r in enumerate(roots):
        code=r['rt_code']
        p=np.unique(np.concatenate([(v*100000).round().astype(np.int32) for v,t in data.parts[i]]),axis=0)
        p-=p.min(axis=0)
        key=hashlib.sha256(p.astype('<i4').tobytes()).hexdigest()
        digests[key].append(code)
        if key in other:print('PRIOR IDENTICAL',code)
        errors=Counter()
        for ob in r.children:
            temp=bmesh.new()
            temp.from_mesh(ob.data)
            bad=sum(not e.is_manifold or not e.is_contiguous for e in temp.edges)
            if bad:errors[ob.name]+=bad
            temp.free()
        if errors:print('NONMANIFOLD',code,errors)
        network=connected(r) if os.environ.get('NETWORK')=='1' else {}
        index[code]=dict(signature=key,**network,nonmanifold=dict(errors),lower=data.low[i].round(6).tolist(),upper=data.high[i].round(6).tolist(),triangles=sum(len(t) for v,t in data.parts[i]))
        if i%50==49:print('Measured',i+1,flush=True)
    repeats=[codes for codes in digests.values() if len(codes)>1]
    print('REPEATS',repeats,'other signatures checked',len(other),'other identical',len(other.intersection(digests)),flush=True)
    (WORK/('geometry-check'+('-'+'-'.join(selected) if selected else '')+'.json')).write_text(json.dumps(index,indent=2))
    print('Completed',len(index))
if __name__=='__main__':
    clean()
    examine()
