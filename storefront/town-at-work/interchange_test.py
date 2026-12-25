"""Measure the files that ship using a second Blender import."""
import os,sys,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read_native(n,table):
    group=open_roles(n)
    batch={}
    for k in group:
        k.location=(0,0,0);k.rotation_euler=(0,0,0)
    ctx.view_layer.update()
    for r in group:
        p=entries[r['tw_number']-1]
        choices=table[p.id]
        choices['tone']=p.tone
        choices['sleeve']=list(arm_cloth(p))
        choices['dyes']=list(dyes[p.palette])
        choices['head']=[round(float(i),9)for i in r['tw_head_matrix']]
        choices['socket']=[round(float(i),9)for i in r['tw_socket_matrix']]
        choices['parts']={}
        for o in r.children:
            choices['parts'][o['tw_layer']]=o.data.name
            assert json.loads(o.data['tw_groups'])==list(o.vertex_groups.keys())
            assert all(m.get('tw_key')for m in o.data.materials)
        original=snapshot(r)
        contact=Matrix([r['tw_socket_matrix'][4*i:4*i+4]for i in range(4)])
        loc=np.array(contact.inverted()).T
        equip=original['Equipment']/float(r.scale[0])
        relative=equip@loc[:3,:3]+loc[3,:3]
        rigging.pose_test(r)
        trial=snapshot(r);delta=skin_delta(r)
        batch[p.code]=dict(id=p.id,original=original,manipulated=trial,delta=delta,piece=relative)
    return batch
def reimport(chunk,table):
    result={}
    for name,row in chunk.items():
        p=entries[row['id']]
        model=KIT/'Characters'/(p.code+'.glb')
        prop=KIT/'Equipment'/(p.code+'.glb')
        stats=check(model,row['original'],row['manipulated'],row['delta'])
        clean()
        bpy.ops.import_scene.gltf(filepath=str(prop),import_shading='NORMALS')
        ctx.view_layer.update()
        shapes=[o for o in ctx.scene.objects if o.type=='MESH']
        assert len(shapes)==1 and all(o.type!='ARMATURE'for o in ctx.scene.objects)
        o=shapes[0]
        assert o.matrix_world.translation.length<1e-6 and o.get('tw_socket')==fits[p.fit]
        points=np.array([list(o.matrix_world@v.co)for v in o.data.vertices])
        score=measure({'Equipment':row['piece']},{'Equipment':points})['Equipment']
        assert score<.00001,score
        stats.update(prop_meshes=1,prop_error_m=score,model_sha256=sha(model),prop_sha256=sha(prop))
        print('PAIR',name,stats['bind_m']*1000,stats['posed_m']*1000,score*1000,flush=True)
        result[name]=stats
    return result
def inspect_main():
    dest=CHECK/'Interchange'
    dest.mkdir(exist_ok=True)
    table=roster()
    args=sys.argv[sys.argv.index('--')+1:]
    for n in list(map(int,args)) or range(1,11):
        chunk=read_native(n,table)
        data={'file':team(n)+'.blend','sha256':sha(source(entries[n*10-1]))}
        if not os.getenv('INDEX_ONLY'):
            data['exports']=reimport(chunk,table)
            (dest/(team(n)+'.json')).write_text(json.dumps(data,indent=1))
    if not args:
        assert all(o['parts'] for o in table)
        (KIT/'Catalogue.json').write_text(json.dumps({'title':'Town at Work','version':'1.0.0','roles':table},indent=1,ensure_ascii=True)+'\n')
if __name__=='__main__':inspect_main()

