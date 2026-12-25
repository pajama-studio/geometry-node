"""JUNIPER · independent asset library, animated blocks and exact snap plans."""
from buildings import *
from collections import namedtuple,Counter,defaultdict
import numpy as np
FAMILIES=['Rolling-stock','Rail','Staff','Buildings','Luggage','Furnishings','Street','Ground']
PARTS={}
DEFS=namedtuple('Module','group factory label description site snap')
def add(key,group,factory,label,description,site=None,snap='Base centre'):
    assert key not in PARTS,key
    PARTS[key]=DEFS(group,factory,label,description,site,snap)
    return key

for key,f in RUNNERS.items():
    name={'Straight':'A 3 m straight. Exit at (3, 0).','Bend-6':'90 degree left curve ending at (6, 6).','Bend-9':'90 degree left curve ending at (9, 9).','Drawbar':'One metre coupling blank. Scale its X length between pin centres.','Pine':'No. 11. Green engine with driving controls and a brass steam dome.','Saloon':'Three painted passenger seats and a cream sun roof.','Milk':'A rack of eight churns.','Post':'Parcels in two rows, tied with cord.'}[key]
    add(key,0 if key in FLEET else 1,f,'Rail',name,None,'Below axle midpoint, +X forward' if key in FLEET else 'Start joint, tangent +X')
for k,(w,name,tone,wood,tile) in SHOPS.items():
    add(k,3,lambda b,k=k:building(b,k),'Masonry',name.title()+' with removable roof. Doors to the front and rear.',(w,6),'Front left corner of plot')
add('Ada',2,lambda b:actor(b,0),'Guard','Signals the driver and holds a hand lamp.',None,'Between boots at ground level')
add('Ned',2,lambda b:actor(b,1),'Clerk','Checks the departure sheet. Set on Seat at the same origin and angle.',None,'Below hips, feet at floor')
for k,g,f,desc,origin in [
 ('Border',6,border,'A 3 m flower border with terracotta sides.','Base centre'),
 ('Postbox',6,postbox,'Circular pillar with brass notice.','Base centre'),
 ('Canopy',6,canopy,'Three metre sheltered stop. Add the bench at the same origin.','Base centre'),
 ('Seat',5,stool,'Place directly under Ned.','Below sitter'),
 ('Semaphore',1,signal,'Two fixed signal boards and a striped post.','Bottom centre'),
 ('Platform',1,platform,'3 by 2 m boarding deck. Surface at 0.24 m.','Southwest corner, edge to -Y'),
 ('Platform-step',1,step,'Two steps, 2 m across. Rise toward +X.','Southwest corner'),
 ('Crossing',1,crosswalk,'Infill for one straight track.','Midpoint of straight'),
 ('Baggage-shelf',4,rack,'For a bag or skateboard up to 1.20 by 0.59 m. Surface at 0.825 m.','Base centre'),
 ('Suitcase',4,suitcase,'Leather case with two straps and a paper tag.','Base centre'),
 ('Flask',4,kit,'Tin with a curved handle.','Base centre'),
 ('Ticket-box',5,tickets,'Eighteen ticket drawers.','Base centre'),
 ('Counter',5,counter,'Ticket counter. Surface at 1.0565 m.','Base centre'),
 ('Cafe-table',5,cafe,'Circular table. Surface at 0.747 m.','Base centre'),
 ('Tea',5,tea,'A blue cup on a white saucer.','Base centre'),
 ('Clock',5,clock,'Two faces set to the departure time.','Face centre'),
 ('Parcel',4,lambda b:(crate(b,.51,.352,.301),b)[1],'Tied and labelled box.','Base centre'),
 ('Street-lamp',6,lamp_post,'Enamel lamp with a brass brace.','Post foot'),
 ('Park-bench',6,bench_park,'Four timber seat slats on cast legs.','Base centre'),
 ('Bollard',6,bollard,'Painted iron street post.','Base centre'),
 ('Shade-tree',6,tree,'Tree with a stone surround.','Base centre'),
 ('Flowers',6,tub,'Small oak planter with new blooms.','Base centre')]:
    add(k,g,f,'Detail',desc,None,origin)
for k,desc,f in [
        (ROAD,'Straight roadway across X, 6 m wide. Street surface 0.132 m below pavement.',None),
        (CROSS,'Four-way junction with crossings on each face.',None),
        (WALK,'Paving with a kerb on its south edge.',None),
        (TURN,'South and west kerbs return at the corner.',None),
        (SQUARE,'Flagstones on the court datum.',None),
        (CUT,'Low side toward the road. Pair along X for a 6 m driveway.',grade),
        (LAWN,'Ground with tufts of grass.',lawn),
        (PAD,'Flat concrete apron for equipment and crew.',apron)]:
    add(k,7,f or (lambda b,name=k:mesh_tile(b,name)),'Road',desc,
        (6 if k==CROSS else 3,6 if k in (CROSS,ROAD) else 3),'Southwest corner at pavement level')
def metadata(k):return PARTS[k]
def make(k):
    b=Builder()
    b.layer=metadata(k).label
    src=PARTS[k].factory(b)
    assert src and src.layers,k
    return src
