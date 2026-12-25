# SPDX-License-Identifier: GPL-3.0-or-later
"""Quayside | Model Boat Works. Procedural mesh construction, in metres."""
bl_info = {
    "name": "Quayside | Model Boat Works",
    "author": "Quayside",
    "version": (1, 0, 2),
    "blender": (3, 6, 0),
    "location": "3D Viewport > Sidebar > Quayside",
    "description": "Build a chamfered shopfront with two model boat displays",
    "category": "Add Mesh",
}

import bpy
import bmesh
import json
import uuid
from math import sin, cos, pi, atan2, sqrt, tan, radians
from mathutils import Vector, Matrix
from bpy.props import (FloatProperty, IntProperty, EnumProperty, BoolProperty,
                       PointerProperty)

TAU = 2*pi
JOIN = tan(pi/8)
HALF = 1.46
DEPTH = 1.20
PALETTES = {
    "MARINA": ("2b463b", "445847", "1a2e27", "87392e", "a84b36", "e7cc93", "e0c5a4"),
    "TIDAL":  ("254361", "395977", "182d44", "b07a36", "c9954d", "ffe2aa", "dfd0b6"),
    "FEN":    ("673534", "844746", "44252a", "387177", "508888", "ffdda0", "d8bb97"),
}
PRESETS = {
    "MARINA": (4.20, 5, 1.0, 0.0, 32.0),
    "TIDAL":  (3.25, 3, 0.0, 0.78, 0.0),
    "FEN":    (5.20, 7, 0.62, 1.0, 58.0),
}


def linear(code):
    def channel(i):
        c = int(code[i:i+2], 16)/255
        return ((c + 0.055)/1.055)**2.4 if c > .04045 else c/12.92
    return tuple(channel(i) for i in (0, 2, 4))


def material(name, code, kind="flat", power=0):
    """The viewport colour doubles as the portable glTF base colour."""
    color = linear(code)
    rough = {"brass": .34, "glass": .18, "iron": .43, "silk": .53,
             "timber": .49, "paint": .48}.get(kind, .74)
    metal = .78 if kind in ("brass", "iron") else 0
    alpha = .046 if kind == "glass" else 1.
    mat = bpy.data.materials.new("Quay / " + name)
    if bpy.app.version < (5, 0, 0):
        mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    link = nt.links.new
    bs = nodes.get("Principled BSDF")
    mat.diffuse_color = (*color, alpha)
    mat.metallic, mat.roughness = metal, rough
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Roughness"].default_value = rough
    if power:
        emit = bs.inputs.get("Emission Color") or bs.inputs.get("Emission")
        emit.default_value = (*color, 1)
        bs.inputs["Emission Strength"].default_value = power
    if kind == "glass":
        bs.inputs["Alpha"].default_value = alpha
        if hasattr(mat, "surface_render_method"):
            mat.surface_render_method = "BLENDED"
        else:
            mat.blend_method = "BLEND"
        if hasattr(mat, "use_transparency_overlap"):
            mat.use_transparency_overlap = False
    textures = {
        # scales in local metres, contrast, bump distance
        "rock": ((5, 6, 6), .26, .009),
        "paver": ((5, 6, 6), .32, .009),
        "paint": ((48, 26, 2.4), .33, .0038),
        "timber": ((1.3, 23, 30), .37, .0024),
        "lining": ((19, 13, 1.2), .25, .003),
        "canvas": ((23, 7, 8), .23, .0032),
        "pot": ((10, 10, 10), .45, .003),
        "brass": ((8, 8, 8), .42, .0014),
        "silk": ((3, 3, 4), .16, .001),
    }
    if kind in textures:
        scale, contrast, bump = textures[kind]
        def node(t, x, y):
            n = nodes.new(t)
            n.location = (x, y)
            return n
        coord = node('ShaderNodeTexCoord', -1320, 320)
        axes = node('ShaderNodeVectorMath', -1120, 320)
        axes.operation = 'MULTIPLY'
        axes.inputs[1].default_value = scale
        link(coord.outputs["Object"], axes.inputs[0])
        noise = node("ShaderNodeTexNoise", -925, 320)
        link(axes.outputs[0], noise.inputs["Vector"])
        noise.inputs["Scale"].default_value = 1.
        noise.inputs["Detail"].default_value = 5.
        noise.inputs["Roughness"].default_value = .66
        ramp = node("ShaderNodeValToRGB", -670, 340)
        link(noise.outputs[0], ramp.inputs[0])
        for i, stop in enumerate(ramp.color_ramp.elements):
            stop.position = .29+i*.42
            stop.color = (*[v*(1+contrast*(i*2-1)) for v in color], 1)
        link(ramp.outputs[0], bs.inputs["Base Color"])
        grit = node("ShaderNodeTexNoise", -920, -130)
        link(coord.outputs["Object"], grit.inputs["Vector"])
        grit.inputs["Scale"].default_value = 148 if kind != "canvas" else 380
        grit.inputs["Detail"].default_value = 2.
        coarse = node("ShaderNodeBump", -425, 30)
        coarse.inputs["Strength"].default_value = .56
        coarse.inputs["Distance"].default_value = bump
        link(noise.outputs[0], coarse.inputs["Height"])
        fine = node("ShaderNodeBump", -230, -255)
        fine.inputs["Strength"].default_value = .39
        fine.inputs["Distance"].default_value = bump*.34
        link(grit.outputs[0], fine.inputs["Height"])
        link(coarse.outputs[0], fine.inputs["Normal"])
        link(fine.outputs[0], bs.inputs["Normal"])
    return mat


def swatches(key):
    p = PALETTES[key]
    colors = {
        'Frame': (p[0],'paint'), 'Edge': (p[1],'paint'), 'Recess': (p[2],'paint'),
        'Canvas': (p[3],'canvas'), 'Selvedge': (p[4],'canvas'), 'Cord': (p[5],'silk'),
        'Lime': (p[6],'rock'), 'Oat': ('e8d1b4','rock'), 'Sand': ('ceb395','rock'),
        'Cap': ('f3dcba','rock'), 'Joint': ('a18b78','rock'), 'Base': ('b29c86','rock'),
        'Walk': ('a69a8b','paver'), 'Slate': ('908782','paver'),
        'Kerb': ('c3b09b','paver'), 'Damp': ('736a63','paver'), 'Seam': ('61554d',),
        'Roof': ('56645c','pot'), 'Soot': ('302c27','iron'), 'Bronze': ('805430','brass'),
        'Brass': ('d69c48','brass'), 'Gold': ('f3bd60','brass'),
        'Rub': ('b68852','timber'), 'Chalk': ('ffe1ab','silk'),
        'Oak': ('a66738','timber'), 'Ash': ('d8954b','timber'), 'Pear': ('bd7239','timber'),
        'Teak': ('79422a','timber'), 'Walnut': ('4c2c1d','timber'),
        'Lining': ('99623f','lining'), 'Burlap': ('b69a7f','silk'), 'Linen': ('f6da9d','silk'),
        'Sail': ('fff0c7','silk'), 'Blue': ('152e46','paint'), 'Keel': ('8e3b25','timber'),
        'Paper': ('edd3a3','silk'), 'Ink': ('61462b',), 'Pane': ('9bbabb','glass'),
        'Pot': ('b1623c','pot'), 'Rim': ('d38b59','pot'), 'Soil': ('382820','pot'),
        'Myrtle': ('536f36',), 'Sprout': ('91a747',), 'Leaf': ('394e28',),
        'Honey': ('d58a60',), 'NailHoney': ('e8ad8b',), 'NailCider': ('c68364',), 'Cider': ('ab6445',), 'Blush': ('c16b51',),
        'Pupil': ('241b18',), 'Pearl': ('fff2d6',), 'Fleece': ('968675',), 'Silver': ('c3b8a6',),
        'Chestnut': ('52271c',), 'Coffee': ('371c1b',), 'Rust': ('ae422a','silk'),
        'Brick': ('bc5034',), 'Ocean': ('254358','silk'), 'Cuff': ('4e6266',),
        'Boot': ('512e24',), 'Saddle': ('915033',), 'Denim': ('3d4b50','silk'),
        'Cotton': ('f6e3c4','silk'), 'Mustard': ('d89733','silk'), 'Ochre': ('ad641e',),
        'Sea': ('358587','silk'),
        'Bud': ('ddd2fc',), 'Flame': ('ffbb54','flat',4.5), 'Bulb': ('ffe0a2','flat',7.0)
    }
    return {k: material(k,*v) for k,v in colors.items()}


from collections import defaultdict
from itertools import chain

def refine(verts,faces):
    """One Catmull-Clark step on a closed cage, with an edge-use check."""
    def mean(points):
        return sum(points,Vector())/len(points)
    fpoints=[mean([verts[i] for i in face]) for face in faces]
    edgefaces=defaultdict(list)
    connected=defaultdict(set)
    incident=defaultdict(set)
    def key(a,b):return (a,b) if a<b else (b,a)
    for n,f in enumerate(faces):
        for a,b in zip(f,f[1:]+f[:1]):
            edgefaces[key(a,b)].append(n)
            connected[a].add(b)
            connected[b].add(a)
            incident[a].add(n)
            incident[b].add(n)
    points=[]
    for i,p in enumerate(verts):
        nb=connected[i]
        count=len(nb)
        assert count==len(incident[i]) and count>=3,(i,count,len(incident[i]))
        mid=mean([verts[k] for k in nb])
        fc=mean([fpoints[k] for k in incident[i]])
        points.append(((count-2)*p+mid+fc)/count)
    edges={}
    for k,pair in edgefaces.items():
        assert len(pair)==2,(k,pair)
        edges[k]=len(points)
        a,b=k
        points.append((verts[a]+verts[b]+fpoints[pair[0]]+fpoints[pair[1]])*.25)
    polys=[]
    for n,f in enumerate(faces):
        ix=len(points)
        points.append(fpoints[n])
        for j,a in enumerate(f):
            polys.append((a,edges[key(a,f[(j+1)%len(f)])],ix,edges[key(a,f[j-1])]))
    return points,polys

# Pose sets populated by figures.py.
FINGERS=('Little','Ring','Middle','Index','Thumb')
POSES=[
    tuple(((s*.30,-.056,1.068),(s*.157,-.284,1.04854),(-s*.19,-1,.175),(0,0,1),'tray') for s in (-1,1)),
    (((-.238,-.166,.938),(-.164,-.261,.858),(.399,-.781,-.636),(.823,-.40,.573),'paper'),
     ((.21,-.355,1.218),(.184,-.441,1.335),(-.216,-.602,.813),(-1.,.05,.049),'point'))]
HAND_SIZE=[.939,.852]

