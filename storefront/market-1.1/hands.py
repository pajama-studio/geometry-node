"""Sculpted, continuous hand topology for the sixteen grips in Market Day.

A common palm patch branches into four fingers. The thumb grows from a cut
in the thenar side, and the forearm flows into the wrist. All lengths below
are in metres. The small control cage gets one subdivision pass in the build.
"""
from math import cos,sin,radians
from mathutils import Vector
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

# Elbow, wrist, finger axis, palm normal, grip.
POSES=[
    [((-.323,-.042,.996),(-.288,-.197,.870),(0,-.92,-.39),(1,0,0),'cloth'),
     ((.302,-.211,1.012),(.228,-.455,1.071),(-.067,-1,.018),(-.14,0,1),'offer')],
    [((-.307,-.177,.979),(-.235,-.384,.995),(.07,-1,.136),(.17,0,1),'receive'),
     ((.358,-.048,1.021),(.483,-.111,.862),(0,0,-1),(-1,0,0),'basket')],
    [((-.306,-.196,.986),(-.218,-.515,.991),(.96,.069,.267),(0,1,.15),'paper'),
     ((.319,-.191,.999),(.168,-.414,.963),(-.86,-.12,-.51),(0,1,0),'stems')],
    [((-.359,-.12,.951),(-.334,-.341,.8813),(.869,-.49,.046),(0,0,1),'crate'),
     ((.359,-.12,.951),(.334,-.341,.8813),(-.869,-.49,.046),(0,0,1),'crate')]
]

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
                 [(.075,.046,.012),(.079,.07,.041),(.074,.093,.069),(.071,.111,.078)])
}

# The two top grips support a shallow honey tray. The left hand on the
# fish carrier holds a steel bale. His other hand greets the next customer.
POSES.extend([
    [((-.351,-.127,.908),(-.334,-.370,.935),(.869,-.49,.046),(0,0,1),'crate'),
     ((.365,-.116,.913),(.334,-.370,.935),(-.869,-.49,.046),(0,0,1),'crate')],
    [((-.425,-.108,1.169),(-.492,-.242,1.422),(-.276,-.217,.938),(.08,-1,-.20),'wave'),
     ((.375,-.074,1.015),(.514,-.253,.904),(0,0,-1),(-1,0,0),'basket')],
    [((-.305,-.153,1.015),(-.319,-.421,1.112),(-.354,-.935,.061),(0,0,1),'tray'),
     ((.324,-.031,1.012),(.341,-.166,.826),(.18,-.401,-.899),(-.96,.05,-.2),'basket')],
    [((-.322,-.193,1.063),(-.146,-.399,1.195),(.31,-.693,.654),(.446,.713,.543),'basket'),
     ((.304,-.182,.953),(.204,-.376,1.043),(-.448,-.894,.023),(.065,0,1),'pot')]
])
GRIPS.update(
    wave=([(-8,7,21),(-4,5,18),(-4,8,14),(-2,9,24)],
          [(.082,.045,.013),(.095,.058,.026),(.114,.077,.025),(.127,.092,.028)]),
    tray=([(3,4,11),(3,3,4),(1,2,5),(-1,1,4)],
          [(.074,.041,.009),(.087,.061,.012),(.097,.079,.010),(.11,.087,.004)]),
    pot=([(6,18,35),(2,10,29),(1,7,26),(6,10,34)],
          [(.074,.053,.014),(.086,.074,.036),(.091,.096,.062),(.089,.116,.079)])
)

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

def hand(b,j,side,skin):
    elbow,wrist,axis,normal,grip=POSES[j][(side+1)//2]
    origin=Vector(wrist)
    Y=Vector(axis).normalized()
    Z=(Vector(normal)-Y*Y.dot(Vector(normal))).normalized()
    X=Y.cross(Z)*(-side)
    cage=Sculpture()
    curls,thumb=GRIPS[grip]
    scale=[.97,1.031,.96,1.01,1.01,1.031,.98,.957][j]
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
    for t,w,h,r in [(min(.28,.059/(origin-e).length),.063,.061,0),(.464,.059,.053,0),(.758,.045,.041,.147),(.916,.041,.038,.457)]:
        section=profile(e.lerp(origin,t),cross.lerp(X,r).normalized(),vertical.lerp(Z,r).normalized(),w,h,1.)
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
    with b.section('Left hand' if side==1 else 'Right hand'):
        b.geometry(skin,points,polys,True)
        _,_,ids,_,materials=b.layers[b.layer]
        shade=materials.setdefault('Nail'+str(j+1),len(materials))
        offset=0
        for i,face in enumerate(cage.faces):
            if i in cage.nails:
                ids[offset:offset+len(face)]=[shade]*len(face)
            offset+=len(face)
        assert offset==len(polys) and ids.count(shade)==80

# Polygon order follows the cage. Named groups make a single finger easy to
# select without weight painting. The web is shared between adjacent fingers.
FINGERS=('Little','Ring','Middle','Index','Thumb')
def zone(mesh,poly):
    if poly<260:return 'Forearm'
    if poly<644:return 'Palm'
    assert len(mesh.polygons) in (1900,2156),len(mesh.polygons)
    span=264 if len(mesh.polygons)==1900 else 328
    return FINGERS[min(4,(poly-644)//span)]

def hand_groups(root):
    for obj in root.children:
        if obj.get('md_layer') not in ('Left hand','Right hand'):continue
        mesh=obj.data
        if len(obj.vertex_groups):
            assert set(obj.vertex_groups.keys())=={'Forearm','Palm',*FINGERS,'Nails'}
            continue
        selected=defaultdict(set)
        for p in mesh.polygons:
            selected[zone(mesh,p.index)].update(p.vertices)
            if p.material_index==1:
                selected['Nails'].update(p.vertices)
        assert len(selected)==8
        for part in ('Forearm','Palm','Thumb','Index','Middle','Ring','Little','Nails'):
            group=obj.vertex_groups.new(name=part)
            group.add(sorted(selected[part]),1.,'REPLACE')
