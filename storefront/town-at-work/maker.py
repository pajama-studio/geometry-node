"""Character assembly. Skin weights are evaluated in metres before root scaling."""
from studio import *
from directory import entries,dyes,fits
from uniforms import uniform,legwear
from faces import face,hair
from hands import hand,POSES,HAND_SIZE
import tailoring
import equipment
from math import radians
PALETTE.update(Teal='317276',OchreTool='E99538',MarineBlue='2D5570',Leather='80452D',Gold='E4B568')
def arm(p,s):
    j=p.id;fit=p.fit
    r=.017*sin(.73*j)
    if s!=p.hand and p.hand:
        return {
          'o':((s*.293,-.059,1.066),(s*.319,-.317,1.147+r),(s*.32,-1,.24),(-s*.34,.03,1),'receive'),
          'g':((s*.283,-.065,1.067),(s*.221,-.277,1.254+r),(-s*.36,-1,.55),(-s,.04,.44),'offer'),
          'w':((s*.295,-.084,1.118),(s*.375,-.234,1.354),(s*.152,-.26,1),(-s*.18,-1,-.17),'wave'),
          'd':((s*.316,-.024,.998),(s*.379,-.071,.736+r),(s*.127,-.23,-1),(-s,.01,.084),'offer')
        }[p.action]
    if fit=='A':
        return ((s*.285,-.065,1.067+r),(s*(.224+.021*cos(j)),-.325,1.137+.033*sin(j*.5)),(-s*.223,-1,.153),(0,0,1),'tray')
    if fit=='B':
        return ((s*.271,-.063,1.055+r),(s*.146,-.321,1.066+r),(-s*.152,-1,.153),(0,0,1),'tray')
    if fit=='C':
        return ((s*.277,-.058,1.056),(s*(.242+.037*sin(j*.729)),-.307,1.149+.043*cos(j)),(-s*.103,-1,.098+.118*sin(1.8*j)),(-s,0,0),'basket')
    if fit=='D':
        return ((s*.309,-.037,1.038),(s*.349,-.292,.963+r),(s*.01,-1,-.046),(0,.046,-1),'basket')
for entry in entries:
    POSES.append(tuple(arm(entry,s) for s in (-1,1)))
    HAND_SIZE.append(.918)
def shoulder(p,s):return Vector((s*.188,-.005,1.227))
def arm_cloth(p):
    c,lining,thread,*_=dyes[p.palette]
    style=p.outfit
    cloth=lining if style in ('bib','waistcoat','overalls') else c
    cuff=c if style in ('overalls','apron','waistcoat') else lining if style in ('cardigan','tunic','utility','rescue','peacoat','jacket') else cloth
    return cloth,cuff,thread
def anchor(b,p):
    s=p.hand or -1
    e,w,u,n,g=arm(p,s)
    y=Vector(u).normalized()
    z=(Vector(n)-y*Vector(n).dot(y)).normalized()
    x=y.cross(z)*(-s)
    scale=HAND_SIZE[p.id]
    if g=='basket':
        center=Vector(w)+(y*.091+z*.031)*scale
        if p.fit=='C':
            up=x if x.z>0 else -x
            right=(Vector((1,0,0))-up*up.x).normalized()
            back=up.cross(right)
            orient=Matrix([right,back,up]).transposed().to_4x4()
        else:orient=Matrix.Identity(4)
        return Matrix.Translation(center)@orient
    center=Vector(w)+y*(.093*scale)
    hand=b.layers['Left hand' if s>0 else 'Right hand'][0]
    # Props use the high point of the resting palm in a shared central socket.
    center.z=w[2]+.03531
    if p.fit=='B':center.x=0;center.y-=.025
    else:center.y+=.013
    return Matrix.Translation(center)
def make(p,gear=True):
    b=Builder();b.tone=p.tone;b.guides={}
    legwear(b,p)
    with b.section('Coat'):uniform(b,p)
    skin='Tone'+str(p.tone)
    with b.section('Neck'):
        body(b,skin,[(1.251,.074,.079,-.019),(1.291,.076,.075,-.014),(1.352,.074,.074,-.018),(1.416,.086,.081,-.028)],20)
    head=pose(0,-.033,1.536,az=radians(p.look),rx=.036+.051*sin(p.id*1.4),ry=.046*cos(p.id*1.76))
    b.head=head
    with b.at(matrix=head):
        with b.section('Face'):face(b,p)
        with b.section('Hair and hat'):hair(b,p)
    with b.section('Sleeves'):
        for s in (-1,1):
            e,w,u,n,g=arm(p,s)
            cloth,cuff,trim=arm_cloth(p)
            tailoring.sleeve(b,shoulder(p,s),e,w,cloth,cuff,trim,small=True,
                  puffed=p.outfit in ('smock','tunic','chef'),braid=p.outfit in ('uniform','peacoat','rescue'),
                  marine=dyes[p.palette][1] if p.outfit=='sailor' else None)
            hand(b,p.id,s,skin)
    b.socket=anchor(b,p)
    if gear:
        with b.section('Equipment'),b.at(matrix=b.socket):equipment.create(b,p)
    return b
def person(p,collection,place=(0,0,0),az=0,rigged=False,gear=True):
    model=make(p,gear)
    meshes=model.pack(p.code)
    if rigged:
        import rigging
        root=rigging.attach(model,p,meshes,collection)
        if os.environ.get('RIG_MODE','FULL')=='FULL':
            import controls
            controls.install(root,p)
    else:root=assemble(collection,p.code,meshes)
    root.location=place
    root.rotation_euler.z=az
    root.scale=(p.height,)*3
    root['tw_code']=p.code
    root['tw_group']=p.group
    root['tw_person']=p.name
    root['tw_socket']=fits[p.fit]
    root['tw_occupation']=p.role
    root['tw_equipment']=p.tool
    root['tw_number']=p.id+1
    return root
