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
    name = 'TW | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('tw_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['tw_pigment'] = PALETTE[key]
    if not m.use_nodes:
        m.use_nodes=True
    tree=m.node_tree
    shader=tree.nodes.get('Principled BSDF')
    def setting(title,value):
        shader.inputs[title].default_value=value
    c=tint(PALETTE[key])
    glass=key in ('SmokedGlass','Pane','Clear','GreenGlass','Flint','SeaGlass','LeafGlass','RoofGlass','PoolWater')
    alpha={'SmokedGlass':.29,'Pane':.205,'Clear':.123,'GreenGlass':.57,'Flint':.325,'SeaGlass':.46,'LeafGlass':.092,'RoofGlass':.129,'PoolWater':.584}.get(key,1.0)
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
            mesh['tw_layer']=name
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
        ob['tw_layer']=layer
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


from math import hypot, exp, atan, acos, asin, copysign
PALETTE.update(
    Flint='BAD0CD',RoofGlass='86B3C1',SeaGlass='489899',LeafGlass='99D1D2',PoolWater='5B9AA6',
    Inkwood='2A4747',Cypress='255D56',Lichen='87A78E',OldPine='558277',Reed='8BB098',
    ReedLight='B8CCB0',Euca='A4BDAA',TeaLeaf='437369',Pond='5F9C9D',Lido='3A7680',
    Canal='2B5A69',Storm='456073',DenimWash='668197',Wave='93B8C1',Harbor='7EA6A7',
    Mist='CAD7D1',Pool='A5C8CD',Glaze='478E8C',Foam='E0EBDF',GreenCeladon='A8C8A5',
    Lapis='37526B',Fig='69394D',FadedFig='90526A',Heather='977690',HeatherDust='B899A3',
    Crocus='BFACC0',Damson='714459',Maroon='893932',Madras='B75C43',Cayenne='BD5532',
    Pimento='CB6949',Terra='C47F5A',Loam='9B533A',Petra='D58C74',BuffRose='E3A594',
    BrickBlush='D6977B',ClayPink='E2B49F',Oatmilk='F4EBD8',Tusk='F6E5C6',Creamy='FFEED0',
    Ivory='FFF7E7',Twill='E3D3B4',Tweed='BDA27E',Jute='BF9365',CanvasRaw='E9CD99',
    Straw='E3BD78',CornSilk='F3CC8C',Saffron='E8A53C',SiennaGold='CE8B39',Butterscotch='DD9332',
    Loquat='E69548',Rosewood='7B4031',Beech='BE8759',Maple='D8A269',Rattan='CD985F',
    WoodWax='9B6243',Teak='B46E47',Cherrywood='915034',Walnut='74442E',WalnutShade='54392B',
    Fennel='7B934B',Dill='9AAF6C',Vine='447050',Laurel='365841',LeafMid='6E9C64',Haze='D5E1CD',
    SlateGreen='587267',BottleBlue='324C5D',Ironwork='3F4241',Wicker='BE8D59',SageGold='AA9858',
    SmokedGlass='8CC6CD',CloudCover='D8E5DD',DotRed='B84A30',Cameo='EBC9AB',Pottery='D6855C',
    DelftWhite='EBEEE3',LightBulb='FFD791',SunLit='FCE3AE',BlushWall='EBC7B0',TeaWall='BDD4BF',
    CreamWall='F3E3C9',BlueWall='C0D1D1',RyeWall='F0D4A2',RainWall='BCD0DA',LilacWall='D8C1C3',
    Clove='976354',PaleWillow='C7D8AE',WoolRose='C06D60',SofaSage='598370',Honeysuckle='F4B75F',
    PaperSky='B2C9C3',SandPaper='DACCB9',PinePaper='7C9891',NightPaper='627782',OchrePaper='DDA670',
    WestWall='A2BDB1',Agave='5F9282',CaramelLeather='B06B39',OrangePeel='EC8346',
    BlueInk='375272',BerryInk='A44754',Turmeric='D59836',Dove='E0DAD2',ShellPink='F1C9AD',
    SnowWhite='FEFBF2',DeepGrey='384347',SkyGrey='A9BEBC',Blonde='BC8149',Cinnamon='AC5536',
    SilverHair='97928B',BlackHair='2A2024',BrownHair='60372B',Chestnut='713723',Plait='4F322B',
    SoftRed='DF7756',Weft='D6996B',PineNeedle='294E45',NewLeaf='97AA49',Coffee='45302A',SlateBlue='5E7D8C')

def softrect(w,d,r,steps=5):
    r=min(r,w*.496,d*.496)
    return [((w/2-r)*(1 if j in (0,3) else -1)+r*cos((j+i/steps)*pi/2),
             (d/2-r)*(1 if j in (0,1) else -1)+r*sin((j+i/steps)*pi/2))
             for j in range(4) for i in range(steps+1)]
def outline(b,m,x,y,z,w,d,r,t,n=5):
    pts=[(x+u,y+v,z) for u,v in softrect(w,d,r,n)]
    b.pipe(m,pts+pts[:1],t,6)
def pad(b,m,x,y,z,w,d,h,r=.08,edge=.026,seam=None):
    edge=min(w*.224,d*.224,h*.451,edge)
    edge=max(edge,.0003)
    levels=[(-h/2,edge),(-h/2+.285*edge,edge*.31),(-h/2+edge,0),(h/2-edge,0),(h/2-.285*edge,edge*.31),(h/2,edge)]
    b.loft(m,[[(x+u,y+v,z+v0) for u,v in softrect(w-2*k,d-2*k,max(.002,r-k*.56),4)] for v0,k in levels],True)
    if seam:
        outline(b,seam,x,y,z+h/2-edge*.76,w-.001,d-.001,r,max(.002,min(edge*.161,.006)),4)
def closed(b,m,points,r,n=6):
    b.pipe(m,points+[points[0]],r,n)
def disc(b,m,x,y,z,r,h,n=32,bev=.006):
    v=min(bev,h*.29,r*.31)
    b.turn(m,x,y,[(z,r-v),(z+v,r),(z+h-v,r),(z+h,r-v)],n)
def curve(b,m,pts,r=.009,n=8):
    b.pipe(m,pts,r,n)
def bow(b,m,x,y,z,r,t,start=0,end=TAU,n=24):
    b.pipe(m,[(x+r*cos(start+(end-start)*i/n),y+r*sin(start+(end-start)*i/n),z) for i in range(n+1)],t)
def angled_disc(b,m,p,r,h,n=28,ang=0):
    with b.at(*p,az=ang,rx=pi/2):disc(b,m,0,0,0,r,h,n)
def blossom(b,x,y,z,r=.048,c='Ivory',ang=0):
    for i in range(5):
        with b.at(x,y,z,az=ang+i*TAU/5,ry=-.232):b.oval(c,.53*r,0,0,.61*r,.34*r,.21*r,8,5)
    b.oval('Pollen',x,y,z+.12*r,.31*r,.31*r,.25*r,8,5)