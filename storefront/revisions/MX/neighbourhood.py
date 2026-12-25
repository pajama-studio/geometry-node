"""Original street plans. Blender Z-up. Plan positions are in metres and yaw is in degrees."""
from functools import lru_cache

from market_parts import *

def pavement(x,y,n,m):
    return [rec(SQUARE,x+i*3,y+j*3) for j in range(m) for i in range(n)]

def kiosk(short=True,cap=None,south=None):
    # Front to south. Side panels run along the long sides in the two-bay arrangement.
    length=3 if short else 6
    roof=cap or ('Flat-roof' if short else 'Pitched-roof')
    p=[rec('Timber-floor'),rec(roof),rec(south or ('Service-hatch' if short else 'Open-bay')),
       rec('Canvas-shade'),rec('Side-door' if short else 'Close-panel',3,length,180),
       rec('Display-window',3,0,90),rec('Close-panel' if short else 'Display-window',0,3,270)]
    if not short:
        p+=[rec('Timber-floor',0,3),rec(roof,0,3),rec('Side-door',0,6,270),
            rec('Service-hatch',3,3,90),rec('End-cap',0,3,270),rec('End-cap',3,3,90),
            rec('Two-step'),rec('Hanging-sign',3,0,90)]
    if roof=='Pitched-roof':
        p.extend([rec('Gable-end'),rec('Gable-end',3,length,180)])
    return p

def place_group(group,x,y,angle=0):
    ref=rec('',x,y,angle)
    return [under(ref,p) for p in group]

def tea_set(x,y,angle=0):
    return place_group([rec('Bistro-table'),rec('Tea-service',0,0,4,.76),
                     rec('Dining-chair',-.649,0,90),rec('Dining-chair',.649,0,-90)],x,y,angle)

def honey_kiosk():
    p=pavement(-3,-3,3,3)+kiosk()
    p+=[rec('Honey-pot',.606,-.076,3,1.025),rec('Honey-pot',.79,-.048,8,1.025),
        rec('Jam-jar',1.077,-.037,-6,1.025),rec('Jam-jar',1.267,-.023,-14,1.025),
        rec('Honey-dipper',2.21,-.106,11,1.025),rec('Side-cabinet',.575,1.432,90,.16),
        rec('Shop-till',.586,1.075,74,1.10),rec('Honeycomb',.591,1.96,90,1.1),
        rec('Bar-stool',2.14,2.218,15,.16),rec(ROSA,1.302,-1.042,53),
        rec(THEO,2.584,-1.128,-58),rec('Honey-cart',-.738,-.977,-14),
        rec('Bee-hive',4.475,1.143,-12),rec('Bee-hive',4.835,2.575,7),
        rec('Apple-tree',-1.524,2.534,17),rec('Flower-cart',-1.29,.527,22),
        rec('Picket-fence',5.65,1.042,90),rec('Picket-fence',5.65,4.042,90),
        rec('Vegetable-bed',-.608,4.983),rec('Sunflower-tub',3.618,-.195,23),
        rec('Rabbit',4.131,3.857,-88),rec('Broom',-.213,1.675,98),
        rec('Box-hedge',3.972,5.342),rec('Pigeon',-.086,-2.146,18)]
    return p

def tea_lane():
    p=pavement(-3,-3,3,4)+kiosk(False)
    p+= [rec('Coffee-bar',1.495,3.117,0,.16),rec('Washstand',1.066,5.459,0,.16),
         rec('Coffee-sack',2.459,5.477,16,.16),rec('Bar-stool',.91,1.974,3,.16),
         rec('Bar-stool',2.104,1.974,-24,.16),rec('Espresso-cup',3.004,4.301,81,1.025),
         rec('Muffin',3.124,4.547,-31,1.025),rec('Milk-jug',3.027,4.841,69,1.025),
         rec(MARA,1.369,-1.618,29),rec('Tea-wagon',-1.297,-.396,19),
         rec('Sunflower-tub',3.554,-.374,17), rec('Tabby',3.14,-1.068,-51),
         rec('Picket-fence',-2.599,2.984,90),rec('Rose-trellis',.945,7.841,0),
         rec('Orange-tree',4.745,7.497,-19),rec('Twin-lantern',-2.019,-1.518,0),
         rec('Pastry-case',4.47,5.149,76),rec('Parasol',-1.465,2.855),
         rec('Pigeon',2.258,-1.786,-12)]
    p+=tea_set(4.345,1.364,81)+tea_set(-1.233,1.313,-2)
    return p

