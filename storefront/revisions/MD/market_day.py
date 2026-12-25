# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Market Day. Build a freestanding produce stand with editable mesh layers."""
bl_info = {
    'name': 'Market Day | Produce Stand', 'author': 'Pajama Miniatures',
    'version': (1, 0, 2), 'blender': (5, 0, 0), 'category': 'Add Mesh',
    'location': '3D View > Sidebar > Market Day',
    'description': 'Add a striped produce stand at the 3D cursor and adjust its stock',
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
    name = 'MD | '+key
    existing = bpy.data.materials.get(name)
    if existing and existing.get('md_pigment') == PALETTE[key]:
        return existing
    m = bpy.data.materials.new(name)
    m['md_pigment'] = PALETTE[key]
    if not m.use_nodes:
        m.use_nodes=True
    tree=m.node_tree
    shader=tree.nodes.get('Principled BSDF')
    def setting(title,value):
        shader.inputs[title].default_value=value
    c=tint(PALETTE[key])
    glass=key in ('Pane','Clear','GreenGlass')
    alpha={'Pane':.205,'Clear':.123,'GreenGlass':.57}.get(key,1.0)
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
            mesh['md_layer']=name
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
        ob['md_layer']=layer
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

def fruit(b,kind,i=0,r=.046,detail=True):
    pear=kind=='Pear'
    col=(('Pear','PearSun','Pear','Pear','Citron') if pear else
         ('Apple','AppleShade','Apple','Blush','Apple','AppleShade','Apple'))[i%(5 if pear else 7)]
    shape=([(-.02,.34),(.18,.83),(.65,1),(.99,.84),(1.61,.46),(1.86,.35),(1.93,.19)]
           if pear else [(-.02,.29),(.21,.74),(.88,1),(1.29,.91),(1.62,.55),(1.54,.21)])
    if detail and not pear and r>.059:
        shape=[(-.02,.29),(.076,.55),(.21,.74),(.48,.90),(.88,.997),(1.19,.956),(1.39,.839),(1.548,.67),(1.62,.55),(1.614,.339),(1.54,.209)]
    b.turn(col,0,0,[(h*r,w*r) for h,w in shape],16 if detail and r>.059 else 9 if detail else 7,True)
    if detail or i%4==0:
        top=(1.83 if pear else 1.5)*r
        b.rod('Stem',(0,0,top-.08*r),(.17*r,0,top+r*.52),r*.075,5)
        if i%3==0 or detail:
            blade(b,'Leaf' if i%2 else 'Thyme',(.05*r,0,top+.14*r),(-1.09*r,.18*r,top+.52*r),.322*r,.15)

def root_crop(b,i=0,scale=1.0):
    s=scale
    b.turn('Carrot' if i%6!=4 else 'Squash',0,0,
           [(z*s,r*s) for z,r in [(0,.005),(.037,.014),(.14,.032),(.173,.032),(.185,.015)]],7,True)
    for j in range(4 if i%2 else 3):
        u,v=cos(j*2.4),sin(j*2.4)
        blade(b,('Leaf','Thyme','Sprig','Olive')[j],(0,0,.171*s),(.051*u*s,.051*v*s,(.24+.024*j)*s),.022*s,j*.8)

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

def bouquet(b,amount=9,kind=0,detail=True,stem=.38,spread=.124,base_ratio=.24):
    for i in range(amount):
        r=spread*sqrt(i/max(amount-1,1))
        ang=i*2.4+.27*kind
        x,y=r*cos(ang),r*sin(ang)
        c=(('Daisy','Maize','Daisy','Rose','Poppy'),('Pink','Berry','Rose','Pink','Daisy'),
           ('Violet','Daisy','Violet','Berry','Pink'))[kind%3][i%5]
        bloom(b,(-x*base_ratio,-y*base_ratio,0),(x,y,stem-.45*r+.015*sin(i*2)),c,.055 if detail else .062,detail)

def flower_pail(b,mat='Pewter',r=.137,h=.285):
    b.turn(mat,0,0,[(0,r*.68),(.035,r*.73),(h-.025,r*.96),(h-.021,r),(h,r),
                      (h+.004,r*.905),(h-.077,r*.87)],12)
    b.turn('Soil',0,0,[(h-.079,r*.86),(h-.066,r*.885)],12)
    b.band('Steel' if mat=='Pewter' else 'ClayRim',0,0,h-.035,r*.95,.007,12,4)

def box_tray(b,w,d=.475,h=.181,wood='Birch'):
    # Open crate with mitred corner posts, two plank courses and a slatted base.
    b.box('Grain',0,0,.011,w-.016,d-.016,.022,.012)
    for i in (-1,1):
        for j in (-1,1):
            b.box('Cut',i*(w*.5-.032),j*(d*.5-.032),h*.51,.032,.032,h-.022,.004)
        for j in range(2):
            z=.024+(h-.024)*(.25+j*.5)
            b.box(wood,0,i*(d*.5-.009),z,w,.018,(h-.024)*.439,.003)
            b.box(wood,i*(w*.5-.009),0,z,.018,d-.038,(h-.024)*.439,.003)
            for side in (-1,1):
                b.rod('Bronze',(side*(w*.5-.035),i*(d*.5-.005),z),
                      (side*(w*.5-.035),i*(d*.5+.002),z),.0045,6)
        b.box('Ash',0,i*(d*.5-.013),h-.006,w,.026,.012,.003)
        b.box('Ash',i*(w*.5-.013),0,h-.006,.026,d-.0515,.012,.003)

def stock(b,kind,w,d=.475,qty=.88,offset=0):
    if qty<=.001:
        return
    # The shallow insert supports the display. Sell from the front first.
    b.box('Oak',0,0,.0605,w-.102,d-.102,.077,.009)
    b.box('Loop',0,0,.108,w-.101,d-.101,.01804,.009)
    if kind=='Carrot':
        n=max(1,int((w-.071)/.071))
        for k in range(int(2*n*qty+.5)):
            i=k%n
            row=k//n
            with b.at((i-(n-1)/2)*.071,.001-row*.177,.12033+.00026*sin(i),.067*sin(k),-1.068):
                root_crop(b,k,.92)
    elif kind=='Bunch':
        for k in range(max(1,int(qty*3))):
            with b.at(0,.13-.13*k,.11,k*.3):
                bouquet(b,4,k+offset,False,.32+.03*k,.091)
    else:
        cols=max(1,int((w-.066)/.097))
        r=min(.046,(w-.072)/(2.15*cols))
        rows=4
        count=int(qty*cols*rows+.5)
        for k in range(count):
            i=k%cols
            row=k//cols
            x=(i-(cols-1)/2)*(2.13*r)
            y=(1.5-row)*.096
            ix=i+row*3+offset*5
            with b.at(x+.0015*cos(k*4.1),y+.002*sin(k),.117,2.39*ix,.07*cos(ix),.052*sin(ix)):
                fruit(b,kind,ix,r,False)
        if qty>.855 and kind!='Pear':
            for k in range(min(cols-1,count//4)):
                with b.at((k-(cols-2)/2)*r*2.13,.096 if k%2 else .0,.117+r*1.116,k*1.2):
                    fruit(b,kind,k+offset,r*.965,True)

def scale_station(b):
    b.box('Petrol',0,0,.038,.372,.302,.076,-.017)
    b.box('Brass',0,0,.084,.333,.265,.021,-.008)
    b.turn('Bottle',0,0,[(.088,.128),(.114,.131),(.186,.081),(.244,.075),(.259,.111)],12)
    with b.at(0,-.091,.195,0,pi/2):
        b.turn('Brass',0,0,[(0,.123),(.052,.129),(.069,.117)],24)
        b.turn('Cream',0,0,[(.066,.105),(.071,.105)],24)
        for i in range(-5,6):
            a=i*.385
            b.rod('Ink',(.078*sin(a),.078*cos(a),.073),(.096*sin(a),.096*cos(a),.073),.003,5)
        b.rod('Cherry',(0,0,.074),(.042,.062,.074),.0045,5)
        b.oval('Gold',0,0,.076,.011,.011,.008,8,4)
    b.turn('Brass',0,0,[(.252,.07),(.271,.093),(.327,.193),(.342,.197),
                         (.342,.18),(.285,.079)],20)
    b.band('Gold',0,0,.341,.189,.008,20)
    for x,s in [(-.121,1),(-.049,.74),(.017,.58)]:
        with b.at(x,-.204,0):
            b.turn('Bronze',0,0,[(a*s,f*s) for a,f in [(0,.032),(.044,.032),(.051,.015),(.065,.015),(.07,.022),(.081,.021)]],10)
            b.band('Gold',0,0,.033*s,.0317*s,.003,10,4)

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

PRESETS={
    'ORCHARD':('Orchard',2.76,4,'Poppy',1.0,.83,True),
    'ROOTS':('Root cellar',2.28,3,'Moss',.75,1.0,True),
    'FLORIST':('Flower shop',2.53,4,'Delft',.9,.94,False),
    'PACKING':('Closing time',1.95,3,'Maize',0.0,0.0,False),
}
STRIPES=('Poppy','Moss','Delft','Maize','Petrol','Berry')

def standard(key):
    _,width,count,stripe,reach,stocked,weigh=PRESETS[key]
    return dict(kind=key,width=width,count=count,stripe=stripe,reach=reach,stocked=stocked,weigh=weigh)

def seal(b,kind,w):
    for side in (-1,1):
        b.box('Linen',side*(.25+w*.137),-.381,.493,w*.274,.009,.011)
        b.box('Linen',side*(.199+w*.111),-.382,.458,w*.222,.009,.006)
        b.profile('Linen',[(side*.148,.49),(side*.18,.518),(side*.212,.49),(side*.18,.462)],-.389,-.378)
    if kind=='FLORIST':
        for i in range(7):
            a=i*TAU/7
            b.oval('Linen',.07*cos(a),-.381,.49+.07*sin(a),.032,.008,.032,7,4)
        b.oval('Linen',0,-.382,.49,.035,.008,.035,9,4)
    elif kind=='ROOTS':
        b.profile('Linen',[(-.036,.519),(.056,.545),(.083,.503),(-.06,.379)],-.386,-.375)
        for i in range(3):
            b.rod('Linen',(.024,-.381,.509),(.021+.039*i,-.381,.626-.021*i),.013,6)
    elif kind=='PACKING':
        for i in range(3):
            b.box('Linen',0,-.381,.422+i*.054,.226,.009,.037)
        for side in (-1,1):
            b.box('Linen',side*.083,-.382,.484,.021,.009,.181)
    else:
        for s in (-1,1):
            b.oval('Linen',s*.035,-.379,.462,.068,.008,.078,11,5)
        b.rod('Linen',(0,-.381,.512),(-.018,-.381,.61),.009,6)
        b.profile('Linen',[(.001,.557),(.034,.611),(.093,.618),(.061,.57)],-.388,-.375)

def stand(b,kind='ORCHARD',width=2.76,count=4,stripe='Poppy',reach=1.,stocked=.83,weigh=True):
    w=width
    edge=w/2-.109
    work=w-.284
    with b.section('Trestle'):
        for side in (-1,1):
            x=side*edge
            for y in (-.342,.342):
                b.box('Oiled',x,y,.05,.128,.133,.10,.014)
                b.box('Grain',x,y,1.079,.082,.085,2.051,.007)
                b.box('Brass',x,y,.123,.088,.089,.033,.005)
                b.box('Cut',x,y,1.89,.099,.1,.064,.005)
                b.beam('Grain',(x,y,1.625),(x-side*.348,y,2.006),.047,.061,.003)
            b.box('Oak',x,0,.664,.078,.754,.127,.006)
            b.box('Oak',x,0,.209,.071,.746,.075,.005)
            b.box('Oiled',x,0,2.028,.092,.996,.097,.005)
        for y in (-.31,.31):
            b.box('Oiled',0,y,.67,w-.235,.051,.145,.003)
            b.box('Cut',0,y,.186,w-.191,.048,.079)
            b.box('Oak',0,y,2.044,w-.126,.079,.094,.007)
        for i in range(4):
            b.box('Cut' if i%3 else 'Birch',0,(i-1.5)*.149,.239,w-.259,.144,.042,.003)
        for i in range(5):
            b.box(('Cut','Ash','Birch','Pine','Birch')[i],0,(i-2)*.151,.758,w-.088,.148,.066,.004)
        b.box('Oak',0,-.39,.719,w-.105,.038,.079,.005)
        for i in (-1,1):
            for j in (-1,1):
                b.rod('Brass',(i*edge,j*.38,.721),(i*edge,j*.419,.721),.011,8)
        # Half apron leaves the lower shelf usable from the back.
        b.box(stripe,0,-.367,.481,w-.293,.025,.403,.008)
        b.box('Linen',0,-.381,.312,w-.30,.009,.022)
        seal(b,kind,w-.565)
        for side in (-1,1):
            b.box('Ash',side*(w/2-.168),-.38,.47,.043,.024,.376)
    with b.section('Awning'):
        bands=int(w/.39)*2+1
        front=-.415-.462*reach
        top=2.172-.142*reach
        for side in (-1,1):
            x=edge*side
            b.beam('Grain',(x,-.452,2.048),(x,0,2.347),.061)
            b.beam('Grain',(x,.45,2.048),(x,0,2.347),.061)
            b.beam('Grain',(x,.452,2.057),(x,front,top-.047),.045,.055)
            b.beam('Bronze',(x,-.341,1.821),(x,front,top-.046),.026)
            b.rod('Oak',(x,0,2.048),(x,0,2.432),.038)
            b.oval('Brass',x,0,2.452,.046,.046,.059,10,5)
        b.rod('Oak',(-w*.5,.015,2.337),(w*.5,.015,2.337),.045)
        b.rod('Oak',(-w*.5,front+.035,top-.036),(w*.5,front+.035,top-.036),.026)
        for i in range(bands):
            x=w*((i+.5)/bands-.5)
            color=stripe if i%2==0 else 'Linen'
            lane=w/bands
            panel(b,color,x,lane,0,.492,2.40,2.143,.026)
            panel(b,color,x,lane,front,0,top,2.40,.026)
            hem(b,color,x,lane,front,top,.167)
            hem(b,color,x,lane,.492,2.143,.124)
            if reach<.55:
                r=.027+.036*(.55-reach)
                b.rod(color,(x-lane/2,front-.018,top-.046),(x+lane/2,front-.018,top-.046),r,10)
    if weigh:
        with b.section('Balance'):
            with b.at(work*.5-.218,.039,.791):
                scale_station(b)
    span=work-(.448 if weigh else 0)
    part=span/count
    for i in range(count):
        x=-work*.5+(i+.5)*part
        amount=max(0,min(1,stocked*(1 if i!=1 else .76)))
        name={'ORCHARD':('Apple','Pear','Apple','Pear'),'ROOTS':('Carrot','Carrot','Pear','Carrot'),
              'FLORIST':('Bunch',)*4,'PACKING':('Apple','Pear','Carrot','Pear')}[kind][i]
        width=min(.615,part-.023)
        with b.at(x,0,.791):
            if name=='Bunch':
                rad=min(.168,width*.407)
                with b.section('Containers'):
                    flower_pail(b,'Clay' if i%3==0 else 'Pewter',rad,.259+i%2*.068)
                if amount>.001:
                    with b.section('Produce'):
                        with b.at(0,0,.187+i%2*.068):
                            bouquet(b,max(1,round(amount*11)),i,True,.361+.057*(i%2),min(.165,width*.399))
            else:
                with b.section('Containers'):
                    box_tray(b,width,wood='Birch' if i!=1 else 'Cut')
                with b.section('Produce'):
                    stock(b,name,width,qty=amount,offset=i)
            if amount>0:
                with b.section('Price cards'):
                    b.box('Oak',0,-.28,.014,.109,.069,.028,.004)
                    b.box('Ash',0,-.269,.071,.147,.023,.112,.005)
                    b.box('Ink',0,-.283,.071,.132,.009,.096)
                    letters(b,['2','3','5','4'][i],0,-.29,.071,.064,'Linen',.72,.066)
    return b

def generate(settings,collection,location):
    b=Builder()
    stand(b,**settings)
    title='Stand | '+PRESETS[settings['kind']][0]
    ob=assemble(collection,title,b.pack(title),location)
    ob['md_generated']=1
    for k,v in settings.items():
        ob['stand_'+k]=v
    return ob

def change_preset(self,context):
    for key,value in standard(self.kind).items():
        if key!='kind':
            setattr(self,key,value)

class MARKETDAY_OT_stand(bpy.types.Operator):
    """Create one independent stand. Adjust from the last operation panel"""
    bl_idname='mesh.market_day_stand'
    bl_label='Add a produce stand'
    bl_options={'REGISTER','UNDO'}
    kind:bpy.props.EnumProperty(name='Preset',items=[(k,v[0],'') for k,v in PRESETS.items()],default='ORCHARD',update=change_preset)
    width:bpy.props.FloatProperty(name='Width',description='Overall stripe span in metres',min=1.8,max=2.88,default=2.76,subtype='DISTANCE')
    count:bpy.props.IntProperty(name='Containers',min=2,max=4,default=4)
    stripe:bpy.props.EnumProperty(name='Stripe',items=[(k,k,'') for k in STRIPES],default='Poppy')
    reach:bpy.props.FloatProperty(name='Shade extension',min=0.0,max=1.0,default=1.0,subtype='FACTOR')
    stocked:bpy.props.FloatProperty(name='Stock',description='Approximate fullness with a gap at the second pitch',min=0.0,max=1.0,default=.83,subtype='FACTOR')
    weigh:bpy.props.BoolProperty(name='Add scale',default=True)

    @classmethod
    def poll(cls,context):
        return context.mode=='OBJECT' and context.collection is not None and context.collection.is_editable

    def execute(self,context):
        options={k:getattr(self,k) for k in standard(self.kind)}
        root=generate(options,context.collection,context.scene.cursor.location.copy())
        for o in context.selected_objects:
            o.select_set(False)
        root.select_set(True)
        context.view_layer.objects.active=root
        return {'FINISHED'}

class MARKETDAY_PT_shelf(bpy.types.Panel):
    bl_idname='MARKETDAY_PT_shelf'
    bl_label='Produce stands'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Market Day'
    def draw(self,context):
        a=self.layout
        a.label(text='Add at the 3D cursor')
        for k,v in PRESETS.items():
            op=a.operator('mesh.market_day_stand',text=v[0])
            for name,value in standard(k).items():
                setattr(op,name,value)
        a.label(text='F9 to adjust the last stand.')
        a.label(text='Move the parent to place it.')

def menu(self,context):
    self.layout.operator('mesh.market_day_stand',text='Market Day | Produce Stand')

def register():
    bpy.utils.register_class(MARKETDAY_OT_stand)
    bpy.utils.register_class(MARKETDAY_PT_shelf)
    bpy.types.VIEW3D_MT_mesh_add.append(menu)

def unregister():
    bpy.types.VIEW3D_MT_mesh_add.remove(menu)
    bpy.utils.unregister_class(MARKETDAY_PT_shelf)
    bpy.utils.unregister_class(MARKETDAY_OT_stand)

if __name__=='__main__':
    register()
