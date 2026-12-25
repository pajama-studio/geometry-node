from motion import *
import csv,struct
def run(index):
    reset()
    a=Animator(*build(index))
    p=a.p;rig=a.rig;m=a.mesh
    f=K/'FBX'/'Runners'
    print('Stage 1',p.name,flush=True)
    export_fbx(f/(p.name+'-Bind.fbx'),[rig,m])
    export_glb(K/'Bind'/(p.name+'-Bind.glb'),[rig,m])
    a.all_clips()
    print('Stage 2',flush=True)
    export_glb(G/'Assets'/'Runners'/(p.name+'.glb'),[rig,m],True)
    # Some previewers play the first clip immediately. Show Ready in these viewers.
    motion_file=G/'Assets'/'Runners'/(p.name+'.glb')
    raw=motion_file.read_bytes()
    old_n=struct.unpack_from('<I',raw,12)[0]
    doc=json.loads(raw[20:20+old_n])
    doc['animations'].sort(key=lambda row:list(CLIPS).index(row['name']))
    encoded=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode()
    encoded+=b' '*(-len(encoded)%4)
    blob=raw[20+old_n:]
    motion_file.write_bytes(raw[:8]+struct.pack('<II',20+len(encoded)+len(blob),len(encoded))+b'JSON'+encoded+blob)
    export_fbx(f/(p.name+'-Motion.fbx'),[rig,m],True)
    rig.animation_data_create().action=bpy.data.actions['Ready']
    bpy.context.scene.frame_set(1);bpy.context.view_layer.update()
    studio((0,0,.51*p.height),2.64*p.k,(.55,-1,.17),ground=0)
    bpy.context.scene.render.resolution_x=1250
    bpy.context.scene.render.resolution_y=1250
    save(B/'Runners'/(p.name+'.blend'),rig,3.3*p.k,(0,0,.5*p.height),(.52,-1,.13))
    data=dict(name=p.name,height=p.height,triangles=len(m.data.loop_triangles),vertices=len(m.data.vertices),capsule_radius=p.radius,
              bind_bones=len(a.keys),weighted_groups=len(m.vertex_groups),clips=list(CLIPS.keys()))
    dump(W/(p.name+'-native.json'),data)
    dump(W/(p.name+'-contacts.json'),{name:[a.traces[name,j] for j in range(length+1)] for name,(length,_,_) in CLIPS.items()})
    (K/'Data'/'Runners').mkdir(parents=True,exist_ok=True)
    with (K/'Data'/'Runners'/(p.name+'-Skeleton.csv')).open('w',newline='') as st:
        w=csv.writer(st);w.writerow(['Joint','Parent','Type','Blender X (m)','Blender Y (m)','Blender Z (m)'])
        for name,row in a.keys.items():
            w.writerow([PREFIX+name,PREFIX+row['parent'] if row['parent'] else '', 'End' if row['end'] else 'Skin',*(round(z,6) for z in row['a'])])
    print('Finished',data,flush=True)
if __name__=='__main__':
    for i in ([int(arg('--pilot'))] if '--pilot' in sys.argv else (1,0,2)):run(i)

