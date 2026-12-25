"""Two linked lighting setups and five selectable views for Harbour Walk."""
from harbour import *
DAY='01 | Harbour Walk'
EVENING='02 | Blue hour'
VIEWS=('01 | The waterfront','02 | Along the quay','03 | The concert','04 | Clockwater Station','05 | From above')
# Locations in Blender metres, aimed at real figures in the furnished collection.
def cameras(scene,group,roots):
    w,h=2640,1880
    main=scene.camera
    main.name=VIEWS[0]
    main.data.name=main.name
    main.hide_select=True
    for name,aim,delta,lens,blur in [
        (VIEWS[1],(18.464,8.831,3.459),(-9.582,-15.708,6.179),31,2.91),
        (VIEWS[2],(19.409,24.373,1.53),(-.237,-5.714,1.159),50,3.47),
        (VIEWS[3],(21.18,33.642,3.843),(8.22,-9.875,4.671),28,3.843),
        (VIEWS[4],(22.5,22.5,3.043),(0,0,89),None,0)]:
        c=put(group,name,bpy.data.cameras.new(name))
        c.hide_select=True
        scene.camera=c
        camera(aim,delta,66.139,w,h,lens)
        c.data.dof.use_dof=bool(blur)
        if blur:
            c.data.dof.aperture_fstop=blur
            c.data.dof.focus_distance=Vector(delta).length
            c.data.dof.aperture_blades=9
    scene.camera=main
    scene.render.filepath='//Render/Harbour-Walk.png'
    return group
def backdrop(g):
    # The low waterfront camera needs a continuous paper sweep past the north edge.
    o=next(o for o in g.objects if o.type=='MESH')
    curve=[(-210.,0.),(49.,0.)]+[(53+24*sin(j*pi/40),24-24*cos(j*pi/40)) for j in range(21)]+[(77.,112.)]
    v=[(x,y,z) for y,z in curve for x in (-275.,275.)]
    faces=[(t,t+1,t+3,t+2) for t in range(0,len(v)-2,2)]
    o.data.clear_geometry()
    o.data.from_pydata(v,[],faces)
    for f in o.data.polygons:f.use_smooth=True
    o.data.update()
def blue_hour(roots):
    day=ctx.scene
    day.name=DAY
    day.world.name='Daylight'
    lightday=bpy.data.collections['90 | Studio']
    lightday.name='90 | Morning light'
    backdrop(lightday)
    lamp_glass=pigment('Lamp')
    for o in roots:
        if o.get('ll_code')!='Promenade-Lamp':continue
        for c in o.children:
            if c.type!='MESH':continue
            for i,mat in enumerate(c.data.materials):
                if mat.name=='LL | Lemon':c.data.materials[i]=lamp_glass
    shared=col('88 | Five views')
    lightday.objects.unlink(day.camera)
    shared.objects.link(day.camera)
    cameras(day,shared,roots)
    afternoon=day.camera
    night=bpy.data.scenes.new(EVENING)
    night.unit_settings.system='METRIC'
    for group in day.collection.children:
        if group!=lightday:night.collection.children.link(group)
    ctx.window.scene=night
    pos=afternoon.location
    span=afternoon.data.ortho_scale
    target=pos+afternoon.rotation_euler.to_matrix()@Vector((0,0,-span*1.34))
    group=studio(target,pos-target,span,-.346,'LakePaper',2640,1880)
    group.name='91 | Blue hour'
    backdrop(group)
    unused=night.camera
    night.camera=afternoon
    bpy.data.objects.remove(unused,do_unlink=True)
    night.world.name='Evening air'
    bg=night.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.246,.411,.761,1.)
    bg.inputs[1].default_value=.179
    night.view_settings.exposure=.794
    night.render.filepath='//Render/Blue-hour.png'
    night.cycles.samples=56
    for o in group.objects:
        if o.type!='LIGHT':continue
        name=o.name.split('.')[0]
        ratio,tone={'Early sun':(.131,(.29,.509,.993)),'Sky':(.222,(.46,.618,1.)),
            'Afternoon rim':(.397,(.975,.473,.321)),'Bounce':(.226,(.307,.471,.88))}[name]
        o.data.energy*=ratio
        o.data.color=tone
        o.name='Blue hour | '+name
    for o in roots:
        code=o['ll_code']
        if code in ('Promenade-Lamp','Inn-Lantern'):
            x,y,z,v=PARTS[code].lights[0]
            p=point(group,(x,y-.178,z-.49),141 if code=='Promenade-Lamp' else 56,.396,(1.,.413,.133),o)
            p.name='Lantern glow | '+code
        elif code in MAIN_KEYS.values() or code=='Concert-Pavilion':
            for x,y,z,power in PARTS[code].lights:
                p=point(group,(x,y,z-.211),power*.612,.49,(1.,.418,.129),o)
                p.name='Inside | '+code
            wid,depth=PARTS[code].lot
            if code=='Concert-Pavilion':points=[(4.5,2.05,3.312)]
            elif code=='Lakeside-Inn':points=[(4.62,.061,2.615),(7.394,.061,2.615)]
            elif code=='Clockwater-Station':points=[(2.923,.186,2.781),(9.077,.186,2.781)]
            elif code=='Palm-House':points=[(4.943,.129,2.337),(7.057,.129,2.337)]
            else:points=[(wid*.513,.08,2.417)]
            for loc in points:
                p=point(group,loc,63,.372,(1.,.48,.183),o);p.name='Eaves | '+code
    for o in group.objects:o.hide_select=True
    for k in ('ll_version','ll_title','ll_guide','ll_publisher'):night[k]=day[k]
    day['ll_lighting']='Daylight. Choose 02 | Blue hour in the Scene selector for evening light.'
    night['ll_lighting']='Evening. The building collections and five camera objects are shared with the daylight scene.'
    assert all(ctx.scene.objects.get(o.name)==o for o in roots)
    ctx.window.scene=day
    setup_view()
