"""Module definitions, two measured block plans and the standalone vignette."""
from studio import *
from fittings import *
from hands import hand_groups
from collections import namedtuple,Counter
CATEGORIES=['Sites','Buildings','Stands','People','Goods','Street','Tools']
PARTS={}
def part(key,group,build,layer,description,site=None):
    PARTS[key]=(group,build,layer,description,site)
    return key

for kind,note in zip(SURFACES,['Road across local X','Crossing with four approaches','Kerb along south','Kerbs south and west','Level court or foundation']):
    part(kind,0,lambda b,k=kind:mesh_tile(b,k),'Bed',note,(6 if kind==CROSS else 3,6 if kind in (CROSS,ROAD) else 3))
HALL=part('Exchange-Hall',1,hall,'Portico','Eight bays and a central passage. Stock separately.',(9,12))
CIDER=part('Cider-House',1,cider,'Press','Press, casks and bottles inside an open loading door.',(6,6))
DAIRY=part('Dairy',1,dairy,'Dairy','Glass counter window, milk cans and cheeses.',(6,6))
BLOOM=part('Flower-House',1,florist,'Greenhouse','Glazed roof, hanging planters and potting benches.',(6,6))
OVEN=part('Bakehouse',1,bakery,'Bakery','Two work tables, hearth and arched tin roof.',(6,6))
BUILDINGS=[HALL,CIDER,DAIRY,BLOOM,OVEN]
SHOP=[CIDER,DAIRY,BLOOM,OVEN]
TENTS=[]
for key in PRESETS:
    opts=standard(key)
    TENTS.append(part('Stand-'+key.title(),2,lambda b,k=key:stand(b,**standard(k)),'Trestle',
                      PRESETS[key][0]+f" / {opts['width']:.2f} m / {opts['count']} containers"))
FRUIT,ROOTS,FLOWERS,EMPTY=TENTS
SHORT=part('Stand-Hall',2,lambda b:stand(b,**{**standard('ORCHARD'),'width':2.466,'count':3,'reach':.78}),
           'Trestle','Short orchard stand for an indoor pitch.')
MILK=part('Milk-counter',2,lambda b:retail(b,'Milk'),'Counter','Open trestle with bottles, cheese and a milk can.')
BREAD=part('Bread-counter',2,lambda b:retail(b,'Bread'),'Counter','Two slatted trays of bread.')
ADA=part('Ada-Greengrocer',3,lambda b:figurine(b,0),'Portrait','Greengrocer holding out a red apple.')
THEO=part('Theo-Cook',3,lambda b:figurine(b,1),'Portrait','Cook with a basket and an open palm.')
VIO=part('Viola-Florist',3,lambda b:figurine(b,2),'Portrait','Florist wrapping a bunch of flowers.')
TOM=part('Tom-Porter',3,lambda b:figurine(b,3),'Portrait','Porter carrying pears.')
APPLE=part('Apples',4,lambda b:display(b,'Apple'),'Crate','Open crate of apples.')
PEARS=part('Pears',4,lambda b:display(b,'Pear'),'Crate','Open crate of pears.')
CARROTS=part('Carrots',4,lambda b:display(b,'Carrot'),'Crate','Open crate of carrots.')
CRATE=part('Empty-crate',4,lambda b:display(b,None),'Crate','Empty slatted crate.')
BUNCH=part('Bouquet',4,posy,'Bouquet','Loose stems tied at the foot.')
BUCKET=part('Flower-bucket',4,mixed_plant,'Bucket','Posy and zinc bucket.')
BASKET=part('Basket',4,lambda b:basket(b),'Basket','Empty woven basket with bent handle.')
CASK=part('Barrel',4,lambda b:barrel(b),'Barrel','Oak cask with hoops and bung.')
BOTTLE=part('Cider-bottle',4,lambda b:bottle(b),'Bottle','Corked bottle.')
CAN=part('Milk-can',4,lambda b:can(b),'Can','Milk can with twin handles.')
WHEEL=part('Cheese',4,lambda b:cheese(b,.211,.134,True),'Cheese','Cheese with a serving cut away.')
LOAF=part('Loaf',4,lambda b:loaf(b),'Bread','Freshly scored loaf.')
SINGLE=part('Apple',4,lambda b:fruit(b,'Apple',0,.055),'Fruit','A single apple with a leaf.')
SINGLE_PEAR=part('Pear',4,lambda b:fruit(b,'Pear',1,.052),'Fruit','A single pear with a stem.')
CARROT=part('Carrot',4,lambda b:root_crop(b),'Vegetable','One carrot with leaves.')
TREE=part('Pear-tree',5,pear_tree,'Orchard','Pear tree in a stone surround.')
LIGHT=part('Market-lamp',5,stand_lamp,'Lamp','Cast-iron market lamp.')
BENCH=part('Timber-bench',5,bench,'Seating','Slatted seat with arm rests.')
FLAGS=part('Pennants',5,pennants,'Flags','A six-metre run of fabric pennants on two weighted poles.')
PUMP=part('Water-pump',5,water,'Water','Public hand pump and stone basin.')
BOARD=part('Price-board',5,board,'Sign','Freestanding chalkboard.')
CART=part('Orchard-cart',6,wagon,'Cart','Handcart loaded for market.')
HAND=part('Empty-cart',6,lambda b:wagon(b,False),'Cart','Empty handcart.')
SCALE=part('Scale',6,scale_station,'Hardware','Brass pan, dial and three weights.')
STOOL=part('Stool',6,stool,'Stool','Low wooden stool.')
PRESS=part('Apple-press',6,press,'Press','Screw press with catching pail.')

