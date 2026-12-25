"""Open the actual package in a clean scene, without trusting embedded scripts."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from town_lab import *
from shells import sha,tree
ROOT=Path(os.environ.get('BW_TEST_KIT',str(KIT)))
def path_for(key,glb=False,part=False):
    return ROOT/('GLB/Parts/'+FAMILIES[metadata(key).group]+'/'+key+'.glb' if part else 'GLB/'+key+'.glb' if glb else 'Scenes/'+key+'.blend')
def native(name,ui=True):
    f=path_for(name)
    assert bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=ui,use_scripts=False)=={'FINISHED'}
    ctx.view_layer.update()
    return sorted((o for o in ctx.scene.objects if 'bw_id' in o),key=lambda o:o['bw_id'])
def import_glb(f,reset=True):
    if reset:clean()
    before=set(ctx.scene.objects)
    assert bpy.ops.import_scene.gltf(filepath=str(f),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    return sorted([o for o in ctx.scene.objects if not o.parent and o not in before],key=lambda o:o.get('bw_id',0))
def opened(name,glb=False,part=False):
    return import_glb(path_for(name,glb,part)) if glb or part else native(name)
def surfaces(root,local=False):
    for obj in root.children:
        if obj.type=='MESH':yield obj['bw_layer'],obj.data,obj.matrix_local if local else obj.matrix_world
def select_geo(o,pred=lambda layer,paint:True,local=False):
    pts=[];idx=[]
    for layer,me,tr in surfaces(o,local):
        colours=[m.name.split(' | ')[-1].split('.')[0] for m in me.materials]
        active={i for i,m in enumerate(colours) if pred(layer,m)}
        if not active:continue
        off=len(pts)
        pts.extend([tr@v.co for v in me.vertices])
        idx.extend(tuple(j+off for j in t.vertices) for t in me.loop_triangles if t.material_index in active)
    assert pts and idx,(o.name,pred)
    return tree(pts,idx)
def layer(o,key):
    return next(c for c in o.children if c.get('bw_layer')==key)
def save_json(filename,data):
    (CHECK/filename).write_text(json.dumps(data,indent=1,ensure_ascii=True,allow_nan=False)+'\n',encoding='utf8')
