"""Open the saved example without enabling the generator and derive reusable parts."""
from pathlib import Path
import os,sys,json,math
from mathutils import Matrix,Vector
import bpy
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/'dev'))
from studio import gpu,setup_view
dst=P/'build'
glb=dst/'GLB'
glb.mkdir(exist_ok=True)
ctx=bpy.context
def open_scene():
    bpy.ops.wm.open_mainfile(filepath=str(dst/'Quayside.blend'))
    assert not hasattr(bpy.types.Scene,'quay_settings')
    assert not bpy.data.libraries and not bpy.data.texts
    ctx.view_layer.update()
    root=next(o for o in ctx.scene.objects if o.get('quay_settings'))
    assert len(root.children_recursive)==52 and json.loads(root['quay_settings'])['artisan']
    return root

def meshes(objects):
    return [ob for ob in objects if ob.type=='MESH']

def dimensions(objects):
    dg=ctx.evaluated_depsgraph_get()
    corners=[]
    count=0
    for obj in meshes(objects):
        ob=obj.evaluated_get(dg)
        count+=sum(len(f.vertices)-2 for f in ob.data.polygons)
        corners.extend(ob.matrix_world @ p.co for p in ob.data.vertices)
    return dict(meshes=len(meshes(objects)),triangles=count,
                size_m=[round(max(axis)-min(axis),5) for axis in zip(*corners)])

def portable():
    for mat in bpy.data.materials:
        if not mat.get("quay_part"):continue
        tree=mat.node_tree
        for n in list(tree.nodes):
            if n.type not in ('OUTPUT_MATERIAL','BSDF_PRINCIPLED'):tree.nodes.remove(n)
        bs=tree.nodes.get('Principled BSDF')
        bs.inputs["Base Color"].default_value=(*mat.diffuse_color[:3],1)
        bs.inputs['Alpha'].default_value=mat.diffuse_color[3]
        mat.use_backface_culling=False

summary={}
def export(name,objects):
    bpy.ops.object.select_all(action='DESELECT')
    for ob in objects:
        if ob.type in ('MESH','EMPTY'):ob.select_set(True)
    ctx.view_layer.objects.active=objects[0]
    ctx.view_layer.update()
    info=dimensions(objects)
    out=glb/(name+'.glb')
    status=bpy.ops.export_scene.gltf(filepath=str(out),export_format='GLB',use_selection=True,
             export_apply=True,export_texcoords=False,export_lights=False,export_animations=False,
             export_cameras=False,export_extras=False,export_yup=True,export_materials='EXPORT')
    assert 'FINISHED' in status
    summary[name]=info
    print('EXPORTED',name,info,flush=True)

# Collection IDs and catalogue layout with dimensions unchanged.
parts=[
    ('Jules-with-tender',[25,26],(-1.79,1.36,0),17),
    ('Nell-at-the-window',[27],(1.76,1.36,0),-37),
    ('Cutter-and-cradle',[17,18,19],(.014,1.233,0),-11),
    ('Hull-and-jig',[20,21],(-.552,-.806,0),10),
    ('Desk-lamp',[22],(-2.023,-.991,0),7),
    ('Rosemary',[15,16],(2.165,-1.194,0),0),
    ('Carved-sign',[14],(.819,-1.041,0),28),
    ('Pier-lantern',[13],(1.504,-1.474,0),-23),
    ('Lofting-plan',[24],(-.655,-1.652,0),-1),
    ('Timber-stock',[23],(.301,-1.737,0),-6),
    ('Tender',[26],(-1.69,-1.779,0),-19),
]

def make_parts(root,do_export):
    scene=ctx.scene
    units=[]
    for name,ids,pos,rotation in parts:
        col=bpy.data.collections.new(name)
        scene.collection.children.link(col)
        master=bpy.data.objects.new(name,None)
        master.empty_display_size=.126
        col.objects.link(master)
        copied=[]
        for idx in ids:
            source=next(ob for ob in root.children_recursive if ob.type=='MESH' and ob.name.startswith(str(idx)+' '))
            obj=source.copy()
            if 'quay_part' in obj:del obj['quay_part']
            obj.parent=master
            col.objects.link(obj)
            obj.name=name+'  /  '+source.name.split('  /  ')[-1]
            obj.matrix_basis=source.matrix_basis.copy()
            copied.append(obj)
        local=[ob.matrix_basis @ v.co for ob in copied for v in ob.data.vertices]
        offset=Vector([(min(a)+max(a))*.5 for a in zip(*local)])
        offset.z=min(p.z for p in local)
        if name in ('Jules-with-tender','Nell-at-the-window'):
            offset.x=offset.y=0
            offset.z=0
        for obj in copied:obj.location-=offset
        ctx.view_layer.update()
        if do_export:export(name,[master]+copied)
        master.location=pos
        master.rotation_euler.z=math.radians(rotation)
        col.instance_offset=pos
        units.append(master)
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=None
    original=root.users_collection[0]
    for ob in list(original.objects):bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.collections.remove(original)
    for ob in list(scene.objects):
        if ob.type=='CAMERA' and ob!=scene.camera:
            bpy.data.objects.remove(ob,do_unlink=True)
    floor=scene.objects["Infinite paper"]
    floor.location.z=-.002
    cam=scene.camera
    cam.name='Parts / catalogue'
    target=Vector((0,-.114,.833))
    cam.location=(0,-12,8.5)
    cam.rotation_euler=(target-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=6.15
    scene.render.resolution_x=2160
    scene.render.resolution_y=1350
    scene.render.filepath='//Render/Parts.png'
    setup_view(scene)
    ctx.view_layer.update()
    return units

if __name__=='__main__':
    root=open_scene()
    if not os.getenv('PREVIEW'):
        portable()
        export('Quayside',[root]+list(root.children_recursive))
        shell=[ob for ob in root.children_recursive if ob.parent.name[:1] not in ['D','E']
            and (ob.type=='EMPTY' and ob.name[0] in 'ABC' or ob.type=='MESH' and int(ob.name[:2])<13)]
        export('Facade',[root]+shell)
        make_parts(root,True)
        (dst/'exports.json').write_text(json.dumps(summary,indent=2))
        root=open_scene()
    units=make_parts(root,False)
    scene=ctx.scene
    if not os.getenv('PREVIEW'):
        bpy.ops.wm.save_as_mainfile(filepath=str(dst/'Parts.blend'),compress=True)
    gpu(scene)
    scene.cycles.samples=10 if os.getenv("PREVIEW") else 40
    scene.render.resolution_percentage=49 if os.getenv('PREVIEW') else 100
    scene.render.filepath=str(dst/'Parts.png')
    bpy.ops.render.render(write_still=True)

