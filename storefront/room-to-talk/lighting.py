"""Blender collection hierarchy and camera staging for Room to Talk."""
from editions import *
def direct(roots,records,key):
    assert len(roots)==len(LAYERS[key])==len(records)
    top={}
    parents={}
    rolegroups={}
    original=list(ctx.scene.collection.children)
    for j,description in PLOTS[key].items():
        c=description
        level=LAYERS[key][TABLES[key].index(j)]
        room=col(level)
        top[level]=room
        pivot=put(room,'Room | '+level,None,(c['x'],c['y'],0))
        pivot.rotation_euler[2]=radians(c['deg'])
        pivot.empty_display_type='PLAIN_AXES'
        pivot.empty_display_size=.34
        pivot['rt_room']=c['theme']
        pivot['rt_plot']=int(j)
        pivot['Hint']='Move or rotate this room. Local origin is the finished floor centre.'
        parents[j]=pivot
    ctx.view_layer.update()
    for i,(root,r,area,plot) in enumerate(zip(roots,records,LAYERS[key],TABLES[key])):
        if area not in top:top[area]=col(area)
        kind=PARTS[r.code].kind
        if kind=='Roof':groupname='90 | Roofs'
        elif kind in ('Front','Wing','Door'):groupname='80 | Enclosures'
        elif kind=='Shell':groupname='01 | Room box'
        elif kind in ('People',):groupname='20 | People'
        elif kind in ('Ground','Cladding'):groupname='02 | Foundations'
        elif kind in ('Table','Seating','Storage','Rug'):groupname='10 | Furniture'
        else:groupname='30 | '+('Furnishings' if plot>=0 else 'Details')
        if groupname.startswith(('80','90')):label=(groupname,'all')
        else:label=groupname,area
        g=rolegroups.get(label)
        if not g:
            g=col(groupname if label[1]=='all' else area+' / '+groupname,None if label[1]=='all' else top[area])
            rolegroups[label]=g
        root['rt_zone']=area
        root['rt_plot']=plot
        if plot>=0:
            mw=root.matrix_world.copy()
            root.parent=parents[plot]
            root.matrix_world=mw
        for ob in [root]+list(root.children):
            for c in list(ob.users_collection):c.objects.unlink(ob)
            g.objects.link(ob)
    for c in original:
        assert not c.objects and not c.children
        bpy.data.collections.remove(c)
    ctx.view_layer.update()
    if key in (MASTER,ALTERNATE):
        lamp_group=col('75 | Room lights')
        for j,par in parents.items():
            light=point(lamp_group,(0,-.08,2.792),53,1.13,(1,.769,.583),par)
            light.name='Ceiling bounce | '+par['rt_room']
    if key==MASTER:
        g=rolegroups['90 | Roofs','all']
        g.hide_render=True
        g.hide_viewport=True
    ctx.view_layer.update()
def portable(roots):
    # Save only renderable assets and their pivots in binary glTF. The room
    # wrappers live only in Blender. Store the cluster ID as a portable extra.
    for c in bpy.data.collections:
        if c.hide_viewport:c.hide_viewport=False
    ctx.view_layer.update()
    for root in roots:
        if root.parent:
            m=root.matrix_world.copy()
            root.parent=None
            root.matrix_world=m
    ctx.view_layer.update()
def stage(key,roots):
    if key in THEMES:
        studio_for(roots,(.804,-1.309,1.018),1920,1536,1.078,'Paper')
    elif key==FOCUS:studio_for(roots,(.511,-1.561,.957),2100,1360,1.062,'Parchment')
    elif key==MASTER:studio_for(roots,(-.605,-1.332,2.57),2200,1470,1.069,'Paper')
    elif key==ALTERNATE:studio_for(roots,(.938,-1.348,1.68),1900,1660,1.048,'Paper')
    elif key=='Kit':studio_for(roots,(.796,-1.424,1.034),1900,1440,1.101,'Paper')
    else:studio_for(roots,(.019,-.815,2.274),2450,1810,1.051,'Parchment')
    ctx.scene['RT title']=caption(key)
    ctx.scene['RT guidance']='Pick a module root to move it. See START.html for instructions. All dimensions are metres.'
    if key in (MASTER,ALTERNATE):
        ctx.scene['RT enclosure']='Toggle collection 90 | Roofs in viewport and render. Use 80 | Enclosures for a two-wall model.'
    setup_view()

