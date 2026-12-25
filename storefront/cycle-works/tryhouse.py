from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from houses import *
from shells import *
from test_cast import surfaces
args=sys.argv[sys.argv.index('--')+1:]
for key in (args or HOUSES.keys()):
    h=HOUSES[key]
    clean()
    b=building(Builder(),key,not bool(os.environ.get('EMPTY')))
    ms=anchored(b,key)
    print('MODEL',key,flush=True)
    g=Audit(rawdata(ms),False)
    print('summary',len(g.pts),len(g.fs),g.bounds,len(g.groups),flush=True)
    gr=col('Test')
    root=put(gr,key,None)
    pp=put_layers(gr,root,key,ms)
    ctx.view_layer.update()
    v=(h.w*.5,h.d*.5,1.962 if key!='Route-Club' else 2.704)
    span=1.267*h.w+.754 if h.w==9 else 9.58 if key!='Route-Club' else 10.3
    studio(v,(4.77,-8,4.414),span,-.00001,'Paper',1032,817)
    lamp=point(gr,h.lamp,127,.41)
    render('Building-'+key,7)
    camera(v,(-6,8,5.8),span,812,683)
    render('Rear-'+key,6)
    if not os.environ.get('EMPTY'):
        for p in pp:
            if p.get('wh_layer','').startswith('Roof'):p.hide_render=True
        camera((h.w/2,h.d/2,.977),(-2.49,-3.276,9),span*.972,965,790)
        render('Inside-'+key,7)

