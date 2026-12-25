"""Arrange actual animation poses from the saved native cats for the cover."""
from portraits import *
from mathutils import Matrix
def actor(i,k,t,x,y,a,mug=False):
    p=profile(i);f=K/'Blender'/(p.label+'.blend')
    with bpy.data.libraries.load(str(f),link=False) as (src,dst):
     assert p.label in src.collections,(p.label,src.collections)
     dst.collections=[p.label]
     dst.actions=[CLIPS[k][0]]
    orig=dst.collections[0]
    ctx.scene.collection.children.link(orig)
    root=next(o for o in orig.all_objects if o.type=='ARMATURE')
    assign(root,dst.actions[0]);ctx.scene.frame_set(t+1)
    frame=Matrix.Translation((x,y,0))@Matrix.Rotation(radians(a),4,'Z')
    graph=ctx.evaluated_depsgraph_get()
    c=col(p.name+' '+str(t))
    for o in orig.all_objects:
        if o.type!='MESH':continue
        posed=o.evaluated_get(graph)
        me=bpy.data.meshes.new_from_object(posed,preserve_all_data_layers=True,depsgraph=graph)
        obj=new(c,p.name+' '+o.name,me);obj.matrix_world=frame@posed.matrix_world
    ctx.scene.collection.children.unlink(orig)
    if mug:
        plan=json.loads((W/'cup'/(p.code+'.json')).read_text())
        cup=place(c,'Tea-mug',0,0)
        cup.matrix_world=frame@Matrix.Translation((plan['x'],plan['y'][t],0))@Matrix.Diagonal((plan['sx'],abs(plan['sx']),plan['sz'],1))
    return c
# id, action, key (zero based), x, y, yaw, tea
tables=[
 [(12,5,31,-.462,.08,29),(1,0,56,-.028,-.045,-36,True),(35,9,46,.439,.125,-38)],
 [(12,5,11,-.447,.074,32),(1,0,34,-.022,-.046,-39,True),(33,8,22,.431,.065,-31)],
 [(12,8,32,-.461,.085,29),(1,0,56,-.023,-.05,-37,True),(34,5,22,.425,.058,-21)],
 [(24,1,29,-.89,.027,29),(12,5,31,-.443,.065,29),(1,0,56,-.033,-.042,-33,True),(35,9,46,.42,.114,-31),(42,8,38,.862,.023,-26)],
 [(12,5,31,-.418,.046,26),(1,0,56,-.02,-.013,-35,True),(35,9,38,.392,.095,-26)],
 [(12,5,31,-.514,.064,25),(1,0,56,-.004,-.045,-36,True),(35,9,46,.45,.125,-36)],
 [(24,1,29,-.962,.06,32),(12,5,31,-.516,.047,25),(1,0,56,-.008,-.047,-36,True),(35,9,46,.44,.119,-31),(42,8,38,.95,.03,-27)],
 [(12,5,31,-.512,.04,24),(1,0,56,-.003,-.053,-35,True),(33,8,22,.457,.04,-36)],
]
def photo_group(num,mode):
    fresh();s=ctx.scene
    sets=[actor(*cast) for cast in tables[num]]
    studio=lights(False)
    for o in studio.objects:
     if o.type!='LIGHT':continue
     f=1.26 if len(sets)==3 else 1.49
     o.location*=f;o.data.energy*=f*f*.96;o.data.size*=f
    backdrop=paper('f4f3ed');backdrop.is_shadow_catcher=True
    # Compare both real coverage and camera framing on the active stage.
    width=1.67 if len(sets)==3 else 2.79
    pixels=1160 if mode=='test' else 3000
    cam((0,-.017,.241),(0,-1,.266),width,pixels,round(pixels*.88/width))
    s.render.film_transparent=True
    photo(W/'posters'/f'{mode}-{num}.png',12 if mode=='test' else 56)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for i in args[1:]:photo_group(int(i),args[0])
