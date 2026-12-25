from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fit_tests import *
from contacts import *
from check_house import probes
for name in (sys.argv[sys.argv.index('--')+1:] or ['Modules','Roll-Call','Through-Shift','First-Out']):
    clean()
    plan=PLANS[name]()
    roots=batch(plan)
    m=Measured(roots)
    print('ASSEMBLY',name,overlap(m,plan),flush=True)
    if name=='Modules':
        for o in roots:
            if o['bw_code'] in [BAY,HALL]:bay_probes(o)
            if o['bw_code'] in HOUSES:probes(o['bw_code'],list(localdata(o)),True)
    else:
        print('contact',support(m,plan)['issues'],flush=True)
        travel(name,roots)