Record=namedtuple('Record','code x y yaw z')
def rec(code,x=0,y=0,a=0,z=0):
    return Record(code,x,y,a,z)

def at_site(code,x,y,a=0):
    w,d=PARTS[code][-1]
    assert a%90==0
    return rec(code,x+[0,d,w,0][int(a/90)%4],y+[0,0,d,w][int(a/90)%4],a)

def under(base,item):
    t=radians(base.yaw)
    return rec(item.code,base.x+item.x*cos(t)-item.y*sin(t),
               base.y+item.x*sin(t)+item.y*cos(t),base.yaw+item.yaw,base.z+item.z)

def deck():
    result=[rec(SQUARE,3*i,3*j) for j in range(9) for i in range(9)]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        base=rec('',x,y,i*90)
        result.extend(under(base,item) for item in [rec(CROSS,-9,-9),rec(TURN,-3,-3)]+
                     [rec(ROAD,-3+3*k,-9) for k in range(11)]+[rec(WALK,3*k,-3) for k in range(9)])
    return result

def exchange(x,y,a=0):
    base=rec('',x,y,a)
    return [under(base,p) for p in [rec(FRUIT),rec(ADA,-.631,-1.199,58),rec(THEO,.627,-1.211,-58)]]

def indoors(hall_root,day_b=False):
    plan=([BREAD,FLOWERS,ROOTS,SHORT],[SHORT,MILK,EMPTY,ROOTS]) if not day_b else (
           [MILK,BREAD,EMPTY,FLOWERS],[SHORT,ROOTS,MILK,BREAD])
    return [under(hall_root,rec(code,1.383+5.234*side,.294+(i+.5)*2.853,90-180*side))
            for side,row in enumerate(plan) for i,code in enumerate(row)]

def full(b=False):
    p=deck()
    hall_root=at_site(HALL,6,18,90) if b else at_site(HALL,9,6)
    p.append(hall_root)
    p+=indoors(hall_root,b)
    if not b:
        p += [at_site(CIDER,0,0),at_site(DAIRY,21,0,90),at_site(OVEN,21,21,180),
              at_site(BLOOM,0,21,270),at_site(OVEN,0,9,270),at_site(BLOOM,21,12,90),
              at_site(DAIRY,12,21,180)]
        p += exchange(9.717,3.197)
        p += [rec(FLAGS,9.311,4.756),rec(FLAGS,17.739,4.684),rec(BOARD,7.887,2.341,-17),rec(CRATE,8.811,4.161,7),rec(PEARS,9.529,4.133,-4),
              rec(FLOWERS,17.027,3.07),rec(VIO,16.277,2.012,-18),rec(BUCKET,18.584,2.74),
              rec(STOOL,17.988,3.941),rec(TOM,14.797,7.981,19),rec(CART,4.383,6.918,82),
              rec(HAND,24.178,10.272,-87),rec(PUMP,3.234,17.769,-18),
              rec(TREE,1.614,19.456,87),rec(TREE,25.553,7.933,-43),
              rec(BENCH,2.068,15.673,180),rec(BENCH,22.711,10.162,270),
              rec(TREE,10.484,24.147,44),rec(CASK,1.172,6.503),rec(CASK,1.832,6.931)]
    else:
        p += [at_site(DAIRY,21,21,180),at_site(CIDER,0,12,270),at_site(OVEN,21,9,90),
              at_site(DAIRY,0,0),at_site(OVEN,9,0),at_site(BLOOM,21,0,90)]
        p += exchange(9.146,12.06,90)
        p += [rec(FLAGS,8.253,12.115,90),rec(FLAGS,18.067,12.066,90),rec(ROOTS,9.146,9.12,90),rec(BREAD,9.146,15.12,90),
              rec(FLOWERS,16.873,9.12,-90),rec(MILK,16.873,12.12,-90),rec(EMPTY,16.873,15.12,-90),
              rec(VIO,15.796,8.57,-103),rec(TOM,13.508,16.143,-63),
              rec(CRATE,17.903,13.755),rec(APPLE,17.876,14.388,3),rec(PUMP,13.65,11.498),
              rec(CART,2.181,20.339,85),rec(TREE,1.651,25.329,73),rec(BOARD,9.967,10.431,73),
              rec(BENCH,19.223,10.021,-90),rec(TREE,19.642,14.824,-41),
              rec(TREE,4.2,9.9,-84),rec(BENCH,2.71,10.61),rec(HAND,23.988,17.246,88),
              rec(BUCKET,16.751,7.615,58),rec(TREE,22.649,19.16,-29)]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        base=rec('',x,y,i*90)
        for t in [rec(LIGHT,.649,-2.388),rec(LIGHT,15.31,-2.405),rec(LIGHT,25.13,-2.389),
                  rec(TREE,5.834,-2.162,42*i),rec(TREE,21.08,-2.161,85-i*33),
                  rec(BENCH,18.241,-2.437,180)]:
            p.append(under(base,t))
    return p

