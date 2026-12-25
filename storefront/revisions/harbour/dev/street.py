"""Three-metre street kit. Build the modules, arrange, then load and check the results."""
import bpy, math, sys, json, os
from pathlib import Path
from mathutils import Matrix,Vector
P=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(P),str(P/'dev')]
import quayside as q
from studio import gpu,studio,setup_view
from parts import portable,export,summary,dimensions
from math import pi,cos,sin,sqrt
ctx=bpy.context
D=P/'build'
R=D/'Street'
R.mkdir(exist_ok=True)
CORNER='C6-Corner'
WALL='S3-Shutters'
DISPLAY='S3-Pottery'
GATE='S3-Boathouse'
LEFT='L-End'
RIGHT='R-End'
TYPES=[CORNER,DISPLAY,WALL,GATE,LEFT,RIGHT]
LAYOUTS={'Street-A':([WALL,DISPLAY],[DISPLAY,GATE]),'Street-B':([GATE],[WALL,WALL,DISPLAY,GATE])}

class Modular(q.Build):
    grid_side=None

    def emit(self,name,bevel=0,pivot=None):
        if self.grid_side is not None:
            # Flush interface. Cut end overhangs back to the grid on masonry only.
            s,w=self.grid_side
            for p in self.v:
                if s<=0 and p.x < -w/2+.006:p.x=-w/2
                if s>=0 and p.x >  w/2-.006:p.x=w/2
        # Compress only the step. The wear follows the unchanged jamb faces.
        if name.startswith('11  /'):
            for p in self.v:
                if p.y<0:p.y*=.792
        return super().emit(name,bevel,pivot)

    def planter(self):
        # The freestanding pot stays in the props library to leave a clear walk.
        pass

    def masonry(self,side,w,straight=False):
        if side:self.grid_side=(0 if straight else side,w)
        super().masonry(side,w,straight)
        # The rear facing and ledger close the gap below the sill and ties.
        a=w/2
        l=q.JOIN if side>=0 and not straight else 0
        r=q.JOIN if side<=0 and not straight else 0
        for m,y0,y1,z0,z1 in [('Base',.05,1.20,-.040,.032),('Sand',1.199,1.228,.006,3.984),
                            ('Base',1.219,1.241,-.022,.346),('Oat',1.221,1.245,3.691,3.821),
                            ('Roof',-.15,1.228,4.065,4.082)]:
            self.slab(m,[(-a+l*y0,y0),(a-r*y0,y0),(a-r*y1,y1),(-a+l*y1,y1)],z0,z1)
        # Bedding below the paver recesses. Shallow grout even at the mitres.
        self.slab('Damp',[(-a-1.60*l,-1.60),(a+1.60*r,-1.60),(a-.06*r,.06),
                   (-a+.06*l,.06)],-.041,-.011)
        self.emit('Back and closure',.003)
        self.grid_side=None

    def pottery(self):
        self.window(1,3,4)
        self.awning(3,.621)
        for j,z in enumerate((1.054,1.659,2.227)):
            self.box("Teak",0,.605,z,1.885,.628,.063)
            self.box("Ash",0,.283,z+.01,1.879,.028,.041)
            for i in (-1,1):
                self.box("Walnut",i*.836,.712,z-.082,.078,.294,.133)
        self.box("Bulb",0,.314,2.844,1.501,.041,.033)
        self.box("Bronze",0,.314,2.867,1.54,.061,.021)
        for u in (-.697,.697):
            self.rod('Bronze',(u,.314,2.871),(u,.314,3.35),.009,8)
        self.emit("Gallery / waxed oak",.005)
        for row,(z,xs,colors) in enumerate(((1.0852,(-.672,-.296,.156,.6),('Rim','Sea','Sail','Pot')),
                                (1.6902,(-.591,-.123,.385,.685),('Sail','Pot','Sea','Sail')),
                                (2.2582,(-.692,-.354,.13,.589),('Sea','Chalk','Rim','Sail')))):
            for i,x in enumerate(xs):
                y=.491+(.051 if i%2 else 0)
                m=colors[i]
                if (i+2*row)%4==0:
                    for h in range(3):
                        b=z+h*.0465
                        self.turn(m,x,y,[(b,.075),(b+.016,.081),(b+.064,.118),(b+.108,.148),(b+.122,.148),
                                    (b+.124,.138),(b+.085,.114),(b+.023,.051)],24)
                elif (i+row)%3==0:
                    self.turn(m,x,y,[(z,.08),(z+.09,.105),(z+.239,.107),(z+.318,.061),
                                   (z+.432,.063),(z+.449,.081),(z+.46,.072)],24)
                    self.turn('Bronze',x,y,[(z+.368,.064),(z+.382,.064)],20)
                else:
                    h=.433 if i==1 else .351
                    self.turn(m,x,y,[(z,.082),(z+.032,.099),(z+h*.35,.145),(z+h*.63,.153),
                               (z+h*.84,.118),(z+h*.923,.089),(z+h,.101),(z+h+.011,.089),
                               (z+h-.021,.079)],26)
                    self.turn("Cord",x,y,[(z+h*.6,.154),(z+h*.65,.155)],26)
                    if i==1:
                        self.tube(m,[(x+.096,y,z+.349),(x+.175,y,z+.338),(x+.21,y,z+.254),
                                 (x+.142,y,z+.182)],.024)
        self.emit("Gallery / slipware")

    def stone(self):
        self.box("Joint",0,.459,1.902,2.308,.941,3.665)
        for j in range(11):
            z=j*.337+.005
            pts=(-1.142,-.702,.018,.707,1.142) if j%2 else (-1.142,-.346,.408,1.142)
            for i,(x0,x1) in enumerate(zip(pts,pts[1:])):
                self.block(('Lime','Oat','Lime','Lime','Sand')[(i+j)%5],x0+.003,x1-.003,-.041,.092,z,z+.33)
        self.box('Base',0,-.026,.199,2.302,.131,.395)
        self.box('Cap',0,-.056,.417,2.28,.095,.052)
        self.emit('Coursed ashlar',.007)

    def shutters(self):
        self.stone()
        for x in (-.553,.553):
            self.box("Recess",x,-.066,2.028,.83,.078,1.913)
            for s in (-1,1):
                u=x+s*.191
                self.box('Frame',u,-.122,2.028,.374,.071,1.837)
                self.box('Recess',u,-.163,2.249,.283,.018,1.221)
                for i in range(16):
                    self.box("Edge",u,-.171,1.689+i*.074,.279,.042,.047)
                self.panel(u,-.155,1.371,.308,.406)
                for j in range(2):
                    self.box('Bronze',u+s*.075,-.18,1.272+1.481*j,.234,.036,.038)
                    self.rod('Brass',(u+s*.162,-.194,1.272+1.481*j),(u+s*.162,-.202,1.272+1.481*j),.014)
            self.box('Cap',x,-.091,1.016,.977,.256,.112)
            self.box('Lime',x,-.076,3.043,.931,.201,.146)
            self.box('Cap',x,-.096,3.135,.974,.244,.044)
            for s in (-1,1):
                self.box("Sand",x+s*.28,-.081,.897,.113,.171,.172)
        self.emit("Louvered shutters",.004)

    def gate(self):
        self.stone()
        self.box("Recess",0,-.075,1.359,1.957,.097,2.693)
        for s in (-1,1):
            x=s*.49
            for j in range(7):
                u=s*(.084+j*.137)
                self.box("Frame" if j%3 else "Edge",u,-.124,1.368,.134,.059,2.653)
            for z in (.168,1.786,2.59):
                self.box('Recess',x,-.164,z,.964,.064,.116)
            self.rod("Recess",(s*.908,-.181,.201),(s*.086,-.181,1.74),.041,8)
            for j in (0,1):
                self.box('Blue',s*(.279+j*.411),-.166,2.188,.381,.048,.588)
                for k in (-1,1):
                    self.box('Brass',s*(.279+j*.411)+k*.171,-.197,2.188,.012,.013,.571)
                self.box("Edge",s*(.279+j*.411),-.194,2.19,.381,.016,.037)
            self.box("Cap",s*1.055,-.124,1.378,.129,.165,2.74)
            self.rod('Gold',(s*.09,-.149,1.179),(s*.09,-.228,1.179),.042)
            self.arc("Bronze",s*.09,-.228,1.114,.049,.066,.023,0,pi*2,24)
        self.box("Oat",0,-.097,2.814,2.249,.227,.187)
        self.box("Cap",0,-.111,2.941,2.353,.259,.083)
        self.emit("Boathouse / double doors",.004)
        self.tube("Soot",[(0,-.021,3.174),(0,-.133,3.361),(0,-.262,3.363),(0,-.31,3.218)],.022)
        self.turn("Bronze",0,-.31,[(3.132,.148),(3.161,.149),(3.226,.043)],20)
        self.bead("Flame",0,-.31,3.127,.079,.064)
        self.emit("Boathouse / bell light")

    def end(self,s):
        self.zone("Terminal")
        for m,y0,y1,z0,z1 in [('Damp',-1.79,1.209,-.18,-.011),('Kerb',-1.84,-1.565,-.19,.008),
             ('Joint',0,1.21,-.041,3.997),('Base',-.09,1.232,.003,.361),
             ('Cap',-.112,1.244,.361,.412),('Sand',-.09,1.232,3.701,3.802),
             ('Cap',-.165,1.238,3.802,3.86),('Cap',-.165,1.235,3.993,4.08),
             ('Roof',-.19,1.253,4.075,4.143),('Roof',-.106,.026,4.142,4.184)]:
            thick=.284 if m=='Joint' else .3
            self.box(m,s*thick/2,(y0+y1)/2,(z0+z1)/2,thick,y1-y0,z1-z0)
        for j in range(4):
            self.box('Walk',s*.15,-1.358+j*.408,-.031,.299,.399,.062)
        for j in range(11):
            if j<1:continue
            self.box('Lime' if j%3 else 'Oat',s*.15,-.009,.171+j*.337,.297,.107,.329)
            for a,b in zip((.046,.52+.25*(j%2)),(.52+.25*(j%2),1.22)):
                self.box('Lime' if j%4 else 'Oat',s*.287,(a+b)/2,.171+j*.337,.023,b-a-.007,.329)
        self.box('Lime',s*.15,.555,3.922,.299,1.307,.144)
        self.emit("Terminal / returned stone",.005)

