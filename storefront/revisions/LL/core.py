# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Geometry primitives and original stroke lettering, with dimensions in metres."""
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
    name = 'LL | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('ll_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['ll_pigment'] = PALETTE[key]
    if not m.use_nodes:
        m.use_nodes=True
    tree=m.node_tree
    shader=tree.nodes.get('Principled BSDF')
    def setting(title,value):
        shader.inputs[title].default_value=value
    c=tint(PALETTE[key])
    glass=key in ('Pane','Clear','GreenGlass','Flint','SeaGlass','LeafGlass','RoofGlass','PoolWater')
    alpha={'Pane':.205,'Clear':.123,'GreenGlass':.57,'Flint':.325,'SeaGlass':.46,'LeafGlass':.092,'RoofGlass':.129,'PoolWater':.584}.get(key,1.0)
    metal = key in ('Brass','Gold','Iron','Pewter','Copper','Bronze','Steel','Tin','Rails')
    shiny = key in ('Apple','AppleShade','Pear','PearSun','Blush','Plum','Bottle','Bowl','Porcelain')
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

def stations_between(rows,n=6):
    """Interpolated sections keep the two faces of tapered shells apart."""
    return [tuple(a+(d-a)*i/n for a,d in zip(first,last))
            for first,last in zip(rows,rows[1:]) for i in range(n)] + [rows[-1]]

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

    @contextmanager
    def batch(self,name):
        old=getattr(self,'merged',None)
        self.merged=name
        try:
            yield self
        finally:
            self.merged=old

    def geometry(self,mat,vs,faces,smooth=False):
        coords,polys,indices,normals,slots=self.layers.setdefault(getattr(self,"merged",None) or self.layer,([],[],[],[],{}))
        k=len(coords)
        coords.extend(self.matrix @ Vector(v) for v in vs)
        mi=slots.setdefault(mat,len(slots))
        for face in faces:
            polys.append(tuple(i+k for i in face))
            indices.append(mi)
            normals.append(smooth)

    def skin(self,mat,rows,smooth=False):
        """Solid band with the same diagonal on corresponding faces and matched end strips."""
        n=len(rows[0])
        m=n//2
        end=(len(rows)-1)*n
        assert n==2*m and m>1
        faces=[]
        for j in range(0,end,n):
            for i in range(n):
                a=j+i
                b=j+(i+1)%n
                if i>=m:faces.extend([(a,b,a+n),(b,b+n,a+n)])
                else:faces.extend([(a,b,b+n),(a,b+n,a+n)])
        for i in range(m-1):
            q=(i,i+1,n-2-i,n-1-i)
            faces.extend([q[::-1],tuple(end+k for k in q)])
        self.geometry(mat,[v for row in rows for v in row],faces,smooth)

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
            mesh['ll_layer']=name
            result[name]=mesh
        return result

def assemble(collection,title,meshes,location=(0,0,0),rotation=0,root=None):
    if root is None:
        root=bpy.data.objects.new(title,None)
        root.empty_display_type='PLAIN_AXES'
        root.empty_display_size=.21
        collection.objects.link(root)
        root.location=location
        root.rotation_euler[2]=rotation
    for layer,mesh in meshes.items():
        ob=bpy.data.objects.new(title+' | '+layer,mesh)
        collection.objects.link(ob)
        ob.parent=root
        ob['ll_layer']=layer
    return root

def blade(b,mat,base,tip,width,angle=0):
    a,z=Vector(base),Vector(tip)
    u=(z-a).normalized()
    p=u.orthogonal().normalized()
    v=(p*cos(angle)+u.cross(p)*sin(angle))*width
    d=u.cross(v)*.26
    h=a.lerp(z,.43)
    b.geometry(mat,[a,h-v,h+d,h+v,z,h-d*.34],
               [(0,1,2),(0,2,3),(1,4,2),(2,4,3),(1,0,5),(0,3,5),(4,1,5),(3,4,5)],True)

