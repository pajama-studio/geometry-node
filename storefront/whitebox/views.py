"""Photographs are made from the exported project and reopened character files."""
from common import *
from layouts import plans
from motion import CLIPS
from mathutils import geometry as geom
def load_actor(name,take,phase,pos=(0,0,0),heading=0,method='blend'):
    origin=0 if method=='glb' else 1
    if method=='blend':
        with bpy.data.libraries.load(str(B/'Runners'/(name+'.blend')),link=False) as (src,dst):
            dst.objects=[name,name+' Shell'];dst.actions=[take]
        rig,mesh=dst.objects
        for ob in (rig,mesh):
            if ob.name not in bpy.context.scene.objects:bpy.context.scene.collection.objects.link(ob)
        act=dst.actions[0]
    else:
        prev=set(bpy.data.objects);actions=set(bpy.data.actions)
        if method=='glb':bpy.ops.import_scene.gltf(filepath=str(G/'Assets/Runners'/(name+'.glb')))
        else:bpy.ops.import_scene.fbx(filepath=str(K/'FBX/Runners'/(name+'-Motion.fbx')))
        rig=next(o for o in bpy.data.objects if o not in prev and o.type=='ARMATURE')
        mesh=next(o for o in bpy.data.objects if o not in prev and o.type=='MESH' and o.vertex_groups)
        act=next(a for a in set(bpy.data.actions)-actions if a.name.split('|')[-1].split('.')[0]==take)
    rig.animation_data_create().action=act
    for t in rig.animation_data.nla_tracks:t.mute=True
    t=round(act.frame_range[0])+round(CLIPS[take][0]*phase)
    sc=bpy.context.scene;sc.frame_set(int(t))
    transform=Mat.Translation(V(pos)) @ Mat.Rotation(radians(heading),4,'Z')
    bpy.context.view_layer.update()
    # Freeze a render-only copy so multiple poses can share the camera.
    raw=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me=bpy.data.meshes.new_from_object(raw)
    frozen=bpy.data.objects.new(name+' - '+take,me)
    bpy.context.scene.collection.objects.link(frozen)
    frozen.matrix_world=transform @ raw.matrix_world.copy()
    joints={b.name.split(':')[-1]:(transform@rig.matrix_world@b.head,transform@rig.matrix_world@b.tail) for b in rig.pose.bones}
    for ob in [mesh,rig]:bpy.data.objects.remove(ob,do_unlink=True)
    return frozen,joints
def load_kit(course):
    bpy.ops.wm.open_mainfile(filepath=str(B/'Courses'/(course+'.blend')),use_scripts=False)
    for o in list(bpy.context.scene.objects):
        if o.type!='MESH':bpy.data.objects.remove(o,do_unlink=True)
def light(target,span,vec,scale=1.55,ground=None,dark=True,power=1.,lens=0,distance=0):
    cam=studio(target,span,vec,ground=ground,light_scale=scale)
    sc=bpy.context.scene
    frame(target,span,vec,distance or span*1.9,lens)
    sc.view_settings.view_transform='Khronos PBR Neutral'
    sc.view_settings.look='None'
    sc.view_settings.exposure=-.75
    for l in sc.objects:
        if l.type=='LIGHT':
            l.data.energy*=power
            if l.name.startswith('Key'):
                l.data.energy*=1.2
                l.data.size*=.6
            if l.name.startswith('Broad'):
                l.data.energy*=.93
    world=sc.world;tree=world.node_tree
    bg=tree.nodes.get('Background');bg.inputs[0].default_value=(1.,1.,1.,1.);bg.inputs[1].default_value=.51
    lp=tree.nodes.new('ShaderNodeLightPath')
    mixn=tree.nodes.new('ShaderNodeMixShader')
    sky=tree.nodes.new('ShaderNodeBackground')
    sky.inputs[0].default_value=(.58,.58,.58,1) if dark else (.9,.9,.9,1)
    sky.inputs[1].default_value=1.
    tree.links.new(lp.outputs['Is Camera Ray'],mixn.inputs[0])
    tree.links.new(bg.outputs[0],mixn.inputs[1])
    tree.links.new(sky.outputs[0],mixn.inputs[2])
    tree.links.new(mixn.outputs[0],tree.nodes.get('World Output').inputs['Surface'])
def art_floor(z=-2.65,col='Void',at=(0,0),width=170):
    m=Mesh();m.box((at[0],at[1],z-.1),(width,width,.2),col)
    return m.object('Studio sweep')
def part(key,loc=(0,0,0),heading=0):
    with bpy.data.libraries.load(str(B/'Parts.blend'),link=False) as (src,dst):dst.objects=[key]
    obj=dst.objects[0]
    bpy.context.scene.collection.objects.link(obj)
    obj.location=loc;obj.rotation_euler.z=radians(heading)
    return obj
def shoot(tag,w,h,camera=None,samples=20,factor=1):
    proof='--proof' in sys.argv
    if camera:
        frame(*camera)
    if proof:
        m=min(1,770/max(w,h))
        render(W/'proofs'/(tag+'.jpg'),round(w*m),round(h*m),6)
    else:
        render(M/(tag+'.jpg'),round(w*factor),round(h*factor),samples)
def try_cover():
    load_kit('01-Fork')
    actor,j=load_actor('Pace','Jump',.38,(0,11.69,1.15),180)
    light((0,11.7,1.1),6.5,(1,.48,.66),2.04,power=1.05)
    for i,(target,span,dr,lens,dist) in enumerate([
        ((0,11.7,1.32),6.35,(1,.58,.68),0,13),
        ((0,11.65,1.46),5.55,(1,.47,.46),0,13),
        ((0,11.81,1.35),6.45,(1,.84,.66),45,7.55),
        ((0,11.75,1.38),6.35,(1,.3,.99),54,9.45),
        ((0,11.7,1.3),6.35,(1,.18,.76),42,6.6)]):
        shoot('concept'+str(i),1200,980,(target,span,dr,dist,lens))
def lineup():
    reset()
    light((0,0,.96),4.8,(.32,-1,.18),1.8,ground=0.)
    for i,(name,take,t) in enumerate([('Pip','Crouch',.53),('Pace','Run',.36),('Rook','Signal',.41)]):
        pos=(-1.38+1.38*i,0,.17 if i==1 else 0)
        load_actor(name,take,t,pos,(-22,-38,35)[i])
    shoot('lineup',1800,1100,((0,0,1.1),5.0,(.09,-1,.16),9.,0))
if __name__=='__main__':
    try_cover()
    lineup()