Record=namedtuple('Record','code x y yaw z')
def rec(code,x=0,y=0,a=0,z=0):
    return Record(code,float(x),float(y),float(a),float(z))
def at_site(k,x,y,a=0):
    w,d=PARTS[k].site
    assert a%90==0
    return rec(k,x+[0,d,w,0][int(a/90)%4],y+[0,0,d,w][int(a/90)%4],a)
def under(base,item):
    t=radians(base.yaw)
    return rec(item.code,base.x+item.x*cos(t)-item.y*sin(t),
               base.y+item.x*sin(t)+item.y*cos(t),base.yaw+item.yaw,base.z+item.z)
def shift(x,y,a,plan,z=0):
    return [under(rec('',x,y,a,z),p) for p in plan]

def deck(row=False):
    result=[]
    for j in range(9):
        for i in range(9):
            u,v=(j,8-i) if row else (i,j)
            grass=(u in (0,8) and v not in (4,)) or (v in (0,8) and u in (0,1,2,6,7,8)) or row and v<2 and u in (1,2,6,7)
            key=LAWN if grass else PAD if 2<=u<=6 and 2<=v<=6 else SQUARE
            result.append(rec(key,3*i,3*j))
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        result.extend(shift(x,y,i*90,[rec(CROSS,-9,-9),rec(TURN,-3,-3)]+
            [rec(ROAD,-3+3*k,-9) for k in range(11)]+[rec(WALK,3*k,-3) for k in range(9)]))
    return result
EAST='JOIN | Juniper east'
WEST_EDGE=(82,148,*range(150,161))
def east_collection(roots):
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['jl_id'] in WEST_EDGE:
            assert r['jl_code'] in (ROAD,CROSS)
            continue
        o=r.copy()
        o.name='East | '+r.name
        o.location.x+=39.
        bundle.objects.link(o)
        for c in r.children:
            child=c.copy()
            child.parent=o
            child.name='East | '+c.name
            bundle.objects.link(child)
    return bundle



BLOCKS=('Morning-Milk','Evening-Post')
def station(row):
    q=[rec('Juniper-Halt',9,6)]+[rec('Platform',i,4) for i in (9,12,15)]
    q+=[rec('Platform-step',8.292,4),rec('Platform-step',18.708,6,180)]
    q+=[rec('Ada',14.68,4.955,4,.24),rec('Ned',11.865,5.193,11,.24),rec('Seat',11.865,5.193,11,.24),
       rec('Baggage-shelf',16.86,5.578,0,.24),rec('Suitcase',16.91,5.577,0,1.065),
       rec('Flask',12.457,5.366,0,.24),rec('Flowers',9.398,5.051,0,.24),rec('Park-bench',10.676,5.584,0,.24),
       rec('Semaphore',17.51,1.896),rec('Bollard',9.225,2.001),rec('Bollard',9.965,2.001)]
    return q
def lineup(loop,members,phase):
    pieces=[rec(key,x,y,math.degrees(a)) for key,x,y,a in loop.parts]
    pose=trainpose(loop,phase,len(members))
    pieces.extend([rec(k,x,y,math.degrees(a),z) for k,(x,y,z,a,l) in zip(members+['Drawbar']*(len(members)-1),pose)])
    return pieces
def recipe(row):
    return (Loop(21,3,21,18,6,pi/2),['Pine','Post','Post'],6.65,432) if row else (Loop(3,3,21,21),['Pine','Saloon','Milk'],7.365,480)
def block(row):
    loop,stock,phase,frames=recipe(row)
    items=station(row)
    if not row:
        items += [rec('Parcel-Office',6,15),rec('Tea-House',15,15),
          rec('Shade-tree',7.323,10.18),rec('Shade-tree',19.823,9.428),
          rec('Park-bench',8.14,13.075,90),rec('Park-bench',18.79,13.314,-90),
          rec('Street-lamp',14.657,16.509),rec('Street-lamp',6.277,14.279),
          rec('Flowers',10.281,14.58),rec('Flowers',16.584,14.426),rec('Flowers',19.418,14.64),
          rec('Crossing',13.5,24),rec('Bollard',11.66,22.39),rec('Bollard',15.362,22.39)]
    else:
        items += [rec('Tea-House',20.993,12.024,90),rec('Parcel-Office',6.01,18.035,-90),
         rec('Street-lamp',14.464,16.838),rec('Park-bench',13.524,17.92),
         rec('Flowers',12.538,18.567),rec('Flowers',14.579,18.585),
         rec('Crossing',13.5,21),rec('Bollard',11.82,19.751),rec('Bollard',15.18,19.751)]
        items=shift(24,0,90,items)
        items+=[rec('Park-bench',24,11.4,-90),rec('Park-bench',24,15.61,-90),
            rec('Street-lamp',24,13.5),rec('Shade-tree',24,7.55),rec('Shade-tree',24,19.7)]
    for x,y,a in ((1.8,1.67,70),(25.09,1.67,142),(25.16,25.17,210),(1.69,25.31,285)):
        items.append(rec('Shade-tree',x,y,a))
    for i,(x,y) in enumerate([(-1.28,1.03),(25.879,-1.672),(28.506,25.611),(1.274,28.6)]):
        items.append(rec('Street-lamp',x,y,(i-1)*90))
    if not row:
        items.extend([rec('Park-bench',5.339,1.377,182),rec('Park-bench',21.526,1.393,178),rec('Flowers',19.837,1.257)])
    for i in range(4):
        xx,yy=[(0,0),(27,0),(27,27),(0,27)][i]
        items+=shift(xx,yy,i*90,[rec('Border',4.85,.545),rec('Border',8.145,.545),rec('Border',20.8,.545)])
    items+=[rec('Postbox',16.061,1.233,-9),rec('Postbox',10.932,25.723,173),
        rec('Canopy',13.6,26.12,180),rec('Park-bench',13.6,26.12,180)]
    if row:
        items.extend([rec('Postbox',23.89,17.263,90),rec('Border',25.432,22.44,90)])
    else:
        items.extend([rec('Canopy',25.93,13.41,-90),rec('Park-bench',25.93,13.41,-90)])
    return deck(row)+items+lineup(loop,stock,phase)
