from blocks import *
from layouts import plans
import shutil
def course(row,variant='A',save_project=True):
    reset(row['key'])
    catalog();materialize()
    roots={key:collection(key) for key in set(LIB[part['id']].info['group'] for part in row['parts'])}
    objects=[]
    for i,part in enumerate(row['parts']):
        if part['mode'] and part['mode']!=variant:continue
        model=LIB[part['id']]
        ob=model.obj.copy()
        ob.name=f"{i+1:02} {part['id']}"
        ob.location=(part['x'],part['y'],part['z']);ob.rotation_euler.z=radians(part['turn'])
        roots[model.info['group']].objects.link(ob)
        ob.asset_clear()
        objects.append(ob)
    for item in LIB.values():bpy.data.objects.remove(item.obj,do_unlink=True)
    bpy.ops.outliner.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
    px,py,pz,span=row['overview']
    studio((px,py,pz),span*1.02,(.4,-.69,1.13))
    sc=bpy.context.scene;sc.render.resolution_x=1560;sc.render.resolution_y=1450
    key=row['key']+('-B' if variant=='B' else '')
    if save_project:
        save(B/'Courses'/(key+'.blend'),None,span*1.09,(px,py,pz),(.38,-.62,1.2))
        export_glb(K/'GLB'/'Courses'/(key+'.glb'),objects)
        for ob in objects:
            if ob.data.users>1:ob.data=ob.data.copy()
        export_fbx(K/'FBX'/'Courses'/(key+'.fbx'),objects)
    print(key,len(objects),flush=True)
    if '--proof' in sys.argv:render(W/'proofs'/(key+'.jpg'),850,800,6)
    return objects
if __name__=='__main__':
    layouts=plans()
    dump(K/'Data'/'Courses.json',layouts)
    for row in layouts:
        if '--only' in sys.argv and row['key']!=arg('--only'):continue
        course(row)
        if row in (layouts[0],layouts[5],layouts[6]):course(row,'B')