def kiln_yard():
    p=pavement(-3,-6,4,4)+[rec(POTS),rec(NOOR,3.08,-1.679,-23),rec('Potters-wheel',2.061,-1.92,-29),
       rec('Pottery-shelf',4.481,-.624,-12),rec('Amphora',5.484,-1.511,14),rec('Tagine',5.069,-1.675,-13),
       rec('Pottery-shelf',-1.482,-1.196,46),rec('Watering-can',1.048,-2.472,-24),
       rec('Bar-stool',2.763,-2.814),rec('Orange-tree',6.958,1.244),rec('Lombardy-poplar',-1.579,3.331),
       rec('Wheelbarrow',-1.157,-3.02,37),rec('Box-hedge',5.611,-4.484),
       rec('Pigeon',3.178,-3.475,-51),rec('Pigeon',3.615,-3.813,52),
       rec('Step-ladder',6.74,3.501,47),rec('Apple-tree',7.1,-2.129,45),rec('Tabby',.518,-1.211,33)]
    return p

def canal_reach(x0,y0,n,bridge_at,pier_at):
    plan=[]
    # Local edge indices run counterclockwise from south. A corner starts south and west.
    for j in range(n):
        if j==bridge_at:
            plan.append(at_site(BRIDGE,x0,y0+3*j,90))
            continue
        for i in range(2):
            if j==0:code,ang=ELBOW,i*90
            elif j==n-1:code,ang=ELBOW,270-i*90
            elif i==1 and j==pier_at:code,ang=WET,0
            else:code,ang=BANK,270-180*i
            plan.append(at_site(code,x0+i*3,y0+j*3,ang))
    plan.append(rec('Landing-stage',x0+6,y0+3*pier_at+1.5,90,WATER_Z))
    return plan

def ferry_landing():
    p=pavement(-3,0,1,4)+pavement(6,0,2,4)+canal_reach(0,0,4,2,1)
    p+=[rec('Dinghy',2.562,4.124,85,WATER_Z),rec('Mooring-buoy',1.051,2.958,0,WATER_Z),
        rec('Mallard',2.123,10.671,-56,WATER_Z),rec('Duckling',1.651,10.819,-26,WATER_Z),
        rec('Duckling',1.399,11.216,-39,WATER_Z),rec('Fishing-basket',4.174,4.992,-12),
        rec('Fish-trug',5.151,4.061,0),rec(ELI,6.964,4.189,-31),rec('Gull',4.307,3.877,67),
        rec('Life-ring',6.327,5.678,-31),rec('Fish-on-ice',8.431,5.572,11),
        rec('Sheepdog',8.814,3.859,-49),rec('Rack-of-oars',7.212,1.239,38),
        rec('Box-van',10.443,7.774,-89),rec('Weeping-willow',-1.1,2.399),
        rec('Twin-lantern',-.534,5.3,-90),rec('Drinking-fountain',-1.257,10.715,52),
        rec('Timber-bench',7.884,10.333),rec('Lombardy-poplar',10.512,10.977)]
    return p

