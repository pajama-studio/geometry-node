from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
reports={}
for key in PLANS:
    clean()
    roots=create(PLANS[key]())
    data=Measured(roots)
    reports[key]=report=data.inspect(key=='Modules')
    if key!='Modules':
        report['grid']=data.grid(key)
    if key in ('Hall-Square','Open-Street'):
        report['walk']=data.walk(key)
    print(key,report['intersections'][:12],report['foot_offsets'][:9],
          report['zero_area_faces'],report.get('walk',{}).get('unreachable'),flush=True)
(WORK/'measured.json').write_text(json.dumps(reports,indent=2))