# Angles at the knuckle, middle and distal segment. The little finger curls first.
GRIPS={
    'offer':    ([(19.49,39.55,71.3),(-.639,20.99,59),(-1.47,18.18,57),(4.21,27.23,63.4)],
                 [(.076,.048,.014),(.084,.069,.043),(.0868,.097,.066),(.0851,.116,.076)]),
    'receive':  ([(4,28,43),(-3,16,29),(-8,6,18),(-5,1,21)],
                 [(.076,.048,.013),(.087,.071,.027),(.096,.099,.034),(.096,.111,.037)]),
    'basket':   ([(29,101,165),(27,108,174),(28,111,178),(29,102,166)],
                 [(.075,.041,.012),(.081,.056,.027),(.08,.065,.038),(.074,.072,.052)]),
    'cloth':    ([(27,93,149),(25,99,157),(23,102,163),(24,89,152)],
                 [(.076,.047,.014),(.077,.061,.046),(.062,.0745,.068),(.038,.0825,.08)]),
    'stems':    ([(19,78,142),(16,82,143),(15,85,149),(18,77,134)],
                 [(.077,.045,.011),(.074,.060,.043),(.060,.072,.066),(.047,.078,.078)]),
    'paper':    ([(9,29,61),(5,24,51),(0,19,43),(-3,15,37)],
                 [(.076,.047,.014),(.087,.069,.039),(.085,.085,.057),(.08,.093,.069)]),
    'crate':    ([(4,5,8),(3,3,3),(2,2,3),(1,1,1)],
                 [(.073,.046,.009),(.088,.067,.012),(.096,.092,.013),(.102,.112,.009)])
}

GRIPS.update(
    wave=([(-8,7,21),(-4,5,18),(-4,8,14),(-2,9,24)],
          [(.082,.045,.013),(.095,.058,.026),(.114,.077,.025),(.127,.092,.028)]),
    tray=([(6.86,7.92,12),(3.42,4.39,4.78),(1.5,2.47,4.47),(1.32,2.30,4.31)],
          [(.074,.041,.003),(.086,.058,.009),(.1,.078,.014),(.11,.088,.018)]),
    pot=([(6,18,35),(2,10,29),(1,7,26),(6,10,34)],
          [(.074,.053,.014),(.086,.074,.036),(.091,.096,.062),(.089,.116,.079)])
)

GRIPS['point']=([(35,83,135),(27,86,138),(26,79,117),(-3,2,5)],
       [(.077,.043,.013),(.079,.06,.036),(.073,.08,.055),(.059,.094,.063)])

class Sculpture:
    def __init__(self):
        self.vertices=[]
        self.faces=[]
        self.nails=set()
    def point(self,p):
        self.vertices.append(Vector(p))
        return len(self.vertices)-1
    def connect(self,prev,row,skip=()):
        assert len(prev)==len(row)
        for i in range(len(row)):
            if i not in skip:
                k=(i+1)%len(row)
                self.faces.append([prev[i],prev[k],row[k],row[i]])
    def close(self,row):
        self.faces.append(list(row))

    def fingertip(self,rings,thumb=False):
        """An inset patch follows the dorsal surface. No separate overlays."""
        a,b,c=rings
        self.connect(a,b,(4,5))
        self.connect(b,c,(4,5))
        outer=[a[4],a[5],a[6],b[6],c[6],c[5],c[4],b[4]]
        q=self.vertices
        centre=q[a[5]]*.2+q[b[5]]*.6+q[c[5]]*.2
        n=(q[b[5]]-q[b[1]]).normalized()
        middle=b[5]
        q[middle]=centre+n*.00036
        inner=[]
        for i,v in enumerate(outer):
            factor=(.59 if thumb else .65) if i%2==0 else .734
            if i in (3,7):factor=.78
            inner.append(self.point(centre.lerp(q[v],factor)+n*.00014))
        self.connect(outer,inner)
        for i in (0,2,4,6):
            self.nails.add(len(self.faces))
            self.faces.append([inner[i],inner[(i+1)%8],middle,inner[i-1]])