def dressing(q=False):
    p=[]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        base=rec('',x,y,i*90)
        a=(i+int(q))%2
        for r in [rec('Twin-lantern',.97,-2.238),rec('Lombardy-poplar' if a else LIGHT,10.78,-2.329),
                  rec('Twin-lantern' if a else LIGHT,24.942,-2.277),
                  rec('Lombardy-poplar' if a else TREE,5.234,-2.236,31*i),
                  rec('Timber-bench' if a else 'Box-hedge',18.174,-2.431,180),
                  rec('Basket-bin' if a else 'Letter-box',20.756,-2.349)]:
            p.append(under(base,r))
    return p

def gardens():
    p=deck()
    p+=[at_site(HONEY,0,0),at_site(TEA,21,0,90),at_site(POTS,9,21,180),
        at_site(BLOOM,21,21,180),at_site(CIDER,0,21,270),at_site(COFFEE,0,9,270),
        at_site(OVEN,21,9,90)]
    p+=[rec('Bandstand',13.487,13.732),rec('Lantern-arch',13.5,.606),
        rec('Rose-trellis',18.01,25.11),rec('Pergola',4.598,17.777,90),
        rec('Coffee-bar',10.074,12.942,90),rec('Ice-cream-cart',16.975,13.968,90),
        rec('Clock-pillar',17.907,18.194),rec('Drinking-fountain',8.992,17.974),
        rec('Fingerpost',11.295,2.146,8),rec('Notice-wall',22.591,19.243,180)]
    p+=[rec('Stand-Honey',8.618,3.715),rec('Stand-Garden',8.611,7.386),rec('Stand-Tea',18.264,3.731),
        rec('Stand-Berry',18.271,7.412),rec('Stand-Squash',7.518,13.847,90),
        rec('Stand-Grove',19.783,13.831,270),rec('Stand-Forager',8.78,20.2,180),
        rec('Stand-Spice',17.355,20.977,180),rec('Honey-cart',9.428,5.201,9)]
    p+=[rec(ROSA,8.193,2.597,43),rec(THEO,9.436,2.363,-58),rec(MARA,17.264,2.59,-44),
        rec(NOOR,12.681,19.62,-9),rec('Pottery-shelf',11.113,20.416,6),rec('Potters-wheel',14.1,19.88,21),
        rec('Bar-stool',13.2,18.73,3),rec('Flower-cart',16.462,23.36,91),
        rec('Pigeon',12.473,8.597,18),rec('Pigeon',12.912,8.4,-72),rec('Hen',4.32,6.893,-57),
        rec('Rabbit',1.039,7.348,-61),rec('Tabby',7.38,2.266,21),
        rec('Parcel-stack',23.27,7.238,-24),rec('Bread-trike',24.17,7.752,13)]
    p+=[rec('Apple-tree',1.651,17.327),rec('Apple-tree',25.261,17.971),rec('Orange-tree',20.025,1.539),
        rec('Lombardy-poplar',.962,19.178),rec('Box-hedge',1.742,8.547),rec('Rose-trellis',7.483,18.338,84),
        rec('Vegetable-bed',5.246,8.151),rec('Pumpkin-patch',24.758,15.987),
        rec('Bee-hive',1.801,6.748,-7),rec('Bee-hive',2.947,6.781,7),rec('Sunflower-tub',3.167,7.957),
        rec('Picket-fence',.157,7.492,90),rec('Cold-frame',24.613,20.148),
        rec('Herb-trough',18.368,8.711),rec('Seedling-bench',10.865,9.067,-13),
        rec('Watering-can',9.352,9.11,5),rec('Nursery-frame',20.039,16.794,-90)]
    p+=tea_set(18.214,5.5,3)+tea_set(7.49,5.456,91)
    p+=dressing()
    return p


