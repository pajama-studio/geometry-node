import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from props import *
from crew import *
from shells import *
if os.environ.get('FULL'):
    from district import *
    plan={key:make(key) for key in PARTS}
else:
    plan={key:f(Builder()) for key,f in RUNNERS.items()}
    plan.update(Ada=actor(Builder(),0),Ned=actor(Builder(),1),Seat=stool(Builder()))
stats={}
for key,b in plan.items():
    m=Audit(rawdata(anchored(b,key)))
    stats[key]=m.report()
    if m.issues or m.disconnected:print(key,m.issues[:2],len(m.disconnected),m.disconnected[:6],flush=True)
    if m.human:
        print(key,list(k for k,v in m.hits.items() if any('hand' in i or 'sheet' in i for i in k)),flush=True)
(CHECK/'Native.json').write_text(json.dumps(stats,indent=2))

