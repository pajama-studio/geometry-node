"""Quayside 2.0 | Houses and the maker's workshop. Coordinates in metres."""
import bpy, sys, math
from pathlib import Path
from math import sin,cos,sqrt,pi,radians
from mathutils import Vector,Matrix
P=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(P),str(P/'dev')]
import quayside as q
from studio import gpu,studio,setup_view
D=P/'build/block'
D.mkdir(exist_ok=True,parents=True)
ctx=bpy.context
TAU=2*pi
S=.34
W=6-2*S
K=q.HALF*sqrt(2)
WING=W-K
BOAT='01-Model-Boat-Works'
HOUSES=[BOAT,'02-Clock-House','03-Ferry-Inn','04-Bakehouse','05-Potters-Cottage',
        '06-Blue-Rowhouse','07-Sail-Loft','08-Garden-Villa']
# Render-material names are shared across assemblies.
def optical(m,showcase):
    # A sheet has two interfaces but negligible refraction offset at this scale.
    # Use a thin, straight-through pane with angle-dependent polished highlights.
    color=q.linear("bddde0" if showcase else "a6d7df")
    alpha=.121 if showcase else .219
    m.diffuse_color=(*color,alpha)
    m.roughness=.087 if showcase else .119
    t=m.node_tree
    b=t.nodes.get("Principled BSDF")
    b.inputs["Alpha"].default_value=alpha
    b.inputs["Base Color"].default_value=(*color,1)
    b.inputs["Roughness"].default_value=m.roughness
    b.location=(-80,-425)
    b.label="GLB fallback"
    def node(kind,x,y):
        n=t.nodes.new("ShaderNode"+kind)
        n.location=(x,y)
        return n
    # Symmetric Schlick term. The reverse of an open sheet also faces air.
    facing=node("LayerWeight",-1000,338)
    facing.inputs["Blend"].default_value=.5
    dielectric=node("Math",-789,338)
    dielectric.operation="POWER"
    dielectric.inputs[1].default_value=4.5
    t.links.new(facing.outputs["Facing"],dielectric.inputs[0])
    weight=node("Math",-600,356)
    weight.operation="MULTIPLY_ADD"
    weight.inputs[1].default_value=.835
    weight.inputs[2].default_value=.059 if showcase else .157
    weight.use_clamp=True
    clear=node("BsdfTransparent",-369,88)
    clear.inputs["Color"].default_value=(.968,.994,1,1) if showcase else (.892,.964,.98,1)
    polish=node("BsdfAnisotropic",-373,-82)
    polish.inputs["Color"].default_value=(.915,.98,1,1)
    polish.inputs["Roughness"].default_value=m.roughness
    mix=node("MixShader",-90,235)
    t.links.new(dielectric.outputs[0],weight.inputs[0])
    t.links.new(weight.outputs[0],mix.inputs[0])
    t.links.new(clear.outputs[0],mix.inputs[1])
    t.links.new(polish.outputs[0],mix.inputs[2])
    t.links.new(mix.outputs[0],t.nodes.get("Material Output").inputs["Surface"])
    m["thin_glass"]=True

def palette():
    bank=q.swatches('MARINA')
    specs={
    'Honey plaster':('e0ab68','rock'),'Salt':('ede1c7','rock'),'Clay plaster':('c87556','rock'),
    'Sage plaster':('9daf8b','rock'),'Blush':('dc9f7f','rock'),'Ice':('a0b6b6','rock'),
    'Red brick':('984f38','rock'),'Tile':('af5035','pot'),'Light tile':('ce6945','pot'),
    'Tile rim':('d78760','pot'),'Tile shadow':('833f32','pot'),
    'Verdigris':('4e8177','pot'),'Sea metal':('66978b','pot'),'Seam metal':('325b59','iron'),
    'Zinc':('465662','pot'),'Zinc rim':('637581','pot'),'Zinc shadow':('303e48','pot'),
    'Aegean':('295875','paint'),'Merlot':('763d34','paint'),'Ivory':('faebcd','paint'),
    'Dark':('1b292c',),'Basin':('679f96','silk'),'Cool reveal':('749393','lining',.21),'Bottle':('31514e',),
    'Warm reveal':('dda36d','lining',.33),'Ivory reveal':('ead2a7','lining',.37),
    'Lace':('eee1c3','canvas',.067),'Sea linen':('c1d4cc','canvas',.084),'Window bead':('9abbb3','silk'),
    'Crown':('a6d7df','glass'),
    'Apricot':('d58b43',),'Roses':('d65344',),'Petal':('fff5c3',),'Wild':('a98aba',),
    'Tar':('51555a','paver'),'Grit':('6d6d6c','paver'),'Worn':('79736e','paver'),
    'Cobbles':('6a6763','paver'),'Pale paving':('c9bba7','rock'),'Stone path':('bfb2a1','paver'),
    'Trunk':('63432a','timber'),'Woodcut':('a38357','timber'),'Pine':('36553a',),
    'Fern':('668538',),'Apple':('95a744',),'Sunleaf':('bdbe56',),'Pond':('417b80',),
    'Deck':('c19059','timber'),'Shell':('f5cda1','silk'),'Golden cloth':('c18635','canvas'),
    'Stripe':('f3deb5','canvas'),'Wheel':('34322d','iron')}
    # Keep the portrait colours independent of the plaster swatches.
    specs["Rose plaster"]=specs.pop("Blush")
    for name,args in specs.items():bank[name]=q.material(name,*args)
    optical(bank["Pane"],True)
    optical(bank["Crown"],False)
    for m in bank.values():m['quay_part']='district'
    return bank