def halt():
    rows=[rec(SQUARE,x,y) for x in range(6,21,3) for y in range(0,12,3)]
    rows+=station(False)
    rows+=[rec('Straight',x,3) for x in range(6,21,3)]
    rows+=[rec('Pine',16.365,3,0,TOP),rec('Saloon',13.535,3,0,TOP),rec('Milk',10.705,3,0,TOP)]
    rows+=[rec('Drawbar',x+1.18,3,0,TOP+.424) for x in [10.705,13.535]]
    return rows
def shelf():
    return [rec('Seat',.647,.106),rec('Ned',.647,.106),rec('Ada',-.39,0),rec('Flask',1.202,.112),rec('Suitcase',-1.134,.255,-9)]+[rec('Platform',-1.5,-1,0,-.24)]
def archive():
    q=[rec('Juniper-Halt',0,21),rec('Tea-House',10,21),rec('Parcel-Office',17,21),rec('Bend-9',.8,9),rec('Bend-6',12,9),rec('Straight',20,9),rec('Crossing',21.5,9)]
    q.extend([rec(k,x,6) for x,k in zip([2,6,10,14],FLEET)])
    q.extend([rec(k,x,6) for x,k in zip([16,18,18,22],['Ada','Ned','Seat','Suitcase'])])
    q.extend([rec(k,x,y) for k,x,y in [(ROAD,0,-7),(CROSS,4,-7),(WALK,11,-7),(TURN,15,-7),(PAD,19,-7),(LAWN,19,-3),(SQUARE,15,-3),(CUT,11,-3)]])
    spare=[k for k in PARTS if k not in {r.code for r in q}]
    q.extend(rec(k,(i%7)*3.56,2.81-(i//7)*3.05,0, .415 if k=='Clock' else .029 if k=='Drawbar' else 0) for i,k in enumerate(spare))
    return q
PLANS={'Last-Bell':shelf,'Platform-One':halt,'Morning-Milk':lambda:block(False),'Evening-Post':lambda:block(True),'Library':archive}
def attach(collection,key,ms,p,n):
    root=put(collection,key,None,(p.x,p.y,p.z))
    root.rotation_euler.z=radians(p.yaw)
    root.empty_display_size=.143
    root['jl_code']=key;root['jl_id']=n
    root['jl_origin']=metadata(key).snap
    root['jl_note']=metadata(key).description
    put_layers(collection,root,key,ms)
    return root
def batch(plan,library=False,lighting=True):
    cache={};groups={};roots=[]
    roofs=col('81 | Roofs');rooms=col('82 | Furnishings')
    for i,p in enumerate(plan):
        key=p.code;fam=PARTS[key].group
        if fam not in groups:groups[fam]=col(f'{fam+1:02} | '+FAMILIES[fam])
        g=groups[fam]
        if key not in cache:
            cache[key]=anchored(make(key),key)
            if library:
                group=bpy.data.collections.new('JL | '+key)
                group.use_fake_user=True
                attach(group,key,cache[key],rec(key),0)
                group.asset_mark();group.asset_data.author='Pajama Miniatures'
                group.asset_data.description=PARTS[key].description
                group.asset_data.tags.new(FAMILIES[fam])
        parent=attach(g,key,cache[key],p,i+1)
        if key=='Drawbar' and not library and len(plan)>35:parent.scale.x=PITCH-2*1.18
        if key in SHOPS:
            for ob in parent.children:
                layer=ob.get('jl_layer')
                target=roofs if layer=='Roof' else rooms if layer in ('Room','Cast frame','Timber','Porter stool') else None
                if target:
                    g.objects.unlink(ob)
                    target.objects.link(ob)
            if lighting:point(g,(SHOPS[key][0]*.5,3,2.96),85,.434,(1.,.757,.531),parent)
        roots.append(parent)
    ctx.view_layer.update()
    return roots

