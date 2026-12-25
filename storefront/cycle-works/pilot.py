"""Private bicycle studies."""
from pathlib import Path
import sys,os,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
args=sys.argv[sys.argv.index('--')+1:]
for k in (args or MODELS):
    clean()
    s=Spec.preset(k)
    c=Fit(s)
    q=create_cycle(s,col('Prototype'))
    ctx.view_layer.update()
    print(k,len(q.children),sum(len(ob.data.loop_triangles) for ob in q.children),c.mounts(),flush=True)
    print(Fit(s).seat)
    span=2.94 if c.cargo else 2.431
    target=(c.front*.5,0,.55)
    studio(target,(1.61,-5,1.69),span,base=-.0001,paper='Paper',w=1152,h=768)
    if k=='BELL':
        setup_view()
        bpy.ops.wm.save_as_mainfile(filepath=str(WORK/'test'/'Pilot.blend'),compress=True)
    render('Pilot-'+k,9)
    if k in ['BELL','DECK']:
        camera(target,(-3.9,5,2.5),span,1152,768)
        render('Reverse-'+k,9)
        camera((.287,-.070,.332),(-1.5,-4,1.3),.962,1152,768)
        render('Drive-'+k,9)

