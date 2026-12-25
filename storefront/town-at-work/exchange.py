"""Export each character with its skin and one prop at its grip origin."""
import os,sys,json,math,hashlib,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from maker import *
import rigging
from mathutils import Vector,Matrix
import numpy as np
from mathutils.kdtree import KDTree
def glb(wanted,path,skin):
    bpy.ops.object.select_all(action='DESELECT')
    for o in wanted:o.select_set(True)
    ctx.view_layer.objects.active=wanted[0]
    path.parent.mkdir(exist_ok=True,parents=True)
    options=dict(filepath=str(path),export_format='GLB',use_selection=True,
          export_apply=False,export_extras=True,export_yup=True,export_animations=False,
          export_rest_position_armature=True,export_skins=skin,export_morph=False,
          export_normals=True,export_tangents=False,export_texcoords=False,export_materials='EXPORT',
          export_cameras=False,export_lights=False,export_leaf_bone=False,export_vertex_color='NONE')
    if skin:options.update(export_def_bones=True,export_armature_object_remove=False)
    assert 'FINISHED' in bpy.ops.export_scene.gltf(**options)
    print('SAVED',str(path.name),path.stat().st_size,flush=True)
def pigments():
    for m in bpy.data.materials:
        if 'tw_pigment' not in m:continue
        shader=m.node_tree.nodes.get('Principled BSDF')
        if shader:
            for n in ['Base Color','Normal']:
                for link in list(shader.inputs[n].links):m.node_tree.links.remove(link)
def write(root,folder):
    pigments()
    p=entries[root['tw_number']-1]
    ctx.view_layer.update()
    target=folder/'Characters'/(p.code+'.glb')
    glb([root]+list(root.children),target,True)
    tool=next(o for o in root.children if o['tw_layer']=='Equipment')
    data=tool.data.copy()
    # Strip armature weights and make the exchange point the asset origin.
    contact=Matrix([root['tw_socket_matrix'][4*i:4*i+4] for i in range(4)])
    data.transform(contact.inverted())
    prop=put(ctx.scene.collection,p.tool,data)
    prop['tw_layer']='Equipment'
    prop['tw_socket']=fits[p.fit]
    prop['tw_code']=p.code
    glb([prop],folder/'Equipment'/(p.code+'.glb'),False)
    bpy.data.objects.remove(prop,do_unlink=True)
def snapshot(root):
    ctx.view_layer.update()
    graph=ctx.evaluated_depsgraph_get()
    d={}
    for o in root.children:
        if o.type!='MESH':continue
        ev=o.evaluated_get(graph)
        pts=np.empty(len(ev.data.vertices)*3,np.float32)
        ev.data.vertices.foreach_get('co',pts)
        tr=np.array(ev.matrix_world)
        coords=pts.reshape(-1,3)@tr[:3,:3].T+tr[:3,3]
        d[o['tw_layer']]=coords
    return d
def skin_delta(root):
    ctx.view_layer.update()
    return {b.name:(root.matrix_world@b.matrix@b.bone.matrix_local.inverted()@root.matrix_world.inverted()).copy() for b in root.pose.bones if b.bone.use_deform}
def apply_delta(root,matrices):
    # Transform in world space so importer-specific bone rolls are irrelevant.
    ctx.view_layer.update()
    desired={}
    inv=root.matrix_world.inverted()
    for posebone in root.pose.bones:
        desired[posebone.name]=inv@matrices[posebone.name]@root.matrix_world@posebone.bone.matrix_local
    for bone in root.pose.bones:
        parent=bone.parent
        if parent:
            basis=bone.bone.matrix_local.inverted()@parent.bone.matrix_local@desired[parent.name].inverted()@desired[bone.name]
        else:basis=bone.bone.matrix_local.inverted()@desired[bone.name]
        bone.matrix_basis=basis
    ctx.view_layer.update()
def measure(source,duplicate):
    assert set(source)==set(duplicate),(set(source),set(duplicate))
    error={}
    for name,pts in source.items():
        kd=KDTree(len(pts))
        for i,q in enumerate(pts):kd.insert(q,i)
        kd.balance()
        other=duplicate[name]
        error[name]=max(kd.find(v)[2]for v in other)
    return error
def import_model(path):
    clean()
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(path),import_shading='NORMALS',bone_heuristic='BLENDER',disable_bone_shape=True)
    ctx.view_layer.update()
    armatures=[o for o in ctx.scene.objects if o.type=='ARMATURE']
    assert len(armatures)==1
    return armatures[0]
def check(path,original,trialpose,delta):
    new=import_model(path)
    assert len(new.data.bones)==57
    assert len([b for b in new.data.bones if b.name.endswith(('.L','.R')) and '.0' in b.name and not b.name.startswith('Twist')])==30
    assert len(new.children)==10,[(o.name,o.type,o.get('tw_layer',''))for o in new.children]
    assert set(delta)==set(new.pose.bones.keys())
    for o in new.children:
        assert any(m.type=='ARMATURE' and m.object==new for m in o.modifiers),o.name
    if new.animation_data:
        # Validate the bind and a fresh hand-authored pose independently of playback.
        new.animation_data_clear()
        for bone in new.pose.bones:bone.matrix_basis=Matrix.Identity(4)
        ctx.view_layer.update()
    neutral=snapshot(new)
    rest=measure(original,neutral)
    apply_delta(new,delta)
    animated=snapshot(new)
    posed=measure(trialpose,animated)
    print('ERROR mm',path.name,max(rest.values())*1000,max(posed.values())*1000,flush=True)
    if max(posed.values())>.00015:print('DIFF',posed)
    assert max(rest.values())<.00015 and max(posed.values())<.00015,(rest,posed)
    return dict(bind_m=max(rest.values()),posed_m=max(posed.values()),layers=len(neutral),joints=len(new.data.bones))
def run():
    directory=WORK/'exchange'
    args=sys.argv[sys.argv.index('--')+1:]
    for name in args:
        clean()
        p=entries[int(name)-1]
        root=person(p,col(p.code),rigged=True)
        write(root,directory)
        original=snapshot(root)
        rigging.pose_test(root)
        trialpose=snapshot(root)
        delta=skin_delta(root)
        check(directory/'Characters'/(p.code+'.glb'),original,trialpose,delta)
if __name__=='__main__':run()
