from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grips import *
from newcast import *
from inspect_shells import groups_of
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
clean()
g=col('New trades')
for i,code in enumerate(PLAN['People']):
    b=Builder()
    vendor(b,i)
    root=assemble(g,code,b.pack(code))
    hand_groups(root)
    ctx.view_layer.update()
    kids={c['md_layer']:c for c in root.children}
    info=groups_of(root)
    print(code,'network',len(info['groups']),'min z',min(u['minimum'][2] for u in info['groups']))
    (WORK/'studies'/(code+'.json')).write_text(json.dumps(info,indent=2))
    print('islands',[(u['materials'][:4],u['centre']) for u in info['groups'][1:8]])
    for h in ('Left hand','Right hand'):
        r=check_hand(kids[h],kids['Carried goods'])
        try:in_hand(kids[h],kids)
        except AssertionError as e:print('Outfit',str(e)[:90])
        hands_v=details(kids[h])[0]
        print('near',min(details(kids['Carried goods'])[2].find_nearest(v)[3] for v in hands_v[::360]))
    print('Prop collisions',[(name,len(details(kids['Carried goods'])[2].overlap(details(kids[name])[2]))) for name in ('Work clothes','Sleeves','Portrait')])
    print('rod endpoints' if i in (2,3) else '',end=' ')
    if i in (2,3):
        p,x=knuckle_rod(i,-1 if i==3 else 1)
        print([list(x) for x in [p,p-.196*x,p+.196*x]])
    root.location=(i*1.39,0,0)
    root.rotation_euler.z=[.195,-.127,.216,-.199][i]
    print('',flush=True)
if 'render' in args:
    studio((2.043,0,.944),(.029,-5,1.271),5.808,paper='WarmPaper',w=1620,h=703)
    render('NewPeople',10,WORK/'studies')
    camera((2.043,0,.944),(-.142,6,2.187),5.808,1396,594)
    render('NewRear',7,WORK/'studies')
    for j,(aim,delta,wide) in enumerate([((0,-.422,1.041),(.492,-2.045,.069),1.094),((.475,-.24,.722),(.873,-1.486,.599),.967),
          ((-.327,-.49,1.103),(-1.714,-1.694,-.355),.837),((.04,-.42,1.181),(.208,-1.994,.797),.764)]):
        camera((aim[0]+j*1.39,aim[1],aim[2]),delta,wide,797,609)
        render('NewHands-'+str(j),8,WORK/'studies')
