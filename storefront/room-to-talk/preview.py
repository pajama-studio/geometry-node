from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rooms import *
def view(code):
    clean()
    args=code.split(':')
    key=args[0]
    rows=plans(key)
    print(key,len(rows),len([x for x in PARTS if PARTS[x].set==key]),flush=True)
    roots=create(rows)
    w=int(os.getenv('WIDE','1120'));h=round(w*.792)
    if len(args)>1:
        x,y,z,s,az,ev=map(float,args[1:])
        studio((x,y,z),Vector((sin(radians(az))*cos(radians(ev)),-cos(radians(az))*cos(radians(ev)),sin(radians(ev))))*max(s*1.5,6),s,-.221,'Paper',w,h,9.8)
    else:studio_for(roots,(.887,-1.349,.979),w,h,1.087,'Paper')
    render(key+('detail' if len(args)>1 else ''),int(os.getenv('SAMP','8')))
for key in sys.argv[sys.argv.index('--')+1:]:view(key)
