import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
args=sys.argv[sys.argv.index('--')+1:]
def show(b,suffix='truck',dx=-1.36,dy=0,dz=1.22,span=7.03,delta=(6.55,-9.48,4.16),width=906,height=660,paper='WarmPaper'):
    g=col('Test')
    put_layers(g,None,'Look',anchored(b,'Look'))
    studio((dx,dy,dz),delta,span,paper=paper,w=width,h=height)
    if 'no' not in args:
        render('test_'+suffix,8)
    print('objects',len(b.layers),sum(len(i[0]) for i in b.layers.values()),flush=True)
if __name__=='__main__':
    for per in args or ['WATCH']:
        clean()
        if per not in MODELS:continue
        s=Spec.preset(per)
        if 'compose' in globals():
            b,c=compose(s)
        else:
            b=Builder();c=Fit(s)
            base_frame(b,c);cab(b,c)
        show(b,per,-(c.wb)*.5,span=c.wb+4.14)
        if 'back' in args:
            camera((-c.wb/2,0,1.19),(-7.41,9.072,4.905),c.wb+4.11,870,620)
            render('test_rear_'+per,7)