def quays():
    p=[r for r in deck() if not (r.code==SQUARE and 9<=r.x<15 and 3<=r.y<24)]
    p+=canal_reach(9,3,7,3,1)
    p+=[at_site(FISH,0,0),at_site(COFFEE,21,0),at_site(TEA,0,12,270),
        at_site(POTS,21,12,90),at_site(DAIRY,0,21,180),at_site(OVEN,21,21,180),
        at_site(HONEY,15,21,180)]
    p+=[rec('Dinghy',10.864,7.54,88,WATER_Z),rec('Mooring-buoy',10.553,10.421,0,WATER_Z),
        rec('Dinghy',12.917,19.685,77,WATER_Z),rec('Mooring-buoy',13.402,22.184,0,WATER_Z),
        rec('Mallard',11.267,16.781,-46,WATER_Z),rec('Duckling',10.811,17.285,-23,WATER_Z),
        rec('Duckling',10.307,17.397,-64,WATER_Z),rec('Duckling',10.488,17.936,-48,WATER_Z)]
    p+=[rec('Fishing-basket',13.291,7.959,-9),rec('Gull',13.22,6.912,68),
        rec('Fish-trug',14.128,7.228,-19),rec(ELI,15.806,7.405,-11),rec('Life-ring',15.369,8.808,-4),
        rec('Fish-on-ice',17.346,8.796,-8),rec('Fish-on-ice',19.847,8.657,-4),
        rec('Sheepdog',17.154,7.134,-43),rec('Rack-of-oars',17.112,5.197,21),
        rec('Gull',8.279,10.739,-3),rec('Gull',8.481,15.712,52),
        rec('Weeping-willow',7.274,8.957,-21),rec('Weeping-willow',15.542,18.141,19),
        rec('Life-ring',8.766,16.913,-91),rec('Twin-lantern',15.542,11.348,90),
        rec('Twin-lantern',8.479,11.28,-90),rec('Twin-lantern',15.428,15.727,90)]
    p+=[rec('Delivery-bike',6.694,3.928,94),rec('Bike-rack',6.614,1.432,90),
        rec('Box-van',23.164,8.264,14),rec('Tow-trolley',25.143,9.456,-63),
        rec('Parcel-stack',24.291,10.189,-24),rec('Lantern-arch',12.047,1.682),
        rec('Pastry-case',19.879,2.542,88),rec(MARA,18.843,2.543,-23),rec('Coffee-bar',18.197,1.152,6),
        rec('Tabby',16.871,4.057,-73),rec('Tea-wagon',2.671,7.413,-15),
        rec('Stand-Grove',2.414,10.831),rec('Stand-Forager',4.949,10.832),
        rec('Stand-Spice',2.437,19.536,180),rec('Stand-Tea',5.019,19.531,180),
        rec('Picket-gate',.276,19.49,90),rec('Box-hedge',.317,10.054,90),
        rec('Lombardy-poplar',8.59,19.187),rec('Lombardy-poplar',8.59,23.681),
        rec('Timber-bench',8.589,21.443,-90),rec('Pigeon',8.164,22.191,-14),
        rec('Rose-trellis',11.911,25.716),rec('Vegetable-bed',18.949,19.93,9),
        rec('Flower-cart',22.215,19.983,169),rec('Bread-trike',25.243,19.742,185),
        rec('Orange-tree',19.444,15.945,-61),rec('Flower-bucket',20.733,16.481,-29)]
    p+=tea_set(4.903,7.572,43)+tea_set(18.191,11.317,-6)
    p+=dressing(True)
    return p

def road_corner(r):
    w,d=PARTS[r.code][-1]
    middle=under(r,rec('',w/2,d/2))
    return round(middle.x,4),round(middle.y,4)

def west_ids(records):
    return tuple(i+1 for i,r in enumerate(records) if r.code in (CROSS,ROAD) and road_corner(r)[0]==-6)

