# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""A miniature wooden bird carousel. Metres, Z up, centre pivot."""
bl_info = {
    "name": "Frostwick | Robin carousel", "author": "Pajama Miniatures",
    "version": (1,0,0), "blender": (5,0,0), "category":"Add Mesh",
    "location":"3D View > Sidebar > Frostwick", "description":"Build a moving wooden carousel with nesting songbirds"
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
    name = 'FW | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('fw_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['fw_pigment'] = PALETTE[key]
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
            mesh['fw_layer']=name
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
        m['fw_pivot']=list(q)
        m.update()
    return meshes
def put_layers(collection,root,title,meshes,generated=False):
    added=[]
    try:
        for name,m in meshes.items():
            ob=bpy.data.objects.new(title+' | '+name,m)
            added.append(ob)
            ob.parent=root
            ob['fw_layer']=name
            if generated:ob['fw_built']=1
            ob.location=m.get('fw_pivot',(0.,0.,0.))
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


PALETTE.update(Pane='9DD0CE',Clear='BFDCD3',GreenGlass='3F837C',Mirror='7EA4A3',
    Lamp='FFD697',Filament='FFB142',Signal='F77822',Tail='AD2423',Siren='EB3926',
    Ivory='FFEAC1',Charcoal='29373B',StripeGold='E4AE59',Braid='BFA772',
    Supply='DA9252',Tank='ACC7B9',Sage='477869',Walnut='714329',Hose='F4D595',
    Float='F78849',Rope='B5905C',Indigo='294858',SealRed='9E2E29',
    Badger='FCBF40',BlueInk='244358',Tin='BBC7BC',Gasket='363B3C',
    Foam='FBF3DB',RubberStep='3A4441',BlueLamp='4C9CBF',Deck='C48147',
    BrickRed='A33322',Coal='243338',Parchment='E8DBC4',Sand='DBAC76')

PALETTE.update(Frostwick='14655A',Limewash='FCE6B6',Caboose='AD382B',Robin='468DA1',Ticket='FFB731',
               Smoke='23323B',Rails='B7B5A3',Sleeper='885637',SleeperII='A46B43',Felt='3F4C51',
               Cast='2A393B',Crimson='B83127',Card='EAC479',Carbon='353536',Sunset='DC643F')

PALETTE.update(Shell='FAF0CD',BlueBlack='202F43',PowderBlue='85ABB3',Redcoat='BB3325',Holly='105C53',
 Cranberry='97243A',Tangerine='EA6024',Dusk='284A69',RobinOak='834D33',Ice='E0EFF4',Brandy='AB5835',Yolk='EEA440',
 Bough='174C44',BoughLight='2B6953',FirBlue='34665D',Cheeks='F58C55',BiscuitWing='C88A4C',Snowcap='FBF9F2')
def star(b,x,y,z,r,mat='Gold'):
    with b.at(x,y,z):
        b.profile(mat,[(sin(i*pi/5)*r*(.46 if i%2 else 1),cos(i*pi/5)*r*(.46 if i%2 else 1)) for i in range(10)],-r*.176,r*.176)
def robin(b,j=0,cap=True):
    # Body faces +X. The foot of its turned wooden shoe is the anchor.
    body,wing,throat,hat=[('RobinOak','BiscuitWing','Tangerine','Holly'),('Dusk','Robin','Yolk','Cranberry'),('Holly','Mint','Redcoat','Yolk')][j%3]
    b.turn('Brass',0,0,[(0,.148),(.028,.174),(.061,.137),(.112,.101)],18)
    b.oval(body,0,0,.321,.412,.252,.281,22,13)
    b.oval('Shell',.079,0,.242,.321,.235,.199,18,11)
    b.oval(body,.216,0,.537,.26,.223,.248,19,13)
    b.oval(throat,.315,0,.411,.188,.22,.206,19,11)
    b.oval(throat,.379,0,.551,.106,.171,.113,15,9)
    with b.at(.459,0,.515,ry=pi/2-.086):
        b.turn('Mustard',0,0,[(-.02,.067),(.042,.049),(.116,.007)],9)
    for side in (-1,1):
        y=side*.205
        b.oval('Shell',.322,y,.596,.054,.017,.054,14,8)
        b.oval('Ink',.337,y*1.041,.599,.036,.019,.04,13)
        b.oval('Daisy',.35,side*.23,.613,.011,.006,.011,8,5)
        with b.at(-.098,.216*side,.38,az=.23*side,ry=.207):
            b.oval(wing,-.014,0,0,.286,.074,.149,17,9)
            for i in range(3):
                b.oval('Shell',-.162+i*.074,.063*side,-.013-i*.017,.053,.012,.019,9,5)
        with b.at(-.39,.081*side,.409,az=-.174*side,ry=.367):
            b.box(body,-.05,0,0,.44,.131,.077,-.015)
            b.box(wing,-.216,.001,.034,.046,.123,.028,-.005)
    if cap:
        with b.at(.169,0,.723,ry=-.24):
            b.turn(hat,0,0,[(-.067,.15),(-.014,.188),(.098,.136),(.153,.057)],16)
            b.turn('Shell',0,0,[(-.045,.186),(-.019,.2),(.017,.198),(.032,.166)],18)
            b.oval('Milk',0,0,.167,.067,.068,.069,11)
    return b
def drum(b,r):
    b.turn('Holly',0,0,[(0,r+.17),(.041,r+.203),(.117,r+.222),(.158,r+.17),(.412,r+.17),(.434,r+.197)],64)
    for z in [.143,.389]:b.band('Brass',0,0,z,r+.18,.027,64,6)
    for j in range(32):
        with b.at(az=j*TAU/32):
            with b.at(0,-r-.169,.267,ry=.7854):
                b.box('Shell' if j%2 else 'Yolk',0,0,0,.119,.021,.121,-.009)
    b.turn('Bronze',0,0,[(.427,.203),(.49,.185)],32)
    return b
def crown_kit(b,r,n,trim='Redcoat',canopy=True):
    b.turn('Redcoat',0,0,[(.459,r+.32),(.495,r+.42),(.653,r+.42),(.681,r+.388)],64)
    b.turn('Birch',0,0,[(.673,r+.355),(.701,r+.355),(.72,r+.334)],64)
    for z in [.51,.646]:b.band('Gold',0,0,z,r+.415,.021,64,5)
    for i in range(3*n):
        with b.at(az=TAU*i/(3*n)):
            b.oval('Lamp',0,-r-.426,.577,.036,.023,.036,9,5)
    b.turn('Holly',0,0,[(.716,.404),(.811,.384),(.98,.259),(1.077,.282),(1.139,.228),(2.193,.225),(2.306,.369),(2.502,.365)],28)
    for z,size in [(1.092,.276),(2.139,.226),(.81,.383),(2.318,.37)]:b.band('Gold',0,0,z,size,.031,28,6)
    for k in range(12):
        with b.at(az=k*TAU/12):
            b.rod('Brass',(0,-.229,1.084),(0,-.229,2.187),.027)
    if canopy:
        for k in range(2*n):
            with b.at(az=k*pi/n):
                half=pi/(2*n)
                # Fluted roof panels meet at brass ribs. Tiny reveals keep the end caps apart.
                panels=[]
                for j in range(6):
                    a=(j/5-.5)*(2*half-.0024)
                    u=sin(a);v=-cos(a)
                    panels.append([(u*q,v*q,z) for q,z in [(.193,3.308),(r+.51,2.53),(r+.49,2.452),(.181,3.237)]])
                b.loft('Shell' if k%2 else trim,panels)
                with b.at(az=-half):
                    b.rod('Gold',(0,-.173,3.322),(0,-r-.516,2.533),.021,9)
                    b.oval('Gold',0,-r-.508,2.514,.051,.051,.056,10)
                for j in (-1,0,1):
                    with b.at(az=half*j*.63):
                        z=2.33 if j else 2.274
                        b.rod('Bronze',(0,-r-.445,z),(0,-r-.45,2.399),.016)
                        b.oval('Filament',0,-r-.477,z,.042,.046,.043,9,6)
        b.turn('Holly',0,0,[(2.298,r+.417),(2.339,r+.46),(2.478,r+.46),(2.517,r+.491)],64)
        b.band('Brass',0,0,2.342,r+.449,.022,64,6)
        for i in range(n*2):
            with b.at(az=pi*i/n):
                b.oval(trim,0,-r-.432,2.338,.31,.042,.103,14,7)
        b.turn('Brass',0,0,[(2.493,.206),(3.303,.214),(3.378,.234),(3.401,.09),(3.64,.052)],24)
        star(b,0,0,3.763,.296)
        b.oval('Lamp',0,-.051,3.753,.064,.037,.067,12)
    else:
        b.turn('Brass',0,0,[(2.494,.367),(2.586,.24),(2.681,.08),(2.815,.058)],18)
        star(b,0,0,2.942,.271)
    for j in range(n):
        with b.at(az=j*TAU/n):
            b.turn('Brass',r,0,[(.71,.135),(.778,.141),(.84,.074),(.916,.068)],14)
            b.turn('Bronze',r,0,[(.894,.049),(1.119,.049)],14)
    return b
STYLES={'SCARLET':'Redcoat','SPRUCE':'Holly','MIDNIGHT':'Dusk'}
def carousel(b,r=2.,n=6,trim='Redcoat',canopy=True):
    with b.section('Fixed plinth'):drum(b,r)
    with b.section('Turntable'):crown_kit(b,r,n,trim,canopy)
    for i in range(n):
        with b.section('Singer %02d'%(i+1)),b.at(az=i*TAU/n),b.at(r,0,1.124,az=pi/2):
            b.turn('Gold',0,0,[(-.209,.065),(-.187,.074),(-.053,.079),(.012,.105)],15)
            robin(b,i)
    return b
def keyed(roots,frames=192,lift=.145,rev=False):
    s=bpy.context.scene;start=s.frame_start;sign=-1 if rev else 1
    pieces=[c for o in roots for c in o.children if c.get('fw_layer','').startswith(('Turntable','Singer '))]
    if not pieces:return
    for i,o in enumerate(pieces):
        name=o['fw_layer'];rider=name.startswith('Singer ')
        for f in range(frames+1):
            a=sign*TAU*f/frames
            o.rotation_euler.z=a;o.keyframe_insert(data_path='rotation_euler',frame=f+start)
            if rider:
                o.location[2]=lift*sin(2*a)*(1 if int(name[-2:])%2 else -1)
                o.keyframe_insert(data_path='location',frame=f+start)
        for l in o.animation_data.action.layers:
            for strip in l.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        for k in fc.keyframe_points:k.interpolation='LINEAR'
    s.frame_set(start)
    s.frame_end=max(s.frame_end,start+frames-1)
from bpy.props import IntProperty,FloatProperty,EnumProperty,BoolProperty
class FW_OT_build(bpy.types.Operator):
    bl_idname='mesh.frostwick_carousel'
    bl_label='Build a carousel'
    bl_options={'REGISTER','UNDO'}
    preset:EnumProperty(name='Canopy colour',items=[('SCARLET','Scarlet','Painted red'),('SPRUCE','Spruce','Evergreen'),('MIDNIGHT','Midnight','Deep blue')])
    count:EnumProperty(name='Birds',items=[('6','Six','Six birds'),('4','Four','Four birds'),('8','Eight','Eight birds')])
    radius:FloatProperty(name='Bird circle radius',default=2.,min=1.9,max=3.6,unit='LENGTH')
    cap:BoolProperty(name='Canopy',default=True)
    motion:BoolProperty(name='Bake one turn',default=True)
    reverse:BoolProperty(name='Reverse',default=False)
    lift:FloatProperty(name='Bob amplitude',default=.145,min=0,max=.16,unit='LENGTH')
    duration:IntProperty(name='Frames',default=192,min=72,max=720)
    def invoke(self,context,event):return context.window_manager.invoke_props_dialog(self,width=350)
    def draw(self,ctx):
        for k in ('count','radius','cap','preset','motion','lift','duration','reverse'):self.layout.prop(self,k)
        self.layout.label(text='New model at cursor. Allow a radius of %.2f m.'%(self.radius+.72))
    def execute(self,ctx):
        if ctx.mode!='OBJECT':self.report({'ERROR'},'Use Object Mode');return {'CANCELLED'}
        b=carousel(Builder(),self.radius,int(self.count),STYLES[self.preset],self.cap)
        ms=anchored(b,'Frostwick')
        g=bpy.data.collections.new('Frostwick | Music box')
        ctx.scene.collection.children.link(g)
        root=bpy.data.objects.new('Carousel | Move all',None);root.location=ctx.scene.cursor.location
        g.objects.link(root)
        put_layers(g,root,'Frostwick',ms,True)
        if self.motion:keyed([root],self.duration,self.lift,self.reverse)
        bpy.ops.object.select_all(action='DESELECT');root.select_set(True)
        ctx.view_layer.objects.active=root
        return {'FINISHED'}
class FW_PT_toys(bpy.types.Panel):
    bl_idname='FW_PT_toys';bl_label='Frostwick';bl_category='Frostwick'
    bl_space_type='VIEW_3D';bl_region_type='UI'
    def draw(self,context):
        self.layout.operator('mesh.frostwick_carousel')
        self.layout.label(text='Each build adds one new model.')
def register():
    for cls in (FW_OT_build,FW_PT_toys):bpy.utils.register_class(cls)
def unregister():
    for cls in (FW_PT_toys,FW_OT_build):bpy.utils.unregister_class(cls)
if __name__=='__main__':register()

