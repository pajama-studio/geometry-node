from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
if __name__=='__main__':
    for k in KEYS[:-1]:
        p=plans(k)
        primary=[n for n,r in PARTS.items() if r.set==k] if k in SETS else [n for n in PARTS]
        used=Counter(r.code for r in p)
        print(k,len(p),len(used),{kind:sum(PARTS[r.code].kind==kind for r in p) for kind in ('Building','People')},'covered',len(set(used)&set(primary)), ('missing '+str([n for n in primary if n not in used])) if k!=ALTERNATE else '')
    m=plans(MASTER)
    print('Master',Counter(r.code for r in m if r.code in SURF),Counter(r.code for r in m if r.code in HOUSE_IDS))
