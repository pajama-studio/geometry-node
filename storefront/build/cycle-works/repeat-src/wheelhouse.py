# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Wheelhouse. Parametric touring, town and cargo cycles in metres."""
bl_info = {
    'name': 'Wheelhouse | Cycle Builder', 'author': 'Pajama Miniatures',
    'version': (1, 0, 0), 'blender': (5, 0, 0), 'category': 'Add Mesh',
    'location': '3D View > Sidebar > Wheelhouse',
    'description': 'Build and refit town, utility and cargo cycles at the 3D cursor',
}
import bpy
import bmesh
from math import pi, sin, cos, radians, sqrt, atan2, ceil
from mathutils import Vector, Matrix, Euler
from contextlib import contextmanager

TAU = 2*pi
PALETTE = dict(
    Birch='DDA466', Grain='BA7842', Ash='EFC58B', Cut='CC8D53', Oak='995637', OakDark='653824',
    Oiled='7C4227', Bark='57382B', Pine='EABA76', Fruitwood='AA6030', Linen='F9E9C7',
    Cream='FFF3D5', Poppy='C43F32', Strawberry='DE5543', Cherry='AA2923', Delft='48799A',
    Lake='245975', Maize='E8A13B', Mustard='C37B2B', Moss='718251', Bottle='1A524A',
    Petrol='20665F', Jade='438274', Mint='89AD92', Loop='D4B682', String='EDCCA1',
    Iron='283C3E', Ink='202E2B', Steel='5B6661', Pewter='ADB6AB', Bronze='906333',
    Brass='D79F4C', Gold='F6C05F', Honey='D29329', Clay='BE6644', ClayRim='DF8956',
    Apple='D74327', AppleShade='AE281C', Blush='EE7143', Plum='87394D', Pear='BAD04A',
    PearSun='D9CC46', Citron='E4B544', Carrot='F47720', Squash='E6922F', Peach='FCB872',
    Stem='6F4E27', Leaf='52763E', Thyme='7FA043', Sprig='8BB45E', Basil='406340',
    Olive='72883B', Root='C79054', Berry='B53D61', Rose='F38483', Pink='F6B0A1',
    Daisy='FFF8EC', Pollen='FFBC2A', Violet='896796', Chive='648B58', Beet='88344F',
    Stone='BFB6A1', Milk='FFF3DD', Black='251C18', Shadow='373D32', Soil='594330',
)

