import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
from shells import *
args=sys.argv[sys.argv.index('--')+1:]
def inspect(b,name,trace=True):
    g=Audit(rawdata(anchored(b,name)),quiet=not trace)
    print(name,'vertices',len(g.pts),'triangles',len(g.fs),'contact groups',len(g.groups),'bounds',g.bounds,'issues',len(g.issues),flush=True)
    if 'contacts' in args:print(g.contact_summary(),flush=True)
    return g
if __name__=='__main__':
    for per in [p for p in args if p in MODELS] or list(MODELS):
        for wb in (list(BASES) if 'all' in args else [None]):
            clean()
            s=Spec.preset(per)
            if wb:s.base=wb
            if 'compose' in globals():
                b,c=compose(s)
            else:
                b=Builder();c=Fit(s)
                base_frame(b,c);cab(b,c)
            inspect(b,per+' '+c.s.base)
