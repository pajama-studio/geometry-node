from library import *
import bpy,math,numpy as np
ctx=bpy.context
def q(v):return [round(float(a),5)for a in v]
def bounds(obs):
    v=[]
    for ob in obs:
        if ob.type in ['MESH','FONT','CURVE']:
            m=np.asarray(ob.matrix_world)
            v.append(np.asarray(ob.bound_box)@m[:3,:3].T+m[:3,3])
    if not v:return None
    u=np.concatenate(v)
    return [q(u.min(0)),q(u.max(0))]
def inspect(k):
    path=file(k)
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    ctx.view_layer.update()
    s=ctx.scene
    info=dict(file=rel(path),key=k,scene=s.name,scenes=[a.name for a in bpy.data.scenes],cam=s.camera and s.camera.name,fps=s.render.fps,first=s.frame_start,last=s.frame_end,frame=s.frame_current,
      exp=s.view_settings.exposure,engine=s.render.engine,film=s.render.film_transparent,world=s.world and s.world.name)
    roots,mesh,lights,cameras=[],[],[],[]
    for o in s.objects:
        m=o.matrix_world
        if o.type=='CAMERA':
            cameras.append([o.name,q(m.translation),q(m.to_3x3().col[2]),round(o.data.ortho_scale,4),o.data.type,o.data.lens,dict((x,o[x])for x in o.keys()if type(o[x]) in [str,int,float])]);continue
        if o.type=='LIGHT':
            lights.append([o.name,o.data.type,o.data.energy]);continue
        if o.type in ['MESH','CURVE','FONT']:
            mesh.append([o.name,o.parent and o.parent.name,*bounds([o]),o.hide_render])
        if not o.parent:
            children=[o,*o.children_recursive]
            bound=bounds(children)
            if bound:
                roots.append([o.name,q(m.translation),round(math.degrees(m.to_euler().z),3),*bound,len(children),o.users_collection[0].name if o.users_collection else ''])
    info.update(roots=roots,mesh=mesh,cameras=cameras,lights=lights)
    store(metadata(k),info)
    print(k,len(roots),len(mesh),len(cameras),len(lights),info['cam'],info['engine'],flush=True)
if __name__=='__main__':
    for k in opts() or default:
        if not metadata(k).exists():inspect(k)