from rooms import Rooms
class Maker(Rooms,q.Build):
    def __init__(self,bank,code):
        cfg=dict(palette='MARINA',width=WING,panes=5,left=1,right=0,door=55,
              visitor=False,artisan=False,models=True,lamps=False,paving=False,glazing=True)
        super().__init__(ctx,cfg)
        self.mats=bank
        self.code=code
        self.col.name=code
        self.root.name=code
        for k in list(self.root.keys()):del self.root[k]
        self.root['part_code']=code
        self.root.empty_display_type='PLAIN_AXES'
        self.group='Walls'
        self.clear_entry=False
        self.sheets={}
        self.zone('Frame')
    def orient(self,origin=(0,0,0),angle=0):
        self.zone('frame',origin,angle)
    def face(self,k):
        self.elevation=k
        self.orient(((S,S,0),(6-S,S,0),(6-S,6-S,0),(S,6-S,0))[k],k*pi/2)
    def emit(self,name,bevel=0,pivot=None):
        if name in ('06  /  Window glass','09  /  Fanlight glass') and not self.v:return self.section
        if name.startswith('12  /  Stores'):
            self.clear()
            return
        ob=super().emit(name,bevel,pivot)
        if ob:ob['block_layer']='Roof' if name.startswith('02  /  Copper') else self.group
        return ob
    def slab(self,m,xy,lo,hi):
        if self.clear_entry and m=='Burlap' and all(p[1]>1 for p in xy):return
        super().slab(m,xy,lo,hi)
    def mesh(self,m,pts,faces,smooth=False):
        if m not in ('Pane','Crown'):
            return super().mesh(m,pts,faces,smooth)
        layer='Glass'
        if self.group=='Roof':layer='Lantern glass'
        if self.group=='Workshop walls':layer='Studio glass'
        self.sheets.setdefault(layer,[]).append((m,[self.frame @ self.local @ Vector(p) for p in pts],faces))
    def glaze(self,x,y,z,w,h,m='Crown'):
        self.mesh(m,[(x+a*w,y,z+b*h) for a,b in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))],[(0,1,2,3)])
    def finish(self):
        if self.sheets:
            self.orient()
            for layer,sections in self.sheets.items():
                self.group=layer
                for m,pts,faces in sections:
                    super().mesh(m,pts,faces)
                self.emit(layer)
        # Flatten the drafting coordinate frames to independently hideable layers.
        ctx.view_layer.update()
        from edges import limit_bevels,polish
        limit_bevels(list(self.col.objects))
        dg=ctx.evaluated_depsgraph_get()
        group={}
        for ob in list(self.col.objects):
            if ob==self.root or ob.type!='MESH':continue
            layer=ob['block_layer']
            evaluated=ob.evaluated_get(dg)
            me=bpy.data.meshes.new_from_object(evaluated,depsgraph=dg)
            me.transform(ob.matrix_world)
            polish(me)
            old=ob.data
            ob.modifiers.clear()
            ob.parent=self.root
            ob.matrix_basis=Matrix.Identity(4)
            ob.data=me
            if not old.users:bpy.data.meshes.remove(old)
            ob.display_type='TEXTURED'
            group.setdefault(layer,[]).append(ob)
        for ob in list(self.col.objects):
            if ob!=self.root and ob.type=='EMPTY':bpy.data.objects.remove(ob,do_unlink=True)
        ctx.view_layer.update()
        for layer,obs in group.items():
            bpy.ops.object.select_all(action='DESELECT')
            for o in obs:o.select_set(True)
            main=obs[0]
            ctx.view_layer.objects.active=main
            if len(obs)>1:bpy.ops.object.join()
            main.name=main.data.name=self.code+' / '+layer
            main['layer']=layer
            if layer in self.sheets:main.display_type='WIRE'
            for k in ('quay_part','block_layer'):
                if k in main:del main[k]
            assert not main.data.validate(),main.name
        ctx.view_layer.update()
        return self.root

    def drain(self,x,z):
        self.tube('Bronze',[(x,-.089,.139),(x,-.062,.224),(x,-.062,z-.167),
                  (x,-.171,z-.068),(x,-.19,z)],.042,10)
        for h in (.38,z*.48,z-.31):
            self.rod('Brass',(x,-.062,h),(x,-.062,h+.055),.051)
    def flowers(self,x,z,w,flower):
        self.box("Teak",x,-.225,z,w,.232,.154)
        self.box("Oak",x,-.23,z+.069,w+.03,.25,.042)
        for j in range(int(w*8)):
            u=x-w*.43+.121*j
            h=z+.138+.05*cos(j*2.41)
            self.bead('Myrtle',u,-.224,h,.106,.131,7)
            self.bead('Fern',u+.026,-.293,h-.042,.083,.098,6)
            self.bead(flower,u+.017,-.29,h+.068,.066,.061,7)
            if j%3==1:self.bead('Petal',u-.038,-.36,h+.042,.044,.048,7)
    def drape(self,x,y,z,w,h,mode,linen):
        # Gathered edges sit behind the sash. Keep the centre clear for light.
        if mode==0:return
        # The rod enters its end bearings, which return to the timber jambs.
        top=z+h*.5-.016
        self.rod('Bronze',(x-w/2-.046,y,top),(x+w/2+.046,y,top),.018)
        for s in (-1,1):
            self.box('Oak',x+s*(w*.5+.031),y-.026,top,.062,.089,.049)
        if mode==1:
            drop=h*.225
            self.box(linen,x,y,z+h*.5-drop*.5,w,.014,drop)
            self.box("Lace",x,y-.018,z+h*.5-drop,w,.025,.032)
            self.rod('Brass',(x+w*.339,y-.017,z+h*.5-drop),(x+w*.339,y-.017,z+h*.09),.007,6)
            self.bead('Brass',x+w*.339,y-.018,z+h*.09,.022,.033,7)
            return
        for s in (-1,1):
            folds=[]
            for i in range(8):
                t=i/7
                reach=w*((.234 if mode==2 else .304)-.119*sin(2.4*t)**2+.017*s)
                def pt(u):
                    return (x+s*(w*.495-u*reach),y+.013*cos(6*pi*u)+.003*sin(3*pi*t),
                           z+h*(.497-.96*t)+.015*t*cos(6*pi*u))
                folds.append([pt(j/18) for j in range(19)])
            self.loft(linen,folds,False,False,True)
            # A straight tie compresses the pleats. A tube following each tight
            # pleat turns back on itself in narrow side windows.
            ends=folds[5]
            length=abs(ends[-1][0]-ends[0][0])
            self.box('Golden cloth' if mode==3 else 'Sea linen',(ends[-1][0]+ends[0][0])*.5,
                     y-.012,z+h*(.497-.96*5/7),length+.012,.012,.023)
    def lightwell(self,x,z,w=1.01,h=1.57,trim='Frame',panes=2,shutter=False,blooms=None,glass='Cool reveal'):
        self.open_sash(x,z,w,h,trim)
        idx=HOUSES.index(self.code)
        mode=(int(x*7)+idx+round(z*2))%4
        if idx in (2,5,7) and z>3.45:mode=2+int(x*3)%2
        self.drape(x,.136,z,w-.094,h-.06,mode,'Sea linen' if glass=='Warm reveal' else 'Lace')
        self.glaze(x,-.09,z,w,h)
        for e in (-1,1):
            self.box('Window bead',x+e*(w/2-.046),-.094,z,.011,.019,h-.078)
            self.box('Window bead',x,-.094,z+e*(h/2-.046),w-.09,.019,.011)
        for s in (-1,1):
            self.box(trim,x+s*w/2,-.088,z,.086,.084,h+.097)
            self.box(trim,x,-.088,z+s*h/2,w,.089,.086)
            if shutter:
                a=x+s*(w*.5+.238)
                self.box(trim,a,-.047,z,.323,.081,h+.03)
                self.box('Recess',a,-.094,z,.248,.024,h-.146)
                for i in range(8):
                    self.box(trim,a,-.108,z-h*.394+i*h*.111,.235,.036,h*.071)
                for j in (-1,1):
                    self.box('Bronze',a-s*.039,-.123,z+j*h*.35,.346,.046,.024)
                    self.rod('Bronze',(a-s*.208,-.112,z+j*h*.35-.041),(a-s*.208,-.112,z+j*h*.35+.041),.02)
        for i in range(1,panes):self.box(trim,x+w*(i/panes-.5),-.107,z,.035,.055,h)
        for k in (-.152,.19):self.box(trim,x,-.108,z+k*h,w,.037,.042)
        self.box('Cap',x,-.102,z-h/2-.096,w+.282,.251,.117)
        self.box('Oat',x,-.046,z+h/2+.11,w+.227,.165,.128)
        if blooms:self.flowers(x,z-h/2+.026,w+.076,blooms)
    def doorleaf(self,x,trim='Frame',back=False,arch=False):
        w=.98 if back else 1.153
        z=2.37 if back else 2.651
        if self.code==BOAT:
            self.box('Recess',x,-.037,z/2+.074,w+.185,.109,z)
            self.box(trim,x,-.092,z/2+.074,w,.091,z)
        else:
            self.cut(x-w/2+.012,x+w/2-.012,.205,z+.068)
            for s in (-1,1):
                self.box(trim,x+s*(w/2-.061),-.091,z/2+.074,.127,.104,z)
                self.box('Recess',x+s*(w/2+.034),.052,z/2+.109,.094,.334,z-.055)
            self.block(trim,x-w*.5+.11,x+w*.5-.11,-.136,-.041,.074,z-1.014)
            self.block(trim,x-w*.5+.11,x+w*.5-.11,-.136,-.041,z-.131,z+.074)
            self.box('Walnut',x,.057,z+.058,w+.162,.311,.041)
            if arch:
                self.cut(x-.57,x+.57,z+.178,z+.755)
                for s in (-1,1):
                    arc=[(x+s*.573*cos(t*pi/32),z+.184+.573*sin(t*pi/32)) for t in range(17)]
                    self.shape('Oat',arc+[(x+s*.57,z+.761)],-.008,.221)
        for s in (-1,1):
            self.box('Oat',x+s*(w/2+.128),-.073,z/2+.046,.139,.193,z+.106)
            self.box(trim,x+s*w*.444,-.155,z/2+.081,.066,.069,z-.018)
        self.box('Base',x,-.191,.061,w+.465,.526,.137)
        self.box('Sand',x,-.148,.165,w+.227,.346,.086)
        if self.code==BOAT:self.box('Cool reveal' if back else 'Warm reveal',x,-.151,z-.574,w-.245,.038,.907)
        self.glaze(x,-.174,z-.574,w-.245,.907)
        for s in (-1,1):
            self.box(trim,x,-.155,z-.574+s*.453,w-.205,.064,.045)
            self.box(trim,x+s*(w/2-.122),-.153,z-.574,.043,.065,.907)
        self.box(trim,x,-.176,z-.574,.044,.045,.947)
        self.box(trim,x,-.177,z-.574,w-.209,.043,.046)
        for s in (-1,1):
            self.box('Recess',x+s*w*.188,-.14,.746,w*.34,.054,.832)
            self.box(trim,x+s*w*.188,-.157,.746,w*.296,.038,.765)
        self.rod('Brass',(x+w*.371,-.158,1.142),(x+w*.371,-.241,1.142),.036)
        self.bead('Gold',x+w*.371,-.25,1.142,.051)
        self.box('Cap',x,-.081,z+.133,w+.411,.255,.127)
        if arch:
            self.mesh('Crown',[(x+.596*cos(t*pi/18),-.087,z+.184+.596*sin(t*pi/18)) for t in range(19)],[range(19)])
            self.arc(trim,x,-.1,z+.184,.557,.63,.116)
            for t in (pi/4,pi/2,3*pi/4):
                self.rod(trim,(x,-.103,z+.184),(x+.56*cos(t),-.103,z+.184+.56*sin(t)),.023)
    def chimney(self,x,y,z,h=1.06):
        self.box('Red brick',x,y,z+h*.5,.538,.529,h)
        # A collar covers the stack at the roof line. The raised skirt follows the pitch.
        if abs(x-4.427)<.01:
            self.loft('Seam metal',[[(x+u,y+v,z+.354+dz-.614*v) for u,v in
                   ((-.373,-.356),(.373,-.356),(.373,.356),(-.373,.356))]
                   for dz in (-.072,.056)],True,True)
        else:
            self.loft('Seam metal',[[(x+u,y+v,z+.398+dz+.79*u) for u,v in
                    ((-.382,-.36),(.382,-.36),(.382,.36),(-.382,.36))]
                    for dz in (-.127,.112)],True,True)
        for j in range(3):
            self.box('Sand' if j==1 else 'Teak',x,y,z+h-.1+j*.086,.682,.623,.085)
        for u in (-.144,.144):
            self.turn('Pot',x+u,y,[(z+h,.106),(z+h+.273,.092),(z+h+.286,.118),(z+h+.343,.118)],12)
            self.turn('Dark',x+u,y,[(z+h+.342,.077),(z+h+.348,.077)],12)

    def roof_slope(self,poly,peak,z,h,ratio,kind,n,landing=None):
        tone,edge,under={'red':('Tile','Tile rim','Tile shadow'),'zinc':('Zinc','Zinc rim','Zinc shadow'),
                         'green':('Verdigris','Sea metal','Seam metal')}[kind]
        upper=[]
        for x,y in poly:
            upper.append((peak[0]+(x-peak[0])*ratio,peak[1]+(y-peak[1])*ratio))
        if landing is not None:upper=landing
        self.slab(under,poly,z-.159,z+.014)
        for j in range(len(poly)):
            a,b=Vector((*poly[j-1],z)),Vector((*poly[j],z))
            c,d=Vector((*upper[j-1],z+h)),Vector((*upper[j],z+h))
            self.mesh(under,[a,b,d,c],[(0,1,2,3)])
            def pt(u,t,extra=0):
                return a.lerp(b,u).lerp(c.lerp(d,u),t)+Vector((0,0,extra))
            strips=max(3,round((a-b).length/.46))
            if kind=='red':
                for i in range(n):
                    # A lapped course has a deep lower lip and a slight rake.
                    t=i/n
                    t1=(i+1)/n
                    sections=[pt(0,t,.051),pt(1,t,.051),pt(1,t1,.019),pt(0,t1,.019)]
                    self.loft(tone,[sections,[p-Vector((0,0,.051)) for p in sections]],True,True)
                    self.rod(edge,sections[0],sections[1],.016,6)
                    for k in range(1,round(strips*(1-(1-ratio)*t))):
                        u=(k-.45*(i%2))/round(strips*(1-(1-ratio)*t))
                        self.rod(under,pt(u,t,.053),pt(u,t1,.021),.008,5)
            else:
                self.mesh(tone,[p+Vector((0,0,.027)) for p in (a,b,d,c)],[(0,1,2,3)])
                for i in range(1,strips):
                    self.rod(edge,pt(i/strips,0,.039),pt(i/strips,1,.039),.018,6)
            if landing is not None:
                # Stop the roll below the curb. A pressed copper shoe closes over
                # its end, widens and then tucks under the uninterrupted drip.
                v=c-a
                cross=Vector((-v.y,v.x,0)).normalized()
                up=Vector((0,0,1))
                self.rod(edge,a+.058*up,a.lerp(c,.872)+.058*up,.061,16)
                def boot(m,profile):
                    rows=[]
                    for t,r,h in profile:
                        axis=a.lerp(c,t)
                        ring=[axis+cross*(cos(pi*k/14)*r)+up*(.028+sin(pi*k/14)*(h-.028)) for k in range(15)]
                        ring.extend((axis-cross*r-up*.014,axis+cross*r-up*.014))
                        rows.append(ring)
                    self.loft(m,rows,True,True,True)
                boot("Verdigris",[(.844,.081,.147),(.859,.082,.146),(.882,.088,.136),
                                 (.914,.097,.108),(.934,.105,.079),(.953,.110,.049),(.983,.105,.038)])
                boot("Sea metal",[(.843,.084,.149),(.848,.088,.154),(.86,.088,.152),(.864,.084,.147)])
            else:
                # Roll over the last course into the cap, without an exposed cut.
                up=Vector((0,0,1))
                self.tube(edge,[a+.061*up,a.lerp(c,.893)+.061*up,
                            a.lerp(c,.956)+.046*up,c+.029*up,c.lerp(a,-.012)+.023*up],
                           [.062,.062,.054,.036,.021],12)
            self.rod(under,a,b,.062,10)
        self.slab(tone,upper,z+h-.041,z+h+.057)
        if landing is None:
            for i,p in enumerate(upper):self.rod(edge,(*p,z+h+.053),(*upper[i-1],z+h+.053),.017,8)
        self.emit('Pitch and hip rolls')
        return upper
    def house_roof(self,z,kind,mode):
        self.group='Roof'
        self.orient()
        t=.118
        corners=[(t,t),(6-t,t),(6-t,6-t),(t,6-t)]
        if mode=='gable':
            for x in (t,6-t):
                self.loft('Oat',[[(a,t,z),(a,6-t,z),(a,3,z+1.71)] for a in (x-.038,x+.038)],True,True)
            for s in (-1,1):
                for i in range(9):
                    a=3+s*(3-t)*(1-i/9)
                    b=3+s*(3-t)*(1-(i+1)/9)
                    self.loft('Tile' if kind=='red' else 'Zinc',[
                        [(x,a,z+1.77*i/9),(x,b,z+1.77*(i+1)/9),
                         (x,b,z+1.77*(i+1)/9+.091),(x,a,z+1.77*i/9+.144)] for x in (.091,5.909)],True,True)
                    for k in range(1,14):
                        u=.1+.412*(k-.5*(i%2))
                        self.rod('Tile shadow' if kind=='red' else 'Zinc shadow',(u,a,z+1.77*i/9+.145),
                                (u,b,z+1.77*(i+1)/9+.095),.01,5)
                for x in (.09,5.91):
                    self.rod('Cap',(x,3+s*2.88,z+.067),(x,3,z+1.867),.082,8)
            self.rod('Tile rim' if kind=='red' else 'Zinc rim',(.057,3,z+1.88),(5.943,3,z+1.88),.105,12)
            for s in (-1,1):
                x=3+s*2.882
                for m,d,r in (('Sand',.076,.444),('Cap',.094,.374),('Dark',.106,.293)):
                    self.rod(m,(x,3,z+.581),(x+s*d,3,z+.581),r,24)
                for a in (-1,0,1):
                    self.rod('Frame',(x+s*.113,2.774,z+.581+a*.129),(x+s*.113,3.226,z+.581+a*.129),.027,8)
                for i in range(7):
                    u=.59+i*.795
                    self.box('Walnut',u,3+s*2.718,z-.186,.103,.415,.146)
            self.emit('Pitched roof',.012)
            self.chimney(4.427,3.84,z+.972,1.318)
        else:
            ratio=.22 if mode=='hip' else .53
            self.roof_slope(corners,(3,3),z,1.773 if mode=='hip' else .792,ratio,kind,8 if mode=='hip' else 4)
            if mode=='hip':self.chimney(1.447,3.11,z+.734,1.277)
            if mode=='tower':self.clock(z+.811)
            if mode=='lantern':
                self.box('Verdigris',3,3,z+.857,2.43,1.994,.098)
                self.box('Sea metal',3,3,z+.898,2.461,2.025,.033)
                self.monitor(z+.962,False)
        self.emit('Stacks',.009)
    def monitor(self,z,vane):
        self.box('Seam metal',3,3,z-.024,2.234,1.782,.098)
        self.box('Sea metal',3,3,z+.032,2.251,1.802,.055)
        self.box('Bronze',3,3,z+.065,2.155,1.719,.031)
        self.box('Frame',3,3,z+.419,2.069,1.623,.768)
        for s in (-1,1):
            for j in range(5):
                self.box('Ivory reveal',3+(j-2)*.384,3+s*.811,z+.43,.317,.021,.536)
                self.glaze(3+(j-2)*.384,3+s*.828,z+.43,.317,.536)
                for e in (-1,1):
                    self.box('Frame',3+(j-2)*.384+e*.159,3+s*.821,z+.43,.022,.039,.554)
                    self.box('Frame',3+(j-2)*.384,3+s*.821,z+.43+e*.268,.302,.039,.019)
            for j in range(4):
                self.box('Warm reveal',3+s*1.034,3+(j-1.5)*.374,z+.43,.026,.314,.536)
                for e in (-1,1):
                    self.box('Frame',3+s*1.046,3+(j-1.5)*.374+e*.157,z+.43,.043,.022,.553)
                    self.box('Frame',3+s*1.046,3+(j-1.5)*.374,z+.43+e*.268,.043,.298,.019)
                self.mesh("Crown",[(3+s*1.057,3+(j-1.5)*.374+u,z+.43+v)
                    for u,v in [(-.157,-.268),(.157,-.268),(.157,.268),(-.157,.268)]],[(0,1,2,3)])
        self.box('Bronze',3,3,z+.81,2.32,1.814,.067)
        self.emit('Clerestory',.008)
        self.roof_slope([(1.819,2.04),(4.181,2.04),(4.181,3.96),(1.819,3.96)],(3,3),z+.884,.451,.18,'green',4)
        if vane:
            h=z+1.392
            self.rod("Brass",(3,3,h),(3,3,h+1.26),.031)
            self.bead("Gold",3,3,h+.31,.109)
            self.transform(3,3,h+.476,-.52)
            self.shape('Gold',[(-.67,.039),(-.455,-.115),(.312,-.123),(.647,.087),(.156,.021)],-.028,.028)
            self.shape('Gold',[(-.54,.125),(-.017,.681),(-.017,.127)],-.021,.021)
            self.shape('Gold',[(.011,.633),(.481,.15),(.013,.134)],-.019,.019)
            self.emit("Sail vane",.006)
    def clock(self,z):
        self.box('Salt',3,3,z+1.11,2.475,2.475,2.212)
        for x in (1.819,4.181):
            for y in (1.819,4.181):self.box('Sand',x,y,z+1.12,.196,.196,2.21)
        for j in range(4):
            self.transform(3,3,z,j*pi/2)
            def pin(m,x,h,r,d):
                self.rod(m,(x,-1.232,h),(x,-d,h),r,40 if r>.4 else 8)
            pin('Bronze',0,1.106,.903,1.324)
            pin('Chalk',0,1.106,.807,1.347)
            for i in range(12):
                t=i*pi/6
                pin('Soot',.693*cos(t),1.106+.693*sin(t),.054 if i%3==0 else .032,1.369)
            self.rod("Soot",(-.059,-1.382,1.09),(.502,-1.382,1.477),.041)
            self.rod("Soot",(0,-1.385,1.104),(-.319,-1.385,1.343),.057)
            pin("Gold",0,1.106,.094,1.428)
        self.local=Matrix.Identity(4)
        self.box("Cap",3,3,z+2.212,2.817,2.817,.178)
        self.emit("Clock")
        self.roof_slope([(1.531,1.531),(4.469,1.531),(4.469,4.469),(1.531,4.469)],(3,3),z+2.378,1.942,.05,'green',7)
        self.rod("Bronze",(3,3,z+4.292),(3,3,z+5.082),.03)
        self.bead("Gold",3,3,z+4.893,.122)


    def boatworks(self):
        a=S+K
        outline=[(a,S),(6-S,S),(6-S,6-S),(S,6-S),(S,a)]
        self.group='Foundation'
        self.orient()
        self.slab('Base',outline,-.104,.165)
        self.slab('Walnut',outline,.162,.184)
        for i in range(24):
            y0=S+i*W/24+.002
            y1=S+(i+1)*W/24-.002
            self.slab(('Deck','Deck','Oak','Deck','Oak')[i%5],
                      [(max(S,a-y0+S),y0),(6-S,y0),(6-S,y1),(max(S,a-y1+S),y1)],.182,.201)
        self.emit('Plank flooring',.002)
        self.group='Entrance'
        self.orient((S+K/2,S+K/2,0),-pi/4)
        self.clear_entry=True
        self.masonry(0,q.HALF*2)
        self.clear_entry=False
        self.entry()
        for side in (-1,1):
            self.group='Cutter display' if side<0 else 'Frames display'
            c=S+K+WING/2
            self.orient((S,c,0) if side<0 else (c,S,0),-pi/2 if side<0 else 0)
            self.masonry(side,WING)
            self.window(side,WING,5)
            self.awning(WING,1 if side<0 else 0)
            self.yacht(WING) if side<0 else self.bench(WING)
            self.box('Burlap',0,1.108,3.842,WING-.9,.204,.356)
            self.emit("Display soffit",.004)
        self.group='Workshop walls'
        for k in (1,2):
            self.face(k)
            # Split actual wall solids at window and service-door openings.
            openings=[(.69,1.86,1.061,2.979),(2.472,3.687,1.061,2.979)] if k==1 else [
                    (.81,1.992,.201,2.604),(2.595,4.082,2.90,3.456)]
            if k==1:openings=[(1.659,2.727,1.139,2.996),(3.363,4.43,1.139,2.996)]
            prev=.0 if k==1 else .205
            end=W-.206 if k==1 else W
            def wall(u,v,lo,hi):
                if v-u<.001 or hi-lo<.001:return
                self.block("Lime",u,v,0,.215,lo,hi)
                self.block("Salt",u,v,.214,.234,lo,hi)
            for u,v,lo,hi in openings:
                wall(prev,u,.171,3.892)
                wall(u,v,.171,lo)
                wall(u,v,hi,3.892)
                prev=v
                if lo>.5:
                    x=(u+v)/2
                    h=hi-lo
                    self.drape(x,.27,(lo+hi)/2,v-u,h,3 if k==1 else 1,'Lace')
                    self.mesh("Crown",[(u,.111,lo),(v,.111,lo),(v,.111,hi),(u,.111,hi)],[(0,1,2,3)])
                    for s in (-1,1):
                        self.box("Frame",x+s*(v-u)*.5,.061,(lo+hi)/2,.111,.377,h+.091)
                        self.box("Frame",x,.061,(lo+hi)/2+s*h/2,v-u-.092,.359,.108)
                        self.box("Window bead",x,.004,(lo+hi)/2+s*(h/2-.055),v-u-.106,.186,.012)
                        self.box("Window bead",x+s*((v-u)/2-.056),.004,(lo+hi)/2,.012,.186,h-.107)
                    for t in (.334,.667):
                        self.box('Edge',u+(v-u)*t,.062,(lo+hi)/2,.039,.126,h)
                        self.box('Edge',x,.062,lo+t*h,v-u,.13,.047)
                    self.box("Cap",x,.009,lo-.08,v-u+.332,.468,.125)
                    self.box('Oat',x,-.052,hi+.121,v-u+.303,.203,.158)
                    if k==1 and u<2:self.flowers(x,lo+.003,v-u,'Roses')
                else:
                    self.doorleaf((u+v)/2,'Frame',True)
                    self.box('Frame',(u+v)/2,.113,1.396,v-u,.198,2.45)
                    for z in (.839,1.868):
                        self.box('Edge',(u+v)/2,.231,z,.833,.046,.884)
                    self.rod('Gold',(u+.186,.22,1.236),(u+.186,.326,1.236),.042)
            wall(prev,end,.171,3.892)
            self.drain(.312,4.012)
            self.box("Base",W/2,.047,.173,W,.176,.323 if k==1 else .327)
            for j in range(10):
                for x in (.129,W-.129):
                    self.box("Oat" if j%2 else "Sand",x,-.034,.536+.343*j,.263,.096,.337)
            for z,d,h,m in ((3.769,.315,.171,'Oat'),(3.924,.356,.145,'Cap'),(4.042,.396,.112,'Roof')):
                self.box(m,W/2,.069,z,W+.18,d,h+(.006 if k==2 else 0))
            self.emit("Masonry",.006)
        self.orient()
        for y in (.466,5.535):
            self.box('Cap',5.535,y,3.93,.37,.438,.313)
        self.box('Cap',.466,5.535,3.93,.442,.368,.313)
        self.emit('Roof corners',.007)
        self.group='Interior fittings'
        self.workroom()
        self.group='Roof'
        outline2=[(a-.083,.15),(5.85,.15),(5.85,5.85),(.15,5.85),(.15,a-.083)]
        # The roof terminates under a copper curb. Its splayed corner clears
        # the lowest corner of the sill by 45 mm in plan, including the drip.
        landing=[(2.001,1.962),(4.186,1.962),(4.186,4.038),(1.814,4.038),(1.814,2.149)]
        self.roof_slope(outline2,(3,3),4.166,1.098,.438,'red',7,landing)
        apron=[(3+(x-3)*1.073,3+(y-3)*1.073) for x,y in landing]
        lower=[(3+(x-3)*1.022,3+(y-3)*1.022) for x,y in landing]
        self.loft('Verdigris',[[(x,y,z) for x,y in shape] for shape,z in
                         ((apron,5.217),(apron,5.284),(lower,5.359),(lower,5.419))],True,True)
        for i,(x,y) in enumerate(apron):
            self.rod('Sea metal',(x,y,5.278),(*apron[i-1],5.278),.018,8)
        rim=[(3+(x-3)*1.029,3+(y-3)*1.029) for x,y in landing]
        self.slab('Sea metal',rim,5.392,5.439)
        self.emit('Continuous monitor flashing',.009)
        self.monitor(5.489,True)

    def workroom(self):
        # Bench tools, a dry fit, paints, timber and a stool by the east window.
        for x in (2.373,4.118):
            for y in (2.893,3.579):
                self.box('Teak',x,y,.628,.107,.107,.856)
            self.box('Oak',x,3.233,.471,.136,.782,.111)
        self.box("Teak",3.25,3.235,.946,1.91,.87,.143)
        self.box("Oak",3.25,3.235,.397,1.838,.669,.085)
        for i in range(4):self.box('Deck',3.25,2.87+.242*i,1.064,2.079,.238,.101)
        for j in range(4):
            self.box('Ash',3.252,3.071,.4658+j*.05284,1.573-.05*j,.166,.053)
        self.box('Bronze',2.44,2.727,1.034,.226,.125,.194)
        self.rod('Soot',(2.44,2.517,1.025),(2.44,2.813,1.025),.033)
        self.rod('Brass',(2.44,2.531,.912),(2.44,2.531,1.145),.015)
        self.emit("Assembly table",.008)
        for x in (1.689,3.211):
            self.box("Teak",x,5.157,1.47,.08,.458,2.558)
        for j in range(6):
            z=.319+j*.439
            self.box('Oak',2.45,5.171,z,1.563,.47,.071)
            for i in range(5):
                x=1.887+i*.276
                if j in (0,3,5) and i<3:
                    if i==0:
                        self.box('Pear',2.154,5.153,z+.1748,.744,.357,.279)
                        self.box('Brass',2.154,4.971,z+.1718,.122,.018,.056)
                    continue
                m=('Aegean','Pot','Sage plaster','Bronze','Merlot','Frame')[(i+3*j)%6]
                self.turn(m,x,5.109,[(z+.0351,.078),(z+.212,.087),(z+.243,.06),(z+.301,.056)],12)
                self.turn('Saddle',x,5.109,[(z+.292,.064),(z+.343,.066)],12)
                self.box('Paper',x,5.022,z+.147,.095,.02,.062)
        for j in range(7):
            x=.887+.079*j
            self.rod(('Ash','Oak','Pear')[j%3],(x,5.068,.217),(x+.125,5.242,2.53+.248*cos(j*2.01)),.047,6)
        self.box('Teak',1.144,5.107,.43,.752,.428,.427)
        self.emit("Stores",.006)
        x,y=4.69,3.61
        for t in (0,TAU/3,2*TAU/3):
            self.rod('Teak',(x+.239*cos(t),y+.239*sin(t),.202),(x+.131*cos(t),y+.131*sin(t),.781),.049)
        self.turn('Oak',x,y,[(.746,.266),(.797,.28),(.841,.25)])
        self.turn('Blue',2.498,3.493,[(1.1141,.087),(1.307,.106)])
        for j in range(5):
            self.rod('Ash',(2.498,3.493,1.25),(2.565+.09*cos(j*2.4),3.493+.09*sin(j*2.4),1.603+.047*sin(j)),.012,7)
        self.box("Paper",4.033,3.116,1.1197,.402,.54,.011)
        for j in range(6):
            self.rod('Ink',(3.903,2.941+.051*j,1.1271),(4.119,2.941+.051*j,1.1271),.003,5)
        self.emit("Stool and plans")
        self.transform(3.213,3.222,1.1101,.087,.741)
        self.box('Walnut',0,0,.051,1.686,.571,.091)
        for x in (-.51,.51):
            self.box('Pear',x,0,.152,.101,.482,.121)
        ribs=[]
        for j in range(-6,7):
            t=j/6
            row=[(.86*t,.311*(1-.88*t*t)*sin(i*pi/16),.164+.214*t*t+.461*(i/8)**2) for i in range(-8,9)]
            ribs.append(row)
            # Pinch the end frames towards the keel without overlapping the inside bend.
            self.tube('Ash',row,[min(.018,.0045+.075*(1-t*t)+.0026*abs(k)) for k in range(-8,9)])
        for i in (0,3,8,13,16):self.tube("Teak" if i==8 else "Pear",[row[i] for row in ribs],.02)
        self.emit("Hull at the bench")
        self.group="Roof"
        for k in range(2):
            self.box('Teak',3.407,2.485+1.527*k,3.905,4.551,.124,.199)
        self.rod("Soot",(3.214,3.222,4.025),(3.214,3.222,2.871),.018)
        self.turn('Frame',3.214,3.222,[(2.67,.299),(2.705,.312),(2.85,.098),(2.91,.052)],20)
        self.bead('Bulb',3.214,3.222,2.675,.109)
        self.emit('Rafters')


    def canopy(self,x,w,z,cloth,striped=True):
        count=max(5,round(w/.338))
        a=x-w/2
        for j in range(count):
            u=a+j*w/count
            v=a+(j+1)*w/count
            m=cloth if not striped or j%2==0 else "Stripe"
            self.loft(m,[[(xx,-.121-.88*t,z-.428*t-.045*sin(pi*t)) for xx in (u,v)]
                         for t in (0,.25,.5,.75,1)])
            edge=[(u+(v-u)*i/8,-1.012,z-.564-.059*sin(i*pi/8)) for i in range(9)]
            self.loft(m,[[(xx,-1.001,z-.418) for xx,y,h in edge],edge])
            self.tube('Cord',edge,.009,6)
        for u in (a,a+w):
            for drop in (0,.938):
                self.box("Bronze",u,-.055,z-drop,.084,.149,.108)
            self.rod('Bronze',(u,-.092,z-.938),(u,-1.006,z-.424),.027)
            self.bead('Brass',u,-1.001,z-.424,.046)
        self.rod('Bronze',(a,-.101,z),(a+w,-.101,z),.038)
        self.rod('Teak',(a,-1.001,z-.436),(a+w,-1.001,z-.436),.021)
    def railing(self,x,z,w):
        self.box("Cap",x,-.331,z,w+.147,.707,.162)
        for s in (-1,1):
            self.rod('Bronze',(x+s*w/2,-.664,z+.86),(x+s*w/2,0,z+.86),.024)
            self.rod("Sand",(x+s*w*.35,-.043,z-.49),(x+s*w*.35,-.54,z-.021),.078)
        for j in range(2):
            self.rod('Soot',(x-w/2,-.664,z+.194+j*.652),(x+w/2,-.664,z+.194+j*.652),.025)
        count=int(w/.164)
        for i in range(count+1):
            u=x-w/2+i*w/count
            self.rod('Soot',(u,-.664,z+.069),(u,-.664,z+.846),.018)
            if i%2==0:self.bead('Brass',u,-.664,z+.64,.033,n=7)

    def merchandise(self,k,trim):
        x=3.39
        self.doorleaf(.994,trim)
        self.cut(x-1.391,x+1.391,.949,2.86)
        self.box(trim,x,-.061,.624,3.11,.152,.625)
        self.box(trim,x,-.061,2.967,3.11,.152,.267)
        for s in (-1,1):
            self.box(trim,x+1.478*s,-.13,1.919,.159,.409,2.036)
            self.box('Lining',x+1.399*s,.097,1.909,.056,.301,1.934)
        for z in (.928,2.385,2.879):
            self.box(trim,x,-.063,z,2.834,.628,.104)
        for j in range(2):
            z=.961+.685*j
            self.box('Oak',x,-.236,z,2.866,.412,.079)
            for i in range(6):
                u=x-1.195+i*.476
                if k==3:
                    self.oval('Ash' if (i+j)%3 else 'Oak',(u,-.295,z+.1541),(.199,.14,.115),12)
                    for d in (-.08,0,.08):
                        score=[]
                        for j2 in range(5):
                            a=.414+j2*.23
                            dx=d-.022+j2*.011
                            t=(1-(dx/.199)**2)**.5
                            score.append((u+dx,-.295-.14*t*cos(a),z+.1541+.115*t*sin(a)))
                        self.tube('Linen',score,.008,6)
                elif k==4:
                    m=('Pot','Basin','Chalk','Sea','Rim','Pot')[(i+3*j)%6]
                    h=(.476,.352,.438,.309)[(i+j)%4]
                    self.turn(m,u,-.264,[(z+.038,.081),(z+h*.47,.158),(z+h*.74,.139),
                                    (z+h*.888,.081),(z+h,.084),(z+h+.012,.109)],16)
                    self.turn('Brass',u,-.264,[(z+h,.104),(z+h+.028,.105)],12)
        for u in (x-1.412,x,x+1.412):
            self.box(trim,u,-.395,1.916,.074,.099,1.998)
        for z in (.918,2.387,2.872):self.box(trim,x,-.39,z,2.891,.123,.111)
        for j in range(5):
            self.box('Warm reveal',x-1.132+j*.567,-.245,2.635,.509,.189,.433)
            self.glaze(x-1.132+j*.567,-.353,2.635,.509,.433)
        self.glaze(x,-.452,1.656,2.825,1.475,'Pane')
        for u in (x-1.412,x,x+1.412):
            self.box(trim,u,-.438,1.656,.068,.079,1.459)
        for i in range(3):
            self.panel(x+(i-1)*.965,-.139,.616,.883,.421,trim)
        self.canopy(x,3.336,3.24,'Golden cloth' if k==3 else 'Sea',True)
        self.box('Bronze',.514,-.026,3.237,.135,.113,.139)
        self.rod("Soot",(.514,-.012,3.237),(.514,-.848,3.237),.036)
        self.tube("Bronze",[(.514,.011,2.968),(.514,-.277,3.169),(.514,-.484,3.227)],.021)
        self.rod("Brass",(.514,-.562,3.239),(.514,-.562,2.937),.014)
        self.transform(.514,-.562,2.685,-.849)
        self.rod('Bronze',(0,-.044,0),(0,.044,0),.379,24)
        self.rod(trim,(0,-.059,0),(0,.059,0),.332,24)
        if k==3:
            self.oval("Ash",(0,0,-.004),(.259,.103,.159))
            for i in range(3):
                self.rod('Chalk',(-.127+i*.112,-.088,.074),(-.067+i*.112,-.097,-.053),.012)
        else:
            self.shape("Chalk",[(-.112,-.184),(-.167,.009),(-.064,.159),(-.115,.207),
                        (.115,.207),(.064,.159),(.167,.009),(.112,-.184)],-.072,.072)
        self.local=Matrix.Identity(4)
    def loft_gate(self,trim):
        self.cut(1.273,4.047,2.34,2.963)
        self.box("Teak",2.66,-.041,1.198,3.167,.139,2.313)
        self.box("Teak",2.66,-.041,3.084,3.167,.139,.301)
        for s in (-1,1):
            self.box("Teak",2.66+s*1.469,-.041,2.648,.217,.139,.644)
        for i in range(14):
            x=1.288+i*.211
            for zz,h in ((1.221,2.186),(3.064,.182)):
                self.box(trim if i%3 else 'Aegean',x,-.118,zz,.205,.084,h)
        for s in (-1,1):
            x=2.66+s*.742
            for z in (.231,2.213,3.089):self.box('Recess',x,-.156,z,1.451,.089,.132)
            self.rod('Recess',(x-s*.695,-.173,2.2),(x+s*.69,-.173,.234),.067,8)
            for j in (-1,0,1):
                for s2 in (-1,1):
                    self.box('Teak',x+j*.422+s2*.205,-.158,2.653,.035,.097,.717)
                self.glaze(x+j*.422,-.196,2.653,.389,.641)
            self.box("Lime",2.66+s*1.653,-.087,1.718,.197,.218,3.436)
            self.rod("Bronze",(2.66+s*.141,-.137,1.23),(2.66+s*.141,-.239,1.23),.023)
            self.bead("Gold",2.66+s*.141,-.245,1.23,.056)
        self.box('Cap',2.66,-.096,3.374,3.731,.277,.169)
        self.box("Teak",2.66,-.609,4.131,.145,1.491,.143)
        self.rod("Bronze",(2.66,-1.206,4.119),(2.66,-1.206,3.672),.021)
        self.arc("Bronze",2.66,-1.205,3.755,.11,.153,.082,0,TAU,20)
        self.rod('Teak',(2.66,-1.116,4.127),(2.66,-.063,3.53),.063)
        for x in (1.247,4.066):self.lightwell(x,4.076,1.02,.728,trim,3)
    def house(self,idx):
        color,trim,z,kind,pitch=(
            ('Sand','Frame',0,'red','hip'),
            ('Lime','Aegean',6.31,'green','tower'),
            ('Honey plaster','Frame',7.211,'red','hip'),
            ('Salt','Merlot',3.863,'red','gable'),
            ('Sage plaster','Aegean',4.121,'zinc','hip'),
            ('Ice','Ivory',6.428,'zinc','gable'),
            ('Rose plaster','Blue',4.985,'green','lantern'),
            ('Clay plaster','Recess',6.083,'red','hip'))[idx]
        self.group='Masonry'
        self.orient()
        self.gaps=[[] for _ in range(4)]
        self.box('Base',3,3,.046,W+.097,W+.097,.271)
        self.course('Oat',.324,.128,.203)
        for i in (-1,1):
            for j in (-1,1):
                x,y=3+i*W*.479,3+j*W*.479
                for h in range(int((z-.42)/.461)):
                    w=.336+.053*(h%2)
                    self.box('Oat' if h%3 else 'Sand',x,y,.684+h*.461,w,w,.451)
        if z>6:
            self.course('Oat',3.358,.174,.203)
            self.course('Cap',3.491,.224,.069)
        self.course('Sand',z-.332,.175,.142)
        self.course('Cap',z-.211,.312,.126)
        self.course('Walnut',z-.082,.407,.171)
        self.emit('Stonework',.012)
        self.group='Frontage'
        self.face(0)
        if idx in (3,4):self.merchandise(idx,trim)
        elif idx==6:self.loft_gate(trim)
        elif idx in (1,2):
            self.doorleaf(2.66,trim,False,idx==1)
            for x in (1.028,4.293):self.lightwell(x,1.789,1.097,1.872,trim,2,False,'Roses',glass='Warm reveal')
            if idx==2:self.canopy(2.66,4.78,3.12,'Frame',False)
        else:
            self.doorleaf(1.279 if idx==5 else 3.967,trim,False,idx==7)
            self.lightwell(3.49 if idx==5 else 1.693,1.791,1.774,1.693,trim,3,True,'Petal' if idx==7 else 'Roses')
            if idx==5:
                self.box("Roof",1.287,-.343,2.953,1.903,.897,.101)
                for x in (.511,2.057):self.rod('Ivory',(x,-.044,2.348),(x,-.703,2.903),.062)
        if z>6:
            for i,x in enumerate((1.074,2.66,4.246) if idx in (1,2,5) else (1.53,3.79)):
                self.lightwell(x,(z+3.27)/2,1.033 if idx!=7 else 1.17,z-4.582,trim,2,idx==7,
                               'Petal' if idx==1 or (idx==7 and i==1) else None,'Cool reveal' if i else 'Warm reveal')
            if idx in (2,5):self.railing(2.66,3.837,4.387 if idx==2 else 2.197)
        self.emit("Street elevation",.005)
        self.group="Sides and rear"
        for k in (1,2,3):
            self.face(k)
            if k==2:
                self.doorleaf(1.116,trim,True)
                self.lightwell(3.611,1.798,1.56,1.418,trim,3,False,'Petal' if idx in (5,7) else None)
                self.drain(4.827,z-.186)
                if idx in (3,6):
                    # A wall-mounted firewood rack with staggered courses.
                    for edge in (2.536,3.708):
                        self.box("Oak",edge,-.192,.066,.081,.41,.132)
                        self.box("Bronze",edge,-.095,.478,.05,.205,.852)
                    self.box("Oak",3.122,-.243,.125,1.201,.236,.052)
                    for j in range(5):
                        for i in range(4-j//2):
                            a=2.714+i*.254+j*.063
                            h=.2625+j*.214
                            self.rod("Teak",(a,-.162,h),(a,-.361,h),.116,12)
                            self.rod("Woodcut",(a,-.36,h),(a,-.367,h),.088,12)
            elif k==1:
                self.lightwell(1.523,1.89,.874,1.224,trim)
                self.lightwell(3.64,2.114,1.162,.776,trim,3)
                self.drain(.435,z-.207)
            else:
                for i,x in enumerate((1.43,3.819)):
                    self.lightwell(x,1.82,1.103,1.705,trim,2,idx in (1,2,7),
                                   'Roses' if idx in (1,2,3) else None,glass='Ivory reveal' if i else 'Cool reveal')
                if idx==3:self.canopy(2.662,4.34,3.052,'Golden cloth',True)
            if z>6:
                xs=(1.158,2.674,4.158) if k==3 and idx==2 else ((1.562,3.738) if k!=1 else (2.443,))
                for i,x in enumerate(xs):
                    self.lightwell(x,(z+3.212)/2,.981,z-4.772,trim,2,k==2 and idx==5,
                                   'Petal' if k==3 and i==0 else None)
            if idx==6:
                for x in (1.065,2.66,4.255):self.lightwell(x,3.817,1.17,.74,trim,3)
            self.emit('Yard and side',.005)
        self.rooms(idx,color,z)
        self.house_roof(z,kind,pitch)
        self.orient()
        self.box('Salt',3,3,z-.116,5.176,5.176,.137)
        self.emit('Plaster ceiling')

