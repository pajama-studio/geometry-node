"""Run selected physical checks before writing release files."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
reports={}
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(PLANS)
for key in args:
    clean()
    roots=create(PLANS[key](),lighting=False)
    data=Measured(roots)
    reports[key]=r=data.inspect(key=='Modules')
    print(key,len(roots),data.count,'crossings',len(r['intersections']),'offsets',len(r['foot_offsets']),
          r['zero_area_faces'],flush=True)
    for row in r['intersections'][:25]:print(row,flush=True)
    if r['foot_offsets']:print('Support',r['foot_offsets'][:12],flush=True)
    if key!='Modules' and os.environ.get('MD_SURVEY')!='fast':
        r['grid']=data.grid(key)
        print(key,r['grid'],flush=True)
    if key in (*BLOCKS,'Market-Town') and os.environ.get('MD_SURVEY')!='fast':
        r['walk']=data.walk(key)
        print('Missing route',r['walk']['unreachable'],flush=True)
    (WORK/(key+'-checked.json')).write_text(json.dumps(r,indent=2))
(WORK/'measured.json').write_text(json.dumps(reports,indent=2))
