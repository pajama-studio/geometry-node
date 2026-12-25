"""Re-light the imported GLBs with the same released studio and the same projection."""
from pathlib import Path
import os,sys,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from mathutils.kdtree import KDTree
proof=json.loads((WORK/'renders'/'Proof.json').read_text())
output=WORK/'pairs'
output.mkdir(exist_ok=True)
samples=13
sets={
'First-Ring':['Service-1','Service-2','Detail-Press','Detail-Ear','Detail-Rest','Detail-Axle-under','Detail-Knees','Detail-Hips','Detail-Mae-sole','Detail-Otis-sole','Worktable'],
'Open-Bay':['Open-Bay','Open-Bay-room'],
'Fleet':['Fleet','Deckhand-Hero','Deckhand-Brake','Day-Bell-Drive','Last-Light-Drive'],
'Modules':['Cycle-Works-Street','Cycle-Works-Back','Cycle-Works-Entry','Cycle-Works-Open','Ferry-Hire-Street','Colour-Lab-Entry','Route-Club-Street'],
'Test-Loop':['Campus-Test-Loop','Bell-front'],
'Hire-Row':['Campus-Hire-Row','Kerb']}
def modes(key,shot,o,c):
    code=o['wh_code']
    if key=='First-Ring':
        return o['wh_id']<=11 if shot!='Worktable' else o['wh_id']<=4 or 12<=o['wh_id']<=20
    if key=='Open-Bay':return shot!='Open-Bay-room' or (not c.get('wh_layer','').startswith('Roof · ') and c.type!='LIGHT')
    if key=='Modules':
        return code==shot.rsplit('-',1)[0] and (not shot.endswith('-Open') or (not c.get('wh_layer','').startswith('Roof') and c.type!='LIGHT'))
    if key=='Fleet':return shot=='Fleet' or code==shot.rsplit('-',1)[0]
    if shot=='Bell-front':return code not in ('Floor-pump','Open-sign','Hoop-bench','Route-post','Flower-tub')
    if shot=='Kerb':return code not in ('Shade-tree',WORKS,'Route-post')
    return True
def cloud(p):
    return [v.co.copy() for v in p.data.vertices]
def one_side(q,t):
    ref=KDTree(len(t))
    for i,p in enumerate(t):ref.insert(p,i)
    ref.balance()
    return float(max(ref.find(p)[2] for p in q))
def layers(native,imported):
    pairs=0;worst_position=0.;worst_transform=0.;source_count=0;new_count=0;tested=set()
    for a,b in zip(native,imported):
        assert a['wh_code']==b['wh_code'] and a['wh_id']==b['wh_id']
        left={c['wh_layer']:c for c in a.children if c.type=='MESH'}
        right={c['wh_layer']:c for c in b.children if c.type=='MESH'}
        assert set(left)==set(right)
        for k,u in left.items():
            v=right[k]
            assert len(u.data.loop_triangles)==len(v.data.loop_triangles)
            worst_transform=max(worst_transform,float(np.abs(np.array(u.matrix_world)-np.array(v.matrix_world)).max()))
            pairs+=1
            key=u.data,v.data
            if key not in tested:
                tested.add(key)
                aa=cloud(u);bb=cloud(v)
                source_count+=len(aa);new_count+=len(bb)
                e=max(one_side(aa,bb),one_side(bb,aa))
                worst_position=max(worst_position,e)
                assert e<.000001,(a.name,k,e)
    assert worst_transform<.00002,worst_transform
    return dict(layer_instances=pairs,unique_mesh_pairs=len(tested),native_position_count=source_count,import_position_count=new_count,
          worst_bidirectional_local_vertex_gap_m=worst_position,largest_abs_matrix_difference=worst_transform)
def frame(key,shot,roots,lights,mode):
    a=proof[shot]
    assert a['source']==key+'.blend' and a['source_sha256']==sha(ROOT/'Scenes'/a['source'])
    assert a['camera_script_sha256']==sha(Path(__file__).with_name('photos.py'))
    assert a['output_sha256']==sha(WORK/'renders'/(shot+'.png'))
    scene=ctx.scene
    s=scene.camera
    s.location=Vector(a['view'])
    s.rotation_euler=a['euler']
    s.data.type='ORTHO'
    s.data.ortho_scale=a['ortho_scale']
    s.data.clip_start=.03
    s.data.clip_end=500
    if key=='Modules':bpy.data.objects['Paper floor'].location.z=-.0004
    for o in roots:
        for c in o.children:
            c.hide_render=not modes(key,shot,o,c)
    for light in lights:
        if light.parent:light.hide_render=not modes(key,shot,light.parent,light)
    ctx.view_layer.update()
    width=928
    height=round(width*a['resolution'][1]/a['resolution'][0])
    lamps=sorted((o.name,o.data.energy,list(o.data.color),[list(row) for row in o.matrix_world]) for o in lights if not o.hide_render)
    active=sum(1 for ob in scene.objects if ob.type=='MESH' and not ob.hide_render and ob.name!='Paper floor')
    assert active==a['visible_meshes'],(shot,active,a['visible_meshes'])
    state=dict(visible_meshes=active,camera_matrix=[list(row) for row in s.matrix_world],ortho_scale=s.data.ortho_scale,
        lamps=hashlib.sha256(json.dumps(lamps,sort_keys=True).encode()).hexdigest(),lamp_count=len(lamps),pixels=[width,height],samples=samples)
    outname=shot+'-'+mode
    render(outname,samples,output,width,height)
    return state,sha(output/(outname+'.png'))
def examine(key,shots):
    rows={}
    nr=load_native(key,ROOT)
    seen=set(ctx.scene.objects)
    lights=[o for o in seen if o.type=='LIGHT']
    for shot in shots:
        state,pic=frame(key,shot,nr,lights,'Blender')
        rows[shot]=dict(setup=state,native_render_sha256=pic)
    for o in nr:
        for c in o.children:
            if c.type=='MESH':c.hide_render=True
    glb=ROOT/'GLB'/(key+'.glb')
    assert bpy.ops.import_scene.gltf(filepath=str(glb),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    new=set(ctx.scene.objects)-seen
    gr=sorted((o for o in new if o.get('wh_code')),key=lambda o:o['wh_id'])
    assert not any(o.type in ('CAMERA','LIGHT') for o in new) and len(gr)==len(nr)
    geom=layers(nr,gr)
    for shot in shots:
        state,pic=frame(key,shot,gr,lights,'GLB')
        assert state==rows[shot]['setup'],(shot,state,rows[shot]['setup'])
        rows[shot]['glb_render_sha256']=pic
    return dict(blend_sha256=sha(ROOT/'Scenes'/(key+'.blend')),glb_sha256=sha(glb),geometry=geom,shots=rows)
def main():
    f=CHECK/'Comparison.json'
    args=sys.argv[sys.argv.index('--')+1:]
    results=json.loads(f.read_text()) if args and f.exists() else {}
    for name in args or sets:
        results[name]=examine(name,sets[name])
        f.write_text(json.dumps(results,indent=1)+'\n')
    print('Native / GLB proof pairs',sum(len(r['shots']) for r in results.values()))
if __name__=='__main__':main()

