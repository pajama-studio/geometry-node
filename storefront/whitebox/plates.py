from views import *
def cover():
    load_kit('01-Fork')
    a,j=load_actor('Pace','Jump',.475,(.85,11.8,1.18),180)
    light((0,11.7,1.4),6.5,(.6,.45,.66),2.04,power=.82,dark=False)
    sc=bpy.context.scene
    sc.world.node_tree.nodes['Background'].inputs[1].default_value=.29
    for obj in sc.objects:
        if obj.type=='LIGHT':
            obj.data.energy*=.75
            if obj.name.startswith('Edge light'):obj.data.energy*=.6
    d=bpy.data.lights.new("Sun","SUN")
    d.energy=1.6;d.angle=.16
    ob=bpy.data.objects.new("Sun",d);sc.collection.objects.link(ob)
    ob.rotation_euler=(-V((.1,-1.,1.3))).to_track_quat('-Z','Y').to_euler()
    shoot('01-Itch-Cover',1260,1000,((.8,11.72,1.36),5.2,(1,.126,.885),8.06,57),32)
    shoot('02-Square',1600,1600,((.68,11.68,1.32),4.9,(1,.19,.85),7.28,54),30)
    shoot('03-Wide',2160,1215,((.8,11.73,1.43),5.2,(1,.1,.88),8.25,57),32)
if __name__=='__main__':cover()
