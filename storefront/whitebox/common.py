"""Small original mesh tools for First Play. All dimensions in metres."""
from pathlib import Path
import os,sys,json,math
from math import sin,cos,pi,radians,atan2,sqrt,asin,acos,tau
import bpy,bmesh
from mathutils import Vector as V,Matrix as Mat,Quaternion as Q,Euler
O=Path(os.environ['O'])
W=Path(os.environ['W'])
K=Path(os.environ['K'])
R=O/'Verification'
M=O/'Listing'/'Media'
G=K/'Godot'
B=K/'Blender'
for p in (B,K/'FBX',K/'Guide',K/'Data',G/'Assets',M,R,W/'proofs',W/'logs'):p.mkdir(parents=True,exist_ok=True)
def dump(file,data):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
def arg(name,default=''):
    return sys.argv[sys.argv.index(name)+1] if name in sys.argv else default
def clamp(x,lo=0.,hi=1.):return max(lo,min(x,hi))
def ease(x):
    u=clamp(x)
    return u*u*(3-2*u)
def mix(a,b,t):return a+(b-a)*t
def lrgb(s):
    return tuple(((x/255+.055)/1.055)**2.4 if x>10 else x/3294.6 for x in bytes.fromhex(s))
colors={
 'Graphite':'686868','White':'f3f3f3','Plane':'eaeaea','Measure':'b4b4b4','Mark':'676767',
 'Chalk':'f3f3f3','Cloud':'eaeaea','Milk':'ffffff','Canvas':'e9e9e9','Ash':'b8b8b8','Line':'dadada',
 'Ink':'4b4b4b','Midnight':'666666','Denim':'727272','Gunmetal':'626262','Pen':'8c8c8c',
 'Floor':'eeeeee','Void':'656565','Fog':'cecece','Shadow':'d3d3d3',
 'Grid':'d3d3d3','Deep':'535353','Edge':'bebebe','Board':'626262'
}
def material(key):
    if key in bpy.data.materials:return bpy.data.materials[key]
    m=bpy.data.materials.new(key)
    col=lrgb(colors.get(key,key))+(1,)
    m.diffuse_color=col
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=col
    bs.inputs['Roughness'].default_value=.6
    return m
def reset(title='First Play'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.name=title
    sc.unit_settings.system='METRIC'
    sc.unit_settings.scale_length=1.0
    sc.render.fps=30
    sc.render.engine='CYCLES'
    sc.cycles.samples=24
    sc.cycles.use_denoising=True
    sc.cycles.max_bounces=4
    sc.cycles.diffuse_bounces=2
    sc.cycles.transparent_max_bounces=6
    sc.cycles.seed=172
    sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB'
    sc.render.filepath='//Render/First-Play.png'
    sc.render.resolution_x=1600;sc.render.resolution_y=1000
    sc.view_settings.view_transform='AgX'
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=.2
    bpy.context.preferences.filepaths.save_version=0
    return sc
def collection(name,parent=None):
    c=bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    return c
def active(obj):
    for s in bpy.context.selected_objects:s.select_set(False)
    obj.hide_set(False)
    obj.select_set(True)
    bpy.context.view_layer.objects.active=obj
def save(file,focus=None,distance=4,target=(0,0,1),direction=(.3,-1,.32)):
    file.parent.mkdir(parents=True,exist_ok=True)
    if focus:active(focus)
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type=='FILE_BROWSER' and space.params:
                    space.params.directory=b'//'+b' '*1020
                    space.params.directory=b'//'
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            v=a.spaces.active;v.overlay.show_relationship_lines=False;v.overlay.show_extras=False;v.overlay.show_bones=False
            v.overlay.show_floor=False
            v.shading.type='SOLID';v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='BOTH'
            v.shading.curvature_ridge_factor=1.05;v.shading.curvature_valley_factor=1.
            v.region_3d.view_rotation=(-V(direction)).to_track_quat('-Z','Y')
            v.region_3d.view_distance=distance;v.region_3d.view_location=target
            v.clip_start=.01;v.clip_end=2000
        if a.type=='FILE_BROWSER':
            par=getattr(a.spaces.active,'params',None)
            if par:par.directory=b'//'
    bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True,relative_remap=False,copy=True)
