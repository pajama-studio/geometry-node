"""FROSTWICK · independent asset library, animated blocks and exact snap plans."""
from winters import *
from collections import namedtuple,Counter,defaultdict
import numpy as np
FAMILIES=['Carousel','Snow','Staff','Buildings','Toys','Furnishings','Street','Ground']
PARTS={}
DEFS=namedtuple('Module','group factory label description site snap')
def add(key,group,factory,label,description,site=None,snap='Base centre'):
    assert key not in PARTS,key
    PARTS[key]=DEFS(group,factory,label,description,site,snap)
    return key

SNOW='Snow-3x3'
SURFACES=(*SURFACES[:5],SNOW)
add('Songbirds',0,carousel,'Painted wood','Six birds. The freestanding part is still. For motion open Birdsong.','' or None,'Turntable centre at ground')
for k,(w,name,tone,wood,tile) in SHOPS.items():
    add(k,3,lambda b,k=k:building(b,k),'Masonry',name.title()+' with removable roof and furnishings. Open doorways front and rear.',(w,6),'Front left corner of plot')
add('Wren',2,lambda b:actor(b,0),'Painter','Carries fresh scarlet paint. Static pose.',None,'Ground at boots')
add('Bram',2,lambda b:actor(b,1),'Maker','Inspects a little truck. Match the Seat position and yaw. Static pose.',None,'Ground under hips')
for k,g,f,desc in [
 ('Snow-Fir',1,spruce,'A pot of green branches tipped with powder and glass berries.'),
 ('Snowman',1,snowman,'Stick arms, a carrot and a tilted hat.'),
 ('Sleigh',1,sled,'Load the slats at Z 0.42581 m above the runners.'),
 ('Winter-Lamp',1,post,'A lantern with a wreath and bow.'),
 ('Gift',4,ribbon,'Small red box with a brass bow.'),
 ('Long-Gift',4,lambda b:ribbon(b,.556,.352,.239,'Dusk','Ivory'),'Low blue parcel with cream ribbon.'),
 ('Tall-Gift',4,lambda b:ribbon(b,.381,.408,.53,'Holly','Gold'),'Tall parcel in fir green.'),
 ('Delivery-Truck',4,blocktoy,'Wooden truck on turned wheels.'),
 ('Robin',4,mini,'Small bird on a wooden foot.'),
 ('Bluebird',4,lambda b:mini(b,1,.46,False),'Larger blue bird with a yellow breast.'),
 ('Paint',4,paintcan,'Tin of red paint with three drips on the rim.'),
 ('Seat',5,stool,'Place directly under Bram.'),
 ('Parts-Drawers',5,tickets,'Eighteen workshop drawers.'),
 ('Counter',5,counter,'Enamel work surface at 1.0565 m.'),
 ('Cafe-Table',5,cafe,'Circular table. Surface at 0.747 m.'),
 ('Cup',5,tea,'A blue cup on a white saucer.'),
 ('Clock',5,clock,'Two clock faces. Mount at centre height.'),
 ('Park-Bench',6,bench_park,'Slats on cast legs.'),
 ('Bollard',6,bollard,'Painted iron street post.')]:
    add(k,g,f,'Detail',desc,None,'Face centre' if k=='Clock' else 'Base centre')
for k,desc,f in [
        (ROAD,'Straight roadway across X, 6 m wide. Street surface 0.132 m below pavement.',None),
        (CROSS,'Four-way junction with crossings on each face.',None),
        (WALK,'Paving with a kerb on its south edge.',None),
        (TURN,'South and west kerbs return at the corner.',None),
        (SQUARE,'Flagstones on the court datum.',None),
        (SNOW,'Level snow with a tapered base.',snow)]:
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
            key=SNOW if u in (0,8) or v in (0,8) or (u in (1,7) and v in (2,3,5,6)) or row and v in (1,2) and u!=4 else SQUARE
            result.append(rec(key,3*i,3*j))
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        result.extend(shift(x,y,i*90,[rec(CROSS,-9,-9),rec(TURN,-3,-3)]+
            [rec(ROAD,-3+3*k,-9) for k in range(11)]+[rec(WALK,3*k,-3) for k in range(9)]))
    return result
EAST='JOIN | Frostwick east'
WEST_EDGE=(82,148,*range(150,161))
def east_collection(roots):
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['fw_id'] in WEST_EDGE:
            assert r['fw_code'] in (ROAD,CROSS)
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



BLOCKS=('Carol-Square','Lantern-Lane')
ANIM=(*BLOCKS,'Birdsong')
def shelf():
    return [rec('Wren',-.758,0,12),rec('Bram',.628,0,-17),rec('Seat',.628,0,-17),
            rec('Gift',1.177,-.452,-12),rec('Robin',-.232,-.613,-107),rec('Paint',-1.263,-.433,-11)]
