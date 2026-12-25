from paint import *
import bpy,bmesh,time
ctx=bpy.context
def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True);ctx.preferences.filepaths.save_version=0
    s=ctx.scene;s.render.fps=24;s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
    s.render.film_transparent=True;s.render.engine='CYCLES';s.cycles.samples=24
    s.cycles.use_denoising=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    s.render.use_stamp=False;s.render.use_stamp_filename=False;s.render.resolution_percentage=100;s.render.filepath='//Pictures/Study.png'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    s.render.image_settings.color_depth='8'
    return s
def col(name):
    c=bpy.data.collections.new(name);ctx.scene.collection.children.link(c);return c
def new(c,n,data=None):
    o=bpy.data.objects.new(n,data);c.objects.link(o);return o
def material(name,base=None,rough=.68,metal=0,sheen=0):
    m=bpy.data.materials.get(name)
    if m:return m
    m=bpy.data.materials.new(name);m.use_nodes=True;m.use_backface_culling=True
    bs=m.node_tree.nodes.get('Principled BSDF');m.roughness=rough;m.metallic=metal
    bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
    bs.inputs['Specular IOR Level'].default_value=.33
    # Core PBR transfers keep a single matte response across renderers.
    if base is None:
     n=m.node_tree.nodes.new('ShaderNodeVertexColor');n.layer_name='Pigment';n.location=(-365,415)
     m.node_tree.links.new(n.outputs['Color'],bs.inputs['Base Color'])
    else:
     color=(*rgb(base),1)
     m.diffuse_color=color;bs.inputs['Base Color'].default_value=color
    return m
def install(g,c,p=None):
    me=bpy.data.meshes.new(g.name)
    me.from_pydata((np.asarray(g.v)*.01).tolist(),[],g.f);me.update()
    bm=bmesh.new();bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    bad=sum(1 for e in bm.edges if not e.is_manifold)
    assert bad==0,(g.name,bad)
    bm.to_mesh(me);bm.free()
    assert len(g.v)==len(me.vertices)
    if p:
     ink=paint(p,g)
     if g.name.startswith('Eye'):m=material('Glass eyes',None,.238)
     elif g.name=='Tag':m=material('Brushed enamel',None,.294,.45)
     elif g.name=='Collar':m=material('Grosgrain',None,.681,.01,.12)
     elif g.name=='Muzzle':m=material('Soft nose',None,.528)
     else:m=material('Brushed fur',None,.797,0,.082)
    else:
     ink=np.array([rgb(a) for a in g.tone])
     m=material('Workshop',None,.65)
    layer=me.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='POINT')
    layer.data.foreach_set('color',np.column_stack((ink,np.ones(len(ink)))).astype(np.float32).ravel())
    me.color_attributes.active_color_index=0
    me.materials.append(m);me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=np.bool_))
    me.update()
    o=new(c,g.name,me)
    o['Part']=g.name
    return o
def make_cat(p):
    c=col(p.label)
    return [install(g,c,p) for g in character(p)]
def lights(floor=True,color='e7d9c6',target=(0,0,.225),span=.82,angle=(.56,-1,.28),w=820,h=670):
    s=ctx.scene;c=col('Portrait studio')
    world=bpy.data.worlds.new('Window fill');s.world=world;world.use_nodes=True
    bg=world.node_tree.nodes['Background']
    bg.inputs[0].default_value=(.82,.874,1,1);bg.inputs[1].default_value=.61
    for name,pos,power,size,colr in [('Window',(-.669,-.88,1.27),25.3,.84,(1,.845,.7)),('Bounce',(.9,-.63,.59),8.9,.87,(.84,.92,1.)),('Top',(.4,.67,1.09),25.8,.68,(1,.887,.762))]:
     la=bpy.data.lights.new(name,'AREA');la.energy=power;la.shape='DISK';la.size=size;la.color=colr
     o=new(c,name,la);o.location=pos;o.rotation_euler=(V3(target)-o.location).to_track_quat('-Z','Y').to_euler()
    camera=new(c,'Portrait',bpy.data.cameras.new('Portrait'))
    camera.data.type='ORTHO';camera.data.clip_start=.001;camera.data.clip_end=160;camera.data.lens=66
    s.camera=camera
    if floor:
     mesh=bpy.data.meshes.new('Paper')
     mesh.from_pydata([(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[],[(0,1,2,3)])
     mesh.materials.append(material('Paper',color));new(c,'Paper',mesh)
    cam(target,angle,span,w,h);return c
def cam(target,angle,span,w,h):
    s=ctx.scene;o=s.camera;s.render.resolution_x=w;s.render.resolution_y=h
    o.location=V3(target)+V3(angle).normalized()*3.15
    o.rotation_euler=(-V3(angle)).to_track_quat('-Z','Y').to_euler()
    o.data.ortho_scale=span
def photo(fn,n=10,gpu=True):
    s=ctx.scene
    if gpu:
     try:
      p=ctx.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.get_devices()
      for d in p.devices:d.use=d.type=='METAL'
      if any(d.use for d in p.devices):s.cycles.device='GPU'
     except Exception:pass
    s.cycles.samples=n;s.render.filepath=str(fn);s.render.use_file_extension=True
    bpy.ops.render.render(write_still=True);print('SHOT',Path(fn).name,flush=True)
if __name__=='__main__':
    for ix in sys.argv[sys.argv.index('--')+1:]:
     p=profile(int(ix));s=fresh();objs=make_cat(p)
     print([(o.name,len(o.data.vertices),len(o.data.loop_triangles)) for o in objs],flush=True);lights()
     for k,a in enumerate([(.73,-1,.28),(0,-1,.08),(1,0,.12),(-.76,1,.28)]):
      cam((0,0,.246),a,.741 if k!=1 else .68,780,655)
      photo(W/'study'/f'{p.code}-{k}.png',12)