def module(name):
    palette={DISPLAY:'TIDAL',GATE:'FEN'}.get(name,'MARINA')
    cfg=dict(palette=palette,width=6-q.HALF*sqrt(2),panes=5,left=1,right=0,door=32,
             visitor=False,artisan=False,models=True,lamps=False,paving=True,glazing=False)
    b=Modular(ctx,cfg)
    if name==CORNER:
        root=b.assemble()
        root.location=(q.HALF/sqrt(2),q.HALF/sqrt(2),0)
        root.rotation_euler.z=-pi/4
    else:
        b.mats=q.swatches(palette)
        for m in b.mats.values():m['quay_part']=b.uid
        if name in (LEFT,RIGHT):b.end(-1 if name==LEFT else 1)
        else:
            b.zone("Bay",(1.5,0,0))
            b.masonry(1,3,True)
            {WALL:b.shutters,GATE:b.gate,DISPLAY:b.pottery}[name]()
    ctx.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    meshes=[o for o in b.col.objects if o.type=='MESH']
    from edges import limit_bevels,polish
    limit_bevels(meshes)
    for ob in meshes:
        ob.select_set(True)
        world=ob.matrix_world.copy()
        ob.parent=None
        ob.matrix_world=world
        ob.display_type='TEXTURED'
    ctx.view_layer.objects.active=meshes[0]
    bpy.ops.object.convert(target='MESH')
    if len(meshes)>1:bpy.ops.object.join()
    ob=ctx.active_object
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    polish(ob.data)
    ob.name=ob.data.name=name
    if 'quay_part' in ob:del ob['quay_part']
    ctx.scene.collection.objects.link(ob)
    b.col.objects.unlink(ob)
    q.discard(b.root,b.col)
    assert not ob.data.validate(verbose=True)
    return ob