def tint(code):
    vals = [int(code[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in vals)

def pigment(key):
    """Use real base values so that the same swatches survive interchange."""
    name = 'WH | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('wh_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['wh_pigment'] = PALETTE[key]
    if not m.use_nodes:
        m.use_nodes=True
    tree=m.node_tree
    shader=tree.nodes.get('Principled BSDF')
    def setting(title,value):
        shader.inputs[title].default_value=value
    c=tint(PALETTE[key])
    glass=key in ('Pane','Clear','GreenGlass')
    alpha={'Pane':.205,'Clear':.123,'GreenGlass':.57}.get(key,1.0)
    metal = key in ('Brass','Gold','Iron','Pewter','Copper','Bronze','Steel','Tin','Rails','Chrome','Alloy','Chain','Hub','Gunmetal','Silver','Ratchet','Bearing')
    shiny = key.startswith('Enamel ') or key in ('Apple','AppleShade','Pear','PearSun','Blush','Plum','Bottle','Bowl','Porcelain')
    rough=.16 if glass else .32 if metal else .335 if shiny else .66
    m.diffuse_color=(*c,alpha)
    m.roughness=rough
    setting('Base Color',(*c,1.0))
    setting('Roughness',rough)
    if metal:
        setting('Metallic',.55)
        m.metallic=.55
    if glass:
        setting('Alpha',alpha)
        setting('Coat Weight',.5)
        setting('Coat Roughness',.12)
        m.surface_render_method='DITHERED'
    elif key in ('Lamp','Filament'):
        setting('Emission Color',(*c,1.))
        setting('Emission Strength',2. if key=='Lamp' else 4.5)
    elif key not in ('Black','Daisy','Gold','Eye','Paper') and not shiny:
        # A very slight variation in the paint, in metres. There are no image files.
        node=tree.nodes.new
        link=tree.links.new
        coords=node('ShaderNodeTexCoord')
        coords.location=(-1010,50)
        noise=node('ShaderNodeTexNoise')
        noise.location=(-805,55)
        noise.inputs['Scale'].default_value=5.1 if key in ('Road','Setts','Gutter','Flag','Path','BuffStone','Paving','Kerb') else 9 if not metal else 25
        noise.inputs['Detail'].default_value=3
        link(coords.outputs['Object'],noise.inputs['Vector'])
        mix=node('ShaderNodeMixRGB')
        mix.name='Paint wash'
        mix.location=(-515,210)
        amt=.29 if key in ('Plaster','Limestone','Brick','Slate','Rafter','CopperRoof','Paving','Flag','Deck','Apricot') else .145
        if key in ('Road','Setts','Gutter','Flag','Path','BuffStone','Paving','Kerb','Brick','RedBrick','ApricotTile','ClayTile','Plaster','Patina','CopperRoof','Terracotta'):
            amt=.546 if key=='Road' else .358
        mix.inputs[1].default_value=(*(x*(1-amt) for x in c),1)
        mix.inputs[2].default_value=(*(x*(1+amt) for x in c),1)
        link(noise.outputs['Fac'],mix.inputs[0])
        link(mix.outputs[0],shader.inputs['Base Color'])
        bump=node('ShaderNodeBump')
        bump.location=(-515,-90)
        bump.inputs['Strength'].default_value=.15
        bump.inputs['Distance'].default_value=.018 if key in ('Road','Flag','Setts','Kerb') else .006
        link(noise.outputs['Fac'],bump.inputs['Height'])
        link(bump.outputs['Normal'],shader.inputs['Normal'])
    return m

def pose(x=0,y=0,z=0,az=0,rx=0,ry=0):
    return Matrix.Translation((x,y,z)) @ Euler((rx,ry,az),'XYZ').to_matrix().to_4x4()

def ring(n):
    return [(cos(i*TAU/n),sin(i*TAU/n)) for i in range(n)]

def rect(w,d,r=0):
    x,y=w*.5,d*.5
    if r<=0:
        return [(-x,-y),(x,-y),(x,y),(-x,y)]
    a=min(x*.94,y*.94,r)
    return [(-x+a,-y),(x-a,-y),(x,-y+a),(x,y-a),(x-a,y),(-x+a,y),(-x,y-a),(-x,-y+a)]

class Builder:
    """Components are batched by purpose. Local axes use metres and Z up."""
    def __init__(self):
        self.matrix=Matrix.Identity(4)
        self.layers={}
        self.layer='Frame'
        self.hints={}

    @contextmanager
    def at(self,x=0,y=0,z=0,az=0,rx=0,ry=0,matrix=None):
        old=self.matrix
        self.matrix=old @ (matrix if matrix is not None else pose(x,y,z,az,rx,ry))
        try:
            yield self
        finally:
            self.matrix=old

    @contextmanager
    def section(self,title):
        old=self.layer
        self.layer=title
        try:
            yield self
        finally:
            self.layer=old

    def geometry(self,mat,vs,faces,smooth=False):
        coords,polys,indices,normals,slots=self.layers.setdefault(self.layer,([],[],[],[],{}))
        k=len(coords)
        coords.extend(self.matrix @ Vector(v) for v in vs)
        mi=slots.setdefault(mat,len(slots))
        for face in faces:
            polys.append(tuple(i+k for i in face))
            indices.append(mi)
            normals.append(smooth)

    def loft(self,mat,rows,smooth=False,cap=True):
        n=len(rows[0])
        last=(len(rows)-1)*n
        faces=[(j+i,j+(i+1)%n,j+n+(i+1)%n,j+n+i) for j in range(0,last,n) for i in range(n)]
        if cap:
            faces += [tuple(reversed(range(n))),tuple(range(last,last+n))]
        self.geometry(mat,[p for row in rows for p in row],faces,smooth)

    def slab(self,mat,xy,bottom,top):
        self.loft(mat,[[(x,y,z) for x,y in xy] for z in (bottom,top)])

    def profile(self,mat,xz,front,back):
        self.loft(mat,[[(x,y,z) for x,z in xz] for y in (front,back)])

    def box(self,mat,x,y,z,w,d,h,c=0):
        assert min(w,d,h)>0,(mat,w,d,h)
        if c<0:
            a=min(-c,h*.22,w*.22,d*.22)
            self.loft(mat,[[(x+u,y+v,z+t) for u,v in rect(w-s,d-s,2*a-s*.5)]
                           for t,s in [(-h/2,a*2),(-h/2+a,0),(h/2-a,0),(h/2,a*2)]])
        else:
            self.slab(mat,[(x+u,y+v) for u,v in rect(w,d,c)],z-h/2,z+h/2)

    def block(self,mat,x0,x1,y0,y1,z0,z1,c=0):
        self.box(mat,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,x1-x0,y1-y0,z1-z0,c)

    def turn(self,mat,x,y,zr,n=12,smooth=False):
        cs=ring(n)
        self.loft(mat,[[(x+a*rad,y+b*rad,z) for a,b in cs] for z,rad in zr],smooth)

    def oval(self,mat,x,y,z,w,d,h,n=10,bands=6,smooth=True):
        cs=ring(n)
        vertices=[(x,y,z-h)]
        for j in range(1,bands):
            a=pi*j/bands
            vertices.extend((x+w*i*sin(a),y+d*k*sin(a),z-h*cos(a)) for i,k in cs)
        top=len(vertices)
        vertices.append((x,y,z+h))
        f=[(0,1+(i+1)%n,i+1) for i in range(n)]
        for j in range(1,top-n,n):
            f.extend((j+i,j+(i+1)%n,j+n+(i+1)%n,j+n+i) for i in range(n))
        f.extend((top,top-n+i,top-n+(i+1)%n) for i in range(n))
        self.geometry(mat,vertices,f,smooth)

    def pipe(self,mat,path,r,n=8,smooth=True):
        pts=[Vector(p) for p in path]
        # Close a cyclic sweep by sharing the first ring. End caps through
        # the same point leave a pinched line in piping and metal frames.
        if len(pts)>=5 and (pts[0]-pts[-1]).length<1e-6:
            path=pts[:-1]
            count=len(path)
            tangents=[]
            verts=[]
            for i,p in enumerate(path):
                u=(p-path[i-1]).normalized()
                v=(path[(i+1)%count]-p).normalized()
                t=(u+v).normalized()
                assert t.length>.95,(mat,i,'folded or repeated station')
                tangents.append(t)
            axis=tangents[0].orthogonal().normalized()
            start=axis.copy()
            axes=[axis]
            for i in range(1,count+1):
                axis=tangents[i-1].rotation_difference(tangents[i%count])@axis
                axes.append(axis.normalized())
            from math import atan2
            theta=atan2(tangents[0].dot(axes[-1].cross(start)),axes[-1].dot(start))
            for i,p in enumerate(path):
                t=tangents[i]
                a=axes[i]*cos(i*theta/count)+t.cross(axes[i])*sin(i*theta/count)
                v=t.cross(a)
                h=r[i] if isinstance(r,(list,tuple)) else r
                verts.extend(p+(a*u+v*w)*h for u,w in ring(n))
            faces=[(i*n+j,i*n+(j+1)%n,((i+1)%count)*n+(j+1)%n,((i+1)%count)*n+j)
                 for i in range(count) for j in range(n)]
            self.geometry(mat,verts,faces,smooth)
            return
        rows=[]
        normal=None
        cs=ring(n)
        for i,p in enumerate(pts):
            unit=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized()
            assert unit.length>.99,('Collapsed pipe direction',mat,i)
            if normal is None or abs(normal.dot(unit))>.996:
                normal=unit.orthogonal().normalized()
            tangent=unit.cross(normal).normalized()
            normal=tangent.cross(unit).normalized()
            radius=r[i] if isinstance(r,(list,tuple)) else r
            rows.append([p+(normal*a+tangent*b)*radius for a,b in cs])
        self.loft(mat,rows,smooth)

    def rod(self,mat,a,b,r,n=8,smooth=True):
        self.pipe(mat,[a,b],r,n,smooth)

    def beam(self,mat,a,b,w,d=None,c=0):
        vec=Vector(b)-Vector(a)
        m=Matrix.Translation((Vector(a)+Vector(b))*.5) @ vec.to_track_quat('Z','Y').to_matrix().to_4x4()
        with self.at(matrix=m):
            self.box(mat,0,0,0,w,w if d is None else d,vec.length,c)

    def band(self,mat,x,y,z,r,t,n=16,cross=5):
        rows=[[(x+(r+t*a)*u,y+(r+t*a)*v,z+t*b) for u,v in ring(n)] for a,b in ring(cross)]
        self.geometry(mat,[p for row in rows for p in row],
                      [(j*n+i,j*n+(i+1)%n,((j+1)%cross)*n+(i+1)%n,((j+1)%cross)*n+i)
                       for j in range(cross) for i in range(n)],True)

    def pack(self,title):
        result={}
        for name,(vs,fs,ids,smooth,slots) in self.layers.items():
            mesh=bpy.data.meshes.new(title+' | '+name)
            mesh.from_pydata(vs,[],fs)
            for key in slots:
                mesh.materials.append(pigment(key))
            mesh.polygons.foreach_set('material_index',ids)
            mesh.polygons.foreach_set('use_smooth',smooth)
            bm=bmesh.new()
            bm.from_mesh(mesh)
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
            bm.to_mesh(mesh)
            bm.free()
            mesh.update()
            mesh['wh_layer']=name
            result[name]=mesh
        return result


# ----- Motorcycle-free cycle kit • measurements in metres -----
from math import acos,asin,hypot,atan,exp
from dataclasses import dataclass, asdict, fields, replace
import json
PALETTE.update(
    Tread='302F30', Gum='B57F50', Whitewall='EFCD91', Rubber='272D32', Trim='424749',
    Chrome='E5E4D9', Alloy='C5C5BC', Bearing='9F9F99', Gunmetal='495250', Hub='788481',
    Chain='817761', Ratchet='635F52', Silver='D4DAD3', Rust='844228',
    Saddle='88442D', Hide='B36538', Suede='DB8B48', Edge='5E332A', Rivet='F5C577',
    RedLight='DD392D', Lens='FFE9B3', White='FAF3DD', Oat='E7C789',
    Bags='415855', Canvas='AA7240', Twill='D1A066', Buckle='D89B52',
    Wick='C88C4A', Reed='E6AF61', Cord='F9D58D', Hamper='AE6F36',
    Well='184A48', Seal='BF452D', Station='EAAA40', Tartan='C83F29',
    SlateBlue='436878', LightBlue='8ABAC3', MintGreen='76A69B',
    MossGreen='626E45', Vanilla='FFEDA9', Corn='DD982A', 
    Powder='C4D7BF', Spruce='1D544A', Asparagus='698655', Mortar='837666')
PAINTS={
    'TIDE':('Harbour green','166A63','Vanilla'),
    'PERSIMMON':('Persimmon','DA4C35','Cream'),
    'SUN':('Buttercup','F2B536','Petrol'),
    'INK':('Inkwell','234265','Station'),
    'LAGOON':('Forget-me-not','78ABB7','White'),
    'MILK':('Porcelain','FCE8BC','Seal'),
    'PEA':('Garden pea','849758','Vanilla'),
    'PLUM':('Wild plum','823753','Peach'),
}
PALETTE.update({'Enamel '+title:rgb for key,(title,rgb,trim) in PAINTS.items()})
PALETTE.update({'Stripe '+title:PALETTE[trim] for title,rgb,trim in PAINTS.values()})
def finish(key): return 'Enamel '+PAINTS[key][0],'Stripe '+PAINTS[key][0]
# key: title, paint, rear and front radius, BB x, BB-to-hub reach, accessory, extras
MODELS={
    'BELL':('Day Bell','SUN',.35,.35,.467,.661,'BASKET','Low step frame, sprung saddle and reed basket'),
    'RIDGE':('Ridgeline','TIDE',.363,.363,.482,.676,'BAGS','Touring diamond, twin panniers and bottle'),
    'FOLD':('Pocket Ferry','LAGOON',.268,.268,.423,.604,'RACK','Small wheels, folding hinge and sprung rack'),
    'DECK':('Deckhand','PERSIMMON',.346,.266,.468,1.431,'BOX','Front loader with a low cradle and steering rod'),
    'PORTER':('Porter','PEA',.304,.341,.701,.667,'BAGS','Extended rear platform, twin panniers and side rails'),
    'SPRINT':('Last Light','MILK',.348,.348,.461,.631,'NONE','Fine tyres, dropped bars and a tuck frame'),
}
LOADS={
    'BELL':('BASKET','NONE','RACK','BAGS'),
    'RIDGE':('NONE','BASKET','RACK','BAGS'),
    'FOLD':('NONE','RACK','BAGS'),
    'DECK':('FLAT','BOX','LIDS'),
    'PORTER':('RACK','BAGS','PARCEL'),
    'SPRINT':('NONE','RACK'),
}
NAMES=dict(NONE='Bare frame',BASKET='Basket',RACK='Rack',BAGS='Panniers',FLAT='Flatbed',BOX='Open box',LIDS='Covered box',PARCEL='Delivery trunk')
RANGES={'reach':(-.048,.08),'rise':(-.05,.072),'post':(-.06,.067),'rubber':(.94,1.05)}
@dataclass(frozen=True)
class Spec:
    model:str='BELL'
    paint:str='SUN'
    load:str='BASKET'
    reach:float=0.
    rise:float=0.
    post:float=0.
    rubber:float=1.
    fenders:bool=True
    stand:bool=True
    bell:bool=True
    def checked(self):
        if self.model not in MODELS or self.paint not in PAINTS or self.load not in LOADS[self.model]:
            raise ValueError('Choose a load that fits this frame')
        for name,(lo,hi) in RANGES.items():
            value=getattr(self,name)
            if not lo-1.e-6 <= value <= hi+1.e-6:
                raise ValueError(name+' outside the supported range')
        for name in ('fenders','stand','bell'):
            if not isinstance(getattr(self,name),bool):
                raise ValueError('Switch expected for '+name)
        return self
    @staticmethod
    def preset(key):
        if key not in MODELS:raise ValueError('Unknown frame')
        return Spec(key,MODELS[key][1],MODELS[key][6],fenders=key!='SPRINT',bell=key!='SPRINT')
    def serialized(self): return json.dumps(asdict(self),sort_keys=True,separators=(',',':'))
    @staticmethod
    def decode(s):return Spec(**json.loads(s)).checked()

def blend(a,b,f):return Vector(a).lerp(Vector(b),f)
def offset(a,x=0,y=0,z=0):return Vector(a)+Vector((x,y,z))
def bez(a,b,c,d,count=8):
    return [(1-i/count)**3*Vector(a)+3*(1-i/count)**2*(i/count)*Vector(b)+
            3*(1-i/count)*(i/count)**2*Vector(c)+(i/count)**3*Vector(d) for i in range(count+1)]
def loop(b,mat,centers,section,closed=True,smooth=True):
    """Sweep a radial profile in the XZ plane. Each station is a local (x,z,cos,sin)."""
    n=len(centers)
    m=len(section)
    vs=[(x+r*u,y,z+r*v) for x,z,u,v in centers for r,y in section]
    fs=[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j)
        for i in range(n if closed else n-1) for j in range(m)]
    if not closed:
        fs.extend([tuple(reversed(range(m))),tuple(range((n-1)*m,n*m))])
    b.geometry(mat,vs,fs,smooth)
def hoop(b,mat,x,z,section,n=48,a=0,d=TAU,smooth=True):
    closed=abs(d-TAU)<1e-5
    loop(b,mat,[(x,z,cos(a+i*d/n),sin(a+i*d/n)) for i in range(n if closed else n+1)],section,closed,smooth)
def torus(b,mat,x,y,z,r,t,n=36,cross=6):
    hoop(b,mat,x,z,[(r+t*u,y+t*v) for u,v in ring(cross)],n)
def axle(b,mat,x,z,y0,y1,r,n=12,smooth=True):
    b.rod(mat,(x,y0,z),(x,y1,z),r,n,smooth)
def sleeve(b,mat,p,q,lo,hi,r,n=10):
    b.rod(mat,blend(p,q,lo),blend(p,q,hi),r,n)
def side_turn(b,mat,x,z,yr,n=16,smooth=True):
    with b.at(x,0,z,rx=-pi/2):b.turn(mat,0,0,yr,n,smooth)
def bolt(b,x,y,z,s,r=.009,mat='Chrome'):
    axle(b,'Gunmetal',x,z,y,y+s*r*.34,r*1.32,10)
    axle(b,mat,x,z,y+s*r*.266,y+s*r*.88,r,6,False)
    axle(b,'Hub',x,z,y+s*r*.86,y+s*r*.94,r*.46,6,False)
def radial(x,y,z,r,a):return (x+cos(a)*r,y,z+sin(a)*r)
def profile_rod(b,mat,path,r,detail=9):
    vs=[Vector(p) for p in path]
    axes=[]
    for i,p in enumerate(vs):
        t=(vs[min(i+1,len(vs)-1)]-vs[max(i-1,0)]).normalized()
        a=(t.orthogonal() if i==0 else t.cross(axes[-1].cross(t))).normalized()
        axes.append(a)
    b.pipe(mat,vs,r,detail)

class Fit:
    def __init__(self,s):
        self.s=s.checked()
        self.model=k=s.model
        self.paint,self.pin=finish(s.paint)
        self.name,_,r,f,X,L,*_=MODELS[k]
        self.front=F=round(X+L+s.reach,6)
        self.R=R=round(r*s.rubber,6)
        self.F=fr=round(f*s.rubber,6)
        self.thin=k=='SPRINT'
        self.cargo=k=='DECK'
        self.small=k=='FOLD'
        self.ext=k=='PORTER'
        self.tyre=.019 if self.thin else .028 if k in ('PORTER','DECK','FOLD') else .024
        self.B=B=Vector((X,0,.303 if k!='FOLD' else .293))
        self.S=S=Vector((X-.137,0,.808 if not self.small else .683))
        self.seat=Vector((S.x-.237*(.925+s.post-S.z),0,.925+s.post))
        self.C=C=Vector((F-.125,0,fr*2+(.116 if self.small else .07 if self.cargo or k=='BELL' else .098)))
        self.H=H=Vector((C.x-.031,0,C.z+.111))
        self.neck=N=Vector((X+.424+s.reach*.38,0,.890)) if self.cargo else H
        self.foot=Vector((N.x+.062,0,.338)) if self.cargo else C
        self.cap=Vector((N.x-.027-.18*s.rise,0,max(N.z+.04,(1.012 if self.thin else 1.035)+s.rise+max(0,(fr-f)*2))))
        self.bars=Vector((self.cap.x+(.105 if self.thin else .058),0,self.cap.z+(.014 if not self.thin else .0)))
        self.grip_width=.39 if self.cargo else .314 if not self.thin else .22
        self.handbar=self.bars.z+(.056 if not self.thin else 0)
        self.rackz=2*R+.069
        self.width=.084
        self.drive=.098
        self.crank=.169 if not self.small else .155
        self.angle=radians(-31 if k in ('BELL','DECK') else -69 if k=='RIDGE' else 55 if k=='FOLD' else 20)
        self.gears=.103 if not self.thin else .113
        self.rear_gear=.05 if k in ('DECK','PORTER','FOLD') else .043
        self.deck_x=N.x+.111
        self.deck_end=F-fr-.07
        self.deck_z=.378
        self.rack_a=-.307 if self.ext else -.213
        self.rack_b=.373 if self.ext else .187
        self.origins={
            'Front wheel':(F,0,fr),'Rear wheel':(0,0,R),'Crankset':tuple(B),
            'Saddle':tuple(self.seat),'Handlebar':tuple(self.bars),'Brake lines':tuple(H),
            'Front guard':(F,0,fr),'Rear guard':(0,0,R),'Drive':tuple(B),
            'Rack':(0,0,self.rackz),'Centre stand':(X-.176,0,.285),
            'Cargo deck':(self.deck_x,0,self.deck_z),'Cargo box':(self.deck_x,0,self.deck_z),
            'Rear load':(0,0,self.rackz),'Chassis':tuple(B),'Steerer':tuple(N),
            'Lamp':tuple(C),'Bottle':tuple(B)}
        self.spokes=20 if self.small or self.thin else 24
        self.axles=((0,0,R),(F,0,fr))
        self.spoke_points=[]
        self.hooks={}
        # The release version puts the front brake on the left, the chain on the right.
    def mounts(self):
        return {name:tuple(round(c,7) for c in p) for name,p in self.hooks.items()}

def wheel(b,x,c,r,tyre=.024,nsp=24,rear=False,accent='Brass',thin=False):
    n=48 if r>=.297 else 40
    # Radius includes the outer rubber. A contact station at 270 degrees is shared by all tyres.
    t=tyre
    rain='Rubber' if thin else 'Tread'
    hoop(b,rain,x,r,[(r,0),(r-.006,.711*t),(r-.014,.93*t),(r-1.08*t,1*t),
        (r-1.73*t,.777*t),(r-1.73*t,-.777*t),(r-1.08*t,-1*t),
        (r-.014,-.93*t),(r-.006,-.711*t)],n)
    for side in (-1,1):
        Y=side*t
        hoop(b,'Gum' if thin else 'Whitewall',x,r,[(r-.789*t,.85*Y),(r-.82*t,1.015*Y),
            (r-1.003*t,1.034*Y),(r-1.628*t,.873*Y),(r-1.647*t,.716*Y)],n)
    rim=r-t*1.724
    hoop(b,'Alloy' if not thin else 'Gunmetal',x,r,[(rim+.0025,.019),(rim+.004,-.019),
        (rim-.004,-.019),(rim-.013,-.014),(rim-.021,-.006),(rim-.021,.006),(rim-.013,.014),(rim-.004,.019)],n)
    for s in (-1,1):
        hoop(b,'Bearing' if not thin else 'Pewter',x,r,[(rim-.012,s*.013),(rim-.009,s*.0169),
            (rim-.009,s*.018),(rim-.004,s*.0198),(rim-.003,s*.0165)],n)
    # Alternating spoke flanges. Adjacent crosses are set on opposite hub faces.
    side_turn(b,'Chrome',x,r,[(-.046,.019),(-.04,.029),(-.034,.03),(-.025,.019),
        (.024,.019),(.033,.03),(.039,.029),(.045,.019)],14)
    for s in (-1,1):
        axle(b,'Gunmetal',x,r,.035*s,.062*s,.0155,12)
    axle(b,'Steel',x,r,-.084 if not rear else -.105,.083,.009,10)
    for j in range(nsp):
        a=j*TAU/nsp; s=-1 if j%2 else 1
        start=radial(x,s*.035,r,.026,a+(-.48 if j%4>=2 else .48))
        stop=radial(x,0,r,rim-.017,a)
        b.rod('Silver',start,stop,.00285 if not thin else .00232,5)
        sleeve(b,'Bearing',start,stop,.954,1,.0049,6)
        if c:c.spoke_points.append((start,stop,(x,0,r),rim))
    a=TAU*.622 if nsp!=20 else TAU*.625
    b.rod('Alloy',radial(x,0,r,rim-.017,a),radial(x,0,r,rim-.052,a),.0047,7)
    b.rod('Bronze',radial(x,0,r,rim-.047,a),radial(x,0,r,rim-.061,a),.0063,8)
    if not thin:
        a=TAU*(.021 if nsp==24 else .025)
        p=radial(x,0,r,rim*.726,a)
        with b.at(*p,ry=-a):
            b.box('Gold' if not rear else 'Honey',0,0,0,.034,.017,.081,-.005)
            for s in (-1,1):
                b.box('Vanilla',0,s*.00835,0,.009,.0026,.062,.001)
    # Duplex drum brake with a reaction lug on the non-drive side.
    side_turn(b,'Hub',x,r,[(.036,.021),(.039,.047),(.05,.05),(.055,.047),(.056,.021)],18)
    axle(b,'Silver',x,r,.053,.0565,.0395,18)
    torus(b,'Gunmetal',x,.056,r,.029,.0035,18,5)
    for j in range(4):
        u,y,v=radial(x,.056,r,.021,TAU*j/4+pi/4)
        axle(b,'Gunmetal',u,v,y,y+.0027,.0046,6,False)


def transmission(b,c):
    B,R=c.B,c.R
    x,z=B.x,B.z
    r,rr=c.gears,c.rear_gear
    y=-c.drive
    with b.section('Drive'):
        axle(b,'Gunmetal',0,R,-.099,-.045,.025)
        axle(b,'Ratchet',0,R,-.105,-.085,rr-.006,18)
        axle(b,'Alloy',0,R,-.108,-.104,.028,14)
        bolt(b,0,-.107,R,-1,.014)
        # External tangent of unequal gears. Two shared arc endpoints per run.
        base=atan2(z-R,x)
        tangent=acos((rr-r)/hypot(x,z-R))
        centers=[]
        for ox,oz,t,a,d,n in [(0,R,rr,base+tangent,TAU-2*tangent,11),(x,z,r,base-tangent,2*tangent,20)]:
            for i in range(n+1):
                angle=a+i*d/n
                u=cos(angle);v=sin(angle)
                centers.append((ox+t*u,oz+t*v,u,v))
        loop(b,'Ratchet',centers,[(-.0065,y-.0056),(-.0065,y+.0056),(.0065,y+.0056),(.0065,y-.0056)],True,False)
        for j in [0,1]:
            near=centers[11 if not j else 12+20]
            far=centers[12 if not j else 0]
            length=hypot(near[0]-far[0],near[1]-far[1])
            count=round(length/.0225)
            for i in range(1,count):
                u=near[0]+(far[0]-near[0])*i/count
                v=near[1]+(far[1]-near[1])*i/count
                axle(b,'Pewter' if i%2==0 else 'Hub',u,v,y-.00684,y-.005,.00373,6,False)
        for u,v,_,__ in centers[::2]:axle(b,'Alloy',u,v,y-.00684,y-.005,.0037,6,False)
    with b.section('Crankset'):
        hoop(b,'Alloy',x,z,[(r-.022,y+.005),(r-.022,y-.0063),(r-.004,y-.0063),(r-.004,y+.005)],32)
        torus(b,'Gunmetal',x,y-.007,z,r-.014,.0025,32,5)
        for i in range(5):
            a=c.angle+i*TAU/5
            p=radial(x,y,z,r-.019,a)
            b.rod('Bearing',(x,y,z),p,[.015,.0105],7)
            bolt(b,p[0],y-.006,p[2],-1,.0056,'Chrome')
        axle(b,'Hub',x,z,-.14,.14,.018)
        for s in (-1,1):
            arm_y=s*.132
            a=c.angle if s<0 else c.angle+pi
            tip=Vector(radial(x,arm_y,z,c.crank,a))
            axle(b,'Silver',x,z,s*.109,s*.139,.024,12)
            b.rod('Alloy',(x,s*.124,z),tip,[.0195,.014],9)
            bolt(b,x,s*.138,z,s,.011)
            axle(b,'Steel',tip.x,tip.z,.126*s,.245*s,.010,10)
            axle(b,'Chrome',tip.x,tip.z,.24*s,.249*s,.012,9)
            b.box('Gunmetal',tip.x,.199*s,tip.z,.096,.098,.022,-.004)
            for u in (-1,1):
                b.box('Rubber',tip.x+.040*u,.199*s,tip.z,.023,.098,.032,-.0035)
                b.box('Station',tip.x+.051*u,.199*s,tip.z,.0035,.07,.012,.001)
            c.hooks['Pedal '+('drive' if s<0 else 'left')]=Vector((tip.x,.2*s,tip.z))
        c.hooks['Crank bolt']=Vector((x,-.148,z))
        c.hooks['Rear nut']=Vector((0,-.12,R))

def mudguard(b,c,rear):
    rr=c.R if rear else c.F
    x=0 if rear else c.front
    y=c.tyre+.014
    R=rr+.022
    a=radians(8 if rear else 56)
    end=radians(210 if rear else 202)
    with b.section('Rear guard' if rear else 'Front guard'):
        hoop(b,c.paint,x,rr,[(R-.006,-y),(R,-y),(R+.008,-y*.73),(R+.011,0),(R+.008,y*.73),(R,y),
               (R-.006,y),(R-.006,y*.88),(R+.003,y*.59),(R+.006,0),(R+.003,-y*.59),(R-.006,-y*.88)],24,a,end-a)
        for s in (-1,1):
            hoop(b,c.pin,x,rr,[(R+.0079,s*y*.57),(R+.010,s*y*.57),(R+.011,s*y*.36),(R+.0085,s*y*.36)],24,a,end-a)
        for t in ((radians(144),radians(186)) if rear else (radians(162),)):
            for s in (-1,1):
                p=radial(x,.949*y*s,rr,R-.003,t)
                # The right hand rear brace stays behind the chain.
                b.rod('Alloy',(x,.065*s,rr),p,.0051,7)
                bolt(b,p[0],p[1],p[2],s,.0064,'Silver')
        with b.at(x,0,rr,ry=-end):
            b.box('Rubber',R-.003,0,.026,.016,2*y,.062,-.004)
            axle(b,'Alloy',R+.001,.001,-y-.003,y+.003,.006)
        if rear:
            with b.at(x,0,rr,ry=-radians(161)):
                b.box('Gunmetal',R+.014,0,0,.027,.068,.046,-.008)
                b.oval('RedLight',R+.028,0,0,.014,.026,.019,10,6)

def stand(b,c):
    X=c.B.x
    x0=X-.046
    z=c.B.z+(c.R-c.B.z)*.046/X
    with b.section('Centre stand'):
        # Keep feet behind the pedal sweep and outside the rotating tyre.
        axle(b,'Gunmetal',x0,z,-.071,.071,.015,12)
        for s in (-1,1):
            x=X-.255
            path=[(x0,.061*s,z),(x0-.116,.072*s,z-.146),(x+.024,.133*s,.096),(x,.171*s,.021)]
            b.pipe('Hub',path,.0135,8)
            b.turn('Rubber',x,.171*s,[(0,.025),(.018,.023),(.039,.018)],10)
            bolt(b,x0,.07*s,z,s,.0071)
            c.hooks['Stand '+str(s)]=(x,.171*s,0)
        b.rod('Hub',blend(path[2],path[3],.51),offset(blend(path[2],path[3],.51),y=.043),.008)
        b.hints['stand']=(x0,0,z)
        c.origins['Centre stand']=(x0,0,z)

def frame(b,c):
    p,t=c.paint,c.pin
    R,F,B,S,C,H,N,P=c.R,c.front,c.B,c.S,c.C,c.H,c.neck,c.foot
    eq=c.thin
    tube=.0169 if eq else .022
    with b.section('Chassis'):
        axle(b,p,B.x,B.z,-.076,.076,.031,14)
        for s in (-1,1):
            axle(b,'Hub',B.x,B.z,s*.07,s*.087,.024,12)
            axle(b,'Alloy',B.x,B.z,s*.082,s*.088,.0235,12)
            a=(0,.066*s,R)
            # Rear triangle stays on the inside of the chain.
            b.rod(p,a,offset(B,y=.06*s),.0145 if not eq else .011,8)
            b.pipe(p,[a,offset(blend(a,S,.44),y=.035*s),offset(blend(a,S,.88),y=.033*s),offset(S,y=.008*s,z=-.017)],
                   [.012,.012,.011,.013],9)
            axle(b,p,0,R,s*.057,s*.076,.023,10)
            if s>0:bolt(b,0,.076,R,s,.012)
            if not eq:sleeve(b,'Chrome',a,offset(B,y=.06*s),.075,.136,.015,8)
        def tube_colored(a,z,r,embellish=True):
            b.rod(p,a,z,r,12)
            if embellish:
                for left,right in ((.117,.133),(.148,.19),(.832,.853)):
                    sleeve(b,t,a,z,left,right,r+.0013,12)
        tube_colored(B,S,tube+.002,False)
        sleeve(b,t,B,S,.636,.769,tube+.0028,12)
        sleeve(b,t,B,S,.79,.815,tube+.003,12)
        sleeve(b,'Gunmetal',B,S,.938,1.015,tube+.006,12)
        b.rod(p,P,N,.029,13)
        sleeve(b,'Chrome',P,N,-.027,.046,.0315)
        sleeve(b,'Alloy',P,N,.941,1.036,.032)
        sleeve(b,t,P,N,.660,.729,.0304,12)
        if c.cargo:
            # Open cradle between steering tube and the front fork.
            b.rod(p,C,H,.0285,12)
            sleeve(b,'Alloy',C,H,-.07,.063,.032)
            sleeve(b,'Silver',C,H,.884,1.063,.0315)
            b.pipe(p,[B,offset(B,.125,0,.017),offset(P,-.084,0,-.009),P],.033,12)
            b.pipe(p,[blend(B,S,.418),offset(B,.180,0,.153),offset(P,-.116,0,.128),blend(P,N,.306)],.022,10)
            for s in (-1,1):
                posts=[offset(P,y=.056*s), (c.deck_x+.055,.166*s,.336),(c.deck_end-.026,.166*s,.336),
                    (c.deck_end+.006,.139*s,H.z-.132),offset(H,y=.009*s,z=-.042)]
                b.pipe(p,posts,.024,10)
                b.rod(p,offset(P,y=.009*s),posts[0],.025,10)
                b.rod(t,posts[1],offset(posts[2],y=-.33*s),.010,9)
            # On the non-drive side the bell crank links both steering pivots.
            foot=offset(P,z=-.018)
            b.rod('Steel',P,foot,.02)
            end1=offset(foot,y=.219)
            end2=offset(C,y=.106,z=-.026)
            b.rod('Gunmetal',foot,end1,.014)
            b.rod('Gunmetal',offset(C,z=-.019),end2,.014)
            b.pipe('Alloy',[end1,offset(end1,.123,.081,0),(c.deck_end+.03,.301,.32),(F-.186,.137,C.z-.126),end2],.0095,8)
            for end in (end1,end2):b.oval('Gunmetal',*end,.019,.019,.019,8,5)
        elif c.small:
            mid=blend(B,N,.508);mid.z=.507
            a=blend(B,S,.334)
            b.pipe(p,[a,offset(mid,-.042,0,-.006),mid,offset(mid,.077,0,.015),blend(P,N,.636)],[.035,.038,.038,.037,.03],12)
            b.turn('Chrome',mid.x,0,[(mid.z-.043,.045),(mid.z+.049,.045)],12)
            b.box('Gunmetal',mid.x+.041,-.043,mid.z,.134,.022,.030,-.004)
            bolt(b,mid.x,-.054,mid.z,-1,.012)
            b.rod(p,B,mid,.0215,10)
        elif c.model=='BELL':
            j=blend(B,S,.137)
            top=blend(P,N,.379)
            b.pipe(p,bez(j,offset(j,.173,0,.029),offset(top,-.294,0,-.256),top,12),.024,11)
            j=blend(B,S,.368)
            top=blend(P,N,.839)
            b.pipe(p,bez(j,offset(j,.15,0,0),offset(top,-.237,0,-.184),top,12),.018,11)
            sleeve(b,t,P,N,.457,.556,.03,12)
        elif c.ext:
            tube_colored(B,blend(P,N,.474),.028)
            b.pipe(p,[blend(B,S,.514),offset(B,.227,0,.238),blend(P,N,.781)],.019,10)
            for side in (-1,1):tube_colored(offset(blend(B,S,.37),y=side*.011),offset(blend((0,.066*side,R),S,.44),y=.035*side),.014)
        else:
            tube_colored(B,blend(P,N,.425),tube+.002)
            tube_colored(blend(B,S,.934),blend(P,N,.778),tube)
        if c.model=='RIDGE':
            a=blend(B,blend(P,N,.425),.248)
            d=blend(P,N,.425)-B
            with b.section('Bottle'),b.at(*a,ry=atan2(d.x,d.z)):
                b.box('Hub',-.028,0,.08,.028,.036,.168,-.004)
                b.box('Steel',-.047,0,.008,.072,.049,.015,.003)
                b.turn('Cream',-.074,0,[(.014,.032),(.022,.039),(.139,.039),(.15,.03),(.165,.03),(.17,.036)],12)
                b.turn('Seal',-.074,0,[(.041,.04),(.102,.04)],12)
                b.turn('Seal',-.074,0,[(.167,.037),(.181,.037),(.184,.014),(.2,.012)],10)
                b.band('Silver',-.074,0,.109,.041,.0047,16,5)
        # A small patch rubbed through under the head badge.
        with b.at(*blend(P,N,.501),ry=atan2(N.x-P.x,N.z-P.z)):
            b.oval('Gold',.028,0,0,.004,.015,.019)
            b.oval('Seal',.031,0,0,.003,.009,.012)
    with b.section('Steerer'):
        # Fork blades follow the outer faces of the drum and leave space above the guard.
        for s in (-1,1):
            p0=Vector((F,s*.064,c.F))
            p1=offset(C,y=.066*s,z=-.018)
            b.pipe(p,bez(p0,offset(p0,-.102,0,.06),offset(p1,.032,0,-.12),p1,8),[.012,.0125,.013,.013,.014,.015,.017,.017,.018],10)
            axle(b,p,F,c.F,s*.0556,s*.076,.020,10)
            bolt(b,F,s*.076,c.F,s,.012)
        b.pipe('Chrome',[offset(C,y=-.066,z=-.026),offset(C,y=-.05,z=-.009),C,offset(C,y=.05,z=-.009),offset(C,y=.066,z=-.026)],.018,11)
        b.rod('Alloy',N,c.cap,.019,13)
        sleeve(b,'Gunmetal',N,c.cap,.11,.20,.022,12)
        b.rod('Chrome',c.cap,c.bars,.017,11)
        b.oval('Gunmetal',*c.bars,.023,.026,.023,12)
        if c.small:
            sleeve(b,p,N,c.cap,.06,.25,.0275,12)
            with b.at(*blend(N,c.cap,.233)):
                b.box('Hub',.036,-.027,0,.099,.019,.027,-.004)
                bolt(b,0,-.032,0,-1,.009)


def seat_unit(b,c):
    with b.section('Saddle'):
        a=c.seat
        b.rod('Silver',c.S,a,.018,14)
        sleeve(b,'Hub',c.S,a,.009,.10,.024,12)
        b.box('Hub',a.x-.018,0,a.z,.134,.067,.032,-.007)
        broad=.078 if c.thin else .094
        with b.at(*a):
            for s in (-1,1):
                b.pipe('Alloy',[(-.096,s*.052,.034),(-.074,s*.028,.004),(.071,s*.024,.004),(.113,s*.018,.033)],.0065,8)
                if not c.thin:
                    b.turn('Gunmetal',-.069,s*.052,[(.002,.021),(.036,.022)],9)
                    for i in range(3):b.band('Silver',-.069,s*.052,.006+.010*i,.021,.003,11,4)
                    axle(b,'Steel',-.065,.004,.026*s,.056*s,.009)
            # A curved pear-shaped leather top, welt and four rivets.
            outline=[(-.126,.035),(-.106,broad*.826),(-.063,broad),(-.024,broad*.858),
                     (.049,.043),(.117,.033),(.146,.024),(.154,.009)]
            outline=outline+[(x,-y) for x,y in outline[::-1]]
            depth=lambda x:.009-.012*exp(-((x-.022)/.065)**2)
            for mat,profile in [('Edge',[(.844,.021),(.968,.029),(1,.039)]),
                                ('Hide' if not c.thin else 'Saddle',[(.981,.036),(1.007,.046),(.923,.062),(.653,.069),(.283,.070)])]:
                b.loft(mat,[[(x*f,y*f,z+depth(x)) for x,y in outline] for f,z in profile],True)
            line=[(x*.992,y*.991,.039+depth(x)) for x,y in outline]
            b.pipe('Suede',line+[line[0]],.0027,6)
            for s in (-1,1):
                for x,y in [(-.119,broad*.50),(-.062,broad*.951)]:
                    b.oval('Rivet',x,y*s,.049+depth(x),.005,.005,.005,8,4)
def ding(b,p):
    """The lever is separate from the striking dome. Return its thumb pad."""
    x,y,z=p
    b.rod('Steel',(x,y,z-.026),p,.012,10)
    b.turn('Gunmetal',x,y,[(z-.006,.034),(z,.034)],16)
    b.turn('Brass',x,y,[(z+.0005,.036),(z+.006,.037),(z+.021,.031),(z+.029,.022),(z+.033,.008)],20,True)
    b.band('Gold',x,y,z+.005,.036,.0022,18,4)
    b.turn('Gunmetal',x,y,[(z+.032,.007),(z+.036,.0075)],10)
    b.rod('Steel',(x,y,z-.003),(x-.043,y+.024,z+.011),.0055,8)
    b.oval('Seal',x-.043,y+.024,z+.013,.013,.021,.009,12)
    return (x-.043,y+.024,z+.022)

def front_controls(b,c):
    x,_,z=c.bars
    w=c.grip_width
    with b.section('Handlebar'):
        axle(b,'Chrome',x,z,-.075,.075,.013,11)
        for s in (-1,1):
            if c.thin:
                q=Vector((x+.037,w*s,z))
                lower=offset(q,-.049,0,-.137)
                b.pipe('Silver',[(x,.053*s,z),(x,s*(w-.045),z),q],.013,11)
                turn=bez(q,offset(q,.151,0,0),offset(q,.096,0,-.151),lower,12)
                b.pipe('Saddle',turn,.0195,10)
                b.rod('Hide',lower,offset(lower,-.056),.02,11)
                for i in (0,3,6,9):
                    sleeve(b,'Edge',turn[i],turn[i+1],.265,.41,.0202,11)
                h=offset(q,.044,0,-.006)
                b.pipe('Gunmetal',[h,offset(h,.04,0,.027),offset(h,.064,0,-.016),offset(h,.04,0,-.096)],
                       [.017,.015,.008,.006],8)
            else:
                pts=[(x,.066*s,z),(x,(w-.212)*s,z+.011),(x-.015,s*(w-.177),z+.05),
                     (x-.031,s*(w-.137),z+.056),(x-.072,w*s,z+.056)]
                b.pipe('Chrome',pts,.0125,11)
                a=Vector(pts[-2])
                d=Vector(pts[-1])
                b.rod('Hide',a,d,[.018,.022],11)
                for lo,hi,m in ((0,.044,'Brass'),(.660,.685,'Saddle'),(.718,.741,'Saddle'),(.924,1.033,'Saddle')):
                    sleeve(b,m,a,d,lo,hi,.0226,11)
                sleeve(b,'Rivet',a,d,.963,.987,.02295,11)
                c.hooks['Grip '+str(s)]=a.lerp(d,.5)
                h=offset(a,.021,y=-.005*s,z=-.005)
                b.rod('Gunmetal',a,offset(h,.017,0,0),.014)
                b.pipe('Alloy',[h,offset(h,.014,y=.027*s,z=-.016),offset(h,.005,y=.091*s,z=-.028),
                                 offset(h,-.001,y=.104*s,z=-.022)],.006,8)
                b.oval('Silver',h.x-.001,h.y+.104*s,h.z-.022,.007,.008,.007,8,4)
            with b.section('Brake lines'):
                if s<0:
                    endpoint=offset(c.neck,y=-.035,z=-.014)
                    path=bez(h,offset(h,.125,.056,-.07),offset(endpoint,.096,-.09,.132),endpoint,12)
                else:
                    endpoint=offset(blend(c.foot,c.neck,.61),y=.029)
                    path=bez(h,offset(h,.126,-.021,-.02),offset(endpoint,.119,.1,.163),endpoint,12)
                b.pipe('Rubber',path,.0043,6)
                b.rod('Steel',endpoint,offset(endpoint,y=-s*.015),.007,8)
        if c.s.bell:
            a=Vector((x-.021,(w-.162),z+.052)) if not c.thin else Vector((x,.135,z))
            with b.section('Bell'):
                c.hooks['Bell button']=ding(b,offset(a,z=.028))
                c.origins['Bell']=tuple(a)
    with b.section('Lamp'):
        if c.s.load=='BASKET':
            a=Vector((c.C.x+.172,0,c.F*2+.083))
            b.rod('Hub',offset(c.C,.053,0,.020),a,.012)
        else:
            a=offset(c.C,.083,0,.064)
            b.rod('Hub',c.C,a,.0115)
        with b.at(*a,ry=pi/2):
            b.turn('Gunmetal',0,0,[(-.031,.014),(-.024,.033),(.002,.043),(.021,.042)],16,True)
            b.turn('Brass',0,0,[(.014,.044),(.028,.044)],16)
            b.oval('Lens',0,0,.026,.039,.039,.013,16,6)
            b.band('Chrome',0,0,.029,.04,.003,16,5)

def wicker(b,w=.336,d=.399,h=.248):
    b.box('Hamper',0,0,.009,w-.069,d-.068,.018,.042)
    def path(t):
        return [(x,y,h*t) for x,y in rect(w-.08*(1-t),d-.08*(1-t),.043)]
    for i in range(10):
        u=(i+.74)/10.55
        a=path(u)
        b.pipe('Reed' if i%3 else 'Wick',a+[a[0]],.014,7)
    q=path(1)
    b.pipe('Hamper',q+[q[0]],.015,8)
    q=path(.989)
    b.pipe('Cord',q+[q[0]],.015,9)
    for side in (-1,1):
        for j in range(-2,3):
            b.rod('Wick',((w*.5-.031)*side,.044*j,.007),((w*.5+.011)*side,.061*j,h),.0068,7)
            b.rod('Wick',(.037*j,(d*.5-.031)*side,.007),(.052*j,(d*.5+.011)*side,h),.0068,7)
        for other in (-1,1):
            b.rod('Wick',((w*.5-.054)*side,(d*.5-.054)*other,.007),
               ((w*.5-.013)*side,(d*.5-.013)*other,h),.0071,7)

def basket(b,c):
    F,R=c.front,c.F
    # Front stays sit clear of the moving fork. The rear lip clears the controls.
    ox=F+.141
    z=2*R+.152
    h=.223
    c.origins['Basket']=(ox,0,z)
    c.origins['Carrier']=(ox,0,z)
    with b.section('Carrier'):
        for s in (-1,1):
            b.pipe('Alloy',[(F,.073*s,R),(F+.092,s*.092,z-.081),(ox,.096*s,z-.016)],.0088)
            b.pipe('Hub',[offset(c.C,y=.023*s),(F-.05,.046*s,z-.014),(ox+.128,.091*s,z-.014)],.0094)
            b.rod('Gunmetal',offset(c.C,.051,0,.02),(F-.033,.061*s,z-.016),.008)
        b.box('Hub',ox,0,z-.009,.281,.277,.018,.029)
    with b.section('Basket'),b.at(ox,0,z):
        wicker(b,h=h)
        for s in (-1,1):
            b.pipe('Saddle',[(.11,s*.116,-.017),(.136,s*.115,.034),(.148,s*.115,.122),(.154,s*.115,.168)],.012,8)
            with b.at(.162,.115*s,.15,ry=pi/2):b.turn('Rivet',0,0,[(0,.006),(.006,.006)],8)
        c.hooks['Basket floor']=(ox,0,z+.018)


def portbag(b,side,mat='Bags'):
    # Origin at centre of the top edge of the fastening back.
    s=side
    def shell(z,w,d,k,c):return [(x,y+s*c,z) for x,y in rect(w,d,k)]
    b.loft(mat,[shell(*p) for p in [(-.29,.222,.113,.019,.075),(-.276,.247,.141,.025,.075),
        (-.109,.288,.162,.025,.084),(-.04,.286,.153,.019,.078),(-.018,.271,.125,.018,.071)]])
    b.box('Edge',0,s*.029,-.036,.212,.048,.041,.009)
    b.loft('Canvas' if mat=='Bags' else 'Hide',[shell(*p) for p in [(-.093,.302,.164,.018,.091),
        (-.061,.307,.175,.022,.093),(-.02,.305,.158,.035,.084),(.002,.284,.118,.028,.074)]])
    seam=[(-.134,s*.164,-.074),(-.124,s*.178,-.082),(.122,s*.178,-.082),(.134,s*.164,-.074)]
    b.pipe('Twill',seam,.006,7)
    for dx in [-.078,.078]:
        pts=[(dx,s*-.017,-.047),(dx,s*-.018,-.009),(dx,s*.017,.002),(dx,s*.076,.005),
             (dx,s*.157,-.012),(dx,s*.18,-.053),(dx,s*.171,-.103),(dx,s*.164,-.162),(dx,s*.159,-.184)]
        b.pipe('Saddle',pts,.012,8)
        b.box('Buckle',dx,s*.171,-.127,.038,.014,.035,-.003)
        b.box('Edge',dx,s*.177,-.128,.022,.006,.017,.001)
        bolt(b,dx,s*.174,-.155,s,.0054,'Gold')
    b.box('Oat',0,s*.154,-.174,.077,.015,.032,-.004)
    b.box('Twill',0,s*.161,-.174,.063,.003,.019,.003)

def trunk(b,w=.48,d=.345,h=.323):
    b.box('Hide',0,0,h*.486,w,d,h*.971,-.025)
    b.box('Edge',0,0,h*.724,w+.008,d+.008,.016,.013)
    b.box('Canvas',0,0,h*.867,w+.016,d+.016,h*.269,-.013)
    for s in (-1,1):
        for i in (-1,1):
            b.box('Saddle',w*.33*i,s*(d/2+.004),h*.5,.037,.016,h,.003)
            b.box('Buckle',w*.33*i,s*(d/2+.011),h*.656,.052,.009,.052,.005)
            b.box('Saddle',w*.33*i,s*(d/2+.016),h*.656,.032,.005,.035,.003)
        b.box('Saddle',w*.33*s,0,h,.037,d+.02,.013,.004)
        b.box('Vanilla',s*(w/2),0,h*.39,.007,.157,.099,.001)
        b.rod('Edge',(-.065*s,0,h),(-.053*s,0,h+.04),.014,8)
    b.rod('Edge',(-.058,0,h+.04),(.058,0,h+.04),.014,8)

def rack(b,c):
    z=c.rackz; a=c.rack_a;d=c.rack_b
    r=(a+d)/2
    with b.section('Rack'):
        for s in (-1,1):
            h=s*.088
            A=(0,s*.072,c.R)
            bb=(a+.036,h,z-.017)
            up=(d-.029,h,z-.017)
            b.pipe('Hub',[bb,A,up],.0095,8)
            b.rod('Alloy',(d-.037,h,z-.013),offset(blend(c.B,c.S,.86),y=.015*s),.0088)
            # Outer rail accepts the bag hooks and a cargo strap.
            b.pipe('Gunmetal',[(a+.04,h,z-.021),(a+.058,s*.113,z-.007),(d-.051,s*.113,z-.007),(d-.032,h,z-.021)],.0095)
            if c.ext:
                b.pipe('Hub',[(a+.046,h,z-.017),(a+.064,s*.185,.321),(d-.034,s*.185,.321),up],.0115)
                b.box(c.paint,r,s*.188,.320,d-a-.119,.085,.024,.014)
        b.box('Steel',r,0,z-.019,d-a,.196,.025,.017)
        for j in range(3):
            b.box('Birch' if not c.thin else c.paint,r,(j-1)*.062,z-.005,d-a-.013,.058,.01,-.002)
        if c.s.load=='RACK':
            b.pipe('Chrome',[(d-.057,-.082,z-.006),(d-.065,-.061,z+.021),
                    (a+.103,-.052,z+.008),(a+.069,-.046,z+.008),(a+.049,-.025,z+.008),(a+.049,.025,z+.008),(a+.069,.046,z+.008),(a+.103,.052,z+.008),(d-.065,.061,z+.021),(d-.057,.082,z-.006)],.0065,7)
    if c.s.load in ('BAGS','PARCEL'):
        with b.section('Rear load'):
            if c.s.load=='BAGS':
                for s in (-1,1):
                    with b.at(r-.012,s*.123,z+.003):
                        portbag(b,s,'Saddle' if c.ext else 'Bags')
            else:
                with b.at(r-.031,0,z):
                    trunk(b)
                for s in (-1,1):
                    for i in (-1,1):
                        b.rod('Saddle',(r-.031+.158*i,.182*s,z+.009),(r-.031+.158*i,.085*s,z-.028),.012,8)

def deckbox(b,length=.516,w=.505,h=.356,lid=False):
    # Locator at bottom left in profile, along the center line.
    for i in range(5):
        b.box('Cut' if i%2 else 'Birch',length*.5,(i-2)*w/5,.012,length-.003,w/5-.002,.024,.002)
    for s in (-1,1):
        b.box('Oiled',.021 if s<0 else length-.021,0,.022,.022,w-.021,.011,.003)
        for i in (-1,1):
            x=.018 if i<0 else length-.018
            b.box('Oak',x,s*(w/2-.021),h/2,.037,.035,h,.004)
            b.box('Gunmetal',x,s*(w/2-.006),.047,.044,.014,.085,.002)
        for j in range(4):
            z=.026+(j+.5)*(h-.041)/4
            ht=(h-.041)/4-.004
            b.box('Birch' if j%2==0 else 'Grain',length/2,s*(w/2-.006),z,length-.006,.014,ht,.003)
            x=.007 if s<0 else length-.007
            if j<3:b.box('Cut',x,0,z,.014,w-.021,ht,.002)
            else:
                for i in (-1,1):b.box('Cut',x,i*(w+.119)/4,z,.014,(w-.166)/2,ht,.002)
                b.box('Cut',x,0,z-.022,.014,.157,ht*.31,.002)
            for xj in [.022,length-.022]:bolt(b,xj,w/2*s,z,s,.0064,'Silver')
        b.box('Oiled',length/2,s*(w/2-.005),h-.011,length+.012,.034,.024,-.004)
        b.box('Oiled',.006 if s<0 else length-.006,0,h-.011,.031,w-.032,.024,-.004)
        b.box('Cream',length*.536,s*(w*.5+.004),h*.504,length*.473,.012,.097,-.002)
        for k in (0,1):torus(b,'Seal',length*(.437+.185*k),s*(w*.5+.012),h*.497,.028,.0044,13,4)
        b.rod('Seal',(length*.437,s*(w*.5+.012),h*.497),(length*.62,s*(w*.5+.012),h*.497),.003,6)
    if lid:
        b.box('Well',length/2,0,h+.017,length+.032,w+.055,.041,-.008)
        for s in (-1,1):
            b.box('Station',length/2,s*(w*.5+.026),h+.017,length+.009,.009,.012,.002)
            b.box('Hide',length*.5,s*(w*.5+.028),h-.039,.047,.011,.099,-.002)
            b.box('Hide',length*.5,s*(w*.5+.014),h-.076,.044,.031,.028,-.002)
            bolt(b,length*.5,s*(w*.5+.032),h-.076,s,.0088,'Brass')

def cargo(b,c):
    x=c.deck_x;y=c.deck_end;z=c.deck_z
    with b.section('Cargo deck'):
        for j in range(4):
            u=x+.028+(y-x-.056)*j/3
            b.box('Gunmetal',u,0,z-.022,.048,.567,.038,.009)
        for j in range(7):
            b.box('Cut' if j%2 else 'Grain',(x+y)/2,(j-3)*.079,z-.009,y-x,.077,.018,-.002)
        for s in (-1,1):b.box(c.paint,(x+y)/2,s*.279,z-.019,y-x,.022,.037,-.006)
    if c.s.load!='FLAT':
        with b.section('Cargo box'),b.at(x+.018,0,z):
            deckbox(b,y-x-.059,.492,.355,c.s.load=='LIDS')
    c.hooks['Box floor']=((x+y)/2,0,z+(.024 if c.s.load!='FLAT' else 0))

def compose(s):
    c=Fit(s)
    b=Builder()
    for rear in [True,False]:
        with b.section('Rear wheel' if rear else 'Front wheel'):
            wheel(b,0. if rear else c.front,c,c.R if rear else c.F,c.tyre,c.spokes,rear,c.pin,c.thin)
        if s.fenders:mudguard(b,c,rear)
    frame(b,c)
    transmission(b,c)
    seat_unit(b,c)
    front_controls(b,c)
    if s.stand:stand(b,c)
    if s.load=='BASKET':basket(b,c)
    if s.load in ('BAGS','RACK','PARCEL'):rack(b,c)
    if c.cargo:cargo(b,c)
    b.hints['origins']=c.origins
    b.hints['mounts']=c.mounts()
    return b,c

def anchored(b,title):
    piv=b.hints.get('origins',{})
    meshes=b.pack(title)
    for name,m in meshes.items():
        q=Vector(piv.get(name,(0,0,0)))
        m.transform(Matrix.Translation(-q))
        m['wh_pivot']=list(q)
        m.update()
    return meshes
def put_layers(collection,root,title,meshes,generated=False):
    added=[]
    try:
        for name,m in meshes.items():
            ob=bpy.data.objects.new(title+' | '+name,m)
            added.append(ob)
            ob.parent=root
            ob['wh_layer']=name
            if generated:ob['wh_built']=1
            ob.location=m.get('wh_pivot',(0.,0.,0.))
            collection.objects.link(ob)
    except Exception:
        for ob in added:bpy.data.objects.remove(ob,do_unlink=True)
        raise
    return added
def cycle_tags(root,s):
    root['wh_spec']=s.serialized()
    root['wh_preset']=s.model
    root['wh_version']='1.0.0'
    root['wh_anchor']='Below rear axle | +X forward | metres'
    root['wh_tip']='Wheels and crankset rotate on local Y. Pedals are fixed to the crank phase.'
def create_cycle(s,collection,loc=(0,0,0),rot=0.):
    b,c=compose(s)
    title='WH · '+c.name
    m=anchored(b,title)
    root=bpy.data.objects.new(title,None)
    root.empty_display_type='CIRCLE'
    root.empty_display_size=.083
    root.location=loc
    root.rotation_euler.z=rot
    collection.objects.link(root)
    try:
        put_layers(collection,root,title,m,True)
        cycle_tags(root,s)
    except Exception:
        bpy.data.objects.remove(root,do_unlink=True)
        for mesh in m.values():
            if not mesh.users:bpy.data.meshes.remove(mesh)
        raise
    return root


# ----- Optional Blender sidebar -----
from bpy.props import EnumProperty, FloatProperty, BoolProperty, PointerProperty
OPTIONS={key:[(name,NAMES[name],NAMES[name],i) for i,name in enumerate(loads)]
         for key,loads in LOADS.items()}
def options(self,context):
    return OPTIONS.get(self.model,OPTIONS['BELL'])
def apply_settings(controls,s):
    controls.model=s.model
    for name,val in asdict(s).items():
        if name!='model':setattr(controls,name,val)
def choice_changed(self,context):
    s=Spec.preset(self.model)
    for name,val in asdict(s).items():
        if name!='model':setattr(self,name,val)
def settings(controls):
    return Spec(**{f.name:getattr(controls,f.name) for f in fields(Spec)}).checked()
def find_root(obj):
    while obj is not None:
        if obj.type=='EMPTY' and obj.get('wh_spec'):return obj
        obj=obj.parent
    return None
def selected_root(context):
    return find_root(context.view_layer.objects.active)
def focus(context,obj):
    for o in context.selected_objects:o.select_set(False)
    obj.select_set(True)
    context.view_layer.objects.active=obj
def can_edit(root):
    if not root or root.library or root.override_library or len(root.users_collection)!=1:
        return False
    parts=[o for o in root.children if o.get('wh_built')]
    if not parts or any(o.children or o.library or len(o.users_collection)!=1 or o.animation_data for o in parts):
        return False
    return True
def replace_cycle(root,s):
    if not can_edit(root):
        raise ValueError('Use a local cycle in one collection with no animated layers or nested parts')
    # Stage all meshes before unlinking a single original. User objects on the root are preserved.
    previous=[o for o in root.children if o.get('wh_built')]
    b,c=compose(s)
    m=anchored(b,c.name)
    try:
        added=put_layers(root.users_collection[0],root,root.name,m,True)
        cycle_tags(root,s)
    except Exception:
        for mesh in m.values():
            if not mesh.users:bpy.data.meshes.remove(mesh)
        raise
    for o in previous:
        mesh=o.data
        bpy.data.objects.remove(o,do_unlink=True)
        if mesh and not mesh.users:bpy.data.meshes.remove(mesh)
    root.name='WH · '+c.name
    for o in added:o.name=root.name+' | '+o['wh_layer']
    for key in ('wh_code','wh_id','wh_category','wh_label','wh_note','wh_origin'):
        if key in root:del root[key]
    return root

class WHOUSE_PG_design(bpy.types.PropertyGroup):
    model:EnumProperty(name='Frame preset',items=[(k,row[0],row[-1]) for k,row in MODELS.items()],
                       default='BELL',update=choice_changed)
    paint:EnumProperty(name='Enamel',items=[(k,title,'Frame and matching guards') for k,(title,rgb,trim) in PAINTS.items()],default='SUN')
    load:EnumProperty(name='Carrier',items=options,description='Only equipment that fits this frame is shown')
    reach:FloatProperty(name='Front reach',subtype='DISTANCE',unit='LENGTH',min=-.048,max=.08,step=.2,precision=3,
                        description='Change the wheelbase relative to this frame')
    rise:FloatProperty(name='Handlebar lift',subtype='DISTANCE',unit='LENGTH',min=-.05,max=.072,step=.2,precision=3,
                       description='Lift the bars relative to the frame, preserving stem clearance')
    post:FloatProperty(name='Seat lift',subtype='DISTANCE',unit='LENGTH',min=-.06,max=.067,step=.2,precision=3)
    rubber:FloatProperty(name='Wheel scale',min=.94,max=1.05,default=1.,step=.3,precision=3,
                         description='Resize both wheels and fit the guards, rack and fork')
    fenders:BoolProperty(name='Mudguards',default=True)
    stand:BoolProperty(name='Centre stand',default=True)
    bell:BoolProperty(name='Bell',default=True)
class WHOUSE_OT_reset(bpy.types.Operator):
    bl_idname='wheelhouse.reset'
    bl_label='Reset Frame Preset'
    bl_options={'UNDO'}
    def execute(self,context):
        p=context.window_manager.wheelhouse
        apply_settings(p,Spec.preset(p.model))
        return {'FINISHED'}
class WHOUSE_OT_load(bpy.types.Operator):
    bl_idname='wheelhouse.load'
    bl_label='Read Selected Cycle'
    bl_description='Copy settings from the active cycle into this panel'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT' and selected_root(context) is not None
    def execute(self,context):
        try:
            s=Spec.decode(selected_root(context)['wh_spec'])
            apply_settings(context.window_manager.wheelhouse,s)
        except (ValueError,TypeError,KeyError) as exc:
            self.report({'WARNING'},'Could not read this cycle. '+str(exc))
            return {'CANCELLED'}
        return {'FINISHED'}
class WHOUSE_OT_add(bpy.types.Operator):
    bl_idname='wheelhouse.add'
    bl_label='Wheelhouse | Add Cycle'
    bl_description='Build an independent cycle at the 3D cursor. Open the Wheelhouse sidebar to change the design'
    bl_options={'REGISTER','UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def execute(self,context):
        try:
            s=settings(context.window_manager.wheelhouse)
            group=context.collection
            layer=context.view_layer.active_layer_collection
            if group.library or group.hide_select or group.hide_viewport or not layer.visible_get():
                raise ValueError('Activate a visible, selectable local collection')
            root=create_cycle(s,group,context.scene.cursor.location.copy())
        except (ValueError,TypeError,RuntimeError,KeyError) as err:
            self.report({'WARNING'},str(err))
            return {'CANCELLED'}
        focus(context,root)
        return {'FINISHED'}
class WHOUSE_OT_refit(bpy.types.Operator):
    bl_idname='wheelhouse.refit'
    bl_label='Rebuild Selected Cycle'
    bl_description='Replace the generated meshes on the active root with the current design. This discards edits to those layers'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT' and can_edit(selected_root(context))
    def invoke(self,context,event):
        return context.window_manager.invoke_confirm(self,event,title='Replace generated parts?',message='Manual mesh edits on this cycle will be discarded.',confirm_text='Rebuild')
    def execute(self,context):
        try:
            root=replace_cycle(selected_root(context),settings(context.window_manager.wheelhouse))
        except (ValueError,TypeError,RuntimeError,KeyError) as exc:
            self.report({'WARNING'},str(exc))
            return {'CANCELLED'}
        focus(context,root)
        return {'FINISHED'}
class WHOUSE_PT_cycles(bpy.types.Panel):
    bl_idname='WHOUSE_PT_cycles'
    bl_label='Cycle Builder'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Wheelhouse'
    def draw(self,context):
        ui=self.layout
        if context.mode!='OBJECT':
            ui.label(text='Switch to Object Mode')
            return
        p=context.window_manager.wheelhouse
        root=selected_root(context)
        if root:
            ui.label(text='Active · '+root.name)
            ui.operator('wheelhouse.load',icon='EYEDROPPER')
        row=ui.row(align=True)
        row.prop(p,'model',text='')
        row.operator('wheelhouse.reset',text='',icon='FILE_REFRESH')
        ui.prop(p,'load')
        ui.prop(p,'paint')
        box=ui.column(align=True)
        for name in ('reach','rise','post','rubber'):box.prop(p,name,slider=True)
        row=ui.row(align=True)
        for name in ('fenders','stand','bell'):row.prop(p,name,toggle=True)
        try:
            f=Fit(settings(p))
            ui.label(text=f'Wheelbase {f.front:.3f} m')
        except (ValueError,TypeError):
            ui.label(text='Reset this preset to continue')
        ui.operator('wheelhouse.add',text='Add at Cursor',icon='ADD')
        if root:
            ui.operator('wheelhouse.refit',icon='FILE_REFRESH')
            if not can_edit(root):ui.label(text='Use a local, unanimated copy')
        ui.label(text='Anchor · below rear axle')
        ui.label(text='Forward · local +X')

CLASSES=(WHOUSE_PG_design,WHOUSE_OT_reset,WHOUSE_OT_load,WHOUSE_OT_add,WHOUSE_OT_refit,WHOUSE_PT_cycles)
def menu(self,context):self.layout.operator(WHOUSE_OT_add.bl_idname,text='Wheelhouse Cycle')
def register():
    for cls in CLASSES:bpy.utils.register_class(cls)
    bpy.types.WindowManager.wheelhouse=PointerProperty(type=WHOUSE_PG_design)
    bpy.types.VIEW3D_MT_mesh_add.append(menu)
def unregister():
    bpy.types.VIEW3D_MT_mesh_add.remove(menu)
    del bpy.types.WindowManager.wheelhouse
    for cls in reversed(CLASSES):bpy.utils.unregister_class(cls)
if __name__=='__main__':register()

