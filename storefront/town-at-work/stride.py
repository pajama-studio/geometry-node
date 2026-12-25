"""Deep step rig study. Allows repeatable high-flexion checks outside the release poses."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dress_rehearsal import *
from inspect_model import inspect
def ex(n,variation):
    p=entries[n-1]
    clean()
    r=person(p,col(p.code),rigged=True)
    c=cards[32]
    ready(r,p)
    rec=[]
    for j,(x,y,z,height) in enumerate(variation):
        if j==0 and n in cards:t=cards[n]
        else:t=replace(c,n=n,hips=(-57,-17,z),torso=(7,-1,-11),eyes=(22,6,-26),cargo=(0,0,0,0,0,0),step=(1 if height else 0,x,y,height))
        act(r,t)
        v=monitor(r,p)
        issues=failures(v)
        if issues:print('STRIDE',n,j,str(issues)[:223],str(v['marks'])[:132],flush=True)
        rec.append(v)
    return rec
if __name__=='__main__':
    notes={}
    for n in list(map(int,sys.argv[sys.argv.index('--')+1:])):
        notes[n]=ex(n,[(0,0,0,0),(53,-96,63,104),(62,93,68,121),(45,-135,56,130),(0,-6,131,0),(63,72,54,148)])
    out=WORK/'logs'/(os.getenv('RUN','stride')+'.json')
    out.write_text(json.dumps(notes,indent=1))
    print('Examined',len(notes),'x6',flush=True)

