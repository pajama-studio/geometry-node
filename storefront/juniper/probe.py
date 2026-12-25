from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from opened import *
for name in ['Morning-Milk','Evening-Post']:
    for glb in [False,True]:
        a=opened(name,glb)
        o=a[-5]
        print('LOOK',name,glb,len(a),list(o.items()),ctx.scene.frame_current,ctx.scene.frame_start,ctx.scene.frame_end)
        print('LOOK',o.animation_data.action.frame_range[:],[c.get('jl_layer') for c in o.children],a[-1].location[:],a[-1].scale[:],o.location[:],len(bpy.data.actions))
        print('LOOK',[m.name for m in o.children[0].data.materials][:3])
        print('LOOK',[(r['jl_code'],list(r.location)) for r in a if r['jl_code'] in ['Baggage-shelf','Suitcase']])
a=opened('Milk',True,True)
print('LOOK',len(a),list(a[0].items()))
f=BASE.parent/'010-Boardwalk/Boardwalk/Boards/001-Night-Ferry.glb'
a=import_glb(f)
print('LOOK',len(a),[(o.name,len(o.children),o.type) for o in a][:8])
ps=[o.matrix_world@v.co for o in ctx.scene.objects if o.type=='MESH' for v in o.data.vertices]
print('LOOK',np.min(ps,axis=0),np.max(ps,axis=0))
