"""Perform a fixed-camera pose check after reopening the retail files."""
from views import *
from math import isfinite
folder=R/'Proofs'
folder.mkdir(exist_ok=True)
for method in ('blend','glb','fbx'):
    for pose,schedule in [
            ('Ready', [('Ready',.5,d) for d in (0,90,180,-98)]),
            ('Motion',[('Run',.05,-5),('Jump',.49,90),('Sneak',.23,141),('Signal',.48,-12)]),
            ('Support',[('Walk',.25,90),('Crouch',.5,-90),('Land',.34,42),('Fall',.74,163)])]:
        if arg('--form','all') not in ('all',method):continue
        reset()
        sc=bpy.context.scene;sc.render.fps=30
        light((0,0,3.4),8.05,(0,-1,0),3.8)
        for i,name in enumerate(['Pip','Pace','Rook']):
            for j,(take,t,angle) in enumerate(schedule):
                x=(j-1.5)*1.94
                z=2.38*(2-i)
                mesh,joints=load_actor(name,take,t,(x,0,z),angle,method=method)
                pts=[mesh.matrix_world @ pt.co for pt in mesh.data.vertices]
                lo=min(p.z for p in pts); hi=max(p.z for p in pts)
                assert lo>z-.0002 and hi<z+2.42 and 1.0<hi-lo<2.42,(take,lo,hi)
                assert max(abs(p.x-x) for p in pts)<1.08
        # Each tiny bar sits just beneath the local ground. No floor obscures the sole.
        bars=Mesh()
        for j in range(3):
            bars.box((0.,.34,j*2.38-.018),(7.65,.012,.012),'Chalk')
        bars.object('Datum')
        frame((0,0,3.39),8.05,(0,-1,0),12,0)
        render(folder/(pose+'-'+method+'.jpg'),1410,1296,8)
        print('Checked',method,pose,flush=True)
