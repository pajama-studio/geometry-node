"""Reopen the actual native buyer files, exercise the skinned mesh in multiple poses."""
from pathlib import Path
import os,sys,json,hashlib,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from movement import *
def checkroot(root,full=True):
    p=entries[root['tw_number']-1]
    assert root['tw_code']==p.code
    deform={b.name for b in root.data.bones if b.use_deform}
    assert len(root.pose.bones)==68 and len(deform)==57
    assert len(root.children)==10
    assert len(root.animation_data.drivers)==8
    for a in root.animation_data.drivers:
        assert a.driver.variables[0].targets[0].id==root and a.driver.is_valid, (p.code,a.data_path)
    for b in root.pose.bones:
        assert not b.custom_shape or b.custom_shape.data.vertices and b.custom_shape.hide_render
        for c in b.constraints:assert c.target==root and c.subtarget in root.data.bones and c.is_valid, (p.code,c.name)
    skinned=0;max_w=0;min_w=100;max_e=0.;ng=0
    vcount=0
    for o in root.children:
        assert len(o.modifiers)==1 and o.modifiers[0].object==root
        assert o.type=='MESH' and not o.data.shape_keys
        ng+=len(o.vertex_groups)
        assert not set(g.name for g in o.vertex_groups)-deform
        for v in o.data.vertices:
            vcount+=1
            vals=[g.weight for g in v.groups]
            if vals:skinned+=1
            max_w=max(len(vals),max_w);min_w=min(len(vals),min_w)
            max_e=max(abs(sum(vals)-1.),max_e)
    assert min_w>0 and max_w<=4 and max_e<.00001 and skinned==vcount, (min_w,max_w,max_e)
    row={'vertices':skinned,'max_influences':max_w,'weight_residual':max_e,'groups':ng}
    if full:
        info=inspect(root,True)
        row['rest']=info
        row.update(measure_motion(root,p))
    return row
def reopen(path,full=True):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    ctx.view_layer.update()
    assert not bpy.data.libraries and not list(bpy.utils.blend_paths(absolute=True,packed=False,local=True)), list(bpy.utils.blend_paths(absolute=True,packed=False,local=True))
    result={}
    for root in sorted([o for o in ctx.scene.objects if o.type=='ARMATURE'],key=lambda r:r.name):
        assert root.name==root['tw_code']
        result[root.name]=checkroot(root,full)
        print('Reopened',root.name,result[root.name].get('outsole_mm'),result[root.name].get('gear_mesh_mm'),flush=True)
    return {'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'file':path.name,'characters':result}
if __name__=='__main__':
    for name in sys.argv[sys.argv.index('--')+1:]:
        path=Path(name)
        row=reopen(path,not os.getenv('REST'))
        folder=CHECK/'Matching' if not os.getenv('TRIAL') else WORK/'logs'
        folder.mkdir(exist_ok=True,parents=True)
        (folder/(path.stem+'.json')).write_text(json.dumps(row,indent=1))

