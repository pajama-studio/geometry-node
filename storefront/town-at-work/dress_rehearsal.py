"""Probe new gestures against actual evaluated geometry before committing any motion."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
def failures(v):
    issues={k:x for k,x in v.items() if (k in ('loose','folds','contacts') and x) or (k=='sole' and abs(x)>.15)}
    if max(v['ik'].values())>.14:issues['ik']=v['ik']
    return issues
def check(choices):
    reports={}
    teams=sorted({1+(n-1)//10 for n in choices})
    target=WORK/'logs'/(os.getenv('RUN','trial')+'.json')
    for tm in teams:
        roots=open_roles(tm)
        for r in roots:
            n=r['tw_number']
            if n not in choices:continue
            p=entries[n-1];c=cards[n];ready(r,p)
            times=[peak(c)]
            if os.getenv('FULL'):times=sorted(set([*times,*range(9,97,int(os.getenv('FULL')))]))
            else:times+=[-1,peak(c)-11]
            table={}
            for t in times:
                if t<0:act(r,c)
                else:act(r,c,*cue_at(c,t))
                data=monitor(r,p,True)
                yes=failures(data)
                if yes:print('FLAG',n,t,str(yes)[:236],str(data['marks'])[:105],flush=True)
                table[t]=data
            reports[n]=table
            if not any(failures(v)for v in table.values()):print('PASS',n,flush=True)
        target.write_text(json.dumps(reports,indent=1))
    print('Roles checked',len(reports),'flagged',sum(any(failures(v)for v in table.values()) for table in reports.values()),flush=True)
if __name__=='__main__':
    check(list(map(int,sys.argv[sys.argv.index('--')+1:])) or sorted(cards))