def bloom(b,start,end,color='Rose',size=.053,detail=True):
    a,p=Vector(start),Vector(end)
    b.rod('Chive',a,p,.005 if detail else .007,5)
    d=p-a
    e=d.normalized()
    blade(b,'Sprig',a+.48*d,a+.80*d+Vector((.06,-.027,0)),.028,2)
    blade(b,'Basil',a+.29*d,a+.66*d+Vector((-.087,-.034,0)),.024)
    with b.at(matrix=Matrix.Translation(p)@e.to_track_quat('Z','Y').to_matrix().to_4x4()):
        if detail:
            for i in range(6):
                with b.at(az=i*pi/3,ry=-.21):
                    b.oval(color,size*.58,0,.002,size*.61,size*.34,size*.218,6,4)
        else:
            b.turn(color,0,0,[(-size*.52,size*.23),(0,size),(.021,size*.78)],7)
        b.oval('Pollen',0,0,size*.22,size*.39,size*.39,size*.27,7,4)

def hem(b,mat,x,w,y,top,h):
    arc=[(x+w*.5*cos(i*pi/10),top-h*.57-h*.43*sin(i*pi/10)) for i in range(11)]
    b.profile(mat,[(x-w/2,top),(x+w/2,top)]+arc,y-.009,y+.009)

def panel(b,mat,x,w,ya,yb,za,zb,t=.018):
    row=[(ya,za-t),(yb,zb-t),(yb,zb),(ya,za)]
    b.loft(mat,[[(u,y,z) for y,z in row] for u in (x-w/2,x+w/2)])

# Original shop lettering. Coordinates run from the foot to the cap line.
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


PALETTE.update(Bilberry='50426E', Forest='2E6A50', Raspberry='AE1C43', Rind='85A34B',
               Cocoa='542D21',SquashGreen='50715A',Crumb='EDAD56',Vanilla='FFE8A8',
               Wax='F6BD4D',Jam='942438',Caramel='BF7B40',Haricot='A1AE4A',
               Shallot='944661',Marmalade='F18219',Cloud='F6ECD6',Baize='497C64')
PALETTE.update(Skin='D28C63',Lids='AF603C',Cheeks='D8785D',Skin2='AE6D4A',Skin3='854734',
               Skin4='E4A074',PeachSkin='EB9067',Toffee='713524',Chocolate='402622',Eye='241718',
               Sienna='974628',Boot='603D31',Sole='352824',Denim='365969',Cloth='344756',
               Porcelain='FFF6D8',Navy='293C4A',Petal='D77862',Oat='E8D7B7',Twine='D4A350',Sand='E7B974',
               Mussel='223344',Collar='F1E5CC',Canvas='E9C997',Ochre='D68635',Apron='1F7568',
               LakeBlue='326B85',PineGreen='164D48',PierBlue='4E8190',Band='961F29',Cord='EBD196',
               Butter='F5CD7E',Leather='A26433',Caramel='BF7B40',
               Nail1='E5A680',Nail2='C88968',Nail3='A06150',Nail4='EDB58D')

def body(b,m,levels,n=16,smooth=True):
    # z, horizontal radius, depth radius, optional centre offset in Y and X
    b.loft(m,[[(rx*a+(offset[1] if len(offset)>1 else 0),ry*k+(offset[0] if offset else 0),z)
        for a,k in ring(n)] for z,rx,ry,*offset in levels],smooth)

def rib(b,m,z,rx,ry,t,cy=0):
    pts=[(rx*cos(i*TAU/20),cy+ry*sin(i*TAU/20),z) for i in range(21)]
    b.pipe(m,pts,t,6)

