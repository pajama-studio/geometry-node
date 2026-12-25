"""Proof frames from reopened package scenes. Separate lens targets for details only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
DEST=WORK/'checks'
DEST.mkdir(exist_ok=True,parents=True)
def frame(roots,dir,w,h,pad=1.114):
    scene=ctx.scene
    points=[(np.array([v.co for v in ob.data.vertices])@np.array(ob.matrix_world)[:3,:3].T+np.array(ob.matrix_world)[:3,3])
        for o in roots for ob in o.children if ob.type=='MESH' and not ob.hide_render]
    pts=np.concatenate(points)
    view=(-Vector(dir)).to_track_quat('-Z','Y').to_matrix() if dir[0] or dir[1] else Matrix.Identity(3)
    p=pts@np.array(view)
    low,high=p.min(0),p.max(0)
    mid=view@Vector((low+high)/2)
    span=max(high[0]-low[0],(high[1]-low[1])*w/h)*pad
    delta=Vector(dir).normalized()*max(span*1.56,5.)
    camera(mid,delta,float(span),w,h)
    ctx.view_layer.update()
    return [list(mid),list(delta),float(span),w,h]
def proof(name,lens,records,samples=14):
    camera(*lens)
    render(name,samples,DEST)
    records[name]={'target':list(lens[0]),'delta':list(lens[1]),'span':lens[2],'pixels':lens[3:],'sha256':sha(DEST/(name+'.png'))}
def with_studio(key,glb=False):
    roots=native(key)
    if not glb:return roots
    # Retain the exact native light positions, floor and camera in the temporary scene.
    for o in roots:
        for m in list(o.children):
            if m.type=='LIGHT':
                mat=m.matrix_world.copy()
                m.parent=None
                m.matrix_world=mat
            else:bpy.data.objects.remove(m,do_unlink=True)
        bpy.data.objects.remove(o,do_unlink=True)
    return import_glb(path_for(key,True),False)
def cast():
    poses={}
    shift=Vector((.13,.115,0))
    result={}
    targets=[
        ('Crank',CRANK,(.52,-1.44,.66),.497),('Pause',(.127,-.18,1.315),(.53,-1.99,.883),.58),
        ('Wrist',CRANK,(.63,-.69,-.26),.615),('Thumb',(.127,-.18,1.318),(-.623,-1.38,.586),.61),
        ('Feed',FEED,(.45,-1,.55),.569),('Grip',GRAB,(-.84,-1.3,.62),.608),
        ('Opposition',GRAB,(.795,-.497,-.318),.486),('Return',FEED,(-.408,-.476,-.51),.485),
        ('Seated',(.685,-.207,.596),(3,-1.54,.559),1.80),('Knees',(.704,-.327,.464),(-1,-3,.342),1.378),
        ('Heel',(.657,-.081,.387),(1.21,2.93,.358),1.44),('Seat',(.653,.028,.461),(2.29,.37,.286),1.15),
        ('Boots',(-.443,.112,.294),(.225,-2,.363),1.149),('Elbow',(-.423,.208,1.117),(-1.03,1.55,.431),1.48)]
    for glb in (False,True):
        roots=with_studio('Last-Turn',glb)
        mode='GLB' if glb else 'Blend'
        result[mode]=record={'file':sha(path_for('Last-Turn',glb))}
        for name,delta in [('Face',(.065,-1,.179)),('Left',(-1,-.14,.209)),('Right',(1,-.045,.188)),('Back',(-.156,1,.224)),('Work',(.422,-1,.428))]:
            if not glb:poses[name]=frame(roots[1:],delta,1080,815)
            proof('Crew-'+mode+'-'+name,poses[name],record,14)
        for name,p,delta,span in targets:
            proof('Crew-'+mode+'-'+name,[shift+Vector(p),delta,span,778,648],record,16)
    save_json('Crew-lenses.json',result)
def builders():
    roots=native('Modules')
    result={}
    for r in roots:
        k=r['bw_code']
        if k not in (*HOUSES,*TRUCKS):continue
        for o in roots:
            for ob in o.children:
                ob.hide_render=o!=r
        bpy.data.objects['Paper floor'].location.z=-.0006
        angles=[('Left',(-.646,-1,.335)),('Rear',(.58,1,.306)),('Roof',(.01,-.14,1)),('Open',(-.327,-.692,1.116))]
        if k in TRUCKS:
            angles=[('Near',(.851,-1,.401)),('Far',(-.987,1,.467)),('Load',(-.14,-.287,1))]
        for name,d in angles:
            if name=='Open':
                for c in r.children:
                    if c.get('bw_layer','').startswith('Roof') or c.type=='LIGHT':c.hide_render=True
            fit=frame([r],d,892,738)
            proof('Model-'+k+'-'+name,fit,result,12)
    save_json('Building-fleet-lenses.json',result)
def inspect_street():
    result={}
    for name in BLOCKS:
        poses={}
        for glb in (False,True):
            roots=with_studio(name,glb)
            for title,delta in [('South',(-4,-51,15)),('East',(51,-5,14)),('North',(6,51,16)),('West',(-51,5,13))]:
                if not glb:poses[title]=frame(roots,delta,1224,725)
                fit=poses[title]
                proof(name+'-'+('GLB-' if glb else 'Blend-')+title,fit,result,10)
    save_json('Street-lenses.json',result)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for group,run in [('crew',cast),('items',builders),('street',inspect_street)]:
        if not args or group in args:run()
