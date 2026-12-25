from archive import glb,sha
from pathlib import Path
from collections import Counter
import sys,json
for arg in sys.argv[1:]:
    base=Path(arg)
    bad=[];nums=Counter()
    for f in sorted(base.glob('*.glb')):
        row,fails,a=glb(f.read_bytes(),f.name)
        nums.update(row)
        if fails:bad.append([f.name,[(m,v.get('zero_area'),v.get('bad_normals')) for m,v in fails]])
    print(base.name,len(list(base.glob('*.glb'))),dict(nums),'problems',len(bad),str(bad)[:380],flush=True)

