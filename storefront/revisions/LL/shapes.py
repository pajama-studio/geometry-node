"""Check detached details. Write a construction workbook of exact mesh extents."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from inspect_parts import *
def book(args,tag='shapes',full=True):
    clean()
    data={}
    for k,r in PARTS.items():
        if args and k not in args and r.set not in args:continue
        ob=create([rec(k)],lighting=False)[0]
        row=groups_of(ob) if full else {'groups':[]}
        pts=bounds_of([ob])
        row['lo']=pts.min(axis=0).astype(float).round(5).tolist()
        row['hi']=pts.max(axis=0).astype(float).round(5).tolist()
        row['size']=(pts.max(axis=0)-pts.min(axis=0)).astype(float).round(5).tolist()
        row['count']=sum(len(c.data.loop_triangles) for c in ob.children)
        row['theme']=r.set
        row['type']=r.kind
        data[k]=row
        extras=row['groups'][1:]
        if extras:
            print(k,len(extras),[(t['materials'][:2],t['centre'],t['minimum'][2]) for t in extras[:6]],flush=True)
        if r.lot and (min(row['lo'][:2])<-.0001 or any(a>v+.0001 for a,v in zip(row['hi'][:2],r.lot))):print(k,'oversize',row['lo'],row['hi'])
    (WORK/(tag+'.json')).write_text(json.dumps(data,indent=1))
    print('Checked',len(data),'parts',sum(r['count'] for r in data.values()),'triangles. Totals',Counter(v['theme'] for v in data.values()),flush=True)
    return data
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    book(args,'-'.join(args) if args else 'shapes')

