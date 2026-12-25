import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
from shells import *
def check(s):
    b,c=compose(s)
    print(s.model,s.load,c.mounts(),flush=True)
    g=Audit(rawdata(anchored(b,'Test')),False)
    for k,v in g.hits.items():
        if any(n in k for n in ['Rear wheel','Front wheel','Cargo box','Crankset','Drive','Bell','Rear load','Basket','Brake lines','Front guard','Rear guard','Saddle']):
            issues=Counter()
            examples={}
            for i,j in v:
                x=(g.mat[i],g.mat[j]);issues[x]+=1
                examples[x]=g.desc(i)[-1]
            print(k,len(v),[(m,n,examples[m]) for m,n in issues.items()])
args=sys.argv[sys.argv.index('--')+1:]
for k in (args or MODELS):
    s=Spec.preset(k)
    check(s)