PALETTE.update(Skin5='CA825F',Skin6='AF734F',Skin7='9B573C',Skin8='DF9464',
               Nail5='DEA07E',Nail6='CE8A69',Nail7='B7705B',Nail8='F1AF85',
               Barista='844235',SiennaRed='913E26',Beeswax='E7A237',Wader='28534C',SoftGold='F4CF7B',
               ShadowBlue='243C51',Curls='3A211D',CoffeeBrown='503022',Plait='652D22',
               HatFelt='BD5938',Raincoat='D68529',CloudGrey='A99682',GardenBlue='28737A',
               ApronClay='A55039',EnamelBlue='48788C',VioletBrown='6D434E',ShellPink='F1C9AD')
PALETTE.update(
    Beam='325958', Rail='386863', Enamel='18746D', Gypsum='F5E9CF', Limestone='DBCAAC',
    Calcite='E3D6BB', Mortar='BAA991', Plaster='EBD1A4', Corn='DC9B53', Apricot='E1A367',
    Terracotta='B74E36', ApricotTile='D37851', Brick='A9533D', RedBrick='C0644A',
    Buff='D98763', Paprika='A04736', ClayTile='C56643', Charcoal='38474C',
    CopperRoof='3C796F', Copper='95603C', Patina='508B78', Verdigris='60987D',
    Slate='4F6777', Ridge='3F5564', Shingle='607888', Tin='90A09B', Silt='8C7865',
    Sash='EFF0D3', Pane='8FD1D9', Clear='BDE4E1', Lamp='FFCA82', Filament='FFEAAD',
    Tile='F3DBB7', Hearth='5D4B3B', GreenGlass='4D7144', Cork='BC8758', Rush='BA8E50',
    Basket='C48345', Candle='FFE8BC', LakeStone='A5917B', Rafter='723F2F', Sedge='74996D',
    Wine='894331', Oxblood='8C3023', Soda='82B49A', Pea='849747',
    Egg='E5B251', MilkBlue='65989E', TeaBlue='46808B', Cellar='7F5440',
    Marigold='F3AB32', Nectar='D89326', Flour='FFE8BE', PewterDark='576360'
)

def arch(b,mat,cx,z,r,h,t,y,depth,n=18,a=0,a2=pi):
    # Closed curved trim. The extrados and intrados meet on radial cuts.
    b.loft(mat,[[(cx+ra*cos(v),ya,z+he*sin(v)) for ra,he,ya in
                 ((r,h,y),(r,h,y+depth),(r-t,h-t,y+depth),(r-t,h-t,y))]
                for v in [a+(a2-a)*i/n for i in range(n+1)]])

def fanlight(b,cx,z,r,h,y,frame='Bottle',lights=8):
    outer=[(cx+(r-.044)*cos(i*pi/24),z+.008+(h-.049)*sin(i*pi/24)) for i in range(25)]
    with b.section('Glass'):
        b.profile('Pane',outer,y+.036,y+.06)
    arch(b,frame,cx,z,r,h,.071,y,.098,24)
    b.box(frame,cx,y+.048,z,r*2,.105,.081,.006)
    for k in range(1,lights):
        a=pi*k/lights
        b.rod(frame,(cx,y+.02,z),(cx+(r-.035)*cos(a),y+.02,z+(h-.032)*sin(a)),.019,6)
    arch(b,'Brass',cx,z,.307,.185,.039,y-.012,.044,12)
    b.oval('Gold',cx,y-.016,z+.018,.081,.044,.081,9,6)

def clock(b,cx,y,z,r):
    with b.at(cx,y,z,rx=pi/2):
        b.turn('Iron',0,0,[(-.04,r*1.118),(.057,r*1.118),(.101,r*1.06)],32)
        b.turn('Cream',0,0,[(.099,r),(.116,r)],32)
        b.band('Brass',0,0,.104,r,.027,32)
        for i in range(12):
            with b.at(az=i*pi/6):
                b.box('Iron',0,r*.806,.123,.028 if i%3==0 else .018,r*.16,.019)
        for a,length in [(pi*.409,r*.56),(-pi*.25,r*.77)]:
            b.rod('Iron',(-.07*sin(a),-.07*cos(a),.148),(length*sin(a),length*cos(a),.148),.021,7)
        b.rod('Brass',(0,0,.11),(0,0,.165),.023,9)
        b.oval('Gold',0,0,.169,.041,.041,.032)