def layout(left,right):
    locs=[(CORNER,(0,0,0),0)]
    for i,name in enumerate(left):locs.append((name,(0,9+3*i,0),-pi/2))
    for i,name in enumerate(right):locs.append((name,(6+3*i,0,0),0))
    locs+=[(LEFT,(0,6+3*len(left),0),-pi/2),(RIGHT,(6+3*len(right),0,0),0)]
    return locs

def stage(view,pieces):
    scene=ctx.scene
    group=studio(scene)
    floor=scene.objects["Infinite paper"].data
    floor.clear_geometry()
    floor.from_pydata([(-150,-150,0),(150,-150,0),(150,150,0),(-150,150,0)],[],[(0,1,2,3)])
    floor.update()
    for ob in list(group.objects):
        if ob.type=='CAMERA' and ob!=scene.camera:bpy.data.objects.remove(ob,do_unlink=True)
    camera=scene.camera
    camera.name=view+' / street'
    # Camera looks down the diagonal towards the chamfer.
    if view=='Street-A':
        target=Vector((3.35,3.35,1.90))
        pos=target+Vector((-22,-23,10.2))
        span=22.9
    elif view=='Street-B':
        target=Vector((7.11,2.08,1.92))
        pos=target+Vector((-13,-29,12))
        span=25.43
    else:
        target=Vector((3.37,3.37,1.74))
        pos=target+Vector((-20,-20,14))
        span=25.97
    camera.location=pos
    camera.rotation_euler=(target-pos).to_track_quat('-Z','Y').to_euler()
    camera.data.ortho_scale=span
    # Keep window models legible under the eaves.
    for ob in pieces:
        mids=[]
        if ob.name.startswith(CORNER):mids=[(4.01,.305,2.765),(.175,4.01,2.673)]
        if ob.name.startswith(DISPLAY):mids=[(1.5,.087,2.798)]
        for co in mids:
            light=bpy.data.lights.new('Window fill','POINT')
            light.energy=21 if co[0]<1 else 7
            light.color=(1,.68,.366)
            light.shadow_soft_size=.37
            lamp=bpy.data.objects.new('Window fill',light)
            lamp.parent=ob
            lamp.location=co
            group.objects.link(lamp)
    for ob in group.objects:
        if ob.type=='LIGHT' and ob.data.type=='SUN':
            ob.rotation_euler=Vector((.38,1,-1.36)).to_track_quat('-Z','Y').to_euler()
    scene.world.node_tree.nodes['Background'].inputs[1].default_value=.48
    scene.render.resolution_x=2400
    scene.render.resolution_y=1200
    scene.render.filepath="//Render/"+view+".png"
    scene.unit_settings.system="METRIC"
    scene.unit_settings.length_unit="METERS"
    if hasattr(scene.tool_settings,'use_snap_grid_absolute'):scene.tool_settings.use_snap_grid_absolute=True
    setup_view(scene)
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=None

