# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Bellwater. Modular fire and rescue vehicles in metres."""
bl_info = {
    'name': 'Bellwater | Fleet Builder', 'author': 'Pajama Miniatures',
    'version': (1, 0, 0), 'blender': (5, 0, 0), 'category': 'Add Mesh',
    'location': '3D View > Sidebar > Bellwater',
    'description': 'Assemble a scale vehicle and change its wheelbase, fittings and finish',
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
    name = 'BW | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('bw_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['bw_pigment'] = PALETTE[key]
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
            mesh['bw_layer']=name
            result[name]=mesh
        return result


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

def anchored(b,title):
    piv=b.hints.get('origins',{})
    meshes=b.pack(title)
    for name,m in meshes.items():
        q=Vector(piv.get(name,(0,0,0)))
        m.transform(Matrix.Translation(-q))
        m['bw_pivot']=list(q)
        m.update()
    return meshes
def put_layers(collection,root,title,meshes,generated=False):
    added=[]
    try:
        for name,m in meshes.items():
            ob=bpy.data.objects.new(title+' | '+name,m)
            added.append(ob)
            ob.parent=root
            ob['bw_layer']=name
            if generated:ob['bw_built']=1
            ob.location=m.get('bw_pivot',(0.,0.,0.))
            collection.objects.link(ob)
    except Exception:
        for ob in added:bpy.data.objects.remove(ob,do_unlink=True)
        raise
    return added
GLYPHS={
 'A':['005a90','2373'],'B':['000a7a996507','057597957490900000'],
 'C':['996a2a0802207091'],'D':['000a5a98026000'],'E':['9a0a000090','0575'],
 'F':['000a9a','0575'],'G':['996a2a08022070929555'],'H':['000a','909a','0595'],
 'I':['1a8a','4a40','1080'],'J':['1a9a92006010'],'K':['000a','029a','4590'],
 'L':['0a0090'],'M':['000a459a90'],'N':['000a909a'],'O':['207092982a2a080220'],
 'P':['000a7a98977505'],'Q':['207092987a2a080220','5490'],'R':['000a7a98977505','4590'],
 'S':['986a2a080725759392702001'],'T':['0a9a','4a40'],'U':['0a022070929a'],
 'V':['0a409a'],'W':['0a2075929a'],'X':['009a','0a90'],'Y':['0a459a','4540'],
 'Z':['0a9a0090'],'0':['207092987a2a080220'],'1':['174a40','1080'],
 '2':['082a7a9897090090'],'3':['092a7a98967545','759392702001'],
 '4':['709a0494'],'5':['9a1a16769492702001'],'6':['886a2a0802207092947606'],
 '7':['0a9a30'],'8':['257597987a2a08072503022070929375'],'9':['93707092987a2a08072595'],
 '-':['0585'],'.':['4041'],'/':['009a']
}
GLYPHS.update({'B':['000a7a98977505','7593927000'],'D':['000a6a98926000'],
               'O':['207092987a2a080220'],'J':['1a9a92702002'],'W':['0a2046809a'],
               '2':['082a7a98970090'],'9':['107092987a2a08072595']})

def letters(b,word,x,y,z,h,mat='Linen',width=.63,stroke=.062,gap=.30):
    advance=h*width*(.9+gap)
    for i,ch in enumerate(word):
        origin=x+(i-(len(word)-1)/2)*advance
        for line in GLYPHS.get(ch,()):
            points=[(origin+(int(a,16)*.1-.45)*h*width,y,z+(int(c,16)*.1-.5)*h)
                    for a,c in zip(line[::2],line[1::2])]
            for a,e in zip(points,points[1:]):
                delta=(Vector(e)-Vector(a)).normalized()*.52*stroke*h
                if delta.length:
                    b.rod(mat,Vector(a)-delta,Vector(e)+delta,h*stroke,6)


# Vehicle stationing: +X toward the windscreen, local Y along the axles.
PALETTE.update(Pane='9DD0CE',Clear='BFDCD3',GreenGlass='3F837C',Mirror='7EA4A3',
    Lamp='FFD697',Filament='FFB142',Signal='F77822',Tail='AD2423',Siren='EB3926',
    Ivory='FFEAC1',Charcoal='29373B',StripeGold='E4AE59',Braid='BFA772',
    Supply='DA9252',Tank='ACC7B9',Sage='477869',Walnut='714329',Hose='F4D595',
    Float='F78849',Rope='B5905C',Indigo='294858',SealRed='9E2E29',
    Badger='FCBF40',BlueInk='244358',Tin='BBC7BC',Gasket='363B3C',
    Foam='FBF3DB',RubberStep='3A4441',BlueLamp='4C9CBF',Deck='C48147',
    BrickRed='A33322',Coal='243338',Parchment='E8DBC4',Sand='DBAC76')
PAINTS={
    'VERMILION':('Vermilion','CA382A','Ivory'),
    'CANARY':('Marigold','EDAE35','BlueInk'),
    'FIR':('Pine','1F6760','Ivory'),
    'DENIM':('Regatta','33617B','Foam'),
    'BERRY':('Oxide','973032','Ivory'),
    'BONE':('Buttermilk','FFEAC4','SealRed'),
    'TEAL':('Sea glass','6AA398','Foam'),
    'MANGO':('Cinder','DF5927','Linen'),
}
PALETTE.update({'Enamel '+title:rgb for title,rgb,trim in PAINTS.values()})
PALETTE.update({'Stripe '+title:PALETTE[trim] for title,rgb,trim in PAINTS.values()})
def finish(key):
    return 'Enamel '+PAINTS[key][0],'Stripe '+PAINTS[key][0]
BODIES={
    'PUMP':'Hose engine','SKIFF':'Boat carrier','LADDER':'Ladder van',
    'TANK':'Water tender','UTILITY':'Supply bed','TRAY':'Open flatbed'
}
BASES={'SHORT':2.70,'MID':3.12,'LONG':3.54}
MODELS={
    'WATCH':('Day Watch','PUMP','MID','VERMILION',7,True,True),
    'SOUND':('South Sound','SKIFF','LONG','FIR',12,True,False),
    'ROOF':('Ridge Runner','LADDER','LONG','BERRY',4,True,True),
    'BROOK':('Mill Brook','TANK','MID','BONE',21,True,False),
    'PATH':('Footpath','UTILITY','SHORT','CANARY',3,False,True),
    'QUAY':('Quay Truck','TRAY','SHORT','DENIM',9,False,False)
}
@dataclass
class Spec:
    model:str='WATCH'
    body:str='PUMP'
    base:str='MID'
    paint:str='VERMILION'
    number:int=7
    beacon:bool=True
    bullbar:bool=True
    @classmethod
    def preset(cls,key):return cls(key,*MODELS[key][1:])
    @classmethod
    def decode(cls,data):return cls(**json.loads(data)).check()
    def serialized(self):return json.dumps(asdict(self.check()),sort_keys=True)
    def check(self):
        if self.model not in MODELS or self.body not in BODIES or self.base not in BASES or self.paint not in PAINTS:
            raise ValueError('Select a displayed vehicle, body, axle spacing and paint.')
        if type(self.number)!=int or not 1<=self.number<=99:raise ValueError('Unit number must be 1 to 99.')
        if type(self.beacon)!=bool or type(self.bullbar)!=bool:raise ValueError('Use the checkboxes for fittings.')
        return self

class Fit:
    def __init__(self,s):
        self.s=s.check()
        self.name=MODELS[s.model][0] if Spec.preset(s.model)==s else BODIES[s.body]+' '+str(s.number).zfill(2)
        self.paint,self.cream=finish(s.paint)
        self.code=str(s.number).zfill(2)
        self.wb=BASES[s.base]
        self.rear=-self.wb-1.015
        self.start=-1.156
        self.long=self.start-self.rear
        self.mid=(self.start+self.rear)*.5
        self.front=1.20209 if s.bullbar else 1.125
        # The enamel tail strips sit 6 mm proud of the bumper. The pump unit has a longer step.
        self.back=self.rear-(.161 if s.body=='PUMP' else .129)
        self.height=max(2.601 if s.beacon else 2.369,dict(PUMP=2.962423,SKIFF=2.4655,TANK=2.558,LADDER=2.785,UTILITY=2.18,TRAY=1.30)[s.body])
        self.length=self.front-self.back
        self.width=2.477

def corners(w,d,r,k=3):
    r=min(w*.48,d*.48,r)
    return [(x+(r*cos(pi/2*(j+i/k))),y+(r*sin(pi/2*(j+i/k))))
       for j,(x,y) in enumerate(((w*.5-r,d*.5-r),(-w*.5+r,d*.5-r),(-w*.5+r,-d*.5+r),(w*.5-r,-d*.5+r)))
       for i in range(k+1)]

def cast(b,m,x,y,z,w,d,h,r=.085,e=.012,k=3):
    a=min(e,.39*h,.4*r)
    b.loft(m,[[(x+p,y+q,z+t) for p,q in corners(w-u*2,d-u*2,r-u,k)] for t,u in (
        (-h/2,a),(-h/2+a,0),(h/2-a,0),(h/2,a))])
def headlamp(b,m,x,y,z,r=.113):
    with b.at(x,y,z,ry=pi/2):
        b.turn('Charcoal',0,0,[(-.04,r*1.18),(.009,r*1.22),(.022,r*1.2)],18)
        b.turn('Chrome',0,0,[(.019,r*1.12),(.044,r*1.12),(.051,r)],18)
        b.turn(m,0,0,[(.05,r*.934),(.063,r*.883),(.078,r*.592),(.083,r*.318)],18,True)
def stud(b,x,y,z,mat='Brass',r=.017,n=6):
    b.rod(mat,(x,y,z-.004),(x,y,z+.011),r,n,False)
def chip(b,x,y,z,w=.031,mat='Steel'):
    b.slab(mat,[(x-.5*w,y),(x-.29*w,y-.135*w),(x+.32*w,y-.17*w),(x+w*.56,y+.06*w),(x+.10*w,y+.088*w)],z-.001,z+.0006)
def anchor(b,layer,p=(0.,0.,0.)):
    b.hints.setdefault('origins',{})[layer]=p
    return b.section(layer)
def road_wheel(b,c):
    # The outer rings are sampled on both principal axes so that the two tread
    # landing bands meet the road at the same Z even on the coarse LOD.
    hoop(b,'Tread',0,0,[(.248,-.086),(.269,-.132),(.365,-.135),(.415,-.115),
        (.442,-.092),(.45,-.071),(.45,-.043),(.437,-.037),(.437,-.027),(.45,-.019),
        (.45,.019),(.437,.026),(.437,.037),(.45,.044),(.45,.080),(.432,.103),
        (.392,.119),(.253,.113)],32)
    # Looking from -Y.
    torus(b,'Trim',0,-.133,0,.339,.005,32,5)
    torus(b,'Gunmetal',0,-.134,0,.312,.004,32,5)
    side_turn(b,'Iron',0,0,[(-.096,.247),(.118,.258),(.177,.159)],22)
    hoop(b,c.cream,0,0,[(.168,-.101),(.19,-.133),(.220,-.138),(.24,-.155),(.263,-.147),(.265,-.11),(.251,-.092),(.17,-.09)],24)
    side_turn(b,c.paint,0,0,[(-.176,.105),(-.165,.144),(-.127,.186),(-.089,.189)],20)
    for i in range(6):
        a=i*pi/3
        p=radial(0,-.146,0,.154,a)
        axle(b,'Chrome',p[0],p[2],-.172,-.127,.018,6,False)
        x,y,z=radial(0,-.136,0,.203,a+pi/6)
        axle(b,'Gunmetal',x,z,-.14,-.12,.018,10)
    side_turn(b,'Chrome',0,0,[(-.208,.062),(-.202,.086),(-.169,.104)],18)
    axle(b,'Brass',0,0,-.214,-.206,.048,14)
    for i in range(16):
        a=(i+.3)*pi/8
        with b.at(0,0,0,ry=-a):
            b.box('Trim',.419,-.111,0,.018,.011,.026,.003)

def base_frame(b,c):
    p,q=c.paint,c.cream
    with b.section('Frame'):
        for side in (-1,1):
            b.block('Iron',c.rear,.98,side*.48-.066,side*.48+.066,.51,.782,-.017)
            b.block('Gunmetal',c.rear+.006,.974,side*.48-.072,side*.48+.072,.733,.781,-.009)
            for x in (0,-c.wb):
                b.box('Iron',x,side*.48,.48,.755,.149,.107,-.01)
                b.pipe('Steel',[(x-.54,side*.48,.61),(x-.31,side*.48,.511),
                    (x+.317,side*.48,.511),(x+.54,side*.48,.61)],.036,6)
            b.box('Steel',-(c.wb+.57)/2,side*.761,.71,c.wb-1.73,.423,.524,-.043)
            b.box(p,-(c.wb+.57)/2,side*.968,.719,c.wb-1.76,.043,.478,-.014)
            b.box('Chrome',-(c.wb+.57)/2,side*.992,.80,.173,.028,.043,-.007)
            b.box('Gunmetal',-(c.wb+.57)/2,side*.995,.792,.092,.036,.015)
            b.box('Pewter',-(c.wb+.57)/2,side*.916,.464,c.wb-1.72,.23,.044,-.013)
            b.box(p,c.rear+.215,side*.747,.726,.40,.465,.527,-.02)
            b.box('Rubber',-c.wb-.528,side*.817,.464,.05,.357,.427,.017)
        for x in (0,-c.wb):
            axle(b,'Gunmetal',x,.45,-.799,.799,.109,12)
            b.oval('Iron',x,0,.433,.208,.229,.178)
        for x in (-.841,-c.wb+.58,c.rear+.14):
            b.box('Gunmetal',x,0,.737,.107,1.717,.139,-.01)
        b.box('Steel',c.mid,0,.905,c.long-.012,1.316,.19,-.031)
        b.box('Gunmetal',c.mid,0,.986,c.long,2.005,.082,-.022)
        b.box('Pewter',c.mid,0,1.036,c.long,2.065,.07,-.016)
        b.box('Gunmetal',c.rear-.024,0,.61,.198,2.109,.192,-.031)
        b.box('Alloy',c.rear-.043,0,.707,.156,2.071,.025,-.008)
        for side in (-1,1):
            b.box('Iron',c.rear+.029,side*.764,.853,.085,.421,.152,-.02)
            for i,mat in enumerate(('Signal','Tail','Ivory')):
                b.box(mat,c.rear-.017,side*(.62+i*.138),.854,.039,.119,.102,-.009)
            for i in range(3):
                b.box('StripeGold',c.rear-.118,side*(.739+i*.089),.626,.022,.04,.121)
        with b.at(c.rear-.026,0,.863,-pi/2):
            b.box('Steel',0,.046,0,.472,.06,.114,-.007)
            b.box('Ink',0,0,0,.51,.044,.157,-.012)
            letters(b,'BW '+c.code,0,-.025,0,.084,'Ivory')
    for x,ax in [(0,'Front'),(-c.wb,'Rear')]:
        with b.section(ax+' wings'):
            for side in (-1,1):
                hoop(b,p,x,.45,[(.503,side*.586),(.503,side*1.016),(.512,side*1.048),
                    (.537,side*1.048),(.555,side*1.035),(.555,side*.586)],18,-.076,pi+.152,False)
                hoop(b,q,x,.45,[(.512,side*1.05),(.524,side*1.05),(.524,side*1.043),(.512,side*1.043)],18,-.068,pi+.136,False)
        for y,side in [(-.808,'Right'),(.808,'Left')]:
            with anchor(b,ax+' wheel '+side,(x,y,.45)):
                with b.at(x,y,.45,pi if y>0 else 0):road_wheel(b,c)

def badge(b,code,main,trim):
    axle(b,trim,0,0,-.012,.002,.158,24)
    axle(b,main,0,0,-.015,-.01,.144,24)
    letters(b,code,0,-.018,.007,.132,trim,.67,.074)
    b.pipe(trim,[(-.09,-.019,-.079),(-.049,-.019,-.093),(0,-.019,-.082),(.048,-.019,-.094),(.091,-.019,-.079)],.006,6)
    b.box('Brass',0,-.02,.108,.118,.014,.019,-.003)

def cab(b,c):
    p,q=c.paint,c.cream
    with b.section('Cab pressing'):
        cast(b,p,-.085,0,1.242,1.996,1.964,.484,.211,.033,5)
        cast(b,q,-.085,0,1.48,1.99,1.955,.089,.198,.016,5)
        cast(b,q,-.085,0,1.385,2.002,1.969,.025,.211,.005,5)
        b.box('Iron',-.086,0,.893,1.948,1.274,.226,-.023)
        cast(b,p,.741,0,.774,.353,1.91,.549,.153,.027,4)
        cast(b,p,-.824,0,.835,.508,1.922,.428,.127,.021)
        b.box('Iron',-.754,0,.65,.434,1.46,.137,-.017)
        # Shaped insets above the front wings.
        for side in (-1,1):
            for a in (-1,1):
                shape=[(a*.548,.45)]+[(.55*a*cos(i*pi/24),.45+.55*sin(i*pi/24)) for i in range(1,13)]+[(a*.58,1.016),(a*.58,.45)]
                b.profile(p,shape,side*.676,side*.951)
            b.box('Chrome',-.826,side*.91,.607,.55,.281,.066,-.012)
            for j in range(4):
                b.box('RubberStep',-.977+j*.102,side*.939,.641,.062,.178,.009,.008)
            for j in (-1,1):
                b.rod('Chrome',(-.836+.19*j,side*.877,.61),(-.836+.19*j,side*.88,.377),.026)
            b.box('Alloy',-.835,side*.939,.368,.501,.289,.052,-.01)
            for j in range(4):b.box('Rubber',-.977+j*.102,side*.969,.397,.062,.161,.009,.008)
            b.box('Iron',-.291,side*.977,1.193,1.134,.022,.366,-.008)
            b.box(p,-.291,side*.985,1.194,1.108,.029,.349,-.008)
            b.box('Black',-.679,side*1.004,1.304,.185,.022,.042,-.008)
            b.box('Chrome',-.666,side*1.015,1.313,.188,.031,.029,-.008)
            for z in (1.108,1.302):
                b.box('Bronze',.285,side*.99,z,.057,.031,.061,-.008)
                b.rod('Brass',(.29,side*1.008,z-.03),(.29,side*1.008,z+.03),.009)
            with b.at(-.264,side*1.0,1.194,pi if side>0 else 0):badge(b,c.code,p,q)
            for j in range(3):b.box('Steel',.462+j*.067,side*.98,1.215,.029,.022,.181,-.007)
            b.pipe('Chrome',[(-.929,side*.91,.836),(-.929,side*1.011,.854),(-.929,side*1.03,.9),(-.929,side*1.03,1.3),(-.929,side*1.01,1.357),(-.929,side*.947,1.366)],.016)
        # Front bumper, lower lamps, enamel grille, registration and tow eyes.
        cast(b,'Steel',.971,0,.557,.264,2.112,.2,.104,.026)
        cast(b,'Chrome',.984,0,.635,.246,2.115,.064,.103,.012)
        cast(b,'Charcoal',.929,0,1.01,.119,1.139,.59,.047,.019)
        for j in range(7):
            z=.775+j*.078
            b.box('Chrome',.989,0,z,.06,1.046-.082*(j==0),.034,-.009)
        for y in [-.45,0,.45]:b.box('Gunmetal',.983,y,1.011,.021,.024,.551,-.004)
        with b.at(.922,0,1.356,pi/2):
            b.box(p,0,0,0,1.038,.064,.149,-.017)
            letters(b,'BELLWATER',0,-.034,0,.082,q,.778,.065,.49)
        with b.at(1.098,0,.568,pi/2):
            b.box('Ink',0,0,0,.51,.019,.132,-.004)
            letters(b,'BW '+c.code,0,-.013,0,.078,'Ivory')
        for side in (-1,1):
            y=.73*side
            headlamp(b,'Lens',.913,y,.933,.117)
            headlamp(b,'Signal',.904,y,1.188,.057)
            b.box('Gunmetal',1.1,.89*side,.57,.05,.157,.134,-.014)
            with b.at(1.058,.41*side,.475,ry=pi/2):
                b.band('Brass',0,0,0,.069,.018,12,6)
            b.box('Steel',1.039,side*.414,.464,.084,.124,.091,-.014)
        for y,z in ((-.50,.667),(.77,.667),(.70,.667)):
            chip(b,1.037,y,z,.039)
    if c.s.bullbar:
        with b.section('Brush guard'):
            for side in (-1,1):
                b.pipe('Iron',[(1.034,side*.56,.61),(1.126,side*.56,.668),(1.164,side*.56,.767),(1.144,side*.56,1.087),(1.104,side*.56,1.121)],.039,10)
            b.pipe('Gunmetal',[(1.033,-.933,.737),(1.133,-.868,.761),(1.145,-.784,.766),(1.145,.784,.766),(1.133,.868,.761),(1.033,.933,.737)],.025)
            b.rod('Chrome',(1.119,-.579,1.107),(1.119,.579,1.107),.024)
    # The openings run all the way through the cab. No dark window decals.
    with b.section('Cab framing'):
        for side in (-1,1):
            b.box(q,-.988,side*.855,1.86,.165,.204,.75,.064)
            b.beam(q,(.773,side*.822,1.478),(.666,side*.814,2.241),.22,.207,.065)
            b.box(q,.286,side*.935,1.86,.069,.081,.756,-.012)
            b.box(q,-.806,side*.931,1.86,.072,.077,.76,-.012)
            for z in (1.531,2.201):
                b.box('Gasket',-.09,side*.933,z,1.697,.043,.042,-.008)
            b.box('Gasket',-.757,side*.937,1.861,.026,.036,.647,-.005)
            b.box('Gasket',-.478,side*.937,1.861,.032,.036,.647,-.005)
            for z in (1.539,2.191):
                b.box('Gasket',(.843 if z<2 else .75),side*.352,z,.052,.774,.047,-.008)
            b.box('Gasket',-1.027,side*.433,1.86,.042,.027,.744,-.005)
            for z in (1.62,2.11):
                b.box('Gasket',-1.028,side*.256,z,.042,.359,.042,-.006)
            b.box(q,-1.016,side*.696,1.864,.113,.508,.754,-.009)
            b.pipe('Gunmetal',[(.61,side*.844,1.663),(.639,side*1.116,1.706),(.651,side*1.149,1.74),(.65,side*1.149,1.954)],.018)
            b.rod('Iron',(.628,side*.858,1.84),(.655,side*1.147,1.74),.014)
            b.box('Iron',.672,side*1.157,1.879,.072,.163,.253,-.02)
            b.box('Mirror',.634,side*1.157,1.879,.012,.133,.222,-.004)
            # Twin wipers against the windscreen.
            a=(.875,side*.571,1.529)
            k=(.851,side*.357,1.693)
            b.rod('Iron',(.83,side*.571,1.529),a,.029,10)
            b.rod('Gunmetal',a,k,.012)
            b.rod('Rubber',(.859,side*.606,1.631),(.839,side*.115,1.755),.012,6)
        b.beam(q,(.844,0,1.478),(.739,0,2.247),.079,.071,-.009)
        b.box(q,-1.022,0,1.865,.104,.16,.73,-.008)
        for z in (1.557,2.173):b.box(q,-1.017,0,z,.104,1.011,.121,-.009)
        cast(b,q,-.135,0,2.223,2.079,2.024,.086,.24,.017,5)
        cast(b,p,-.135,0,2.231,2.087,2.037,.031,.24,.008,5)
        b.loft(q,[[(x-.139,y,z) for x,y in corners(w,d,r,4)] for z,w,d,r in [
            (2.247,1.957,1.967,.212),(2.306,1.904,1.915,.242),(2.347,1.793,1.796,.251),(2.369,1.569,1.585,.26)]])
    with b.section('Cab glass'):
        with b.at(.794,0,1.865,ry=-.145):
            b.box('Pane',0,0,0,.015,1.532,.707)
        for side in (-1,1):
            b.profile('Pane',[(-.931,1.514),(.778,1.514),(.68,2.206),(-.931,2.206)],side*.923,side*.936)
            b.box('Pane',-1.017,side*.255,1.865,.015,.396,.518)
    with b.section('Crew seats'):
        b.box('Ink',.559,0,1.563,.429,1.692,.13,-.021)
        for y in (-.499,.499):
            b.box('Saddle',-.633,y,1.702,.19,.571,.437,-.041)
            b.box('Hide',-.722,y,1.759,.154,.531,.477,-.041)
            for j in range(3):
                b.box('Oak',-.533,y+(j-1)*.12,1.736,.017,.018,.329,-.005)
            for d in (-1,1):b.rod('Chrome',(-.715,y+.131*d,1.887),(-.715,y+.131*d,2.057),.016)
            b.box('Saddle',-.703,y,2.048,.125,.393,.141,-.03)
        b.rod('Iron',(.463,.469,1.536),(.213,.469,1.726),.025)
        with b.at(.215,.469,1.726,ry=-.706):
            b.band('Rubber',0,0,0,.202,.015,22,6)
            for u,v in ring(3):b.rod('Steel',(0,0,0),(.2*u,.2*v,0),.013)
            b.turn('Iron',0,0,[(-.026,.054),(.026,.054)])
        b.box('Pewter',.636,-.398,1.633,.166,.372,.037,-.009)
        b.box('Oat',.636,-.392,1.655,.144,.331,.013,-.004)
    if c.s.beacon:
        with b.section('Warning lights'):
            for side in (-1,1):
                x=.236
                y=side*.58
                b.turn('Gunmetal',x,y,[(2.307,.125),(2.373,.119),(2.387,.118)],16)
                b.turn('Chrome',x,y,[(2.374,.121),(2.406,.137),(2.426,.129)],18)
                b.turn('Siren',x,y,[(2.424,.116),(2.555,.112),(2.586,.086),(2.601,.046)],18,True)
                b.band('Blush',x,y,2.458,.116,.006,18,4)
                b.box('Signal',.789,side*.613,2.254,.074,.164,.037,-.009)
            with b.at(.316,0,2.436,ry=pi/2):
                b.turn('Chrome',0,0,[(-.159,.05),(.018,.066),(.157,.101),(.172,.099)],14)
                b.turn('Iron',0,0,[(.171,.089),(.177,.089)],14)
                stud(b,0,0,.179,'Pewter',.032,10)
            b.box('Gunmetal',.347,0,2.374,.139,.084,.113,-.018)

# Interchangeable equipment. Optional slots use the same hard points as the stock parts.
def ladder(b,length=2.25,wide=.452,mat='Fruitwood',tipped='Brass',height=.078):
    for s in (-1,1):
        b.box(mat,0,s*wide/2,height*.5,length-.014,.057,height,-.009)
        for a in (-1,1):
            b.box(tipped,a*(length/2-.058),s*wide/2,height*.5,.116,.066,height+.004,-.007)
            stud(b,a*(length/2-.053),s*wide/2,height+.003,'Steel',.008)
    n=round((length-.35)/.268)+1
    for i in range(n):
        x=(length-.357)*(i/(n-1)-.5)
        axle(b,'Birch' if mat!='Chrome' else 'Alloy',x,height*.52,-.5*wide,.5*wide,.021,10)
        for side in (-1,1):
            stud(b,x,side*wide*.5,height-.001,'Brass',.008,8)

def meter(b,x,y,z,r,needle=.6):
    axle(b,'Chrome',x,z,y-.029,y+.006,r,20)
    axle(b,'Ink',x,z,y-.034,y-.015,r*.883,20)
    axle(b,'Foam',x,z,y-.035,y-.033,r*.792,20)
    for i in range(7):
        a=-.46+i*.638
        b.rod('Ink' if i else 'Cherry',radial(x,y-.0354,z,r*.55,a),radial(x,y-.0354,z,r*.72,a),.023*r,5)
    b.rod('Cherry',(x,y-.037,z),radial(x,y-.037,z,r*.593,needle),.034*r,6)
    axle(b,'Steel',x,z,y-.041,y-.033,.109*r,8)

def valve(b,x,y,z,r=.081,mat='SealRed'):
    axle(b,'Brass',x,z,y-.057,y+.005,r*.352)
    axle(b,'Iron',x,z,y-.104,y-.05,r*.178)
    torus(b,mat,x,y-.096,z,r,.156*r,14,6)
    for u,v in ring(4):
        b.rod(mat,(x,y-.096,z),(x+u*r,y-.096,z+v*r),r*.09,6)
    axle(b,'Brass',x,z,y-.121,y-.097,r*.197,6)

def inlet(b,x,y,z,r=.093,colour='Brass'):
    side_turn(b,'Iron',x,z,[(y-.089,r*.894),(y-.051,r*.945),(y-.03,r*1.138),(y+.015,r*1.17)])
    side_turn(b,colour,x,z,[(y-.123,r*.963),(y-.115,r*1.065),(y-.076,r*1.068),(y-.064,r*.978)],16)
    for s in (-1,1):
        b.box(colour,x+s*r,y-.098,z,r*.342,.047,.048,-.007)
    axle(b,'Gunmetal',x,z,y-.134,y-.119,r*.813,16)
    b.box(colour,x,y-.14,z,r*1.137,.022,r*.343,-.004)

def panel(b,q='Iron',full=True):
    b.box('Iron',0,0,.488,1.039,.143,.976,-.028)
    b.box(q,0,-.068,.484,1.013,.034,.929,-.01)
    for x,r,z,t in [(-.29,.117,.754,.75),(0,.133,.77,1.41),(.29,.117,.752,2.52)]:
        meter(b,x,-.082,z,r,t)
    for x in (-.31,0,.31):
        inlet(b,x,-.079,.226)
        valve(b,x,-.08,.485,.08,'Petrol' if x==.31 else 'Siren')
    for x in [-.483,.483]:
        for z in [.066,.9]:bolt(b,x,-.085,z,-1,.013)
    if full:
        b.box('Ink',0,-.083,.064,.405,.016,.066,-.005)
        letters(b,'PUMP',0,-.092,.063,.041,'Ivory')
    for x in [-.306,0,.308]:
        for j in [-1,1]:axle(b,'Badger' if j==1 else 'Petrol',x+.116*j,.623,-.091,-.081,.019,10)

def drum(b,p='Poppy',q='Ivory',hose='Hose',reverse=False):
    # A low cradle with two bearings and a handwheel, axle on Y at 0.38.
    b.box('Gunmetal',0,0,.043,.741,.757,.086,-.011)
    axle(b,'Iron',0,.38,-.393,.393,.047)
    axle(b,'Root',0,.38,-.26,.26,.23,24)
    for j in range(9):
        torus(b,hose,0,(j-4)*.055,.38,.251,.0272,24,7)
    for side in (-1,1):
        y=.266*side
        axle(b,p,0,.38,y-.015,y+.015,.317,26)
        torus(b,q,0,y+side*.011,.38,.287,.01,26)
        side_turn(b,'Brass',0,.38,[(side*.276,.113),(side*.312,.092),(side*.327,.06)])
        for d in [-1,1]:
            b.beam('Steel',(d*.263,.341*side,.063),(0,.341*side,.386),.046,.067,-.004)
        axle(b,'Steel',0,.38,side*.327,side*.375,.083,12)
        axle(b,'Brass',0,.38,side*.369,side*.416,.044,8)
    s=1 if reverse else -1
    b.beam('Brass',(0,s*.399,.382),(-.147,s*.399,.288),.024,.037,-.004)
    axle(b,'Oak',-.147,.288,s*.386,s*.51,.021,9)
    axle(b,'Brass',-.147,.288,s*.495,s*.525,.024,9)
    b.box('Alloy',.329,0,.174,.048,.68,.248,-.009)
    b.box('Hose',.357,.217,.169,.025,.067,.216,-.008)
    axle(b,'Steel',.368,.232,.194,.242,.02)

def crate_box(b,p='Petrol',q='Gunmetal'):
    cast(b,p,0,0,.161,.703,.486,.322,.044,.017)
    cast(b,q,0,0,.292,.707,.492,.036,.044,.008)
    cast(b,p,0,0,.343,.717,.502,.081,.041,.011)
    for x in (-.233,.233):
        b.box('Brass',x,-.247,.28,.057,.028,.1,-.005)
        b.box('Gunmetal',x,-.264,.256,.037,.014,.039,-.004)
        b.box('Steel',x,.244,.288,.094,.027,.042,-.004)
    for s in (-1,1):
        b.pipe('Steel',[(.333*s,-.074,.238),(.38*s,-.074,.217),(.38*s,.074,.217),(.333*s,.074,.238)],.012,7)
        b.box(q,0,.135*s,.389,.461,.025,.021,-.004)
    b.box('Oat',-.08,-.244,.158,.196,.014,.068,-.003)
    for i in range(4):
        b.box('Gunmetal',-.143+i*.032,-.251,.158,.012,.005,.036)
def ringfloat(b,outer=.298):
    r=outer/1.24
    b.band('Float',0,0,.24*r,r,.24*r,28,9)
    for a in (0,pi/2,pi,3*pi/2):
        with b.at(0,0,.24*r,rx=pi/2):
            hoop(b,'Foam',0,0,[(r+.253*r*x,.253*r*y) for x,y in ring(9)],4,a-.20,.4)
    b.band('Rope',0,0,.238*r,r*1.303,r*.034,28,6)
    for u,v in ring(8):
        b.rod('Rope',(r*1.19*u,r*1.19*v,.238*r),(r*1.306*u,r*1.306*v,.238*r),.039*r,6)

def folded(b,size=.861,m='Hose'):
    for j in range(5):
        cast(b,m if j in (0,2,3) else 'Braid',0,.014*(j%2),.034+j*.058,size-.023*(j%3),.214,.061,.036,.015)
    for s in [-1,1]:
        x=.31*size*s
        b.box('Hide',x,0,.152,.043,.25,.304,-.009)
        b.box('Brass',x,-.126,.184,.055,.013,.064,-.004)
        b.box('Saddle',x,-.134,.186,.035,.008,.046,-.003)
    with b.at(0,-.115,.138,ry=pi/2):
        b.turn('Brass',0,0,[(-.09,.043),(-.081,.056),(-.043,.046),(.041,.042),(.057,.055),(.091,.055)],12)
        b.band('Steel',0,0,.048,.048,.011,12,5)
def shutter(b,span,height,x,y,z,mat='Alloy'):
    b.box('Gunmetal',x,y,z,span,.042,height,-.012)
    b.box(mat,x,y-.021,z,span-.069,.028,height-.068,-.009)
    for i in range(1,round(height/.112)):
        b.box('Pewter',x,y-.036,z+(i/round(height/.112)-.5)*(height-.068),span-.071,.011,.018,-.003)
    b.box('Steel',x,y-.049,z-.5*height+.093,span-.09,.03,.071,-.008)
    b.box('Ink',x,y-.067,z-.5*height+.093,.252,.032,.048,-.01)
    b.box('Chrome',x,y-.078,z-.5*height+.104,.174,.031,.023,-.005)
def tail_board(b,c,w=.466):
    for s in (-1,1):
        b.box('Steel',c.rear-.052,s*.853,1.07,.129,.058,.047,-.011)
        b.box('Brass',c.rear-.073,s*.853,1.097,.059,.038,.03,-.008)
    b.box(c.paint,c.rear+.034,0,1.06+w/2,.073,1.98,w,-.015)
    with b.at(c.rear-.004,0,1.06+w/2,-pi/2):
        for i in range(7):
            x=(i-3)*.212
            for s in [-1,1]:
                b.beam(c.cream,(x+s*.094,-.003,-.054),(x,-.003,.058),.038,.01,-.002)
def woodbed(b,c):
    for i in range(9):
        y=(i-4)*.217
        b.box(('Birch','Deck','Cut','Deck','Birch')[i%5],c.mid,y,1.089,c.long-.024,.214,.044,-.006)
        for x in [c.start-.091,c.rear+.091]:stud(b,x,y,1.107,'Steel',.009,8)
    for s in [-1,1]:
        b.box('Chrome',c.mid,s*.985,1.099,c.long,.035,.071,-.009)
def deck_slats(b,c,height=.55):
    for s in (-1,1):
        for a in (c.rear+.11,c.mid,c.start-.124):
            b.box('Steel',a,s*.962,1.057+height*.5,.083,.065,height+.014,-.009)
            for z in (1.187,1.033+height):bolt(b,a,s*.993,z,s,.014)
        for j in range(3):
            b.box('Fruitwood' if j==0 else 'Cut',c.mid,s*.907,1.152+height*j/3,c.long-.119,.053,height*.26,-.007)
    b.box(c.paint,c.start-.046,0,1.05+height*.5,.083,1.93,height,-.009)
    tail_board(b,c,height)

TENDER_STATIONS=[(-1.085,.435,.035),(-.806,.554,.009),(-.337,.608,0),
              (.148,.608,0),(.518,.531,.018),(.829,.357,.065),(1.048,.085,.114)]
def chock(b,x,z,deck,width):
    """Build a timber saddle to the local rise of the hull, with relieved side runners."""
    rows=[]
    p=x-width/2
    q=x+width/2
    for u in [p]+[u for u,w,h in TENDER_STATIONS if p<u<q]+[q]:
        for (a,wa,ha),(e,we,he) in zip(TENDER_STATIONS[:-1],TENDER_STATIONS[1:]):
            if a<=u<=e:
                f=(u-a)/(e-a)
                w=wa+f*(we-wa)
                keel=z+ha+f*(he-ha)
                break
        side=[(.518*w,keel+.00008),(.542*w,keel-.003),(.744*w,keel+.081),(.819*w,keel+.149),
              (.893*w,keel+.133),(.811*w,keel+.044),(.637*w,deck-.004)]
        contour=side+[(-v,t) for v,t in reversed(side)]
        rows.append([(u,v,t) for v,t in contour])
    b.loft('Bark',rows)
    for sign in (-1,1):
        stud(b,x,sign*.523,deck-.004,'Brass',.012)

def tender(b,p='SealRed',q='Ivory'):
    # The shell returns over the sheer and through the whole cockpit.
    # Two annular frames close the transom and bow without filling the hull.
    stations=TENDER_STATIONS
    rows=[]
    for x,w,h in stations:
        def yz(w,h,inside):
            t=.033 if inside else 0
            return [(s*(w*k-t),h+z+(0 if z>.428 else t)) for s,items in [(1,((1,.467),(.954,.306),(.727,.084),(.528,0))),(-1,((.528,0),(.727,.084),(.954,.306),(1,.467)))] for k,z in items]
        seq=yz(w,h,False)+list(reversed(yz(w,h,True)))
        rows.append([(x,y,z) for y,z in seq])
    b.loft(p,rows)
    # Coamings and the inboard sole.
    for s in [-1,1]:
        b.pipe(q,[(x,s*(w-.018),h+.466) for x,w,h in stations],.026,8)
        b.pipe('Oat',[(x,s*(w*.99),h+.393) for x,w,h in stations],.014,7)
    # Recess the wooden transom 9 mm behind the painted hull rim.
    # A flush cap on this cross-section can cause a dark double surface.
    with b.at(-1.083,0,.032,pi/2):
        b.profile('Cut',[(-.219,.005),(.219,.005),(.309,.089),(.423,.291),(.43,.472),(-.43,.472),(-.423,.291),(-.309,.089)],-.034,-.007)
    with b.at(1.046,0,.114,pi/2):
        b.profile(p,[(-.044,0),(.044,0),(.089,.46),(-.089,.46)],-.037,.02)
    for j in range(5):
        b.box('Birch' if j in (1,3) else 'Deck',-.106,(j-2)*.111,.07,1.746,.109,.037,-.005)
    for x,w,z in [(-.695,1.026,.303),(.153,1.112,.292),(.717,.728,.341)]:
        b.box('Cut',x,0,z,.237,w,.056,-.007)
        for y in (-w*.42,w*.42):
            stud(b,x,y,z+.024)
        b.box('Oiled',x,0,.18,.067,.348,z-.06,-.006)
    for s in (-1,1):
        y=.216*s
        with b.at(-.057,y,.421,s*.061):
            b.rod('Ash',(-.88,0,0),(.628,0,0),.018,9)
            b.slab('Deck',[(.495,-.02),(.636,-.071),(.896,-.054),(.896,.054),(.636,.071),(.495,.02)],-.017,.017)
            b.rod('Hide',(-.88,0,0),(-.689,0,0),.024,9)
            b.rod('Brass',(.365,0,0),(.42,0,0),.023)
    for y in (-.26,.26):
        b.box('Saddle',.153,y,.368,.112,.095,.101,-.009)
    b.box('Brass',1.04,0,.58,.105,.075,.049,-.013)
    b.box('Brass',-1.102,0,.489,.075,.33,.068,-.011)
    b.box('BlueInk',-1.143,0,.349,.072,.119,.384,-.02)
    cast(b,'Gunmetal',-1.141,0,.582,.186,.325,.177,.071,.015)
    b.box('Signal',-1.229,0,.582,.025,.171,.057,-.006)
def boat_load(b,c):
    with b.section('Boat cradle'):
        woodbed(b,c)
        for s in (-1,1):
            for x in [c.mid-.57,c.mid+.57]:
                for j in (-1,1):
                    b.beam('Steel',(x+j*.006,s*.814+j*.135,1.104),(x+j*.006,s*.694,1.727),.046,.074,-.005)
            b.box('Oiled',c.mid,s*.831,1.161,2.004,.098,.114,-.009)
            b.box('Chrome',c.mid,s*.695,1.724,1.733,.066,.071,-.009)
        for x in [c.mid-.57,c.mid+.57]:
            b.box('Steel',x,0,1.72,.096,1.649,.093,-.008)
            with b.at(c.mid,0,0):
                chock(b,x-c.mid,1.795,1.7665,.076)
        for x in (c.rear+.411,c.start-.468):
            with b.at(x,0,1.109):crate_box(b,'Oat','Steel')
        for y in (-.398,.398):
            with b.at(c.mid,y,1.11,pi/2):ringfloat(b)
    with anchor(b,'Rescue dinghy',(c.mid,0,1.795)):
        with b.at(c.mid,0,1.795):tender(b,'Float','Foam')
    with b.section('Retention bands'):
        for idx,x in enumerate((c.mid-.337,c.mid+.148)):
            # Each tie tracks a real cross-section of the boat.
            for s in (-1,1):
                b.pipe('Braid',[(x,s*.692,1.699),(x,s*.69,1.783),(x,s*.636,2.24),(x,s*.608,2.285),(x,s*.547,2.299),(x,s*.031,2.301),(x,0,2.301)],.014,7)
                b.box('Brass',x,s*.665,2.043,.049,.042,.065,-.007)
def ladder_body(b,c):
    p,q=c.paint,c.cream
    with b.section('Equipment case'):
        cast(b,p,c.mid,0,1.758,c.long-.035,1.992,1.394,.091,.019)
        cast(b,q,c.mid,0,2.302,c.long-.02,2.011,.052,.099,.012)
        cast(b,q,c.mid,0,2.457,c.long-.009,2.032,.08,.087,.011)
        for s in (-1,1):
            with b.at(c.mid,s*.999,1.709,pi if s==1 else 0):
                span=(c.long-.29)/3
                for j in (-1,0,1):
                    shutter(b,span-.04,1.016,j*span,0,0)
                b.box(p,0,-.002,.627,1.488,.03,.144,-.008)
                letters(b,'RESCUE '+c.code,0,-.019,.628,.087,q,.78,.07,.451)
        with b.at(c.rear+.018,0,1.754,-pi/2):
            shutter(b,1.69,1.093,0,-.013,0)
            b.box('Signal',0,-.006,.626,.297,.04,.052,-.008)
    with b.section('Rail bed'):
        for x in [c.start-.33,c.rear+.34]:
            b.box('Gunmetal',x,0,2.528,.123,1.757,.074,-.009)
            for y in (-.746,-.16,.17,.766):b.box('Brass',x,y,2.59,.082,.068,.175,-.009)
    with anchor(b,'Roof ladders',(c.mid,0,2.561)):
        for side in (-1,1):
            for j in range(2):
                with b.at(c.mid,side*.464,2.56+.08*j):ladder(b,c.long-.086-.18*j,.471,'Fruitwood' if not j else 'Birch')
        for x in [c.start-.33,c.rear+.34]:
            b.box('Steel',x,0,2.752,.063,1.64,.057,-.009)
            for s in [-1,1]:
                b.box('Brass',x,.819*s,2.646,.069,.049,.266,-.005)
                stud(b,x,.821*s,2.774,'Brass')
def pump_body(b,c):
    p,q=c.paint,c.cream
    x=c.start-.697
    with b.section('Tank and lockers'):
        cast(b,p,c.mid,0,1.621,c.long-.026,1.692,1.121,.07,.018)
        # Cabinet doors and raised shoulders around recessed panels.
        for side in (-1,1):
            bx=c.rear+(c.long-1.267)/2
            cast(b,p,bx,side*.858,1.618,c.long-1.307,.271,1.129,.065,.017)
            cast(b,p,c.start-.087,side*.843,1.61,.133,.268,1.108,.04,.013)
            with b.at(bx,side*.984,1.626,pi if side>0 else 0):
                shutter(b,c.long-1.51,.90,0,-.027,0,'Pewter')
                b.box('Brass',0,-.005,.498,c.long-1.509,.022,.028,-.004)
            b.box('Steel',x,side*.908,1.094,1.222,.24,.061,-.009)
        cast(b,q,c.mid,0,2.202,c.long-.004,2.024,.093,.071,.013)
        cast(b,p,c.mid,0,2.248,c.long-.044,1.953,.049,.063,.008)
        with b.at(c.rear+.018,0,1.593,-pi/2):
            b.box('Ink',0,0,0,1.594,.058,.838,-.018)
            for i in range(3):
                z=.289*(i-1)
                b.box('Saddle',0,-.095,z-.125,1.49,.168,.04,-.008)
                for j in range(4):
                    b.box('Braid' if j%2 else 'Hose',0,-.065,z-.091+j*.054,1.391-.027*((j+i)%3),.117,.051,-.012)
                for s in (-1,1):
                    b.box('Brass',s*.446,-.134,z,.052,.034,.25,-.005)
            for x1 in (-.88,.88):b.box('Siren',x1,-.017,.418,.088,.075,.16,-.014)
    for side in (-1,1):
        with anchor(b,'Pump desk '+('right' if side<0 else 'left'),(x,.91*side,1.137)):
            with b.at(x,.91*side,1.137,pi if side>0 else 0):panel(b,'Steel')
    with anchor(b,'High reel',(c.rear+.567,-.388,2.266)):
        with b.at(c.rear+.567,-.388,2.266):drum(b,p,q)
    with b.section('Roof load'):
        for x0 in [c.start-.27,c.rear+.29]:
            b.box('Gunmetal',x0,.383,2.307,.098,.986,.08,-.009)
            for s in (-1,1):b.box('Steel',x0,.457+s*.29,2.382,.061,.058,.189,-.007)
            b.box('Brass',x0,.457,2.467,.051,.607,.036,-.007)
        with b.at(c.mid,.455,2.343):ladder(b,c.long-.195)
        with b.at(c.start-.603,-.503,2.27):crate_box(b,'Ivory','Badger')
        for s in [-1,1]:
            b.pipe('Chrome',[(c.rear+.125,s*.932,2.245),(c.rear+.125,s*.932,2.446),(c.rear+.216,s*.932,2.49),
                        (c.start-.195,s*.932,2.49),(c.start-.123,s*.932,2.429),(c.start-.123,s*.932,2.246)],.02)
            b.rod('Steel',(c.mid,s*.932,2.247),(c.mid,s*.932,2.49),.019)

def tank_body(b,c):
    p,q=c.paint,c.cream
    with b.section('Saddle rails'):
        for y in [-.615,.615]:
            b.box('Steel',c.mid,y,1.135,c.long-.31,.207,.154,-.021)
            b.box(p,c.mid,y,1.271,c.long-.45,.161,.179,-.013)
        for x in [c.mid-.278*c.long,c.mid+.278*c.long]:
            b.box('Saddle',x,0,1.129,.149,1.79,.122,-.018)
    with anchor(b,'Water tank',(c.mid,0,1.16)):
        r=(c.long-.077)*.5
        with b.at(c.mid,0,1.806,ry=pi/2):
            def ovalring(x,sz):return [(.665*u*sz,.909*v*sz,x) for u,v in ring(32)]
            b.loft(p,[ovalring(x,t) for x,t in [(-r,.713),(-r+.042,.854),(-r+.107,.967),(-r+.213,1),(r-.213,1),(r-.107,.967),(r-.042,.854),(r,.713)]],True)
            for x in [-.56*r,.56*r]:
                b.loft('Steel',[ovalring(x-.047,1.003),ovalring(x-.036,1.02),ovalring(x+.036,1.02),ovalring(x+.047,1.003)])
                b.loft('Brass',[ovalring(x-.012,1.021),ovalring(x+.012,1.021)])
        b.turn('Steel',c.mid,0,[(2.416,.313),(2.502,.31)],24)
        b.turn(q,c.mid,0,[(2.495,.332),(2.523,.338),(2.549,.307)],24)
        for x,y in ring(8):stud(b,c.mid+x*.265,y*.265,2.547)
        for s in (-1,1):
            with b.at(c.mid,s*.875,1.811,pi if s>0 else 0):
                b.box('Petrol',0,0,0,1.235,.103,.368,-.024)
                b.box('Ivory',0,-.046,0,1.184,.032,.319,-.011)
                letters(b,'WATER '+c.code,0,-.065,0,.146,'Petrol',.71,.069,.43)
        with b.at(c.rear+.043,0,1.774,-pi/2):
            valve(b,0,.006,.113,.161)
            for x in (-.323,.323):inlet(b,x,.025,-.18,.128)
    with b.section('Transfer line'):
        for s in (-1,1):
            for i in range(2):
                y=s*(.902-.033*i)
                z=1.15+i*.12
                b.rod('Ink',(c.rear+.184,y,z),(c.start-.2,y,z),.057,10)
                for x in [c.mid,c.start-.295,c.rear+.271]:
                    b.rod('Brass',(x-.061+.012*i,y,z),(x+.06-.012*i,y,z),.064,12)
            for x in [c.mid,c.start-.295,c.rear+.271]:
                b.box('Chrome',x,.805*s,1.211,.068,.241,.136,-.009)
def utility_body(b,c):
    with b.section('Stake bed'):
        woodbed(b,c)
        deck_slats(b,c,.487)
    with b.section('Portable kit'):
        for s in (-1,1):
            for j in range(2):
                with b.at(c.start-.656,.459*s,1.11+j*.393,0 if s<0 else pi):
                    crate_box(b,'Petrol' if j else 'Bags','Brass')
            with b.at(c.rear+.584,s*.388,1.108,pi/2):folded(b,.697)
        with b.at(c.rear+.571,0,1.405):drum(b,c.paint,c.cream,'Braid')
def compose(s):
    b=Builder()
    c=Fit(s)
    base_frame(b,c)
    cab(b,c)
    if s.body=='PUMP':pump_body(b,c)
    elif s.body=='SKIFF':boat_load(b,c)
    elif s.body=='LADDER':ladder_body(b,c)
    elif s.body=='TANK':tank_body(b,c)
    elif s.body=='UTILITY':utility_body(b,c)
    else:
        with b.section('Flatbed'):woodbed(b,c);tail_board(b,c,.20)
    return b,c

# Blender sidebar. Saved model properties are plain JSON, independent of the add-on.
def vehicle_tags(root,s):
    root['bw_spec']=s.serialized()
    root['bw_preset']=s.model
    root['bw_version']='1.0.0'
    root['bw_anchor']='Below front axle | +X forward | metres'
    root['bw_tip']='Wheel pivots are on local Y. Parent anchors at road level on the front axle.'
def create_vehicle(s,collection,loc=(0,0,0),rot=0.):
    b,c=compose(s)
    title='BW · '+c.name
    m=anchored(b,title)
    root=bpy.data.objects.new(title,None)
    root.empty_display_type='CIRCLE'
    root.empty_display_size=.083
    root.location=loc
    root.rotation_euler.z=rot
    collection.objects.link(root)
    try:
        put_layers(collection,root,title,m,True)
        vehicle_tags(root,s)
    except Exception:
        bpy.data.objects.remove(root,do_unlink=True)
        for mesh in m.values():
            if not mesh.users:bpy.data.meshes.remove(mesh)
        raise
    return root


# ----- Optional Blender sidebar -----
from bpy.props import EnumProperty, IntProperty, BoolProperty, PointerProperty
def apply_settings(controls,s):
    controls.model=s.model
    for name,val in asdict(s).items():
        if name!='model':setattr(controls,name,val)
def choice_changed(self,context):
    s=Spec.preset(self.model)
    for name,val in asdict(s).items():
        if name!='model':setattr(self,name,val)
def settings(controls):
    return Spec(**{f.name:getattr(controls,f.name) for f in fields(Spec)}).check()
def find_root(obj):
    while obj is not None:
        if obj.type=='EMPTY' and obj.get('bw_spec'):return obj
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
    parts=[o for o in root.children if o.get('bw_built')]
    if not parts or any(o.children or o.library or len(o.users_collection)!=1 or o.animation_data for o in parts):
        return False
    return True
def replace_vehicle(root,s):
    if not can_edit(root):
        raise ValueError('Use a local vehicle in one collection with no animated layers or nested parts')
    # Stage all meshes before unlinking a single original. User objects on the root are preserved.
    previous=[o for o in root.children if o.get('bw_built')]
    b,c=compose(s)
    m=anchored(b,c.name)
    try:
        added=put_layers(root.users_collection[0],root,root.name,m,True)
        vehicle_tags(root,s)
    except Exception:
        for mesh in m.values():
            if not mesh.users:bpy.data.meshes.remove(mesh)
        raise
    for o in previous:
        mesh=o.data
        bpy.data.objects.remove(o,do_unlink=True)
        if mesh and not mesh.users:bpy.data.meshes.remove(mesh)
    root.name='BW · '+c.name
    for o in added:o.name=root.name+' | '+o['bw_layer']
    for key in ('bw_code','bw_id','bw_category','bw_label','bw_note','bw_origin'):
        if key in root:del root[key]
    return root


class BWATER_PG_design(bpy.types.PropertyGroup):
    model:EnumProperty(name='Starting vehicle',items=[(k,v[0],BODIES[v[1]]) for k,v in MODELS.items()],
                default='WATCH',update=choice_changed)
    body:EnumProperty(name='Equipment',items=[(k,name,name) for k,name in BODIES.items()],default='PUMP')
    base:EnumProperty(name='Axle spacing',items=[(k,f'{v:.2f} m',k.title()) for k,v in BASES.items()],default='MID')
    paint:EnumProperty(name='Enamel',items=[(k,v[0],'Body and contrast trim') for k,v in PAINTS.items()],default='VERMILION')
    number:IntProperty(name='Unit',min=1,max=99,default=7,description='Unit number on both doors and plates')
    beacon:BoolProperty(name='Beacons',default=True)
    bullbar:BoolProperty(name='Guard',default=True)
class BWATER_OT_reset(bpy.types.Operator):
    bl_idname='bellwater.reset'
    bl_label='Reset Starting Vehicle'
    bl_options={'UNDO'}
    def execute(self,context):
        p=context.window_manager.bellwater
        apply_settings(p,Spec.preset(p.model))
        return {'FINISHED'}
class BWATER_OT_load(bpy.types.Operator):
    bl_idname='bellwater.load'
    bl_label='Read Selected Vehicle'
    bl_description='Copy settings from the active vehicle into this panel'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT' and selected_root(context) is not None
    def execute(self,context):
        try:
            s=Spec.decode(selected_root(context)['bw_spec'])
            apply_settings(context.window_manager.bellwater,s)
        except (ValueError,TypeError,KeyError) as exc:
            self.report({'WARNING'},'Could not read this vehicle. '+str(exc))
            return {'CANCELLED'}
        return {'FINISHED'}
class BWATER_OT_add(bpy.types.Operator):
    bl_idname='bellwater.add'
    bl_label='Bellwater | Add Vehicle'
    bl_description='Build an independent vehicle at the 3D cursor. Open the Bellwater sidebar to change the design'
    bl_options={'REGISTER','UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def execute(self,context):
        try:
            s=settings(context.window_manager.bellwater)
            group=context.collection
            layer=context.view_layer.active_layer_collection
            if group.library or group.hide_select or group.hide_viewport or not layer.visible_get():
                raise ValueError('Activate a visible, selectable local collection')
            root=create_vehicle(s,group,context.scene.cursor.location.copy())
        except (ValueError,TypeError,RuntimeError,KeyError) as err:
            self.report({'WARNING'},str(err))
            return {'CANCELLED'}
        focus(context,root)
        return {'FINISHED'}
class BWATER_OT_refit(bpy.types.Operator):
    bl_idname='bellwater.refit'
    bl_label='Rebuild Selected Vehicle'
    bl_description='Replace the generated meshes on the active root with the current design. This discards edits to those layers'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT' and can_edit(selected_root(context))
    def invoke(self,context,event):
        return context.window_manager.invoke_confirm(self,event,title='Replace generated parts?',message='Manual mesh edits on this vehicle will be discarded.',confirm_text='Rebuild')
    def execute(self,context):
        try:
            root=replace_vehicle(selected_root(context),settings(context.window_manager.bellwater))
        except (ValueError,TypeError,RuntimeError,KeyError) as exc:
            self.report({'WARNING'},str(exc))
            return {'CANCELLED'}
        focus(context,root)
        return {'FINISHED'}
class BWATER_PT_fleet(bpy.types.Panel):
    bl_idname='BWATER_PT_fleet'
    bl_label='Fleet Builder'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Bellwater'
    def draw(self,context):
        ui=self.layout
        if context.mode!='OBJECT':
            ui.label(text='Switch to Object Mode')
            return
        p=context.window_manager.bellwater
        root=selected_root(context)
        if root:
            ui.label(text='Active · '+root.name)
            ui.operator('bellwater.load',icon='EYEDROPPER')
        row=ui.row(align=True)
        row.prop(p,'model',text='')
        row.operator('bellwater.reset',text='',icon='FILE_REFRESH')

        ui.prop(p,'body')
        ui.prop(p,'base')
        ui.prop(p,'paint')
        ui.prop(p,'number')
        row=ui.row(align=True)
        for name in ('beacon','bullbar'):row.prop(p,name,toggle=True)
        f=Fit(settings(p))
        box=ui.box()
        box.label(text='Park in a Bellwater bay')
        box.label(text=f'{f.length:.2f} × {f.width:.2f} × {f.height:.2f} m')
        box.label(text=f'Side gap {(3.90-f.width)/2:.2f} m each')
        box.label(text=f'Headroom {3.48-f.height:.2f} m')
        ui.operator('bellwater.add',text='Add at Cursor',icon='ADD')
        if root:
            ui.operator('bellwater.refit',icon='FILE_REFRESH')
            if not can_edit(root):ui.label(text='Use a local, unanimated copy')
        ui.label(text='Anchor · below front axle')
        ui.label(text='Forward · local +X')

CLASSES=(BWATER_PG_design,BWATER_OT_reset,BWATER_OT_load,BWATER_OT_add,BWATER_OT_refit,BWATER_PT_fleet)
def menu(self,context):self.layout.operator(BWATER_OT_add.bl_idname,text='Bellwater Vehicle')
def register():
    for cls in CLASSES:bpy.utils.register_class(cls)
    bpy.types.WindowManager.bellwater=PointerProperty(type=BWATER_PG_design)
    bpy.types.VIEW3D_MT_mesh_add.append(menu)
def unregister():
    bpy.types.VIEW3D_MT_mesh_add.remove(menu)
    del bpy.types.WindowManager.bellwater
    for cls in reversed(CLASSES):bpy.utils.unregister_class(cls)
if __name__=='__main__':register()

