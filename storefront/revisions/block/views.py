import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from architecture import *
import os,time
VIEW=D/'views'
VIEW.mkdir(exist_ok=True)

def world(target,delta,span,name='Overview',floor_z=-.006):
    scene=ctx.scene
    g=studio(scene)
    for o in list(g.objects):
        if o.type=='CAMERA' and o!=scene.camera:bpy.data.objects.remove(o,do_unlink=True)
    floor=scene.objects['Infinite paper']
    floor.location.z=floor_z
    floor.data.clear_geometry()
    floor.data.from_pydata([(-250,-250,0),(250,-250,0),(250,250,0),(-250,250,0)],[],[(0,1,2,3)])
    floor.data.update()
    for ob in list(g.objects):
        if ob.type!='LIGHT':continue
        if ob.data.type=='SUN':
            ob.data.angle=.106
            ob.data.energy=3.54
            ob.rotation_euler=Vector((.624,.9,-1.444)).to_track_quat('-Z','Y').to_euler()
        else:
            d=Vector(ob.location)*max(1.2,span/17)
            ob.location=d+Vector(target)
            ob.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
            ob.data.energy*=.56*max(1.2,span/17)**2
            ob.data.size*=max(1.2,span/17)
    scene.world.node_tree.nodes['Background'].inputs[1].default_value=.478
    scene.render.resolution_x=2000
    scene.render.resolution_y=1500
    scene.render.filepath='//Render/'+name+'.png'
    scene.unit_settings.system='METRIC'
    scene.unit_settings.length_unit='METERS'
    cam=scene.camera
    cam.name=name
    eye(cam,target,delta,span)
    setup_view(scene)
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=None
    return g

def eye(cam,target,delta,span):
    cam.location=Vector(target)+Vector(delta)
    cam.rotation_euler=(-Vector(delta)).to_track_quat('-Z','Y').to_euler() if delta[0] or delta[1] else (0,0,0)
    cam.data.type='ORTHO'
    cam.data.ortho_scale=span

def fill(group,location,w,size=.34):
    data=bpy.data.lights.new("Practical",'POINT')
    data.energy=w
    data.color=(1,.644,.331)
    data.shadow_soft_size=size
    lamp=bpy.data.objects.new("Practical",data)
    lamp.location=location
    group.objects.link(lamp)
    return lamp

def glow(root):
    name=root['part_code']
    if name!=BOAT:
        i=HOUSES.index(name)
        for xyz,w,c in [((2.917,2.731,2.713),181,(1,.786,.552)),((3.875,1.123,2.718),53,(1,.688,.403))]+(
                [((2.841,2.79,5.721),212,(1,.827,.618)),((2.116,1.281,5.087),56,(1,.663,.347))]
                if i in (1,2,5,7) else []):
            lamp=fill(root.users_collection[0],xyz,w,.443)
            lamp.data.color=c
            lamp.parent=root
        return
    for xyz,w in [((.56,3.954,2.735),41),((4.03,.603,2.681),29),((3.18,3.217,2.49),74),((1.95,1.95,2.859),30)]:
        lamp=fill(root.users_collection[0],xyz,w)
        lamp.parent=root

def render(name,cam,x,y,samples=30):
    scene=ctx.scene
    gpu(scene)
    eye(scene.camera,*cam)
    scene.render.resolution_x=x
    scene.render.resolution_y=y
    scene.cycles.samples=samples
    scene.render.filepath=str(VIEW/(name+'.png'))
    bpy.ops.render.render(write_still=True)
    print('RENDER',name,flush=True)

housecam=((2.75,2.75,3.647),(-13,-16,8.34),11.997)
inside=((3.01,3.01,1.933),(-3,-4,26),9.33)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bank=palette()
    b=Maker(bank,BOAT)
    b.boatworks()
    root=b.finish()
    g=world(*housecam)
    glow(root)
    render('Pilot-Boat',housecam,1060,866,9)
    render('Flashing',((2.35,2.33,5.699),(-13,-16,8.34),3.62),1090,620,21)
    for ob in root.children:
        if ob.get('layer')=='Roof':ob.hide_render=True
    render('Pilot-Inside',inside,984,900,9)
    for ob in root.children:
        if ob.get('layer') in ('Entrance','Frames display','Cutter display'):ob.hide_render=True
    render('Pilot-Workshop',((3.04,3.05,1.418),(-10,-15,15),7.94),1000,803,10)

