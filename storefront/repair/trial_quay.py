"""Trial only. Analyze the authored object transforms in the native coordinate system."""
import bpy,sys,json,os
from pathlib import Path
D=Path(os.environ['D']); P=Path(os.environ['HB'])
sys.path.insert(0,str(Path(__file__).parent))
from solid_review import native
from people import treecount
# Avoid cross-loading the Room to Talk utilities into the block release script.
sys.path=[str(P/'block'),str(P),str(P/'dev'),str(P/'ferry')]+sys.path
sys.modules.pop('studio',None)
import street
import district as dd
from mathutils import Matrix
ctx=bpy.context
args=sys.argv[sys.argv.index('--')+1:]
report=Path(os.environ['HQ'])
os.environ['NEAR']='1'
def count(label,obs):
    ctx.view_layer.update()
    graph=ctx.evaluated_depsgraph_get()
    group=[o.evaluated_get(graph) for o in obs if o.type=='MESH']
    check={o.name:native(o.data)for o in group}
    issues={n:{k:v[k]for k in ['flat','folds','nonmanifold','winding']if v[k]} for n,v in check.items() if any(v[k] for k in ['flat','nonmanifold','folds','winding'])}
    row=treecount(group)
    row['native']=issues
    print('NATIVE',label,'tri',row['triangles'],'islands',row['contact_groups'],'problems',str(issues)[:176],flush=True)
    return row
data={}
if 'Q1' in args:
    street.q.register()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.quay.preset(key='MARINA')
    bpy.ops.quay.build()
    root=ctx.active_object
    for key,span in [('shop',('A','B','C')),('left',('B',)),('right',('C',)),('entry',('A',))]:
        objects=[o for o in root.children_recursive if o.type=='MESH' and o.parent.name[0] in span]
        for o in root.children:
            if o.name[0] in span and key!='shop':o.matrix_world=Matrix.Identity(4)
        data[key]=count(key,objects)
    for label in ['C6-Corner','S3-Pottery','S3-Boathouse','S3-Stone']:
        if label not in street.__dict__.values():continue
        o=street.module(label)
        data[label]=count(label,[o])
if 'QF' in args:
    import kiosk as k
    k.build()
    zone=k.load()
    data['Ferry-Stop']=count('Ferry-Stop',zone.children)
if 'QB' in args:
    for index,code in enumerate(dd.ALL):
        if str(index) not in args and 'all' not in args:continue
        bpy.ops.wm.read_factory_settings(use_empty=True)
        o=dd.District(dd.palette(),code).make()
        data[code]=count(code,o.children)
(report/(args[0]+'-parts-gaps.json')).write_text(json.dumps(data,indent=1))