def studio(target=(0,0,.9),span=3.,direction=(.45,-1,.16),distance=None,ground=None,light_scale=None):
    sc=bpy.context.scene
    world=bpy.data.worlds.new('Soft daylight');world.use_nodes=True;sc.world=world
    bg=world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(1.,1.,1.,1.)
    bg.inputs[1].default_value=.63
    c=collection('Studio view')
    cam=bpy.data.cameras.new('Composition')
    o=bpy.data.objects.new('Composition',cam);c.objects.link(o);sc.camera=o
    L=light_scale or max(1.,span/2.9)
    for name,pos,strength,size,col in (('Key',(-3,-4,6),550,3.9,(1,.89,.74)),('Broad fill',(4,-2,3),212,3.5,(.71,.91,1)),('Edge light',(1.8,4,4.4),645,3.2,(1,.9,.73))):
        d=bpy.data.lights.new(name,'AREA');d.energy=strength*L**2;d.shape='DISK';d.size=size*L;d.color=(1.,1.,1.)
        light=bpy.data.objects.new(name,d);c.objects.link(light)
        light.location=V(target)+V(pos)*L
        light.rotation_euler=(-V(pos)).to_track_quat('-Z','Y').to_euler()
    if ground is not None:
        m=Mesh()
        m.box((0,0,ground-.027),(L*130,L*130,.054),'Floor')
        g=m.object('Seamless ground',c)
        g.hide_set(True)
    if L>5.:
        # Keep the sheet background separate from sky bounce.
        tree=world.node_tree
        lp=tree.nodes.new('ShaderNodeLightPath')
        mixn=tree.nodes.new('ShaderNodeMixShader')
        ink=tree.nodes.new('ShaderNodeBackground')
        ink.inputs[0].default_value=(.45,.45,.45,1)
        ink.inputs[1].default_value=.75
        tree.links.new(lp.outputs['Is Camera Ray'],mixn.inputs[0])
        tree.links.new(bg.outputs[0],mixn.inputs[1])
        tree.links.new(ink.outputs[0],mixn.inputs[2])
        tree.links.new(mixn.outputs[0],tree.nodes.get('World Output').inputs['Surface'])
        sc.view_settings.exposure=-.57
        sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.3
        for light in c.objects:
            if light.type=='LIGHT':
                light.data.size*=.55
                if light.name.startswith('Key'):light.data.energy*=1.31
    frame(target,span,direction,distance)
    return o
def frame(target,span,direction,distance=None,lens=0):
    o=bpy.context.scene.camera
    o.data.type='PERSP' if lens else 'ORTHO'
    if lens:o.data.lens=lens
    o.data.ortho_scale=span;o.data.clip_start=.01;o.data.clip_end=2000
    o.location=V(target)+V(direction).normalized()*(distance or span*2.1)
    o.rotation_euler=(-V(direction)).to_track_quat('-Z','Y').to_euler()
def render(file,w=900,h=720,samples=10):
    sc=bpy.context.scene
    sc.render.resolution_x=w;sc.render.resolution_y=h
    sc.cycles.samples=samples
    sc.render.image_settings.file_format='JPEG' if file.suffix.lower()=='.jpg' else 'PNG'
    sc.render.image_settings.quality=95
    sc.render.use_stamp_filename=False
    sc.render.use_stamp_date=False
    sc.render.use_stamp_render_time=False
    file.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.render.render()
    bpy.data.images['Render Result'].save_render(str(file),scene=sc)
    print('Rendered',file.name,flush=True)
def export_glb(file,objs,animation=False,**kwargs):
    file.parent.mkdir(parents=True,exist_ok=True)
    active(objs[0])
    for o in objs:o.select_set(True)
    kw=dict(filepath=str(file),use_selection=True,export_animations=animation,export_yup=True,export_lights=False,export_cameras=False,
        export_texcoords=True,export_normals=True,export_extras=False,export_skins=True,export_morph=False,export_apply=False,export_copyright='Pajama Miniatures 2026')
    if animation:kw.update(export_animation_mode='ACTIONS',export_anim_slide_to_zero=True,export_anim_single_armature=True,export_force_sampling=True,export_leaf_bone=False,
                             export_optimize_animation_size=True,export_rest_position_armature=True,export_reset_pose_bones=True)
    kw.update(kwargs)
    assert bpy.ops.export_scene.gltf(**kw)=={'FINISHED'}
def export_fbx(file,objs,animate=False):
    file.parent.mkdir(parents=True,exist_ok=True)
    active(objs[0])
    for o in objs:o.select_set(True)
    assert bpy.ops.export_scene.fbx(filepath=str(file),use_selection=True,object_types={'MESH','ARMATURE','EMPTY'},apply_unit_scale=True,
          apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Z',axis_up='Y',primary_bone_axis='Y',secondary_bone_axis='X',
          add_leaf_bones=False,use_armature_deform_only=False,use_mesh_modifiers=False,mesh_smooth_type='FACE',
          bake_anim=animate,bake_anim_use_all_actions=animate,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0.,path_mode='STRIP',
          use_custom_props=False,use_metadata=False)=={'FINISHED'}
