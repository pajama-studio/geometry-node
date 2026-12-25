# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""A parametric miniature railway for Blender. Metres, Z up, trains face +X."""
bl_info = {
    "name": "Juniper Line | Park railway", "author": "Pajama Miniatures",
    "version": (1,0,0), "blender": (5,0,0), "category":"Add Mesh",
    "location":"3D View > Sidebar > Juniper", "description":"Lay a loop and animate a miniature train"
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
    name = 'JL | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('jl_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['jl_pigment'] = PALETTE[key]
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
            mesh['jl_layer']=name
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
        m['jl_pivot']=list(q)
        m.update()
    return meshes
def put_layers(collection,root,title,meshes,generated=False):
    added=[]
    try:
        for name,m in meshes.items():
            ob=bpy.data.objects.new(title+' | '+name,m)
            added.append(ob)
            ob.parent=root
            ob['jl_layer']=name
            if generated:ob['jl_built']=1
            ob.location=m.get('jl_pivot',(0.,0.,0.))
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

PALETTE.update(Juniper='14655A',Limewash='FCE6B6',Caboose='AD382B',Robin='468DA1',Ticket='FFB731',
               Smoke='23323B',Rails='B7B5A3',Sleeper='885637',SleeperII='A46B43',Felt='3F4C51',
               Cast='2A393B',Crimson='B83127',Card='EAC479',Carbon='353536',Sunset='DC643F')
TOP=.15
WR=.212
AX=.62
PITCH=2.83
def rail(b,r=0):
    """One incoming joint at the origin. 3 m straight or a left turn."""
    n=1 if not r else 64
    end=3 if not r else pi*r/2
    def at(s,t,h):
        if not r:return (s,t,h)
        a=s/r
        return ((r-t)*sin(a),r-(r-t)*cos(a),h)
    k=8 if not r else round(end/.375)
    with b.section('Sleepers'):
        for i in range(k):
            s=(i+.5)*end/k
            with b.at(*at(s,0,0),az=s/r if r else 0):
                b.box('Sleeper' if i%3 else 'SleeperII',0,0,.037,.176,1.24,.074,-.008)
                for side in [-1,1]:
                    b.box('Cast',0,.4*side,.08,.133,.192,.012,.01)
                    for t in (-.073,.073):
                        b.turn('Bronze',0,.4*side+t,[(.085,.017),(.097,.017)],6)
    for side in [-1,1]:
        with b.section('Running rails'):
            for m,w,z,h in [('Iron',.1,.086,.014),('Steel',.033,.1,.03),('Rails',.059,.13,.02)]:
                b.loft(m,[[at(end*j/n,.4*side+t,d) for t,d in [(-w/2,z),(w/2,z),(w/2,z+h),(-w/2,z+h)]] for j in range(n+1)])
    return b

def crate(b,w,d,h,m='Card'):
    b.box(m,0,0,h/2,w,d,h,-.012)
    for s in (-1,1):
        b.box('TwineJL',w*.27*s,0,h/2,.019,d+.004,h+.004,-.002)
    b.box('Parchment',0,-d/2-.002,h*.6,w*.28,.005,.064)
    for i in range(2):
        b.box('Bark',-.008*i,-d/2-.005,h*.61-i*.019,.08-i*.019,.002,.005)
PALETTE['TwineJL']='835836'
def railcar(b,kind):
    engine=kind=='Pine'
    colour={'Pine':'Juniper','Saloon':'Caboose','Milk':'Robin','Post':'Mustard'}[kind]
    with b.section('Oak underframe'):
        b.box('Cast',0,0,.413,2.288,.51,.172,-.016)
        b.box('Oak',0,0,.568,2.294,1.084,.108,-.017)
        b.box('Crimson' if engine else 'ButterJL',0,0,.633,2.32,1.115,.061,-.008)
        for s in (-1,1):
            b.box('Caboose',1.139*s,0,.448,.077,1.091,.18,-.01)
            b.box('Ink',1.18*s,0,.424,.098,.138,.11,.013)
            b.turn('Brass',1.18*s,0,[(.359,.036),(.509,.036),(.516,.02)],12)
            for y in (-.39,.39):
                with b.at(s*1.164,y,.458,ry=s*pi/2):
                    b.turn('Iron',0,0,[(0,.042),(.05,.041),(.058,.073),(.076,.077),(.083,.069)],16)
            for x in (-.923,-.269,.265,.927):
                bolt(b,x,.540*s,.574,s,.016,'Brass')
    for s in (-1,1):
            for x in (-AX,AX):
                b.box('Iron',x,.239*s,.303,.19,.079,.205,-.011)
                axle(b,'Steel',x,WR,.213*s,.294*s,.077,16)
    for p in (-1,1):
        x=AX*p
        layer='Rear axle' if p<0 else 'Lead axle'
        b.hints.setdefault('origins',{})[layer]=(x,0,WR)
        with b.section(layer):
            axle(b,'Steel',x,WR,-.508,.508,.046,16)
            for s in (-1,1):
                y=.4*s
                hoop(b,'Iron',x,WR,[(WR-.04,y-.067),(WR,y-.067),(WR,y+.067),(WR-.04,y+.067)],40)
                torus(b,'Silver',x,y+.067*s,WR,WR-.017,.009,40)
                axle(b,'Crimson',x,WR,y-.045,y+.045,.077,18)
                for i in range(10):
                    a=i*TAU/10
                    b.rod('Crimson' if engine else colour,(x,y,WR),(x+.184*cos(a),y,WR+.184*sin(a)),.019,8)
                axle(b,'Brass',x,WR,.48*s,.524*s,.036,12)
                bolt(b,x+.115,.414*s,WR,s,.017,'Gold')
    if engine:
        with b.section('Boiler'):
            b.box('Juniper',.367,0,.751,1.46,.74,.213,-.036)
            with b.at(-.237,0,1.137,ry=pi/2):
                b.turn('Juniper',0,0,[(0,.38),(1.052,.38)],40)
                for z in (.202,.599,.98):
                    b.turn('Brass',0,0,[(z,.389),(z+.039,.389)],40)
                b.turn('Smoke',0,0,[(1.041,.391),(1.245,.391),(1.266,.345),(1.278,.317)],40)
                b.band('Iron',0,0,1.275,.307,.032,40,8)
                for x,y in ring(16):b.oval('Brass',.31*x,.31*y,1.301,.012,.012,.012)
                b.turn('Iron',0,0,[(1.265,.292),(1.304,.28),(1.326,.18),(1.33,.04)],36)
            with b.at(1.096,0,1.145,az=pi/2):
                plate_rail(b,'11',0,0,0,.285,.18)
            for s in (-1,1):
                b.box('Juniper',.054,.39*s,.893,.751,.215,.421,-.026)
                b.box('Gold',.056,.498*s,.919,.683,.012,.024,-.002)
                b.pipe('Brass',[(-.22,.39*s,1.276),(-.213,.438*s,1.294),(.753,.438*s,1.294),(.782,.35*s,1.274)],.014)
                for x in (.55,.68,.81):b.rod('CopperJL',(x,.439*s,.653),(x,.353*s,1.015),.022)
                with b.at(1.015,s*.369,.78,ry=pi/2):
                    b.turn('Brass',0,0,[(-.087,.071),(-.014,.091),(.092,.089),(.103,.085)],18)
                    b.turn('Lamp',0,0,[(.1,.064),(.12,.059),(.127,.021)],18)
                b.box('Cast',1.026,.371*s,.679,.08,.062,.067)
            b.turn('Cast',.71,0,[(1.471,.181),(1.56,.17),(1.608,.119),(1.78,.132),(1.972,.219),(2.039,.212)],28)
            b.turn('Brass',.71,0,[(1.953,.221),(2.002,.221)],28)
            b.turn('Black',.71,0,[(2.036,.184),(2.042,.184)],30)
            b.turn('Brass',.104,0,[(1.46,.161),(1.554,.148),(1.652,.145),(1.703,.115),(1.731,.056)],24)
            b.turn('Caboose',.104,0,[(1.554,.151),(1.59,.15)],24)
        with b.section('Cab'):
            b.box('Juniper',-1.037,0,.925,.108,1.041,.537,-.017)
            b.box('Juniper',-.276,0,1.043,.098,1.061,.763,-.015)
            for s in [-1,1]:
                b.box('Juniper',-.592,.49*s,.864,.621,.073,.421,-.011)
                for x in (-1.027,-.284):
                    b.box('Juniper',x,.487*s,1.54,.085,.087,.963,-.009)
                    b.box('Gold',x,.487*s,1.911,.092,.094,.054,-.006)
                b.box('Limewash',-.654,.484*s,1.97,.839,.102,.114,-.008)
                with b.at(-.596,.521*s,.878,az=pi if s==1 else 0):
                    plate_rail(b,'J L',0,-.014,0,.458,.202)
                b.box('Steel',-.996,.562*s,.44,.25,.194,.057,-.007)
                b.rod('Brass',(-1.027,.55*s,1.158),(-1.027,.55*s,.46),.017)
                b.box('Brass',-1.029,.535*s,1.16,.036,.072,.031)
            b.box('Juniper',-.275,0,1.965,.094,1,.126,-.006)
            b.box('Juniper',-.276,0,1.657,.083,.063,.55)
            b.box('Clear',-.276,0,1.668,.014,.92,.495)
            b.box('DyeJL',-.852,0,.875,.276,.64,.09,-.019)
            b.box('Iron',-.852,0,.749,.12,.265,.178)
            for i in range(3):
                b.rod('Steel',(-.318,-.17+i*.17,1.222),(-.531,-.17+i*.17,1.45),.016)
                b.oval('Caboose' if i==1 else 'Gold',-.531,-.17+i*.17,1.45,.038,.038,.038,12)
        with b.section('Cab canopy'):
            for i in range(10):
                a=(i-4.5)*.052
                with b.at(-.643,2.39*sin(a),-.296+2.39*cos(a),rx=-a):
                    b.box('Smoke',0,0,0,1.058,.126,.087,-.006)
            b.box('Brass',-.64,0,2.151,.774,.019,.032)
    elif kind=='Saloon':
        with b.section('Carriage'):
            for s in [-1,1]:
                b.box('Caboose',0,s*.491,.815,2.218,.082,.32,-.021)
                b.box('Limewash',0,s*.498,.975,2.24,.091,.05,-.006)
                b.box('Caboose',s*1.06,0,.874,.084,.989,.431,-.01)
                for x in (-1.061,-.375,.375,1.061):
                    b.box('Oak',x,.487*s,1.401,.063,.066,1.001,-.007)
                    b.box('Brass',x,.49*s,1.127,.073,.078,.047,-.005)
                b.box('Gold',0,.533*s,.786,2.162,.009,.018)
                with b.at(0,.55*s,.846,az=pi if s==1 else 0):
                    plate_rail(b,'JUNIPER',0,0,0,.745,.169)
            for x in (-.737,0,.737):
                b.box('Pine',x,0,.787,.36,.912,.236,-.02)
                b.box('Oak',x-.169,0,1.041,.058,.93,.409,-.016)
                b.box('Petrol',x,0,.934,.351,.882,.093,-.027)
        with b.section('Sun roof'):
            b.box('Caboose',0,0,1.938,2.271,1.16,.122,-.032)
            b.box('Limewash',0,0,2.016,2.325,1.212,.064,-.024)
            for x in (-1,-.51,0,.51,1):
                b.box('Bronze',x,0,2.051,.031,1.166,.019,-.006)
    else:
        with b.section('Goods wagon'):
            for s in (-1,1):
                b.box(colour,0,.482*s,.824,2.226,.081,.326,-.009)
                b.box(colour,1.06*s,0,.829,.082,.91,.334,-.009)
                for x in (-1.046,-.348,.348,1.046):
                    b.box('Iron',x,.523*s,.816,.052,.038,.362,-.004)
                    bolt(b,x,.54*s,.909,s,.012,'Gold')
                with b.at(0,.520*s,.813,az=pi if s==1 else 0):
                    plate_rail(b,'MILK' if kind=='Milk' else 'POST',0,-.015,0,.495,.185)
        with b.section('Cargo'):
            for i,x in enumerate((-.74,-.247,.247,.74)):
                for j,y in enumerate((-.207,.207)):
                    with b.at(x,y,.6635):
                        if kind=='Milk':
                            b.turn('Chrome',0,0,[(0,.157),(.029,.171),(.465,.171),(.56,.101),(.629,.101)],18)
                            b.turn('Alloy',0,0,[(.609,.129),(.65,.114),(.657,.093)],18)
                            b.turn('Brass',0,0,[(.649,.046),(.693,.046)],12)
                            for t in (-1,1):b.rod('Steel',(.148*t,-.079,.442),(.148*t,.079,.442),.024)
                        else:
                            crate(b,.456,.375,.376+((i+j)%3)*.097,('Card','Ash','Hide')[(i*3+j)%3])
    return b
PALETTE.update(DyeJL='392D2B',CopperJL='B87543',ButterJL='F9DE91')
def plate_rail(b,word,x,y,z,w,h):
    b.box('Brass',x,y,z,w,.028,h,-.008)
    b.box('Crimson',x,y-.016,z,w-.033,.012,h-.032,.011)
    letters(b,word,x,y-.025,z,h*.45,'Ivory',.75,.064,.346)


def straight(b):return rail(b)
def curve6(b):return rail(b,6)
def curve9(b):return rail(b,9)
def bar(b):
    b.box('Steel',.5,0,0,1,.061,.058,-.006)
    return b
FLEET=('Pine','Saloon','Milk','Post')
RUNNERS={'Straight':straight,'Bend-6':curve6,'Bend-9':curve9,'Drawbar':bar}
for k in FLEET:RUNNERS[k]=lambda b,k=k:railcar(b,k)
class Loop:
    """x, y specify the outside limits of the track centre line, including both bends."""
    def __init__(self,x,y,w,d,r=6,a=0):
        self.x=x;self.y=y;self.w=w;self.d=d;self.r=r;self.a=a
        dx=w-2*r;dy=d-2*r
        if r not in (6,9) or any(t<0 or t%3 for t in (dx,dy)):raise ValueError('Choose whole straights with a 6 or 9 m bend')
        self.parts=[];self.spans=[];self.distance=0.
        for i,(xx,yy,l) in enumerate(((r,0,dx),(w,r,dy),(w-r,d,dx),(0,d-r,dy))):
            q=i*pi/2+a
            u=x+cos(a)*xx-sin(a)*yy;v=y+sin(a)*xx+cos(a)*yy
            for j in range(l//3):
                self.parts.append(('Straight',u+3*j*cos(q),v+3*j*sin(q),q))
            if l:self.spans.append((self.distance,l,u,v,q,False))
            self.distance+=l
            u+=l*cos(q);v+=l*sin(q)
            self.parts.append(('Bend-'+str(r),u,v,q))
            self.spans.append((self.distance,r*pi/2,u,v,q,True))
            self.distance+=pi*r/2
    def at(self,s):
        s%=self.distance
        for base,length,x,y,q,curve in self.spans:
            if s<base+length+1e-9:
                m=s-base
                a=q+(m/self.r if curve else 0)
                return (x+self.r*(sin(a)-sin(q)),y+self.r*(cos(q)-cos(a)),a) if curve else (x+cos(q)*m,y+sin(q)*m,a)
    def rolling(self,s):
        x,y,_=self.at(s-AX);u,v,_=self.at(s+AX)
        return (x+u)*.5,(y+v)*.5,atan2(v-y,u-x)
def coupler(a,sign):
    x,y,q=a
    return Vector((x+sign*1.18*cos(q),y+sign*1.18*sin(q),.424+TOP))
def trainpose(loop,s,n):
    v=[loop.rolling(s-i*PITCH) for i in range(n)]
    out=[(x,y,TOP,a,1.) for x,y,a in v]
    for i in range(n-1):
        start=coupler(v[i+1],1)
        d=coupler(v[i],-1)-start
        out.append((*start,atan2(d.y,d.x),d.length))
    return out
def move(loop,objects,n,frames,phase=0):
    """Bake independent rigid transforms. Sample the closing pose once outside the playback range."""
    prior=[None]*len(objects)
    scene=bpy.context.scene
    start=scene.frame_start
    saved=scene.frame_current
    for tick in (range(frames+1) if frames else [0]):
        s=loop.distance*tick/max(frames,1)
        for i,(ob,(x,y,z,ang,length)) in enumerate(zip(objects,trainpose(loop,s+phase,n))):
            if prior[i] is not None:ang+=TAU*round((prior[i]-ang)/TAU)
            prior[i]=ang
            ob.location=(x,y,z)
            ob.rotation_euler[2]=ang
            ob.scale[0]=length
            if frames:
                for prop in ('location','rotation_euler','scale'):
                    if i<n and prop=='scale':continue
                    ob.keyframe_insert(data_path=prop,frame=tick+start)
                for c in ob.children:
                    if c.get('jl_layer','').endswith('axle'):
                        c.rotation_euler[1]=TAU*round(loop.distance/(WR*TAU))*tick/frames
                        c.keyframe_insert(data_path='rotation_euler',frame=tick+start)
    if frames:
        for ob in [o for item in objects for o in [item,*item.children]]:
            if ob.animation_data and ob.animation_data.action:
                act=ob.animation_data.action
                for lay in act.layers:
                    for strip in lay.strips:
                        for bag in strip.channelbags:
                            for fc in bag.fcurves:
                                for k in fc.keyframe_points:k.interpolation='LINEAR'
        scene.frame_set(saved)
    bpy.context.view_layer.update()

def set_up(loop,stock,frames):
    scene=bpy.context.scene
    parent=bpy.data.collections.new('Juniper | New railway')
    scene.collection.children.link(parent)
    ctrl=bpy.data.objects.new('Railway | Move all',None)
    parent.objects.link(ctrl)
    ctrl.location=scene.cursor.location.copy()
    ctrl.empty_display_size=.7
    cache={}
    def make(code):
        if code not in cache:cache[code]=anchored(RUNNERS[code](Builder()),code)
        ob=bpy.data.objects.new(code,None)
        ob.parent=ctrl
        parent.objects.link(ob)
        ob.empty_display_size=.16
        put_layers(parent,ob,code,cache[code])
        return ob
    for k,x,y,a in loop.parts:
        o=make(k);o.location=(x,y,0);o.rotation_euler.z=a
    train=[make(key) for key in stock]+[make('Drawbar') for _ in stock[1:]]
    bpy.context.view_layer.update()
    move(loop,train,len(stock),frames,.5*(loop.w-2*loop.r))
    if frames:scene.frame_end=max(scene.frame_end,scene.frame_start+frames-1)
    return ctrl

from bpy.props import IntProperty,EnumProperty,BoolProperty
class JUNIPER_OT_build(bpy.types.Operator):
    bl_idname='mesh.juniper_train'
    bl_label='Build a railway'
    bl_options={'REGISTER','UNDO'}
    radius:EnumProperty(name='Bend radius',items=[('6','6 m','Tight'),('9','9 m','Wide')])
    long:IntProperty(name='Straights along X',default=3,min=0,max=8)
    high:IntProperty(name='Straights along Y',default=3,min=0,max=8)
    rake:EnumProperty(name='Train',items=[('MILK','Milk run','Engine, saloon and milk wagon'),('POST','Mail train','Engine and two post wagons'),('FAIR','Fair day','Engine and three saloons'),('SOLO','Light engine','Engine only')])
    frames:IntProperty(name='Frames per lap',default=480,min=240,max=1440,step=24)
    rolling:BoolProperty(name='Bake motion',default=True)
    def invoke(self,context,event):return context.window_manager.invoke_props_dialog(self,width=380)
    def draw(self,context):
        box=self.layout
        for k in ('rake','radius','long','high','rolling','frames'):box.prop(self,k)
        r=int(self.radius)
        box.label(text=f'Centre lines {2*r+3*self.long} x {2*r+3*self.high} m')
        box.label(text='Southwest corner at 3D cursor')
    def execute(self,context):
        if context.mode!='OBJECT':
            self.report({'ERROR'},'Switch to Object Mode')
            return {'CANCELLED'}
        r=int(self.radius)
        route=Loop(0,0,2*r+3*self.long,2*r+3*self.high,r)
        stock={'MILK':['Pine','Saloon','Milk'],'POST':['Pine','Post','Post'],'FAIR':['Pine']+['Saloon']*3,'SOLO':['Pine']}[self.rake]
        root=set_up(route,stock,self.frames if self.rolling else 0)
        bpy.ops.object.select_all(action='DESELECT')
        context.view_layer.objects.active=root;root.select_set(True)
        self.report({'INFO'},'Built '+root.name)
        return {'FINISHED'}
class JUNIPER_PT_line(bpy.types.Panel):
    bl_idname='JUNIPER_PT_line'
    bl_label='Juniper Line'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Juniper'
    def draw(self,context):
        self.layout.operator('mesh.juniper_train',icon='CURVE_PATH')
        self.layout.label(text='Each build adds a separate loop.')
def register():
    for cls in (JUNIPER_OT_build,JUNIPER_PT_line):bpy.utils.register_class(cls)
def unregister():
    for cls in (JUNIPER_PT_line,JUNIPER_OT_build):bpy.utils.unregister_class(cls)
if __name__=='__main__':register()