def loadout():
    return [rec('Sleigh')]+[rec(key,0,dy,0,.42581) for key,dy in zip(('Gift','Long-Gift','Tall-Gift'),(-.49,-.021,.454))]
def table():
    return [rec('Cafe-Table'),rec('Cup',.117,-.126,18,.747),rec('Cup',-.137,.149,207,.747),rec('Seat',.729,0,-90),rec('Seat',-.729,0,90)]
def work():
    return [rec('Counter'),rec('Parts-Drawers',.304,.185,0,1.0565),rec('Bluebird',-.619,-.011,-34,1.0565),
            rec('Delivery-Truck',.493,-.198,0,1.0565),rec('Paint',-.151,-.207,0,1.0565)]
def block(row=False):
    if row:
        items=[at_site('Toy-Works',3,9,90),at_site('Wrap-House',12,18),at_site('Cocoa-Cabin',18,3,-90),rec('Songbirds',15,12)]
        items+=shift(12.156,9.545,36,shelf())+shift(12.677,16.531,-16,loadout())+shift(16.333,6.043,-90,table())+shift(10.594,16.72,79,work())
        items+=[rec('Park-Bench',20.483,14.74,-90),rec('Snowman',18.72,16.408),rec('Snow-Fir',20.271,11.403)]
    else:
        items=[at_site('Toy-Works',9,15),at_site('Wrap-House',3,6,90),at_site('Cocoa-Cabin',18,6,-90),rec('Songbirds',13.5,9)]
        items+=shift(11.209,13.149,5,shelf())+shift(15.972,13.411,-28,loadout())+shift(19.93,13.631,8,table())+shift(7.535,13.313,-23,work())
        items+=[rec('Park-Bench',12.419,23.392,180),rec('Snowman',10.324,7.419),rec('Snow-Fir',18.992,17.392),rec('Snow-Fir',7.56,17.328)]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        items+=shift(x,y,i*90,[rec('Snow-Fir',1.561,1.531,i*17),rec('Winter-Lamp',-1.411,1.532,-90),rec('Bollard',7.5,-2.14),rec('Bollard',19.5,-2.14),rec('Winter-Lamp',22.181,1.512,19)])
    for x,y in ([(21.146,21.711),(24.831,19.681),(5.112,5.025),(7.633,22.426),(24.708,13.052)] if row else [(5.379,20.541),(21.705,21.828),(6.059,3.567),(20.969,3.214),(19.124,25.322)]):
        items.append(rec('Snow-Fir',x,y,int(16*x)))
    items+=shift(11.08,2.225,-31,loadout())+shift(19.78,23.91,89,loadout()) if row else shift(9.559,4.072,47,loadout())+shift(16.974,23.031,-19,loadout())
    return deck(row)+items
def archive():
    q=[rec('Toy-Works',0,21),rec('Wrap-House',10,21),rec('Cocoa-Cabin',17,21),rec('Songbirds',3,16),rec('Snow-Fir',8,16)]
    q+=shift(12,16,0,[rec('Wren',-.846,0),rec('Bram',.669,0),rec('Seat',.669,0)])
    q.extend([rec(k,x,y) for k,x,y in [(ROAD,0,-7),(CROSS,4,-7),(WALK,11,-7),(TURN,15,-7),(SNOW,19,-7),(SQUARE,15,-3)]])
    spare=[k for k in PARTS if k not in {r.code for r in q}]
    q.extend(rec(k,(i%6)*3.78+1,10.81-(i//6)*3.48,0, .415 if k=='Clock' else 0) for i,k in enumerate(spare))
    return q
PLANS={'Birdsong':lambda:[rec('Songbirds')],'Paint-Bench':shelf,'Carol-Square':lambda:block(False),'Lantern-Lane':lambda:block(True),'Library':archive}

def attach(collection,key,ms,p,n):
    root=put(collection,key,None,(p.x,p.y,p.z))
    root.rotation_euler.z=radians(p.yaw)
    root.empty_display_size=.143
    root['fw_code']=key;root['fw_id']=n
    root['fw_origin']=metadata(key).snap
    root['fw_note']=metadata(key).description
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
                group=bpy.data.collections.new('FW | '+key)
                group.use_fake_user=True
                attach(group,key,cache[key],rec(key),0)
                group.asset_mark();group.asset_data.author='Pajama Miniatures'
                group.asset_data.description=PARTS[key].description
                group.asset_data.tags.new(FAMILIES[fam])
        parent=attach(g,key,cache[key],p,i+1)
        if key in SHOPS:
            for ob in parent.children:
                layer=ob.get('fw_layer')
                target=roofs if layer=='Roof' else rooms if layer in ('Room','Cast frame','Timber','Workshop stool') else None
                if target:
                    g.objects.unlink(ob)
                    target.objects.link(ob)
            if lighting:point(g,(SHOPS[key][0]*.5,3,2.96),85,.434,(1.,.757,.531),parent)
        roots.append(parent)
    ctx.view_layer.update()
    return roots