def normsign(x,p):return math.copysign(abs(x)**p,x)
def weights(w):
    if not w:return {}
    if isinstance(w,str):return {w:1.}
    w={k:v for k,v in w.items() if v>.00001}
    den=sum(w.values())
    return {k:v/den for k,v in w.items()}
def blend(a,b,t):
    t=clamp(t)
    a=weights(a);b=weights(b)
    return weights({k:(1-t)*a.get(k,0)+t*b.get(k,0) for k in set(a)|set(b)})
class Mesh:
    def __init__(self):
        self.xyz=[];self.w=[];self.faces=[];self.fm=[];self.smooth=[];self.part=[];self.label='Body'
    def vertex(self,p,w=None):
        self.xyz.append(tuple(p));self.w.append(weights(w(p) if callable(w) else w));self.part.append(self.label)
        return len(self.xyz)-1
    def polygon(self,inds,m,s=False):
        self.faces.append(tuple(inds));self.fm.append(m);self.smooth.append(s)
    def quad(self,p,m,w=None):
        self.polygon([self.vertex(i,w) for i in p],m)
    def solid(self,rings,mats,w=None,smooth=True,caps=True):
        n=len(rings[0]);ids=[]
        for i,row in enumerate(rings):
            assert len(row)==n
            ids.append([self.vertex(p,w[i] if isinstance(w,list) else w) for p in row])
        if caps:self.polygon(ids[0][::-1],mats[0] if isinstance(mats,list) else mats,False)
        for i,(a,b) in enumerate(zip(ids,ids[1:])):
            for j in range(n):
                k=(j+1)%n
                col=mats(i,j) if callable(mats) else (mats[i] if isinstance(mats,list) else mats)
                self.polygon([a[j],a[k],b[k],b[j]],col,smooth)
        if caps:self.polygon(ids[-1],mats[-1] if isinstance(mats,list) else mats,False)
        return ids
    def loft(self,rows,n=20,axis='z',pow=.9,w=None,shift=0,rotate=None,smooth=True):
        # Rows specify travel, centre along both other axes, radii and material toward the next row.
        rings=[]
        for t,u,v,a,b,mat,*extra in rows:
            r=[];k=extra[0] if extra else pow
            for j in range(n):
                phi=tau*(j+shift)/n
                x=u+a*normsign(cos(phi),k);y=v+b*normsign(sin(phi),k)
                p={'z':(x,y,t),'x':(t,x,y),'y':(y,t,x)}[axis]
                r.append(rotate(p) if rotate else p)
            rings.append(r)
        return self.solid(rings,[row[5] for row in rows],w,smooth)
    def box(self,c,d,m,w=None,rot=None):
        a,b,h=[k/2 for k in d]
        r=[(a,b),(-a,b),(-a,-b),(a,-b)]
        rings=[[V(c)+(rot@V((x,y,z)) if rot is not None else V((x,y,z))) for x,y in r] for z in (-h,h)]
        self.solid(rings,m,w,False)
    def ellipsoid(self,c,d,m,w=None,n=16,l=10,rot=None,k=1.):
        a,b,h=d
        rows=[]
        for i in range(l+1):
            phi=-pi*.5+.065+i*(pi-.13)/l
            rows.append((h*normsign(sin(phi),k),0,0,a*abs(cos(phi))**k,b*abs(cos(phi))**k,m))
        self.loft(rows,n,pow=k,w=w,rotate=lambda p:V(c)+(rot@V(p) if rot is not None else V(p)))
    def cylinder(self,a,b,r,m,w=None,n=16):
        a,b=V(a),V(b);delta=b-a;rot=V((0,0,1)).rotation_difference(delta)
        self.loft([(0,0,0,r,r,m),(delta.length,0,0,r,r,m)],n,pow=1.,w=w,rotate=lambda p:a+rot@V(p))
    def object(self,name,coll=None,scale=(1,1,1),fix=True):
        me=bpy.data.meshes.new(name);me.from_pydata([(x*scale[0],y*scale[1],z*scale[2]) for x,y,z in self.xyz],[],self.faces)
        ms=list(dict.fromkeys(self.fm))
        for m in ms:me.materials.append(material(m))
        mid={m:i for i,m in enumerate(ms)}
        for f,m,s in zip(me.polygons,self.fm,self.smooth):
            f.material_index=mid[m];f.use_smooth=s
        if fix:
            bm=bmesh.new();bm.from_mesh(me)
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
            bm.to_mesh(me);bm.free()
        me.update()
        assert not me.validate(),name
        ob=bpy.data.objects.new(name,me);(coll or bpy.context.scene.collection).objects.link(ob)
        return ob

