from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from props import *
clean()
if 'CREW' not in os.environ:
    register()
    print(bpy.ops.mesh.juniper_train(rake='MILK',frames=480))
    ctx.scene.frame_set(46)
    studio((13.4,.0,.94),(5.5,-9,3.3),9.8,-.001,w=1150,h=680)
    render('train',7)
else:
    from crew import *
    g=col('Scene')
    for j in [0,1]:
        b=actor(Builder(),j)
        root=put(g,'Crew',None,(j*1.55,0,0))
        put_layers(g,root,'People',anchored(b,'People'))
    studio((.72,0,.9),(2,-10,2.35),3.55,-.001,w=1120,h=812)
    render('crew',8)
    camera((.72,0,.9),(-3.2,10,1.8),3.55,920,660)
    render('crew-back',6)

