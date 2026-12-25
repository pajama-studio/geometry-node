"""Sequential CPU rendering for the game postage series. Originals are opened read-only."""
from plans import *
import bpy,time,re,math
from mathutils import Vector
ctx=bpy.context
def illumination(s,t):
    if not t:return
    if s.world and s.world.node_tree:
        bg=s.world.node_tree.nodes.get('Background')
        if bg:
            bg.inputs[0].default_value=(.235,.358,.658,1.)
            bg.inputs[1].default_value=max(.052,min(bg.inputs[1].default_value,.44))*(1.15-.66*t)
    lights=set()
    for ob in s.objects:
        if ob.type!='LIGHT':continue
        la=ob.data
        if la in lights:continue
        lights.add(la)
        if la.type=='SUN':
            la.energy*=1-.87*t
            la.color=(1-.4*t,1-.21*t,1.)
        elif la.type=='AREA' and la.energy>320:
            la.energy*=1-.79*t
            la.color=(1-.39*t,1-.31*t,1.)
        elif la.type in ['POINT','SPOT'] and la.energy<420:
            la.color=(1,.46,.156)
            la.energy*=1.+1.6*t
    s.view_settings.exposure+=.24*t
def place_module(s,k,name,offset,turn=0):
    # Append into the disposable render scene only. No retail file is saved.
    with bpy.data.libraries.load(str(file(k)),link=False) as (src,dst):
        dst.objects=[n for n in src.objects if n==name or (not re.search(r'\.\d{3}$',n) and (n.startswith(name+' / ') or n.startswith(name+' | ')))]
    root=next(o for o in dst.objects if o.name==name or o.name.startswith(name+'.') and o.type=='EMPTY')
    assert len(dst.objects)>1
    for o in dst.objects:
        assert o==root or o in root.children_recursive,(name,o.name,'unowned mesh')
        s.collection.objects.link(o)
    root.location=offset
    root.rotation_euler.z=math.radians(turn)
    return root
def extend_paving(s,origins):
    # Reuse a complete 3 m tile. The paving and its support travel together.
    original=s.objects['Market-stone-3x3']
    assert len(original.children)>0
    current={tuple(round(p,4) for p in o.location) for o in s.objects if o.type=='EMPTY' and o.name.split('.')[0]=='Market-stone-3x3'}
    for x,y in origins:
        assert x%3==0 and y%3==0 and (x,y,0) not in current
        current.add((x,y,0))
        replica=original.copy();s.collection.objects.link(replica)
        for item in original.children:
            q=item.copy()
            s.collection.objects.link(q);q.parent=replica
        replica.location=(x,y,0.)
        replica.rotation_euler.z=0.
def reposition(s,name,location,angle=0):
    obj=s.objects[name]
    assert obj.type=='EMPTY' and obj.parent is None
    obj.location=location;obj.rotation_euler.z=math.radians(angle)
    return obj
def shoot(d,mode):
    i=d['id'];k=d['k'];n=number(i)
    path=file(k)
    proof=mode=='proof'
    folder=BW/('stage' if proof else 'shots')
    started=time.perf_counter()
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    if d.get('scene'):ctx.window.scene=bpy.data.scenes[d['scene']]
    s=ctx.scene
    if d.get('cam'):s.camera=s.objects[d['cam']]
    c=s.camera;cam=c.data
    frame=d.get('frame')or c.get('Frame')or s.frame_current
    assert s.frame_start<=frame<=s.frame_end
    s.frame_set(frame)
    for ob in s.objects:
        if d.get('hide') and re.search(d['hide'],ob.name):ob.hide_render=True
        if d.get('skip') and any(o.name.split('.')[0] in d['skip']for o in [ob,ob.parent]if o):ob.hide_render=True
    if d.get('extend'):extend_paving(s,d['extend'])
    for item in d.get('borrow',[]):place_module(s,*item)
    for item in d.get('move',[]):reposition(s,*item)
    if d['at'] is not None:
        at=Vector(d['at']);v=Vector(d['eye']);span=d['width']
        cam.sensor_fit='HORIZONTAL';cam.sensor_width=36.
        cam.clip_start=.004;cam.clip_end=2500.
        cam.dof.use_dof=False;cam.shift_x=cam.shift_y=0
        if d.get('lens'):
            cam.type='PERSP';cam.lens=d['lens']
            v=v.normalized()*(span*cam.lens/36.)
        else:
            cam.type='ORTHO';cam.ortho_scale=span
            if v.length<span*1.12:v=v.normalized()*span*2
        c.location=at+v
        c.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
        if d.get('fstop'):
            cam.dof.use_dof=True;cam.dof.focus_distance=v.length;cam.dof.aperture_fstop=d['fstop']
    else:
        zoom=d.get('zoom',1.)
        if cam.type=='PERSP':cam.lens*=zoom
        else:cam.ortho_scale/=zoom
    if d.get('shift'):
        cam.shift_x+=d['shift'][0];cam.shift_y+=d['shift'][1]
    ctx.view_layer.update()
    illumination(s,d.get('dusk'))
    if 'ex' in d:s.view_settings.exposure+=d['ex']
    if d.get('fill'):
        lamp=bpy.data.lights.new('Portrait card',type='AREA')
        lamp.energy=d['fill']*span**2;lamp.color=(1,.876,.745);lamp.shape='DISK';lamp.size=.716*span
        board=bpy.data.objects.new('Portrait card',lamp);s.collection.objects.link(board)
        bounce=v.normalized()*.654*span+Vector((-.21,0,.146))*span
        board.location=at+bounce;board.rotation_euler=(-bounce).to_track_quat('-Z','Y').to_euler()
    s.render.engine='CYCLES'
    s.cycles.device='CPU'
    s.render.threads_mode='FIXED';s.render.threads=4
    s.cycles.use_denoising=True
    s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_threshold=.05 if proof else .022
    s.cycles.samples=4 if proof else d.get('samples',21)
    s.cycles.max_bounces=max(5,min(9,s.cycles.max_bounces));s.cycles.transparent_max_bounces=max(12,s.cycles.transparent_max_bounces)
    s.render.use_persistent_data=False
    s.render.resolution_percentage=100
    s.render.resolution_x=288 if proof else 684
    s.render.resolution_y=256 if proof else 608
    s.render.pixel_aspect_x=s.render.pixel_aspect_y=1.
    s.render.use_border=False
    s.render.film_transparent=False
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB'
    s.render.image_settings.color_depth='8'
    s.render.filepath=str(folder/(n+'.png'))
    s.render.use_file_extension=True
    bpy.ops.render.render(write_still=True)
    dt=round(time.perf_counter()-started,2)
    scene=dict(source=rel(path),frame=frame,scene=s.name,camera=c.name,position=list(c.location),direction=list(c.rotation_euler),settings=d,mode=mode,seconds=dt,sha256=digest(folder/(n+'.png')))
    store(folder/(n+'.json'),scene)
    print('PRINT',n,k,mode,dt,flush=True)
def select(args):
    out=[]
    for a in args:
        if '-' in a:
            f,l=map(int,a.split('-'));out.extend(range(f,l+1))
        else:out.append(int(a))
    return out or sorted(allshots)
if __name__=='__main__':
    args=opts()
    for i in select(args[1:]):shoot(allshots[i],args[0])