def make(view):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if view in LAYOUTS:poses=layout(*LAYOUTS[view])
    else:
        poses=[(CORNER,(0,0,0),0),(WALL,(0,9.56,0),-pi/2),(DISPLAY,(0,13.12,0),-pi/2),
               (GATE,(6.56,0,0),0),(DISPLAY,(10.12,0,0),0),
               (LEFT,(0,13.64,0),-pi/2),(RIGHT,(13.64,0,0),0)]
    ref={}
    pieces=[]
    for name,pos,angle in poses:
        if name not in ref:
            ob=module(name)
            ref[name]=ob
        else:
            ob=ref[name].copy()
            ctx.scene.collection.objects.link(ob)
        ob.location=pos
        ob.rotation_euler.z=angle
        pieces.append(ob)
    ctx.view_layer.update()
    stage(view,pieces)
    bpy.ops.wm.save_as_mainfile(filepath=str(R/(view+'.blend')),compress=True)
    portable()
    if view=='Street-A':
        for name,ob in ref.items():
            rot=ob.matrix_world.copy()
            ob.matrix_world=Matrix.Identity(4)
            ctx.view_layer.update()
            export(name,[ob])
            ob.matrix_world=rot
        ctx.view_layer.update()
    export(view,pieces)
    print('SAVED',view,flush=True)

if __name__=='__main__':
    for view in ['Street-A','Street-B','Modules']:make(view)
    (R/'modules.json').write_text(json.dumps(summary,indent=2))