def sculpt_hand(b,j,side,skin):
    elbow,wrist,axis,normal,grip=POSES[j][(side+1)//2]
    origin=Vector(wrist)
    Y=Vector(axis).normalized()
    Z=(Vector(normal)-Y*Y.dot(Vector(normal))).normalized()
    X=Y.cross(Z)*(-side)
    cage=Sculpture()
    axes={}
    curls,thumb=GRIPS[grip]
    scale=HAND_SIZE[j]
    forward=lambda u,v,z:origin+(X*u+Y*v+Z*z)*scale
    # Rings use nine vertices across each broad surface and a midpoint on each side.
    def profile(center,xx,zz,w,h,roundness,knuckles=False):
        row=[]
        for sign in (1,-1):
            for index in (range(9) if sign==1 else range(8,-1,-1)):
                t=(index-4)/4
                a=abs(t)
                u=t*(.953+.066*roundness*(1-a))
                height=h*(1-(.25+.419*roundness)*a*a)
                if knuckles:
                    height=(.0172 if index%2 else .0124)*(.897 if index<2 else 1)
                    height*=scale
                bias=(.0041*a*a if knuckles else 0)
                row.append(cage.point(center+xx*(w*u)+zz*(sign*height+bias)))
            row.append(cage.point(center+xx*w*sign+(zz*.004 if knuckles else Vector())))
        return row
    e=Vector(elbow)
    arm=(origin-e).normalized()
    cross=(X-arm*arm.dot(X)).normalized()
    vertical=arm.cross(cross)
    if vertical.dot(Z)<0:vertical=-vertical
    old=None
    for t,w,h,r in [(min(.16,.039/(origin-e).length),.063,.061,0),(.464,.059,.053,0),(.758,.045,.041,.147),(.916,.041,.038,.457)]:
        section=profile(e.lerp(origin,t),cross.lerp(X,r).normalized(),vertical.lerp(Z,r).normalized(),w*scale,h*scale,1.)
        if old is not None:cage.connect(old,section)
        else:cage.close(section[::-1])
        old=section
    palm=[]
    for index,(v,w,h,bias,rnd) in enumerate([
            (.011,.041,.036,0,.90),(.024,.047,.035,.001,.66),
            (.047,.059,.032,.001,.38),(.066,.061,.026,-.001,.22),
            (.082,.061,.019,-.001,.03)]):
        blend=[.228,.053,0.,0.,0.][index]
        section=profile(forward(0,v,bias),X.lerp(cross,blend).normalized(),Z.lerp(vertical,blend).normalized(),w*scale,h*scale,rnd,index==4)
        cage.connect(old,section,(8,9) if index in (2,3) else ())
        old=section
        palm.append(section)
    def octagon(center,u,v,r,aspect=1):
        return [cage.point(center+(u*x+v*y*aspect)*r*scale) for x,y in
               [(-.742,.77),(0,1.058),(.742,.77),(1.06,0),(.749,-.766),(0,-1.05),(-.749,-.766),(-1.06,0)]]
    # Shared web at the base of the four digits.
    row=palm[-1]
    mids=[row[19]]+[cage.point((cage.vertices[row[i]]+cage.vertices[row[18-i]])*.5) for i in (2,4,6)]+[row[9]]
    for k in range(4):
        i=2*k
        edge=[row[i],row[i+1],row[i+2],mids[k+1],row[16-i],row[17-i],row[18-i],mids[k]]
        length=[.068,.086,.096,.088][k]
        width=[.0128,.0147,.0152,.0145][k]
        splay=[-.165,-.054,.031,.166][k] if grip in ('receive','wave') else [-.102,-.037,.017,.094][k] if grip in ('offer','paper') else [-.035,-.015,.013,.028][k]
        a1,a2,a3=[radians(v) for v in curls[k]]
        loc=forward((k-1.5)*.029,.082,[-.0002,-.001,-.001,.001][k])
        chain_centers=axes[FINGERS[k]]=[loc.copy()]
        if grip in ('basket','cloth','stems'):
            centre,depth,radius,arcs={
                'basket':(.091,.031,.026,[2.26,2.64,2.808,2.55]),
                'cloth':(.096,.036,.0327,[1.737,2.073,2.176,2.178]),
                'stems':(.099,.04,.036,[1.635,1.981,2.152,2.061])
            }[grip]
            if grip=='stems':
                radius=[.0283,.0299,.0305,.0308][k]
            start=-.048 if grip=='basket' else -.185
            tip=[]
            for fraction,ratio in [(.0,1.01),(.168,1.02),(.338,.98),(.501,.957),(.672,.911),(.786,.858),(.891,.78),(.958,.64),(1.,.364)]:
                angle=start+fraction*(arcs[k]-start)
                loc=forward((k-1.5)*(.029+.002*fraction),centre+radius*sin(angle),depth-radius*cos(angle))
                if fraction in (.338,.672,1.):chain_centers.append(loc.copy())
                target=octagon(loc,X,Z*cos(angle)-Y*sin(angle),width*ratio*.899,1.026)
                if fraction<=.786 or fraction==1.:
                    cage.connect(edge,target)
                if fraction>=.786:
                    tip.append(target)
                if fraction==.958:cage.fingertip(tip)
                edge=target
            cage.close(edge)
            continue
        # Two shoulder loops surround each flexion point. The tip rounds away from the nail.
        tip=[]
        for amt,a,z,ratio in [(.128,a1,a1,.996),(.289,a1,(a1+a2)*.5,1.019),
                (.243,a2,a2,.922),(.075,a2,(a2+a3)*.5,.94),(.15,a3,a3,.857),
                (.088,a3,a3,.731),(.057,a3,a3,.382)]:
            direction=(Y*cos(a)+Z*sin(a)+X*splay).normalized()
            loc+=direction*length*amt*scale
            if amt in (.289,.075,.057):chain_centers.append(loc.copy())
            vertical=Z*cos(z)-Y*sin(z)
            lateral=(X-(Y*cos(z)+Z*sin(z))*splay).normalized()
            target=octagon(loc,lateral,vertical,width*ratio,.952)
            if amt!=.15 and amt!=.088:
                cage.connect(edge,target)
            if amt in (.075,.15,.088):
                tip.append(target)
            if amt==.088:cage.fingertip(tip)
            edge=target
        cage.close(edge)
    # The thumb has its own side opening instead of sitting on the surface of the palm.
    a,m,d=palm[1:4]
    edge=[a[8],m[8],d[8],d[9],d[10],m[10],a[10],a[9]]
    points=[forward(.051,.044,0)]+[forward(*p) for p in thumb]
    direction=(points[-1]-points[-2]).normalized()
    points.append(points[-1]+direction*.008)
    axes['Thumb']=[points[i].copy() for i in (0,1,3,5)]
    lateral=Y.copy()
    tip=[]
    for i in range(1,len(points)):
        tang=(points[min(i+1,len(points)-1)]-points[i-1]).normalized()
        vertical=tang.cross(lateral)*(-side)
        if vertical.length<.001:
            vertical=Z.copy()
        vertical.normalize()
        lateral=(vertical.cross(tang)*(-side)).normalized()
        target=octagon(points[i],lateral,vertical,[.0,.019,.0184,.0175,.0151,.008][i],1.016)
        if i<=3:cage.connect(edge,target)
        if i>=3:tip.append(target)
        if i==5:cage.fingertip(tip,True)
        edge=target
    cage.close(edge)
    used=sorted(set(chain.from_iterable(cage.faces)))
    remap={v:i for i,v in enumerate(used)}
    points,polys=refine([cage.vertices[v] for v in used],[[remap[v] for v in f] for f in cage.faces])
    cursor=len(b.ids)
    b.mesh(skin,points,polys,True)
    shade=b.slots.setdefault('Nail'+skin,len(b.slots))
    for index,f in enumerate(cage.faces):
        if index in cage.nails:
            b.ids[cursor:cursor+len(f)]=[shade]*len(f)
        cursor+=len(f)
    assert cursor==len(b.ids)


class Build:
    """Groups are editable mesh assemblies. All coordinates are facade-local."""
    def __init__(self, ctx, config):
        self.scene = ctx.scene
        self.cfg = config
        self.uid = uuid.uuid4().hex
        self.col = bpy.data.collections.new('Quayside | Boat Works')
        self.col["quay_id"] = self.uid
        self.scene.collection.children.link(self.col)
        self.root = bpy.data.objects.new("Quayside | "+config['palette'].title(), None)
        self.col.objects.link(self.root)
        self.root.empty_display_size = .32
        self.root["quay_id"] = self.uid
        self.root["quay_settings"] = json.dumps(config)
        self.root["quay_version"] = "1.0.2"
        self.mats = {}
        self.frame = Matrix.Identity(4)
        self.section = self.root
        self.clear()

    def clear(self):
        self.v, self.f, self.ids, self.smooth = [], [], [], []
        self.slots = {}
        self.local = Matrix.Identity(4)

    def zone(self, name, origin=(0,0,0), angle=0):
        self.frame = Matrix.Translation(origin) @ Matrix.Rotation(angle,4,'Z')
        self.section = self.link_obj(name, None, self.root, self.frame)
        self.section.empty_display_size = .16

    def link_obj(self, name, data, parent, matrix):
        obj = bpy.data.objects.new(name, data)
        obj["quay_part"] = self.uid
        if data is not None:
            data["quay_part"] = self.uid
        self.col.objects.link(obj)
        obj.parent = parent
        obj.matrix_basis = matrix
        return obj

    def emit(self, name, bevel=.0, pivot=None):
        if not self.v:
            return
        if pivot is None:
            pivot = [(min(a)+max(a))*.5 for a in zip(*self.v)]
        center = Vector(pivot)
        me = bpy.data.meshes.new(name)
        me.from_pydata([p-center for p in self.v], [], self.f)
        for k in self.slots:
            me.materials.append(self.mats[k])
        me.polygons.foreach_set("material_index", self.ids)
        me.polygons.foreach_set("use_smooth", self.smooth)
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        bm.to_mesh(me)
        bm.free()
        me.update()
        ob = self.link_obj(name, me, self.section, Matrix.Translation(center))
        if bevel:
            if hasattr(me, 'use_auto_smooth'):
                me.use_auto_smooth = True
            mod = ob.modifiers.new("Eased edges", 'BEVEL')
            mod.width = bevel * (.915 if name.startswith("10  /") else .27 if name.startswith("11  /") else 1.)
            mod.segments = 2
            mod.limit_method = 'ANGLE'
            mod.angle_limit = .63
            mod.harden_normals = True
            mod.use_clamp_overlap = True
            ob.modifiers.new("Face normals", 'WEIGHTED_NORMAL')
        self.clear()
        return ob

    def mesh(self, m, pts, faces, smooth=False):
        start = len(self.v)
        self.v.extend(self.local @ Vector(p) for p in pts)
        slot = self.slots.setdefault(m, len(self.slots))
        for f in faces:
            self.f.append(tuple(start+i for i in f))
            self.ids.append(slot)
            self.smooth.append(smooth)

    def loft(self,m,rows,cap=False,wrap=False,smooth=False):
        n = len(rows[0])
        f = [(a*n+b,a*n+(b+1)%n,(a+1)*n+(b+1)%n,(a+1)*n+b)
             for a in range(len(rows)-1) for b in range(n if wrap else n-1)]
        if cap:
            f += [list(range(n-1,-1,-1)), list(range(n*(len(rows)-1),n*len(rows)))]
        self.mesh(m, [p for row in rows for p in row],f,smooth)

    def slab(self,m,xy,lo,hi):
        self.loft(m,[[(x,y,z) for x,y in xy] for z in (lo,hi)],True,True)

    def shape(self,m,xz,front,back):
        self.loft(m,[[(x,y,z) for x,z in xz] for y in (front,back)],True,True)

    def box(self,m,x,y,z,w,d,h):
        self.slab(m, [(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],z-h/2,z+h/2)

    def block(self,m,x0,x1,y0,y1,z0,z1):
        self.box(m,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,x1-x0,y1-y0,z1-z0)

    def tube(self,m,path,r,n=8):
        path = list(map(Vector,path))
        rows = []
        normal = None
        for i,p in enumerate(path):
            direction = (path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized()
            if normal is None:
                normal = direction.orthogonal().normalized()
            cross = direction.cross(normal).normalized()
            normal = cross.cross(direction).normalized()
            radius = r[i] if isinstance(r,(list,tuple)) else r
            rows.append([p+radius*(normal*cos(TAU*j/n)+cross*sin(TAU*j/n)) for j in range(n)])
        self.loft(m,rows,True,True,True)

    def rod(self,m,a,b,r,n=10):
        self.tube(m,[a,b],r,n)

    def turn(self,m,x,y,profile,n=24,soft=True):
        rows = [[(x+r*cos(TAU*i/n),y+r*sin(TAU*i/n),z) for i in range(n)] for z,r in profile]
        self.loft(m,rows,True,True,soft)

    def bead(self,m,x,y,z,r,h=None,n=12):
        h = r if h is None else h
        self.turn(m,x,y,[(z+h*sin(a*.48),r*cos(a*.48)) for a in range(-3,4)],n)

    def arc(self,m,x,y,z,ri,ro,d,t0=0,t1=pi,n=36):
        rows = [[(x+r*cos(t),yy,z+r*sin(t)) for r,yy in
                 ((ri,y-d/2),(ro,y-d/2),(ro,y+d/2),(ri,y+d/2))]
                for t in (t0+(t1-t0)*i/n for i in range(n+1))]
        if abs(abs(t1-t0)-TAU)<1.e-5:
            # A whole rim shares its first row with the last segment.
            faces=[(i*4+j,i*4+(j+1)%4,((i+1)%n)*4+(j+1)%4,((i+1)%n)*4+j)
                   for i in range(n) for j in range(4)]
            self.mesh(m,[p for line in rows[:-1] for p in line],faces)
        else:
            self.loft(m,rows,True,True)

    def light(self,name,pos,target,color,watts,size,span=None):
        if not self.cfg['lamps']:
            return
        data = bpy.data.lights.new(name, 'AREA' if target else 'POINT')
        data.color = color
        data.energy = watts
        transform = Matrix.Translation(pos)
        if target:
            transform @= (Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_matrix().to_4x4()
            data.size = size
            if span:
                data.shape = 'RECTANGLE'
                data.size_y = span
        else:
            data.shadow_soft_size = size
        self.link_obj(name, data, self.section, transform)

    def transform(self,x,y,z,angle=0,s=1):
        self.local = Matrix.Translation((x,y,z)) @ Matrix.Rotation(angle,4,'Z') @ Matrix.Scale(s,4)


    def masonry(self,side,w,straight=False):
        # Mitre wall bands, return walls and paving along the two corner bisectors.
        a = w/2
        left, right = int(side >= 0)*JOIN, int(side <= 0)*JOIN
        end_l, end_r = int(side==-1), int(side==1)
        if straight:
            left=right=end_l=end_r=0

        def course(m,y0,y1,z0,z1,margin=0,cut=None):
            def limits(y):
                return -a+left*y-margin*end_l, a-right*y+margin*end_r
            x0,x1 = limits(y0)
            u0,u1 = limits(y1)
            if cut:
                i, n, gap = cut
                x0,x1,u0,u1 = (x0+(x1-x0)*i/n+gap,x0+(x1-x0)*(i+1)/n-gap,
                                 u0+(u1-u0)*i/n+gap,u0+(u1-u0)*(i+1)/n-gap)
            self.slab(m,[(x0,y0),(x1,y0),(u1,y1),(u0,y1)],z0,z1)

        course('Joint',.015,DEPTH,3.70,3.97)
        course('Walnut',.02,DEPTH,.0,.18)
        course('Burlap',DEPTH-.085,DEPTH,.18,3.70)
        if side:
            self.box("Burlap",0,DEPTH-.10,1.99,w-1.10,.06,3.54)
        for s in (-1,1):
            sl = left if s<0 else right
            opening = a-.365 if side else .92
            def jamb(m,y0,y1,z0,z1,inset=0,margin=0):
                q0,q1 = a-y0*sl+margin*int(not sl), a-y1*sl+margin*int(not sl)
                self.slab(m,[(s*(opening+inset),y0),(s*q0,y0),
                             (s*q1,y1),(s*(opening+inset),y1)],z0,z1)
            jamb('Joint',.013,.49,.01,3.73)
            if not sl:
                jamb('Joint',.49,DEPTH,.01,3.73)
            else:
                # A return with a clipped edge behind each window recess.
                self.slab('Burlap', [(s*(opening-.025),.49),(s*(a-.49*sl),.49),
                           (s*(a-DEPTH*sl),DEPTH),(s*(opening-.17),DEPTH)],.17,3.71)
            for j in range(11):
                z = .004+j*.337
                shade = ('Lime','Lime','Oat','Lime','Sand','Lime','Oat')[(j+(s+1)*2+side)%7]
                jamb(shade,-.038-.009*(j%2),.095,z,z+.331, -.012 if not j%2 else 0,.014)
                if not sl:
                    for k in range(2):
                        y0,y1 = (.096,.65+(.15 if j%2 else -.10)) if k==0 else (.65+(.15 if j%2 else -.10),DEPTH)
                        self.box(shade,s*a,(y0+y1)/2,z+.1655,.076,y1-y0-.007,.331)
            jamb("Base",-.089,.14,.015,.36,-.033,.056)
            jamb("Cap",-.099,.14,.36,.416,-.041,.064)
            jamb("Sand",-.072,.14,.416,.48,-.022,.045)
            jamb("Lime",-.082,.135,3.49,3.705,-.022,.045)
        self.emit("01  /  Quoins and returns",.0085)
        course("Sand",-.09,.23,3.703,3.79,.09)
        course("Cap",-.148,.20,3.792,3.847,.148)
        count = 3 if not side else round(w/.85)
        for i in range(count):
            course("Oat" if i%3 else "Lime",-.108,.10,3.85,3.994,.108,(i,count,.003))
        course("Cap",-.165,DEPTH+.035,3.993,4.068,.165)
        course("Roof",-.19,DEPTH+.053,4.066,4.142,.19)
        course("Bronze",-.193,-.161,4.067,4.087,.195)
        course("Roof",-.106,.026,4.14,4.184,.1)
        self.emit("02  /  Copper coping and drip",.009)
        if self.cfg["paving"]:
            course('Seam',-1.60,DEPTH,-.178,-.033,.12)
            course("Damp",-1.82,-1.54,-.175,-.058,.12)
            for j in range(4):
                y0,y1 = -1.558+j*.408, -1.158+j*.408
                x = -a+left*y1-.12*end_l
                stop = a-right*y1+.12*end_r
                n = max(3,round((stop-x)/.66))
                strips = [x]+[x+(stop-x)*(i+(.22 if j%2 else -.16))/n for i in range(1,n)]+[stop]
                for i,(u,v) in enumerate(zip(strips,strips[1:])):
                    l = left*(y1-y0) if i==0 else 0
                    r = right*(y1-y0) if i==n-1 else 0
                    m = ("Walk","Walk","Slate","Walk","Kerb","Walk","Slate")[(i+3*j+side)%7]
                    self.slab(m,[(u-l+.004,y0),(v+r-.004,y0),(v-.004,y1),(u+.004,y1)],-.065,0)
            n = round((w+1.3)/.8)
            for i in range(n):
                course('Kerb',-1.84,-1.565,-.19,.008,.12,(i,n,.005))
            self.emit("03  /  Cut flags and kerb",.012)

    def panel(self,x,y,z,w,h,body='Frame'):
        self.box('Recess',x,y+.017,z,w,.06,h)
        self.box(body,x,y-.011,z,w-.094,.036,h-.096)
        for s in (-1,1):
            self.box('Edge',x+s*(w-.035)/2,y-.021,z,.028,.043,h-.014)
            self.box('Edge',x,y-.021,z+s*(h-.035)/2,w-.06,.043,.028)

    def window(self,side,w,panes):
        a = w/2-.343
        b = a-.189
        self.box("Recess",0,.056,.569,2*a,.16,.893)
        self.box("Base",0,.02,.116,2*a+.03,.26,.228)
        self.box("Recess",0,-.027,.275,2*a,.204,.115)
        self.box("Frame",0,-.021,.567,2*a,.199,.526)
        self.box("Edge",0,-.065,.864,2*a,.155,.088)
        self.box("Recess",0,-.059,.93,2*a+.03,.195,.075)
        self.box("Edge",0,-.069,.978,2*a+.067,.247,.048)
        self.box("Bronze",0,-.19,1.001,2*a+.075,.035,.021)
        n = round(w/1.3)
        for i in range(n):
            self.panel((i+.5)*2*b/n-b,-.14,.578,2*b/n-.055,.458)
        self.emit("04  /  Fielded panels",.007)
        self.box("Frame",0,.02,3.515,2*a,.205,.395)
        self.box("Recess",0,-.071,3.43,2*a,.069,.157)
        self.box("Edge",0,-.109,3.341,2*a+.04,.066,.058)
        for s in (-1,1):
            x = s*(a-.09)
            self.box("Recess",x,.02,1.847,.196,.238,3.317)
            self.box("Frame",x,-.099,1.825,.136,.039,3.183)
            self.box("Edge",x-s*.068,-.113,1.865,.023,.031,3.109)
            self.box("Frame",x,-.071,.389,.222,.202,.34)
            self.box("Edge",x,-.095,.568,.234,.182,.046)
            self.box("Edge",x,-.095,3.318,.24,.183,.062)
            self.box("Walnut",s*(b+.018),.53,2.224,.084,.95,2.45)
            for j in range(5):
                self.box("Lining",s*(b-.026),.149+j*.208,2.208,.011,.203,2.418)
            self.box("Teak",s*(b-.044),1.013,2.207,.044,.046,2.42)
            self.box("Bronze",s*(b-.021),-.049,1.965,.021,.043,1.91)
        self.box('Frame',0,-.008,2.905,2*b,.165,.098)
        self.box('Edge',0,-.085,2.918,2*b,.036,.028)
        self.box('Brass',0,-.065,2.855,2*b,.05,.014)
        for i in range(1,panes):
            self.box("Frame",-b+i*2*b/panes,-.008,3.123,.043,.101,.357)
        self.box('Oak',0,.538,.977,2*b+.076,1.175,.08)
        for i in range(5):
            self.box(('Pear','Oak','Oak','Pear','Oak')[i],0,.10+.222*i,1.02,2*b,.219,.026)
        self.box("Walnut",0,.51,3.374,2*b,1.19,.07)
        self.box("Teak",0,1.009,1.071,2*b,.048,.091)
        self.box("Ash",0,1.001,1.122,2*b,.05,.015)
        self.emit("05  /  Joinery and transom",.0045)
        for s in (-1,1):
            x = s*(a-.09)
            for z in (.373,.481,1.12,2.755,3.172):
                y = -.167 if z<.5 else -.115
                self.rod("Bronze",(x,y,z),(x,y-.006,z),.012)
            for j,(dz,dx,span) in enumerate(((.196,.023,.046),(.217,.044,.019),(.364,.061,.031),
                                               (.538,.033,.029),(.575,.063,.042),(.948,.044,.038),
                                               (1.023,.056,.108),(1.154,.058,.032))):
                if s==side and j%3: continue
                y= -.17226 if dz<.549 else (-.18625 if dz<.591 else (-.15675 if dz<.961 else -.11876))
                u=x-s*dx
                top=dz+span
                pts=[(u,y,dz),(u+.008,y,dz+.28*span),(u+.004,y,top),(u-.006,y,top-.01),
                     (u-.002,y,dz+.42*span),(u-.009,y,dz+.2*span)]
                self.shape("Rub",[(p[0],p[2]) for p in pts],y,y+.0011)
        self.emit("05b /  Pins and wear")
        if self.cfg["glazing"]:
            self.mesh("Pane",[(-b,.01,1.03),(b,.01,1.03),(b,.01,3.32),(-b,.01,3.32)],[(0,1,2,3)])
            self.emit("06  /  Window glass").display_type="WIRE"
        self.light("Case light",(0,.29,2.823),(0,.74,1.17),(1,.715,.408),18,2*b*.66,.19)

    def awning(self,w,extension):
        # The roller stays in place. Fabric not in use builds up around its core.
        a = w/2-.315
        r = .083+.036*(1-extension)
        y0,z0 = -.193,3.517
        y1,z1 = y0-.093-.991*extension, z0+.014-.464*extension
        self.rod("Canvas",(-a,y0,z0),(a,y0,z0),r,36)
        for s in (-1,1):
            self.box("Soot",s*(a+.037),-.13,3.534,.067,.238,.279)
            self.rod("Bronze",(s*(a-.036),y0,z0),(s*(a+.078),y0,z0),r+.006,30)
            self.rod("Brass",(s*(a+.077),y0,z0),(s*(a+.104),y0,z0),.058,18)
            for j in (-1,1):
                self.rod('Brass',(s*(a+.038),-.244,z0+j*.09),(s*(a+.038),-.260,z0+j*.09),.014)
        if extension < .035:
            self.rod("Selvedge",(-a,y0-.065,z0-.059),(a,y0-.065,z0-.059),.027,18)
            self.rod("Cord",(-a,y0-.083,z0-.077),(a,y0-.083,z0-.077),.005)
            self.emit("07  /  Stowed awning")
            return
        self.rod("Selvedge",(-a,y1,z1),(a,y1,z1),.043,24)
        for s in (-1,1):
            x = s*(a-.037)
            self.box("Bronze",x,-.135,2.69,.094,.088,.244)
            self.rod("Bronze",(x,-.171,2.696),(x,y1,z1),.027,12)
            self.rod("Brass",(x,-.171,2.696),(x,(y1-.171)*.5,(z1+2.696)*.5),.034)
            for y,z in ((-.18,2.695),(y1,z1)):
                self.rod("Bronze",(x-.063,y,z),(x+.063,y,z),.051,16)
                self.rod("Gold",(x-.069,y,z),(x+.069,y,z),.029)
        n = round(2*a/.36)
        drop = .075+.084*extension
        def fabric(u,t,hem=0):
            return (-a+2*a*u, y0-.035+(y1-y0+.035)*t,
                    z0+r*.885+(z1+.039-z0-r*.885)*t-.038*extension*sin(t*pi)
                    -.009*(sin(pi*u*n)**2)*sin(t*pi)+hem)
        for k in range(n):
            self.loft("Canvas", [[fabric((k+i/6)/n,j/12) for i in range(7)] for j in range(13)])
            self.tube("Selvedge",[fabric(k/n,j/12,.001) for j in range(13)],.004,6)
            edge = []
            for j in range(13):
                u = j/12
                x = -a+2*a*(k+u)/n
                edge.append((x,y1-.046-.01*sin(pi*u),z1-drop-.048*(sin(pi*u)**.56)))
            self.loft("Canvas",[[(x,y1-.039,z1+.012) for x,y,z in edge],edge])
            self.tube("Cord",edge,.006,7)
        self.tube("Selvedge",[fabric(1,j/12,.001) for j in range(13)],.005,6)
        self.emit("07  /  Canvas and stays")


    def entry(self):
        spring = 2.682
        for s in (-1,1):
            self.box("Frame",s*.867,.041,1.456,.124,.23,2.54)
            self.box("Edge",s*.848,-.076,1.45,.041,.026,2.543)
            self.box("Bronze",s*.924,-.043,1.56,.018,.03,2.31)
            self.box("Walnut",s*.896,.392,1.49,.08,.76,2.48)
            self.box("Joint",s*.894,.056,3.194,.136,.11,1.02)
            self.box("Cap",s*.988,-.078,spring-.034,.194,.129,.086)
        # Spandrels above the ring.
        for s in (-1,1):
            cut = [(s*.918*cos(t*pi/48),spring+.918*sin(t*pi/48)) for t in range(25)]
            self.shape('Lime',cut+[(0,3.736),(s*.918,3.736)],.012,.31)
        self.box("Recess",0,.014,spring-.035,1.819,.196,.105)
        self.box("Edge",0,-.073,spring-.067,1.81,.059,.034)
        self.arc("Frame",0,.01,spring,.782,.911,.216)
        self.arc("Brass",0,-.084,spring,.771,.788,.031)
        self.arc("Frame",0,-.004,spring,.274,.306,.077)
        for i in (1,2,3,4):
            t = pi*i/5
            self.rod("Frame",(.291*cos(t),-.007,spring+.291*sin(t)),(.783*cos(t),-.007,spring+.783*sin(t)),.019)
        for i in range(13):
            self.arc("Cap" if i==6 else ("Oat","Lime","Oat")[i%3],0,-.046-.016*(i==6),spring,
                     .909,1.08 if i==6 else 1.057,.146,i*pi/13+.003,(i+1)*pi/13-.003,5)
        self.arc("Sand",0,-.058,spring,1.05,1.075,.123)
        self.emit("08  /  Fanlight and voussoirs",.005)
        if self.cfg['glazing']:
            self.mesh('Pane',[(.795*cos(i*pi/32),.051,spring+.795*sin(i*pi/32)) for i in range(33)],[range(33)])
            self.emit("09  /  Fanlight glass").display_type="WIRE"
        for s in (-1,1):
            angle = -radians(self.cfg["door"]) if s>0 else 0
            x0 = s*.81
            self.transform(x0,.068,.204,angle)
            x = -s*.404
            for c in (x-.339,x+.339):
                self.box("Frame",c,0,1.204,.13,.100,2.402)
                self.box("Edge",c-.052*s,-.046,1.203,.016,.017,2.392)
            self.box("Frame",x,0,.133,.57,.1,.255)
            self.box("Frame",x,0,.852,.57,.1,.139)
            self.panel(x,-.014,.522,.563,.538)
            self.box("Frame",x,0,2.31,.562,.1,.18)
            self.box("Frame",x,0,1.559,.034,.07,1.351)
            for height in (1.358,1.788):
                self.box("Frame",x,0,height,.572,.072,.037)
            self.box('Bronze',x,-.055,.092,.754,.017,.119)
            self.box('Brass',x,-.064,.142,.748,.006,.009)
            for c in (x-.351,x+.351):
                self.rod("Gold",(c,-.061,.092),(c,-.07,.092),.009)
            handle = -s*.737
            self.box('Bronze',handle,-.057,1.012,.076,.024,.352)
            for z in (.89,1.136):
                self.rod("Brass",(handle,-.059,z),(handle,-.092,z),.036,16)
                self.rod("Gold",(handle,-.082,z),(handle,-.149,z),.019)
                self.bead('Gold',handle,-.146,z,.023)
            self.rod("Brass",(handle,-.15,.89),(handle,-.15,1.136),.016,16)
            self.rod("Soot",(handle,-.063,.85),(handle,-.074,.85),.012)
            for z in (.31,1.26,2.134):
                self.rod("Brass",(0,-.047,z),(0,-.047,z+.119),.016)
            if s > 0:
                # Abrasion along the opening stile and the edge above the kick plate.
                for i,(u,v,h) in enumerate(((.8,.254,.081),(.802,.31,.028),(.79,.848,.064),
                                          (.803,1.11,.105),(.691,.418,.062),(.702,.167,.028),
                                          (.774, .173,.02),(.798,1.193,.023))):
                    self.shape("Rub",[(-u,v),(-u+.006,v+h*.43),(-u+.016,v+h*.57),
                                     (-u+.008,v+h),(-u-.002,v+h*.46)],-.055,-.049)
            if self.cfg['glazing']:
                self.mesh("Pane",[(xx,.009,zz) for xx,zz in
                                ((x-.28,.90),(x+.28,.90),(x+.28,2.23),(x-.28,2.23))],[(0,1,2,3)])
            self.emit("10  /  "+("Swing leaf" if s==1 else "Fixed leaf"),.003,(x0,.068,.204))
        # Scuffed approach on the side of the swinging door.
        for i in range(8):
            self.box("Oak" if i%3 else "Pear",-.7+.2*i,.595,.193,.197,1.137,.025)
        self.box("Bronze",0,.003,.205,1.769,.087,.024)
        for j in range(2):
            limit = 1.033+.136*j
            y = -.306-.345*j
            z = .20-.097*j
            rows=[]
            for k in range(49):
                x = limit*(k/24-1)
                dip = .018*max(0,1-((x-.411)/.405)**2)**2
                rows.append([(x,y+.33,-.031),(x,y,-.031),(x,y,z-.033-dip),
                             (x,y+.016+dip,z-.008-dip),(x,y+.039+dip,z-dip),(x,y+.35,z)])
            self.loft("Base" if j==0 else "Sand",rows,True,True)
        for i,(x,z) in enumerate(((.312,.057),(.364,.056),(.476,.044),(.54,.052),(.145,.049))):
            self.shape("Joint",[(x,z),(x+.023,z+.004),(x+.04,z+.022),(x+.013,z+.015)],-.6516,-.641)
        self.emit("11  /  Worn threshold",.004)
        self.wear()
        # Recessed bookcase seen through the partly open door
        self.box('Walnut',0,1.086,1.949,1.833,.065,3.575)
        for k in range(6):
            z = .566+.389*k
            self.box("Teak",0,.936,z,1.66,.336,.045)
            for i in range(6):
                x = -.669+.253*i
                if (k+i)%5==0:
                    continue
                if (k+i)%3:
                    self.turn("Blue" if i%3 else "Bronze",x,.913,[(z+.0219,.066),(z+.18,.067),(z+.21,.041),(z+.264,.04)],12)
                    self.box("Paper",x,.847,z+.12,.071,.012,.061)
                else:
                    self.box("Oak",x,.923,z+.093,.23,.2,.142)
                    self.box("Brass",x,.817,z+.09,.057,.017,.034)
        self.emit("12  /  Stores",.005)
        self.light("Entrance",(.27,.55,2.566),(-.22,.85,.455),(1,.532,.23),14,.35)
        self.light("Fanlight pool",(-.22,.338,2.986),(0,1.08,3.02),(1,.548,.221),10,.422)
        self.lantern()
        self.shingle()
        self.planter()

    def wear(self):
        # Short strokes follow contact surfaces, kept off pristine upper panels.
        def mark(x,y,z,w,h):
            outline = [(0,.44),(.195,.28),(.211,0),(.28,.184),(.55,.23),(.62,0),
                       (.7,.324),(1,.455),(.93,.61),(.78,.56),(.671,.97),(.617,.78),
                       (.398,.556),(.301,.831),(.279,.668)]
            pts=[(x+u*w,y,z+v*h) for u,v in outline]
            self.shape("Rub",[(p[0],p[2]) for p in pts],y,y+.0015)
        for u,v,w,h in ((-.864,.237,.021,.179),(-.839,.21,.013,.114),(-.866,.394,.009,.093),
                        (.832,.209,.026,.221),(.86,.219,.006,.093),(.831,1.063,.014,.089),
                        (.836,.443,.008,.079),(.846,.212,.018,.087),(-.856,1.254,.011,.042)):
            mark(u,-.08929,v,w,h)
        self.transform(.81,.068,.204,-radians(self.cfg["door"]))
        for x,z,w,h in ((-.604,.238,.068,.007),(-.798,.215,.013,.142),(-.379,.153,.1,.007),
                        (-.594,.169,.041,.011),(-.772,.681,.008,.092),(-.803,1.19,.019,.13),
                        (-.722,1.219,.013,.051),(-.76,1.197,.043,.008),(-.16,.228,.043,.01),
                        (-.425,.89,.129,.009),(-.602,.891,.074,.006),(-.71,1.074,.007,.085)):
            mark(x,(-.0693 if -.777<=x<-.703 and .837<z<1.187 else (-.05485 if -.804<x<-.782 else -.05035)),z,w,h)
        self.emit("11b /  Exposed oak")
    
    def lantern(self):
        x,y = -1.179,-.308
        self.box("Bronze",x,-.094,2.329,.085,.118,.459)
        self.tube("Soot",[(x,-.137,2.189),(x,-.242,2.176),(x,y,2.241),(x,y,2.344)],.023)
        self.bead("Bronze",x,y,2.241,.054,.073)
        self.turn("Bronze",x,y,[(2.286,.062),(2.319,.121),(2.347,.121)],6,False)
        self.turn("Flame",x,y,[(2.347,.099),(2.615,.146)],6,False)
        for i in range(6):
            t = TAU*i/6
            self.rod("Soot",(x+.104*cos(t),y+.104*sin(t),2.343),(x+.15*cos(t),y+.15*sin(t),2.632),.012)
        self.turn("Bronze",x,y,[(2.612,.167),(2.634,.179),(2.659,.158),(2.77,.049),(2.793,.049)],6,False)
        self.turn("Brass",x,y,[(2.632,.18),(2.645,.18)],6,False)
        self.bead("Soot",x,y,2.823,.03,.053)
        self.emit("13  /  Pier lantern",.003)
        self.light("Porch pool",(x,y-.18,2.45),None,(1,.52,.17),16,.151)

    def shingle(self):
        # Gilded perch on a projecting bracket.
        x=1.19
        self.box("Soot",x,-.093,2.956,.091,.115,.462)
        self.rod("Soot",(x,-.145,3.109),(x,-.992,3.109),.023)
        self.tube("Bronze",[(x,-.15,2.827),(x,-.197,2.972),(x,-.28,3.06),(x,-.432,3.106)],.018)
        self.bead("Gold",x,-.995,3.109,.042)
        self.transform(x,-.629,2.65,radians(-38))
        self.rod("Soot",(-.169,0,.45),(.169,0,.45),.015)
        for u in (-.14,.14):
            self.rod("Bronze",(u,0,.077),(u,0,.452),.009)
            for j in range(4):
                self.bead("Brass",u,0,.197+j*.069,.013,.02,8)
        self.shape("Oak",[(-.318,.012),(-.23,.104),(-.119,.149),(.009,.14),(.16,.092),(.222,.046),
                         (.361,.132),(.319,.015),(.359,-.1),(.219,-.056),(.069,-.13),(-.119,-.138),
                         (-.233,-.081)],-.042,.042)
        self.shape("Teak",[(-.133,.131),(-.06,.2),(.038,.182),(.13,.093)],-.022,.022)
        for s in (-1,1):
            self.rod("Gold",(-.211,s*.040,.042),(-.211,s*.056,.042),.026,18)
            self.rod("Soot",(-.211,s*.055,.042),(-.211,s*.061,.042),.014)
            for i in range(4):
                u = -.143+.082*i
                self.tube('Brass',[(u+.028*cos(t*pi/10),s*.044,.1*sin(t*pi/10)) for t in range(-4,5)],.005)
            self.tube("Gold",[(-.293,s*.044,.016),(-.224,s*.044,.089),(-.114,s*.044,.127),
                            (.009,s*.044,.121),(.155,s*.044,.076),(.216,s*.044,.037)],.005)
        self.emit("14  /  Carved perch",.004)

    def planter(self):
        self.transform(-1.407,-.494,0)
        self.turn('Pot',0,0,[(-.0001,.155),(.042,.183),(.074,.179),(.401,.246),(.475,.236)],32)
        self.turn('Rim',0,0,[(.399,.25),(.425,.263),(.477,.264),(.492,.249),(.488,.226),(.455,.224)],32)
        self.turn('Soil',0,0,[(.455,.223),(.474,.22)],28)
        self.emit("15  /  Clay pot",.005)
        self.transform(-1.407,-.494,0)
        for i in range(29):
            t = i*2.4
            radius = sqrt((i+1)/29)
            length = .689-.338*radius**2+.095*sin(i*1.79)
            def stem(u):
                r = radius*(.091+.259*u**1.52)
                return Vector((r*cos(t),r*sin(t),.47+u*length))
            self.tube("Leaf",[stem(j/6) for j in range(7)],[.007,.006,.005,.004,.003,.002,.001],5)
            for j in range(14):
                u=.19+.057*j
                root=stem(u)
                for s in (-1,1):
                    a = j*1.419+i+s*pi/2
                    v = Vector((cos(a),sin(a),0))
                    cross=Vector((-sin(a),cos(a),0))
                    tip = root+v*(.041+.028*u)+Vector((0,0,.066-.013*radius))
                    mid=(tip+root)*.5+Vector((0,0,.014))
                    self.mesh(("Sprout" if j>10 else ("Leaf","Myrtle","Myrtle")[i%3]),
                              [root,mid+cross*.011,tip,mid-cross*.011,mid+Vector((0,0,.004))],
                              [(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
            if i%4==0:
                for j in range(3):
                    self.bead("Bud",*stem(.92+j*.045),.011,.017,6)
        self.emit("16  /  Rosemary")


    def yacht(self,w):
        size = min(.937,(w-1.17)/2.77)
        def place():
            self.transform(-.343*size,.401,1.0327,.225,size)
        place()
        self.box("Walnut",0,0,.024,1.217,.461,.048)
        self.box("Pear",0,0,.057,1.173,.425,.028)
        self.box("Brass",0,-.223,.046,.34,.013,.047)
        for x in (-.399,.399):
            self.box("Teak",x,0,.103,.128,.368,.068)
            for s in (-1,1):
                self.rod("Brass",(x,s*.121,.117),(x,s*.134,.251),.022)
                self.rod("Oak",(x-.051,s*.134,.257),(x+.051,s*.134,.257),.032)
        self.emit("17  /  Mahogany cradle",.006)
        place()
        # Half breadth, sheer and keel depth are laid out at each hull station.
        lines = [(-1.01,.094,.51,.436),(-.936,.138,.489,.353),(-.78,.174,.456,.281),
                 (-.551,.207,.442,.219),(-.252,.225,.431,.168),(.045,.222,.434,.164),
                 (.354,.191,.451,.188),(.62,.127,.478,.244),(.851,.066,.513,.345),
                 (1.042,.008,.564,.507)]
        sections=[]
        for x,b,h,k in lines:
            sections.append([(x,b*u,k+(h-k)*v) for u,v in
                         ((-1,1),(-.99,.74),(-.84,.44),(-.55,.19),(-.27,.046),(0,0),
                          (.27,.046),(.55,.19),(.84,.44),(.99,.74),(1,1))])
        self.loft("Blue",sections,True,True,True)
        self.shape("Keel",[(-.76,.286),(-.54,.136),(.33,.133),(.662,.278),(.16,.187),(-.25,.19)],-.023,.023)
        self.loft("Ash",[[(x,-b,h+.003),(x,b,h+.003)] for x,b,h,k in lines])
        for s in (-1,1):
            deck = [(x,s*b,h+.011) for x,b,h,k in lines]
            self.tube("Brass",deck,.012)
            self.tube("Chalk",[(x,s*(b+.002),h-.038) for x,b,h,k in lines],.007)
            self.tube("Keel",[(x,s*(b*.863),k+(h-k)*.45) for x,b,h,k in lines],.008)
            rail = [(x,y,z+.069) for x,y,z in deck]
            for a,c in zip(deck,rail):
                self.rod("Gold",a,c,.006,6)
            self.tube("Bronze",rail,.004,6)
        self.box("Teak",-.38,0,.48,.451,.24,.106)
        self.box("Ash",-.38,0,.542,.482,.26,.028)
        for x in (-.525,-.388,-.251):
            self.rod("Brass",(x,-.13,.495),(x,.13,.495),.029,16)
            self.rod("Blue",(x,-.135,.495),(x,.135,.495),.021,16)
        for x in (-.795,.285,.612):
            self.turn("Oak",x,0,[(.45,.032),(.511,.032),(.516,.052),(.535,.052)],12)
        self.rod("Teak",(.716,0,.501),(1.271,0,.623),[.022,.012])
        self.rod("Oak",(.017,0,.437),(.017,0,1.719),[.021,.011],16)
        self.rod("Pear",(-.955,0,.633),(.073,0,.609),.014)
        self.bead("Gold",.017,0,1.721,.018)
        self.mesh("Canvas",[(.015,0,1.69),(-.254,-.024,1.64),(.015,0,1.608)],[(0,1,2)])
        for x in (-.993,1.27,.92):
            self.rod('Burlap',(.017,0,1.686 if x!=.92 else 1.471),(x,0,.622 if x>1 else .523),.0038,6)
        for s in (-1,1):
            self.rod("Teak",(.017,0,1.469),(-.146,.198*s,.453),.004,6)
        self.emit("18  /  Cutter · hull and standing rigging")
        place()
        def sail(m,peak,clew,tack,belly):
            A,B,C = map(Vector,(peak,clew,tack))
            def pt(u,v):
                p=A.lerp(B.lerp(C,u),v)
                p.y-=belly*sin(pi*u)*sin(v*2.013)*v**.54
                p.z+=.039*v*sin(pi*u)
                return p
            self.loft(m,[[pt(i/16,.003+.997*j/16) for i in range(17)] for j in range(17)])
            for u in (0,1):
                self.tube("Ash",[pt(u,j/12) for j in range(13)],.005,6)
            self.tube("Oak",[pt(j/20,1) for j in range(21)],.006)
            for j in range(2,10):
                self.tube('Burlap',[pt(i/16,j*.1)-Vector((0,.001,0)) for i in range(17)],.0016,5)
        sail("Sail",(-.011,0,1.639),(-.916,-.029,.65),(-.014,0,.631),.135)
        sail("Linen",(.061,0,1.525),(1.15,0,.638),(.071,-.033,.593),.094)
        self.emit("19  /  Broadseam sails")

    def bench(self,w):
        size = min(.945,(w-1.155)/2.94)
        def place():
            self.transform(.443*size,.575,1.033,-.211,size)
        place()
        self.box("Teak",0,0,.208,1.926,.521,.081)
        self.box("Oak",0,0,.247,1.95,.547,.035)
        for x in (-.722,.722):
            self.box("Walnut",x,0,.105,.123,.41,.21)
        for x in (-.518,.518):
            self.box("Pear",x,0,.296,.105,.443,.065)
            for s in (-1,1):
                self.rod("Oak",(x,s*.126,.318),(x,s*.198,.491),.028)
        self.emit("20  /  Building jig",.007)
        place()
        # Frames spring from the keel. Two continuous stringers follow the sheer.
        rows=[]
        for i in range(15):
            t = (i-7)/7
            b = .289*(1-.78*abs(t)**2.2)
            k = .331+.182*abs(t)**3
            h = .792+.095*t*t+.038*t
            row = [(.865*t+.034*t*(v/9)**2,b*sin(v/9*1.52),k+(h-k)*abs(v/9)**2.58) for v in range(-9,10)]
            rows.append(row)
            self.tube("Ash" if i%4 else "Pear",row,.0165,8)
        for i in (1,17,4,14,9):
            self.tube("Oak" if i==9 else "Ash",[r[i] for r in rows],.023 if i==9 else .012)
        self.tube("Pear",[(-.929,0,.876),(-.885,0,.54),(-.719,0,.403),(-.463,0,.323),
                          (0,0,.307),(.431,0,.321),(.726,0,.411),(.864,0,.51),(.962,0,.991)],.025)
        for j in (3,7,11):
            # Each cross-spall bears on both frames at its own breadth.
            x,b,z=rows[j][-2]
            self.rod("Ash",(x,-b-.002,z),(x,b+.002,z),.014,8)
        self.emit("21  /  Pearwood frames")
        self.transform(.207*size,.391,1.033,-.091,size)
        self.turn("Recess",-1.06,0,[(0,.191),(.051,.19),(.069,.141),(.094,.128)],26)
        self.turn("Brass",-1.06,0,[(.048,.191),(.058,.183)],26)
        hinge = [(-1.06,0,.086),(-1.167,.006,.719),(-.714,-.073,1.092),(-.581,-.108,1.019)]
        for a,b in zip(hinge,hinge[1:]):
            for d in (-.034,.034):
                offset=Vector((d,0,0))
                self.rod("Frame",Vector(a)+offset,Vector(b)+offset,.015)
        for x,y,z in hinge:
            self.rod("Bronze",(x,y-.049,z),(x,y+.051,z),.058,16)
            self.rod("Gold",(x,y-.059,z),(x,y+.056,z),.032,16)
        old=self.local.copy()
        self.local @= Matrix.Translation(hinge[-1]) @ Matrix.Rotation(-.56,4,'Y')
        self.turn("Frame",0,0,[(-.25,.214),(-.215,.206),(-.126,.124),(-.105,.079),(-.034,.069),(0,.036)],30)
        self.turn("Brass",0,0,[(-.266,.222),(-.245,.222)],30)
        self.turn("Bulb",0,0,[(-.27,.204),(-.263,.204)],30)
        self.bead("Bulb",0,0,-.272,.067,.038)
        self.emit("22  /  Enamel task light")
        source = old @ Vector((-.397,-.13,.712))
        self.light("Task light",source,(.21,.549,1.34),(1,.625,.293),4,.244)
        self.transform(.207*size,.391,1.033,-.091,size)
        for i in range(4):
            self.box("Ash" if i%2 else "Oak",.602+.018*i,-.173+.009*i,.01922+.03884*i,.807-.044*i,.129,.039)
        self.emit("23  /  Stock",.004)
        # Lofting sheet with a drawn body plan. The paper drapes over the jig.
        self.transform(-.135*size,.348,1.034,-.048,size)
        def plan(u,v,dz=0):
            t=v*24
            j=min(23,int(t))
            def lift(e):
                return .018+.26*(.5-.5*cos(min(1,e*2.32/24)*pi))
            return (u,v*.572-.301,lift(j)+(t-j)*(lift(j+1)-lift(j))+dz)
        self.loft("Paper",[[plan(u,v/24) for u in (-.46,.46)] for v in range(25)])
        for u in (-.422,.422,-.365,0,.365):
            self.tube("Ink",[plan(u,v/24,.00085) for v in range(2,23)],.002,5)
        for v in (.103,.182,.413,.815,.919):
            self.rod("Ink",plan(-.422,v,.00085),plan(.422,v,.00085),.002,5)
        for i in range(5):
            self.tube("Ink",[plan((.148+.041*i)*sin(v/24*1.47),.216+(.536-.035*i)*abs(v/24)**2.33,.00125)
                          for v in range(-24,25)],.0024,5)
        self.emit("24  /  Body plan")


    # Character volumes are cross-sections through the pose, with the soles at z=0.
    def contour(self,mat,profile,n=24,ruffles=0):
        rows=[]
        for z,x,y,a,b in profile:
            rows.append([(x+a*cos(t)*(1+ruffles*cos(7*t)),y+b*sin(t)*(1+ruffles*cos(7*t)),z)
                         for t in (TAU*j/n for j in range(n))])
        self.loft(mat,rows,True,True,True)

    def oval(self,mat,p,r,n=16):
        x,y,z=p
        a,b,h=r
        self.contour(mat,[(z+h*sin(j*.382),x,y,a*cos(j*.382),b*cos(j*.382))
                          for j in range(-4,5)],n)

    def head(self,maker):
        # Faces look down the negative Y axis before the neck rotation.
        self.local=Matrix.Translation((0,-.063 if maker else -.082,1.589 if maker else 1.547))
        self.local @= Matrix.Rotation(radians(-13 if maker else 20),4,'Z')
        self.local @= Matrix.Rotation(radians(9 if maker else -10),4,'X')
        skin = "Honey" if maker else "Cider"
        hair = "Fleece" if maker else "Chestnut"
        self.contour(skin,[(-.164,0,-.045,.055,.046),(-.143,0,-.042,.093,.085),
                      (-.087,0,-.018,.129,.125),(-.033,0,-.012,.151,.146),
                      (.056,0,-.002,.154,.145),(.132,0,0,.128,.131),
                      (.173,0,.005,.081,.086),(.182,0,0,.018,.018)],32)
        self.oval(hair,(0,.057,.039),(.164,.134,.163),24)
        for s in (-1,1):
            self.oval(skin,(s*.147,-.009,-.033),(.031,.026,.049))
            self.oval("Blush",(s*.162,-.026,-.036),(.012,.009,.024))
            self.oval("Pupil",(s*.066,-.142,-.009),(.011,.008,.016))
            self.oval("Pearl",(s*.065-.002,-.149,-.003),(.003,.003,.004),8)
            self.tube(hair,[(s*.039,-.146,.028),(s*.064,-.142,.036),
                            (s*.082,-.129,.037),(s*.103,-.112,.027)],[.006,.012,.01,.004],10)
            if maker:
                self.oval(hair,(s*.132,-.055,-.03),(.023,.038,.089))
            else:
                self.oval("Gold",(s*.165,-.017,-.082),(.014,.014,.019))
                self.tube("Chestnut",[(s*.054,-.105,.14),(s*.12,-.095,.091),
                           (s*.143,-.075,.024),(s*.147,-.053,-.043)],[.061,.043,.026,.008],14)
        self.oval(skin,(0,-.151,-.034),(.032,.035,.041))
        self.oval("Blush",(0,-.171,-.044),(.03,.025,.025))
        if maker:
            self.contour("Fleece",[(-.196,0,-.088,.032,.032),(-.183,0,-.081,.086,.072),
                          (-.151,0,-.053,.123,.111),(-.102,0,-.038,.145,.124),
                          (-.059,0,-.021,.143,.109)],28,.033)
            for s in (-1,1):
                self.tube("Silver",[(s*.005,-.164,-.069),(s*.032,-.171,-.075),
                                     (s*.072,-.151,-.087),(s*.09,-.134,-.094)],
                          [.018,.026,.021,.005],12)
            self.contour("Rust",[(.074,0,0,.167,.166),(.124,0,0,.163,.173),
                        (.165,-.009,.012,.145,.154),(.202,-.018,.023,.103,.114),
                        (.227,-.022,.03,.044,.058),(.231,-.024,.03,.014,.02)],32)
            self.contour("Rust",[(.056,0,0,.166,.161),(.068,0,0,.182,.177),
                        (.116,0,0,.18,.177),(.13,0,0,.168,.17)],32)
            for j in range(46):
                a=TAU*j/46
                self.rod("Brick",(.181*cos(a),.177*sin(a),.07),
                         (.18*cos(a+.019),.176*sin(a+.019),.119),.004,6)
        else:
            self.oval("Chestnut",(0,.026,.125),(.173,.181,.109),24)
            self.oval("Chestnut",(-.023,.156,.16),(.107,.109,.102),24)
            self.oval("Coffee",(-.013,.199,.18),(.095,.083,.077),20)
            for i in range(6):
                self.tube("Coffee",[(-.128+i*.041,-.049,.144),(-.092+i*.033,-.116,.14),
                           (-.107+i*.026,-.147,.093),(-.146+i*.029,-.119,.054)],
                           [.028,.035,.023,.006],12)
        lip=.16 if maker else .139
        self.tube("Coffee",[(-.033,-lip+.004,-.094),(0,-lip,-.104),(.036,-lip+.005,-.094)],.005,8)
        self.local=Matrix.Identity(4)

    def lower(self,maker):
        for s in (-1,1):
            y = s*(.075 if maker else -.095)
            x = s*(.164 if maker else .101)
            self.local=Matrix.Translation((x,y,0)) @ Matrix.Rotation(s*(.208 if maker else .094),4,'Z')
            # The sole meets the shared paving datum in standalone and street scenes.
            self.contour("Pupil",[(0,0,-.048,.078,.139),(.014,0,-.049,.089,.15),
                         (.044,0,-.046,.089,.151),(.052,0,-.042,.081,.14)])
            self.contour("Boot",[(.039,0,-.049,.089,.149),(.076,0,-.054,.086,.146),
                         (.099,0,-.048,.084,.132),(.127,0,-.009,.076,.102),
                         (.166,0,0,.076,.077),(.224,0,0,.074,.073)])
            for j in range(3):
                v = -.151+j*.022
                self.tube("Saddle",[(-.046,v+.013,.103+.012*j),(0,v,.113+.012*j),
                                    (.046,v+.013,.103+.012*j)],.005,6)
            self.local=Matrix.Identity(4)
            hip=1 if maker else .684
            rings=[(.172,x,y,.083,.084),(.246,x,y,.081,.09),
                         (.311,x,y-.008,.081,.083),(.444,x*.943,y*.78-.032,.091,.101),
                         (.484,x*.918,y*.719-.038,.095,.106),(.513,x*.889,y*.64-.038,.096,.108),
                         (.54,x*.864,y*.60-.029,.094,.105),(.568,x*.852,y*.558-.015,.093,.101),
                         (.725,x*.812,y*.26,.115*hip,.121*hip),(.871,s*.1*hip,.005,.116*hip,.136*hip),
                         (.936,s*.092*hip,0,.103*hip,.127*hip)]
            self.contour("Denim",rings,24)
            self.contour("Cuff",[(.164,x,y,.087,.095),(.172,x,y,.092,.099),
                         (.218,x,y,.093,.1),(.229,x,y,.088,.094)],20)

    def striped(self,base,stripes,n):
        knots=sorted(set([a[0] for a in base]+[z for pair in stripes for z in pair]))
        zone=self.slots.setdefault('Ocean',len(self.slots))
        def at(z):
            for a,b in zip(base,base[1:]):
                if a[0]<=z<=b[0]:
                    u=(z-a[0])/(b[0]-a[0])
                    return tuple(x+(y-x)*u for x,y in zip(a,b))
        start=len(self.ids)
        self.contour('Cotton',[at(z) for z in knots],n)
        for i,(a,b) in enumerate(zip(knots,knots[1:])):
            if any(lo<=.5*(a+b)<=hi for lo,hi in stripes):
                self.ids[start+n*i:start+n*(i+1)]=[zone]*n

    def artisan(self):
        self.lower(True)
        self.oval("Honey",(0,-.033,1.408),(.086,.09,.118))
        shirt=[(.849,0,0,.204,.146),(.89,0,0,.227,.165),(.98,0,0,.223,.162),
               (1.063,0,.004,.233,.169),(1.167,0,.005,.238,.176),(1.299,0,.003,.257,.145),
               (1.346,0,.003,.237,.132),(1.392,0,0,.129,.102),(1.4,0,0,.092,.092)]
        self.striped(shirt,[(1.102+j*.051,1.119+j*.051) for j in range(5)],32)
        self.contour("Ocean",[(1.367,0,0,.137,.114),(1.402,0,0,.12,.102)])
        # Cross-back waxed apron, bib and pencil pocket.
        apron=[]
        for z,a,b,arc in ((.513,.274,.24,1.59),(.55,.27,.236,1.59),(.843,.246,.171,1.64),
                (1.019,.241,.172,1.65),(1.115,.237,.181,.959),(1.293,.23,.171,.712)):
            outline=[]
            for shift,it in [(0,range(29)),(.012,range(28,-1,-1))]:
                for k in it:
                    t=arc*(k/14-1)
                    outline.append(((a-shift)*sin(t),-(b-shift)*cos(t)-.012,z+.006*cos(t*5)))
            apron.append(outline)
        self.loft("Ocean",apron,True,True,True)
        self.contour("Boot",[(.978,0,0,.25,.19),(1.017,0,0,.245,.19)])
        for s in (-1,1):
            self.tube('Saddle',[(s*.124,-.158,1.256),(s*.152,-.109,1.36),(s*.152,.006,1.389),
                          (s*.143,.114,1.338),(-s*.081,.176,1.094),(-s*.185,.108,1.001)],.019,10)
            self.bead("Gold",s*.124,-.175,1.26,.012)
        self.box("Cuff",-.022,-.195,.815,.27,.023,.168)
        self.box("Ocean",-.022,-.209,.81,.261,.013,.156)
        for j in range(2):
            self.rod("Ash",(-.126+j*.043,-.201,.856),(-.105+j*.046,-.212,.931+j*.026),.009,8)
        for s in (-1,1):
            arm=[(1.041,s*.297,-.079,.079,.069),(1.058,s*.301,-.068,.09,.081),
                 (1.114,s*.301,-.043,.093,.091),(1.193,s*.288,-.02,.098,.095),
                 (1.247,s*.27,-.004,.102,.095),(1.291,s*.244,.003,.099,.089),
                 (1.33,s*.218,.009,.091,.072),(1.35,s*.205,.012,.063,.06),
                 (1.356,s*.199,.014,.041,.041)]
            self.striped(arm,[(1.139+j*.046,1.155+j*.046) for j in range(3)],22)
            self.contour("Cotton",[(1.023,s*.295,-.082,.083,.073),(1.032,s*.295,-.081,.103,.092),
                         (1.083,s*.299,-.06,.105,.101),(1.104,s*.301,-.048,.098,.096),
                         (1.109,s*.302,-.044,.091,.09)],24)
            sculpt_hand(self,0,s,'Honey')
        self.head(True)
        self.emit("25  /  Jules · boatwright",0,(0,0,0))
        # A thick hull with a curved keel line and closed transoms. The three
        # thwarts sit on six cleats which follow the changing width of the hull.
        rows=[]
        for j in range(25):
            t=j/12-1
            b=.102*(1-.88*t*t)
            z=1.074+.045*t*t
            rows.append([(.348*t,-.356+u*b,z+v) for u,v in
                         ((-1,.109),(-.91,.062),(-.62,.019),(-.23,.003),(0,0),(.23,.003),(.62,.019),(.91,.062),(1,.109),
                          (.892,.109),(.804,.066),(.544,.028),(.18,.014),(-.18,.014),(-.544,.028),(-.804,.066),(-.892,.109))])
        self.loft("Rust",rows,True,True,True)
        for i in (0,8):
            self.tube("Chalk",[row[i] for row in rows],.0078,10)
            self.tube("Gold",[(x,y+(.002 if i else -.002),z-.014) for x,y,z in [row[i] for row in rows]],.0034,7)
        for sign in [-1,1]:
            self.shape_end(sign)
        for t in (-.56,0,.56):
            w=.102*(1-.88*t*t)
            x=.348*t
            z=1.158+.045*t*t
            for side in [-1,1]:
                self.box("Pear",x,-.356+side*w*.808,z-.012,.041,w*.194,.015)
            self.box("Ash",x,-.356,z,.046,w*1.611,.014)
            for side in [-1,1]:
                self.bead('Gold',x,-.356+side*w*.689,z+.007,.0036,.0018,8)
        self.emit("26  /  Tender",.0,(0,-.356,1.084))

    def shape_end(self,s):
        self.loft("Pear",[[(.348*s+s*t,-.356+u*.01224,1.119+v) for u,v in
             ((-.951,.109),(-.864,.062),(-.568,.019),(0,.006),(.568,.019),(.864,.062),(.951,.109))]
             for t in (-.01,.002)],True,True)

    def visitor(self):
        self.lower(False)
        self.oval("Cider",(0,-.059,1.36),(.085,.078,.122))
        self.contour("Mustard",[(.623,0,-.006,.264,.219),(.643,0,-.008,.269,.222),(.819,0,0,.228,.172),
                      (.95,0,-.009,.193,.14),(1.05,0,-.016,.166,.125),(1.16,0,-.023,.189,.143),
                      (1.251,0,-.03,.206,.142),(1.293,0,-.023,.182,.121),
                      (1.34,0,-.02,.117,.091)],32,.018)
        self.contour("Ochre",[(.944,0,-.009,.199,.147),(.988,0,-.011,.194,.145)])
        for j,d in enumerate((.199,.171,.151,.141,.158)):
            self.oval("Boot",(.038,-d,.72+j*.103),(.014,.013,.014))
        self.tube("Mustard",[(.153,-.016,1.257),(.206,-.041,1.222),(.237,-.166,1.12),
                  (.237,-.238,1.096),(.22,-.317,1.174),(.201,-.401,1.286)],
                  [.055,.083,.078,.079,.073,.061],20)
        self.rod("Ochre",(.207,-.368,1.238),(.194,-.41,1.296),.068,18)
        sculpt_hand(self,1,1,'Cider')
        self.tube("Mustard",[(-.148,-.019,1.246),(-.194,-.032,1.229),(-.254,-.075,1.072),
                  (-.264,-.068,1.005),(-.234,-.16,.934),(-.197,-.225,.893)],
                  [.059,.088,.077,.081,.073,.065],20)
        self.rod("Ochre",(-.209,-.208,.903),(-.178,-.237,.878),.069,18)
        sculpt_hand(self,1,-1,'Cider')
        self.tube("Saddle",[(.16,-.032,1.316),(.141,-.153,1.256),(.017,-.19,1.135),
                  (-.149,-.133,.994),(-.251,-.103,.823)],.019)
        self.tube("Saddle",[(.16,-.032,1.316),(.139,.077,1.286),(-.067,.118,1.086),
                  (-.187,.132,.955),(-.26,.11,.822)],.019)
        self.contour("Boot",[(.65,-.263,.032,.051,.123),(.671,-.263,.032,.078,.145),
                      (.842,-.25,.032,.074,.15),(.868,-.246,.032,.051,.136)])
        self.oval("Saddle",(-.301,.035,.808),(.046,.142,.077))
        self.box("Boot",-.342,.041,.778,.021,.046,.104)
        self.bead("Gold",-.356,.041,.769,.015)
        self.contour("Sea",[(1.27,0,-.046,.123,.108),(1.303,0,-.046,.169,.144),
                      (1.337,0,-.051,.154,.129),(1.367,0,-.052,.151,.132),
                      (1.391,0,-.048,.127,.12)],28)
        self.tube("Sea",[(-.081,.028,1.332),(-.102,.132,1.219),(-.094,.165,1.094)],.048,12)
        self.rod("Chalk",(-.095,.163,1.104),(-.094,.167,1.084),.049,12)
        self.head(False)
        self.emit("27  /  Nell · visitor",0,(0,0,0))


    def assemble(self):
        c = self.cfg
        self.mats = swatches(c["palette"])
        for mat in self.mats.values():
            mat["quay_part"] = self.uid
        self.zone("A  /  Cut corner")
        self.masonry(0,2*HALF)
        self.entry()
        w = c["width"]
        for s in (-1,1):
            self.zone("B  /  Showroom" if s<0 else "C  /  Workshop",
                      (s*(HALF+w/sqrt(8)),w/sqrt(8),0),s*pi/4)
            self.masonry(s,w)
            self.window(s,w,c["panes"])
            self.awning(w,c["left" if s<0 else "right"])
            if c["models"]:
                self.yacht(w) if s<0 else self.bench(w)
        if c["artisan"]:
            self.zone("D  /  Jules and tender",(1.52,-.963,0),radians(-25))
            self.artisan()
        if c["visitor"]:
            u=-w*.23
            self.zone("E  /  Nell",(-HALF-w/sqrt(8)+(u-1.06)/sqrt(2),
                      w/sqrt(8)+(-u-1.06)/sqrt(2),0),radians(84))
            self.visitor()
        return self.root


def settings(props):
    return {k:getattr(props,k) for k in QuaySettings.__annotations__}


def select_root(ctx, root):
    ctx.view_layer.update()
    for obj in ctx.selected_objects:
        obj.select_set(False)
    root.select_set(True)
    ctx.view_layer.objects.active = root


def root_of(obj):
    while obj is not None:
        if obj.get("quay_settings") and obj.get("quay_id"):
            return obj
        obj = obj.parent
    return None


def discard(root, col):
    uid = root["quay_id"]
    data = []
    for ob in list(col.objects):
        if ob == root or ob.get("quay_part")==uid:
            if ob.data and ob.data.get("quay_part")==uid:
                data.append(ob.data)
            bpy.data.objects.remove(ob, do_unlink=True)
    if not col.objects and not col.children:
        bpy.data.collections.remove(col)
    for item in set(data):
        if item.users == 0:
            db = bpy.data.lights if isinstance(item,bpy.types.Light) else bpy.data.meshes
            db.remove(item)
    for mat in list(bpy.data.materials):
        if mat.get("quay_part")==uid and not mat.users:
            bpy.data.materials.remove(mat)


def editable_collection(root):
    if root is None or len(root.users_collection)!=1 or root.parent or root.library:
        return
    col = root.users_collection[0]
    uid = root["quay_id"]
    if col.get("quay_id")!=uid or col.users!=1 or col.children or col.hide_viewport:
        return
    if any(o!=root and (o.get("quay_part")!=uid or len(o.users_collection)!=1
                        or root_of(o)!=root) for o in col.objects):
        return
    members = set(col.objects)
    if any(o not in members for o in root.children_recursive):
        return
    return col


class QuaySettings(bpy.types.PropertyGroup):
    palette: EnumProperty(name="Paint & fabric", items=[
        ("MARINA","Laurel / Brick",""),("TIDAL","Indigo / Ochre",""),("FEN","Oxblood / Teal","")])
    width: FloatProperty(name="Each wing (m)",default=4.2,min=3.2,max=5.4,precision=2)
    panes: IntProperty(name="Transom panes",default=5,min=2,max=9)
    left: FloatProperty(name="Left awning",default=1,min=0,max=1,subtype='FACTOR')
    right: FloatProperty(name="Right awning",default=0,min=0,max=1,subtype='FACTOR')
    door: FloatProperty(name="Door (degrees)",default=32,min=0,max=65,precision=0)
    artisan: BoolProperty(name="Boatwright",default=True)
    visitor: BoolProperty(name="Visitor",default=True)
    models: BoolProperty(name="Window displays",default=True)
    glazing: BoolProperty(name="Window glass",default=True)
    paving: BoolProperty(name="Pavement",default=True)
    lamps: BoolProperty(name="Light objects",default=True)


class QUAY_OT_preset(bpy.types.Operator):
    bl_idname = "quay.preset"
    bl_label = "Load settings"
    bl_description = "Set the controls. Build or replace to apply"
    bl_options = {'UNDO'}
    key: bpy.props.StringProperty()
    def execute(self,ctx):
        p = ctx.scene.quay_settings
        if self.key == 'READ':
            root = root_of(ctx.active_object)
            if not root:
                return {'CANCELLED'}
            for k,v in json.loads(root["quay_settings"]).items():
                setattr(p,k,v)
        else:
            p.palette = self.key
            p.width,p.panes,p.left,p.right,p.door = PRESETS[self.key]
            p.artisan=p.visitor=p.models=p.paving=p.glazing=p.lamps=True
        return {'FINISHED'}


class QUAY_OT_build(bpy.types.Operator):
    bl_idname = "quay.build"
    bl_label = "Build Quayside"
    bl_description = "Create a new storefront at the 3D cursor, or replace a selected generated assembly"
    bl_options = {'REGISTER','UNDO'}
    replace: BoolProperty(default=False, options={'HIDDEN','SKIP_SAVE'})

    @classmethod
    def poll(cls,ctx):
        return ctx.mode == 'OBJECT'

    def invoke(self,ctx,event):
        if self.replace:
            return ctx.window_manager.invoke_props_dialog(self,width=355)
        return self.execute(ctx)

    def draw(self,ctx):
        if self.replace:
            self.layout.label(text="Replace this shop and its generated meshes?",icon='ERROR')
            self.layout.label(text="Manual edits inside this shop will be lost.")

    def execute(self,ctx):
        old = root_of(ctx.active_object)
        col = editable_collection(old) if self.replace else None
        if self.replace and not col:
            self.report({'WARNING'},"Select an intact, local Quayside shop or build a new one")
            return {'CANCELLED'}
        build = Build(ctx, settings(ctx.scene.quay_settings))
        try:
            root = build.assemble()
            if col:
                root.matrix_world = old.matrix_world.copy()
            else:
                root.location = ctx.scene.cursor.location
            select_root(ctx,root)
        except Exception:
            discard(build.root,build.col)
            raise
        if col:
            discard(old,col)
        return {'FINISHED'}


class QUAY_PT_main(bpy.types.Panel):
    bl_label = "Model Boat Works"
    bl_idname = "QUAY_PT_main"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quayside"

    def draw(self,ctx):
        layout = self.layout
        p = ctx.scene.quay_settings
        row = layout.row(align=True)
        for key,label in (('MARINA','Marina'),('TIDAL','Tidal'),('FEN','Fen')):
            row.operator("quay.preset",text=label).key = key
        layout.separator()
        for key in ('width','panes','left','right','door'):
            layout.prop(p,key,slider=True)
        layout.prop(p,'palette',text="")
        grid = layout.grid_flow(columns=2,align=True)
        for key in ('artisan','visitor','models','glazing','paving','lamps'):
            grid.prop(p,key)
        row = layout.row()
        row.scale_y = 1.4
        row.operator("quay.build",text="Build at Cursor",icon="ADD").replace=False
        if root_of(ctx.active_object):
            layout.operator("quay.preset",text="Read Selected Shop",icon="EYEDROPPER").key="READ"
            layout.operator("quay.build",text="Replace Selected…",icon="FILE_REFRESH").replace=True


classes = (QuaySettings, QUAY_OT_preset, QUAY_OT_build, QUAY_PT_main)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.quay_settings = PointerProperty(type=QuaySettings)


def unregister():
    del bpy.types.Scene.quay_settings
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__=="__main__":
    register()

