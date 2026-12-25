"""Report suspect seams in standalone files. Adjacent triangle contacts
and legitimate inter-part joins are not treated as self-intersections."""
from pathlib import Path
import sys,os,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from people import *
ed=sys.argv[sys.argv.index('--')+1]
keys=sys.argv[sys.argv.index('--')+2:] or ['RT','LL','MX','MD','QB','Q1']
for key in keys:
    t=time.time()
    dr=W/ed/'probe'/key
    archive=W/ed/'actors'/key
    data={}
    if os.getenv('NEAR')=='1':
        source=json.loads((R/'Reports'/f'{ed}-{key}-parts.json').read_text())
    for f in sorted(dr.glob('*.glb')):
        if os.getenv('NEAR')=='1' and (f.stem not in source or source[f.stem]['contact_groups']==1):continue
        if (archive/f.name).exists():continue
        nodes=read(f)
        summary=treecount(nodes)
        data[f.stem]=summary
        n=sum(summary['crossings'].values())
        if n or summary['contact_groups']>1:
            print('FLAG',key,f.stem,n,summary['contact_groups'],flush=True)
    out=R/'Reports'/f'{ed}-{key}-parts.json'
    if os.getenv('NEAR')=='1':out=out.with_name(out.stem+'-gaps.json')
    out.write_text(json.dumps(data,indent=1))
    print('DONE',key,len(data),round(time.time()-t,2),flush=True)