def hanging(b,x,y,z,h=.6):
    b.rod('Iron',(x,y,z),(x,y,z-h+.023),.018)
    b.turn('Bottle',x,y,[(z-h,.193),(z-h+.028,.211),(z-h+.114,.081),(z-h+.198,.042)],16)
    b.band('Brass',x,y,z-h,.194,.014,16)
    b.oval('Lamp',x,y,z-h-.035,.092,.092,.108,12,7)

def placard(b,word,x,y,z,width,h,frame='Bottle',ink='Linen',edge='Brass',scale=.59):
    b.box(frame,x,y,z,width,.103,h,-.012)
    for side in (-1,1):
        b.box(edge,x,y-.055,z+side*(h/2-.043),width-.091,.018,.016)
        b.box(edge,x+side*(width/2-.047),y-.055,z,.016,.018,h-.071)
        b.oval(edge,x+side*(width/2-.117),y-.058,z,.027,.016,.027,8,4)
    cap=min(h*scale,(width-.34)/(.78*len(word)))
    letters(b,word,x,y-.054,z,cap,ink,.662,.062,.33)

def folded_roof(b,mat,nail,x0,x1,z0,z1,y0,y1,thick=.097,step=.52,flank='Beam',ribs=True):
    length=x1-x0
    gradient=(z1-z0)/length
    b.profile(mat,[(x0,z0-thick),(x1,z1-thick),(x1,z1),(x0,z0)],y0,y1)
    for y in [y0+.045,y1-.045]:
        b.profile(flank,[(x0-.003,z0-thick-.081),(x1,z1-thick-.081),(x1,z1-thick+.01),(x0-.003,z0-thick+.01)],y-.048,y+.048)
    if ribs:
        n=max(1,round((y1-y0)/step))
        for i in range(n+1):
            y=y0+.022+(y1-y0-.044)*i/n
            b.profile(nail,[(x0+.004,z0-.003),(x1,z1-.003),(x1,z1+.028),(x0+.004,z0+.028)],y-.018,y+.018)

def ridgecap(b,mat,x,z,y0,y1,slope=.51,r=.116):
    pts=[(x-r,z-r*slope-.017),(x,z-.012),(x+r,z-r*slope-.017),(x+r,z-r*slope+.054),
         (x+.033,z+.056),(x-.033,z+.056),(x-r,z-r*slope+.054)]
    b.profile(mat,pts,y0,y1)
    b.rod(mat,(x,y0,z+.06),(x,y1,z+.06),r*.419,12)

def spire(b,x,y,z):
    b.turn('Bottle',x,y,[(z-.054,.073),(z+.053,.106),(z+.117,.086),
                         (z+.166,.041),(z+.38,.031),(z+.51,.01)],10)
    b.oval('Brass',x,y,z+.267,.079,.079,.084,10,6)
    b.band('Gold',x,y,z+.123,.073,.015,10)

PALETTE.update(Flag='CBBAA4',Paving='D1C2AF',BuffStone='B8AB9B',Path='D8C9B4',PaleStone='DFD1BF',
               Kerb='BDAD98',Bed='8B7C6E',Setts='928981',Gutter='878079',Road='817B75',
               RoadDark='665F5C',Drains='514F4E',Stripe='DAD2BD',Binding='EDDDC3',
               Foliage='87943B',Tip='B2B846',PearLeaf='58793A',Fern='6F8E3E',Grape='415D31',
               PearBark='78543D',Sandstone='D5AE83',ClayPot='BA6547',Pave='C3AD90',
               Basin='66A5A1',Chalk='2F423E',AshGrey='989D96')