TOWN_QUARTERS=[('Hall-Square',0,0),('Canal-Market',39,0),('Honey-Gardens',0,39),('Open-Street',39,39)]
BLOCKS=tuple(name for name,*_ in TOWN_QUARTERS)
def township():
    out=[]
    roads=set()
    # Eight figures retain individual identities across one physical town.
    owners={'Hall-Square':{ADA,THEO},'Open-Street':{VIO,TOM},'Honey-Gardens':{ROSA,NOOR},'Canal-Market':{ELI,MARA}}
    for name,x,y in TOWN_QUARTERS:
        base=rec('',x,y)
        for r in PLANS[name]():
            if r.code in PEOPLE and r.code not in owners[name]:continue
            t=under(base,r)
            if t.code in (CROSS,ROAD):
                key=road_corner(t)
                if key in roads:continue
                roads.add(key)
            out.append(t)
    out += [rec('Box-van',16.81,-4.578,180,-.132),rec('Delivery-bike',21.497,-4.127,164,-.132),
            rec('Flower-cart',34.571,7.112,76,-.132),rec('Bread-trike',31.696,22.043,267,-.132),
            rec('Delivery-bike',-4.322,47.381,86,-.132),rec('Box-van',31.546,51.211,-90,-.132),
            rec('Ice-cream-cart',59.806,34.367,3,-.132),rec('Orchard-cart',42.673,31.529,91,-.132),
            rec('Bread-trike',56.772,-4.346,175,-.132),rec('Tea-wagon',10.823,31.578,9,-.132)]
    assert sum(1 for p in out if p.code==CROSS)==9 and sum(1 for p in out if p.code in PEOPLE)==8
    return out

@lru_cache(maxsize=1)
def library_layout():
    # Life-size, on the same plane. Every swatch remains a real object at native scale.
    dims={}
    for code,(group,fn,layer,*_) in PARTS.items():
        b=Builder()
        b.layer=layer
        fn(b)
        points=[p for coords,*_ in b.layers.values() for p in coords]
        x0,y0=min(v.x for v in points),min(v.y for v in points)
        dims[code]=(x0,y0,max(v.x for v in points)-x0,max(v.y for v in points)-y0)
    rows=[(BUILDINGS[:6],.756),([*BUILDINGS[6:],CROSS,ROAD,WALK,TURN,SQUARE],.603),
          ([*WATER,*[k for k in BOOTH if k!='End-cap'][:7]],.537),
          ([*BOOTH[7:],*PLAN['Harbour'][4:]],.512),
          ([k for k in PARTS if PARTS[k][0]==2],.353),
          (PLAN['Garden']+PLAN['Town'],.508),
          ([k for k in PARTS if PARTS[k][0] in (5,6)]+PLAN['Delivery'],.424),
          (PEOPLE+PLAN['Animals']+PLAN['Furniture'],.351),
          ([k for k in PARTS if PARTS[k][0]==4]+PLAN['Trades']+PLAN['Table'],.241),
          (PLAN['Harvest']+PLAN['Larder'],.161)]
    result=[]
    y=0.
    for codes,gap in rows:
        parts=[]
        w=0.
        for code in codes+[None]:
            if code is None or w+dims[code][2]>47.2:
                x=-(w-gap)*.5
                depth=max(dims[k][3] for k in parts)
                for k in parts:
                    x0,y0,width,d=dims[k]
                    result.append(rec(k,round(x-x0,5),round(y-y0-depth+.17*(depth-d),5)))
                    x+=width+gap
                y-=depth+gap+.54
                parts=[]
                w=0.
                if code is None:break
            parts.append(code)
            w+=dims[code][2]+gap
    assert len(result)==len(PARTS) and {r.code for r in result}==set(PARTS)
    return result


PLANS={
        'First-Sale':vignette, 'Honey-Kiosk':honey_kiosk,'Tea-Lane':tea_lane,
        'Kiln-Yard':kiln_yard,'Ferry-Landing':ferry_landing,'Stocked-Hall':marketplace,
        'Hall-Square':lambda:full(False),'Open-Street':lambda:full(True),
        'Honey-Gardens':gardens, 'Canal-Market':quays, 'Market-Town':township, 'Modules':library_layout}