def vignette():
    return ([rec(SQUARE,-3+3*i,-3+3*j) for i in range(2) for j in range(2)]+
            exchange(0,.243)+[rec(CART,-2.15,.049,-8),rec(BOARD,1.83,-.585,-19),
                 rec(PEARS,-1.712,-1.213,12),rec(CRATE,-2.391,-1.409,-8),
                 rec(BUCKET,1.721,.194),rec(TREE,2.124,2.093,-48),rec(STOOL,-.335,1.27,-20)])

def marketplace():
    h=rec(HALL)
    return [rec(SQUARE,i*3,j*3) for j in range(4) for i in range(3)]+[h]+indoors(h)

def gallery():
    p=[rec(HALL,0,10.78),rec(CIDER,10.6,17.734),rec(DAIRY,17.542,17.734),
       rec(BLOOM,10.6,7.631),rec(OVEN,17.542,7.631)]
    p+=[rec(c,.24+i*6.016,0) for i,c in enumerate([CROSS,ROAD,WALK,TURN])]
    p+=[rec(SQUARE,21.675,0)]
    p+=[rec(c,1.592+i*3.318,-1.992) for i,c in enumerate([FRUIT,ROOTS,FLOWERS,EMPTY,SHORT,MILK,BREAD])]
    p+=[rec(c,1.309+i*2.819,-5.805) for i,c in enumerate([CART,HAND,PRESS,PUMP,TREE,LIGHT,BENCH,BOARD])]
    p+=[rec(c,1.108+i*1.521,-8.874) for i,c in enumerate([ADA,THEO,VIO,TOM,BUCKET,SCALE,BASKET,STOOL,CASK,CAN,APPLE,PEARS,CARROTS,CRATE])]
    p+=[rec(FLAGS,22.809,-5.358,90)]
    p+=[rec(c,10.35+i*.573,-10.701) for i,c in enumerate([BUNCH,BOTTLE,WHEEL,LOAF,SINGLE,SINGLE_PEAR,CARROT])]
    assert sorted(r.code for r in p)==sorted(PARTS)
    return p

EAST='JOIN | Market Day east of Quayside'
WEST_EDGE=(82,148,*range(150,161))

def east_collection(roots):
    # A dormant append collection. Uses the same meshes, no second street below the first.
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['md_id'] in WEST_EDGE:
            assert r['md_code'] in (ROAD,CROSS)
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

PLANS={'First-Sale':vignette,'Stocked-Hall':marketplace,'Hall-Square':lambda:full(False),
       'Open-Street':lambda:full(True),'Modules':gallery}

def make(key):
    group,build,layer,_,_=PARTS[key]
    b=Builder()
    b.layer=layer
    build(b)
    return b.pack(key)

def light_room(g,code,root):
    if code==HALL:
        for y in (3.147,6,8.853):
            point(g,(4.5,y,3.055),78,.537,(1,.762,.49),root)
    elif code in SHOP:
        colors={BLOOM:(1,.871,.667),CIDER:(1,.745,.489),OVEN:(1,.751,.467),DAIRY:(1,.818,.628)}
        for x,y,p in [(3.177,1.537,99),(3.18,4.116,83)]:
            point(g,(x,y,2.398),p*(.58 if code==BLOOM else 1),.447,colors[code],root)

def create(records,library=False,lighting=True):
    cache={}
    groups={}
    roots=[]
    for i,record in enumerate(records):
        code,x,y,a,z=record
        group=PARTS[code][0]
        if group not in groups:
            groups[group]=col('%02d | '%(group+1)+CATEGORIES[group])
        g=groups[group]
        if code not in cache:
            cache[code]=make(code)
            if library:
                source=bpy.data.collections.new('MD | '+code)
                source.use_fake_user=True
                asset=assemble(source,code,cache[code])
                asset['md_code']=code
                if group==3:hand_groups(asset)
                source.asset_mark()
                source.asset_data.description=PARTS[code][3]
                source.asset_data.author='Pajama Miniatures'
        ob=assemble(g,code,cache[code],(x,y,z),radians(a))
        if group==3:hand_groups(ob)
        ob['md_code']=code
        ob['md_id']=i+1
        ob['md_note']=PARTS[code][3]
        if lighting:
            light_room(g,code,ob)
        roots.append(ob)
    ctx.view_layer.update()
    return roots
