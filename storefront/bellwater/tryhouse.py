import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from houses import *
from trial import inspect
args=sys.argv[sys.argv.index('--')+1:]
for k in [n for n in args if n in HOUSES] or HOUSES:
    clean()
    h=HOUSES[k]
    b=Builder()
    if 'building' in globals():building(b,k)
    else:shell(b,h)
    g=inspect(b,k,True)
    if 'no' in args:continue
    gp=col('Model')
    put_layers(gp,None,k,anchored(b,k))
    if h.bays and 'fleet' in args:
        for j,x in enumerate(h.bays):
            v,c=compose(Spec.preset('SOUND' if j else 'WATCH'))
            r=put(gp,'Test vehicle',None,(x,3.0,Z));r.rotation_euler.z=-pi/2
            put_layers(gp,r,'Fleet',anchored(v,'Fleet'))
    target=(h.w/2,h.d/2,g.bounds[1][-1]*.451)
    span=max(g.bounds[1][-1]*1.84,h.w*1.19+h.d*.551)
    studio(target,(5.92,-11,5.55),span,-.0005,'Paper',1020,737)
    for x,y,z in h.lamps:point(gp,(x,y,z-.169),223,.508)
    render('test_'+k,8)
    if 'rear' in args:
        camera(target,(-7,11,4.17),span,910,710)
        render('test_back_'+k,8)
    if 'open' in args:
        for o in gp.objects:
            if 'Roof' in o.name:o.hide_render=True
        camera((h.w/2,h.d/2,1),(2,-6,12),max(h.w*1.25+h.d*.48,h.d*1.675),963,768)
        render('test_open_'+k,9)
