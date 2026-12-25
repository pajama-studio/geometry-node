"""Wheelhouse | module definitions and documented placement plans."""
from outside import *
from ground import SURFACES,ROAD,CROSS,WALK,TURN,SQUARE,grade,lawn,CUT,LAWN
from collections import namedtuple,Counter,defaultdict
import numpy as np
FAMILIES=['Cycles','People','Buildings','Workshop','Furnishings','Accessories','Outside','Track','Ground']
PARTS={}
BIKES={}
DEFS=namedtuple('Module','group factory label description site snap')
def add(key,group,factory,label,description,site=None,snap='Base centre'):
    assert key not in PARTS,key
    PARTS[key]=DEFS(group,factory,label,description,site,snap)
    return key
for key in MODELS:
    code=MODELS[key][0].replace(' ','-')
    BIKES[code]=Spec.preset(key)
    add(code,0,lambda b,k=key:compose(Spec.preset(k))[0],'Chassis',MODELS[key][-1]+'.',None,'Below rear axle, +X forward')
BELL,RIDGE,FOLD,DECK,PORTER,SPRINT=BIKES
MAE=add('Mae',1,lambda b:actor(b,0),'Portrait','One hand on the bell lever, one at her ear. Use the First Ring placement.')
OTIS=add('Otis',1,lambda b:actor(b,1),'Portrait','Seats on the shop stool. Fits the socket ratchet and rear guard in First Ring.',None,'Under stool centre')
for k,h in HOUSES.items():
    desc={'service':'Through the roller door to the truing jig, parts bins and beech bench. Two strips of roof lights.',
          'hire':'Helmet tree, return keys, ledger and hire counter. Look for the wing sign above the shade.',
          'paint':'Drying rail, enamel swatches, trolley and a raised daylight monitor.',
          'club':'A route library and tea tables below the clock. The upper tower is a fixed architectural detail.'}[h.icon]
    add(k,2,lambda b,kk=k:building(b,kk),'Masonry',desc,(h.w,h.d),'Front left corner of plot')
WORKS,HIRE,LAB,CLUB=HOUSES
SHED=add('Cycle-shelter',2,shelter,'Frame','Open shelter with a removable vaulted canopy. Repeat across X.',(3,3),'Front left corner of plot')
STAND=add('Post-stand',3,lift,'Tube base','Padded seatpost clamp. Match the service cycle in First Ring.',None,'Below centre of column')
SEATCODE=add('Shop-stool',3,roller_seat,'Stool','Low padded seat with a 455 mm top. Fits Otis.')
RATCHET=add('Socket-ratchet',3,socket_wrench,'Handle','Loose socket tool. Put the socket origin on a drive-side nut.',None,'Socket centre, mouth toward +Y')
for k,f,description in [
 ('Repair-mat',shop_floor,'A 3 × 2.04 m work mat. Place feet at 0.024 m.'),
 ('Beech-bench',bench,'Timber top at 0.914 m, drawer pulls, worn ruler and open shelf.'),
 ('Tool-board',pegboard,'Upright beech organizer with hand tools, hooks and oil shelf.'),
 ('Bench-vice',vice,'Screw vice with two jaws. Let the handle project over the front edge.'),
 ('Truing-jig',stand_truer,'Upright forks with paired side gauges. Set the loose wheel origin 0.111 m above the base.'),
 ('Floor-pump',pump,'Floor pump with gauge, plunger and curved hose.'),
 ('Puncture-tin',repair_tin,'Open repair tin with patches and glue.'),
 ('Spanner',open_spanner,'Open jaw and boxed end for a pegboard or worktop.'),
 ('Pliers',pliers,'Red grips with a peened hinge.'),
 ('Screwdriver',flat_driver,'Flat tip, steel shank and amber handle.'),
 ('Hex-keys',hexkit,'Five hex keys on one clip.'),
 ('Chain-oil',oil,'Lubricant bottle with a fine spout.'),
 ('Tube-pack',folded_tube,'Folded inner tube and a proud valve.'),
 ('Frame-rail',frame_rack,'Part-painted frame hung from a two-hook drying rail.'),
 ('Paint-cart',paint_cart,'Three shelves on castors with enamel tins and a brush.'),
 ('Enamel-tin',paintpot,'Single closed tin with a wire bail.'),
 ('Swatches',sampleboard,'An eighteen-colour wall display.'),
 ('Tyre-bin',wheel_bin,'Six bays for five spare tyres. One space left open.')]:
    add(k,3,f,'Tool',description)
for k,f,description in [
 ('Hire-counter',counter,'Two-door counter with a worktop at 1.0315 m.'),
 ('Return-keys',key_board,'Wall rack with numbered tags and four empty hooks.'),
 ('Desk-bell',desk_bell,'Brass counter bell.'),
 ('Helmet-tree',helmet_tree,'Four helmets on a five-position stand.'),
 ('Map-display',pamphlet,'Folded maps in a shallow three-tier display.'),
 ('Route-map',mapboard,'Framed wall map with a loop and five stops.'),
 ('Member-boxes',cabinet,'Open shelving with labelled storage boxes.'),
 ('Ledger',routes,'Open hire ledger with a pencil.'),
 ('Club-table',round_table,'Round table on a cast pedestal. Top at 0.7503 m.'),
 ('Club-chair',club_chair,'Timber chair with upholstered pads.'),
 ('Tea-cup',mug,'Tea, blue rim and a swept handle.'),
 ('Keeper',cat,'A curled-up tabby for a seat, shelf or delivery box.')]:
    add(k,4,f,'Furniture',description)
def carry_bag(b):
    with b.at(0,-.082,.29):portbag(b,1)
    return b
def bed(b):
    with b.at(-.258,0,0):deckbox(b)
    return b
def loose_basket(b):
    with b.at(z=.000145):wicker(b)
    return b
def case(b):trunk(b);return b
def brass_bell(b):ding(b,(0,0,.026));return b
for k,f,description in [
 ('Service-wheel',spare,'A full-size front wheel, with its mesh pivot on the axle.'),
 ('Spare-tyre',tire,'Loose tyre with gum sidewalls.'),
 ('Delivery-trailer',cargo_trailer,'Twin-wheel trailer with a grounded prop foot. Hitch to Day Bell as shown in Fleet.'),
 ('Helmet',helmet,'Vented shell, chin strap and buckle. A counter prop.'),
 ('Wicker-basket',loose_basket,'Freestanding basket with bound lip.'),
 ('Pannier',carry_bag,'Single pannier with twin straps.'),
 ('Delivery-trunk',case,'Latched leather delivery case.'),
 ('Timber-box',bed,'Empty open cargo box with finger pulls.'),
 ('Bar-bell',brass_bell,'Brass bell with a red thumb pad.')]:
    add(k,5,f,'Accessory',description)
for k,f,description in [
 ('Front-dock',dock,'Three parking slots. Wheels face +Y with the middle front hub at the origin.'),
 ('Day-lockers',lockers,'Twelve numbered day lockers.'),
 ('Open-sign',roadside_sign,'Two-sided A-frame with hours.'),
 ('Path-lamp',lamp_post,'Curved enamel lamp post with a brass brace.'),
 ('Route-post',wayfinding,'Enamel fingers pointing to three destinations.'),
 ('Water-stop',refill,'Public refill bowl and brass tap.'),
 ('Hoop-bench',bench_park,'Park bench with cast arms and timber slats.'),
 ('Bollard',bollard,'Reflective post for the edge of a lane.'),
 ('Shade-tree',tree,'Branching deciduous tree in a stone surround.'),
 ('Flower-tub',tub,'Barrel planter with late summer flowers.')]:
    add(k,6,f,'Street',description)
for k,f,description,site,snap in [
 ('Loop-end',curve,'Half-circle. The strip joins at X = 6 m. Rotate 180 degrees for the east end.',(6,9),'Southwest of 6 × 9 m lot'),
 ('Loop-pair',lane,'Two parallel strips. Repeat every 3 m between two ends.',(3,9),'Southwest of 3 × 9 m lot'),
 ('Cycle-lane',street_lane,'Bidirectional green strip with a dashed centre line. Repeat along X.',(3,3),'Southwest of 3 × 3 m lot'),
 ('Bike-stencil',marking,'Direction chevron and bicycle symbol on one layer. Along +X.',None,'Stencil centre, +X forward'),
 ('Finish-line',starting_line,'Two rows of chequers across the lane.',None,'Centre of first row'),
 ('Loop-gate',trail_gate,'Free-standing arch with 2.3 m of headroom. Feet straddle a strip.',None,'Ground between feet'),
 ('Practice-cone',cone,'Freestanding slalom cone on a weighted foot.',None,'Base centre')]:
    add(k,7,f,'Track',description,site,snap)
add(CUT,8,grade,'Grade','Roll from street to green lane. The low end faces the road.',(3,3),'Southwest corner at pavement datum')
add(LAWN,8,lawn,'Turf','Level turf on the courtyard datum. Replaces one stone tile.',(3,3),'Southwest corner')
add('Garden-bed',6,planter,'Flowers','Low rectangular brick planter with clipped shrubs and flowers.')
for k,description in zip(SURFACES,['Street across X, 6 m wide. Surface 0.132 m below the yard.',
         'Four-way 6 m crossing with markings.', 'Sidewalk with kerb along the front.', 'Sidewalk turn. Kerbs face south and west.',
         'Level stone court and building support.']):
    add(k,8,lambda b,name=k:mesh_tile(b,name),'Base',description,(6 if k==CROSS else 3,6 if k in (CROSS,ROAD) else 3),'Southwest corner at pavement level')

# Set useful placement origins instead of the geometric centre of an asymmetric silhouette.
for code,snap in {
    MAE:'Standing reference between feet',
    'Tool-board':'Lower board edge at centre, tools face -Y',
    'Bench-vice':'Centre of mounting plate, handle to -Y',
    'Spanner':'Open jaw at bench level, handle along +Y',
    'Pliers':'Between jaws at bench level, grips along +Y',
    'Screwdriver':'Under flat tip, handle along +Y',
    'Hex-keys':'Centre of holder at bench level',
    'Swatches':'Bottom edge of display, faces -Y',
    'Return-keys':'Bottom edge of rack, faces -Y',
    'Route-map':'Bottom edge of frame, faces -Y',
    'Delivery-trailer':'Below crate centre, tow point toward +X',
    'Front-dock':'Centre front tyre contact point, bikes face +Y',
    'Path-lamp':'Column foot, light extends to -Y',
    'Route-post':'Post foot',
    'Bar-bell':'Base below dome',
    'Service-wheel':'Below axle, axle pivot at Z = 0.35 m',
    'Spare-tyre':'Below centre of upright tyre'
}.items():
    PARTS[code]=PARTS[code]._replace(snap=snap)

# Service-Bell is the shop-worn, centre-stand-free version of Day Bell.
# It appears in context only, and is not sold as a seventh model.
SERVICE='Service-Bell'
def metadata(k):return PARTS[k if k!=SERVICE else BELL]
def make(k):
    b=Builder()
    b.layer=metadata(k).label
    src=demo_bike(b) if k==SERVICE else PARTS[k].factory(b)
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
    greens=({(i,j) for i in (0,1) for j in (3,4)}|{(0,5),(7,4),(8,4),(8,8),(6,8)} if row else
            {(i,j) for i in (0,1) for j in (7,8)}|{(0,0),(1,0),(2,0),(6,1),(6,2),(7,3),(8,3),(6,8)})
    result=[rec(LAWN if (i,j) in greens else SQUARE,3*i,3*j) for j in range(9) for i in range(9)]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        result.extend(shift(x,y,i*90,[rec(CROSS,-9,-9),rec(TURN,-3,-3)]+
            [rec(ROAD,-3+3*k,-9) for k in range(11)]+[rec(CUT if row and i in (0,2) and k==4 else WALK,3*k,-3) for k in range(9)]))
    return result
def service(x=.0,y=.0,yaw=0):
    # The local centre of the mat is offset to contain all four planted shoe soles.
    p=[rec('Repair-mat',.184,.142)]
    for name,fn,pivot,ang in scene_spec():
        p.append(rec(name,pivot[0],pivot[1],ang*180/pi,pivot[2]+.024))
    return shift(x,y,yaw,p)
def dock_plan(x,y,a=0,cover=True,bikes=(RIDGE,BELL,FOLD)):
    x0=rec('',x,y,a)
    items=[rec('Front-dock',0,0)]
    if cover:items.append(rec(SHED,-1.5,-1.986))
    for j,k in enumerate(bikes):
        if k is None:continue
        items.append(rec(k,(j-1)*.916,-Fit(BIKES[k]).front,90))
    return [under(x0,item) for item in items]
def trailer_set(x,y,a=0,kitten=True):
    items=[rec(BELL),rec('Delivery-trailer',-1.043,0)]
    if kitten:items.append(rec('Keeper',-1.103,-.034,12,.283))
    return shift(x,y,a,items)
def example():
    return ([rec(SQUARE,-3+3*i,-3+3*j) for j in (0,1) for i in (0,1)]
      +service(-.289,-.411)
      +[rec('Beech-bench',.228,1.741),rec('Tool-board',.228,2.109,0,BENCH),
        rec('Bench-vice',-.631,1.612,0,BENCH),rec('Truing-jig',.856,1.669,0,BENCH),
        rec('Service-wheel',.856,1.669,0,BENCH+.111),
        rec('Puncture-tin',.116,1.728,0,BENCH),rec('Chain-oil',-.283,1.814,0,BENCH),
        rec('Tube-pack',.558,1.755,11,.167),rec('Pliers',-.411,1.49,-2,BENCH),
        rec('Floor-pump',1.697,.351,22),rec('Paint-cart',-2.067,.604,34),rec('Open-sign',-2.113,-1.461,19),
        rec('Tyre-bin',-1.927,2.158,4),rec('Flower-tub',2.126,1.92),rec('Keeper',1.698,-1.264,-42)])
def workshop():
    # A 3 by 3 tile cut of the town, with the bay and the delivery area accessible.
    plan=[rec(SQUARE,i*3,j*3) for j in range(3) for i in range(3)]
    return (plan+[rec(WORKS,0,3)]+service(1.705,1.287,-7)+[
        rec('Floor-pump',3.674,2.313,12),rec('Open-sign',6.494,2.374,-21),
        rec('Keeper',.358,.346,51),rec('Flower-tub',8.492,2.522),
        rec(DECK,6.319,.741,17),rec('Paint-cart',7.546,2.311,8)])
def studio_fleet():
    # Objects at the origin share no external data or geometry cache with other files.
    return [rec(k,-.72+(3.37 if i%2 else 0),-1.81+(i//2)*1.81)
             for i,k in enumerate(BIKES)]+[rec('Delivery-trailer',-1.763,-1.81),rec('Keeper',-1.823,-1.844,12,.283)]
def shops():
    return [rec(WORKS),rec(HIRE,10.2,0),rec(LAB,0,7.45),rec(CLUB,7.2,7.45),rec(SHED,14.1,8.39)]


def promenade(row=False):
    p=[]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        p+=shift(x,y,i*90,[rec('Path-lamp',.766,-2.041),rec('Path-lamp',10.331 if row and i in (0,2) else 13.523,-2.087),
                    rec('Path-lamp',25.171,-2.069),rec('Hoop-bench',17.079,-2.199,180),
                    rec('Shade-tree',2.836 if row and i==0 else 5.744,-2.113,i*63),rec('Shade-tree',21.219,-2.116,-i*39),
                    rec('Bollard',-.122,-.574),rec('Bollard',27.594,-.528)])
    return p
def loop_yard():
    p=deck()
    p+=[at_site(WORKS,9,21),at_site(HIRE,0,9,90),at_site(LAB,9,0,180),at_site(CLUB,21,12,-90)]
    p+=service(11.419,19.556,-3)
    p+=[rec('Floor-pump',13.478,19.398,26),rec('Open-sign',9.484,19.818,19),
        rec('Flower-tub',9.311,20.648),rec('Flower-tub',17.691,20.901),
        rec('Paint-cart',15.911,19.773,-18),rec('Keeper',16.859,19.494,32)]
    p+=[at_site('Loop-end',6,9),at_site('Loop-pair',12,9),at_site('Loop-end',15,9,180),
        rec('Loop-gate',13.528,13.496-LANE,90),rec('Finish-line',13.468,13.5-LANE,0,.008),
        rec('Bike-stencil',13.571,13.95+LANE,180,.008)]
    p+=[rec('Hoop-bench',13.32,14.566),rec('Water-stop',15.183,14.56),rec('Flower-tub',11.708,14.553),
        rec('Garden-bed',10.878,13.615,90),rec('Route-post',16.261,13.295,81),rec('Practice-cone',13.612,12.117),
        rec('Practice-cone',11.682,12.117),rec('Practice-cone',12.642,12.117)]
    p+=dock_plan(4.525,6.514,0,True,(FOLD,None,BELL))
    p+=dock_plan(1.53,6.514,0,True,(RIDGE,SPRINT,PORTER))
    p+=dock_plan(3.256,17.613,180,False,(None,SPRINT,RIDGE))
    p+=trailer_set(3.129,8.021,5)
    p+=[rec('Day-lockers',1.896,16.249,180),rec('Helmet-tree',6.608,10.476,69),
        rec('Open-sign',6.709,13.656,69),rec('Flower-tub',6.632,14.764,73),
        rec('Bollard',6.379,9.281),rec('Bollard',6.392,8.557),
        rec(DECK,15.381,4.499,-53),rec('Frame-rail',10.402,7.019,176),
        rec('Paint-cart',13.818,7.156,193),rec('Bollard',12.253,7.911),rec('Bollard',13.282,7.929),
        rec('Hoop-bench',20.723,7.412,74),rec('Water-stop',19.965,9.19,69),rec('Shade-tree',19.439,5.767,141),
        rec('Shade-tree',24.793,9.823,-32),rec('Shade-tree',7.162,3.036,21),
        rec('Shade-tree',3.37,23.832,122),rec('Hoop-bench',4.116,22.474,12),rec('Route-post',7.766,18.73,39),
        rec('Day-lockers',23.927,21.319,0)]
    p+=dock_plan(23.286,4.289,-90,True,(None,FOLD,RIDGE))
    p+=dock_plan(22.35,24.893,0,True,(BELL,PORTER,None))
    p+=[rec('Club-table',21.527,11.016),rec('Club-chair',20.77,10.919,101),rec('Club-chair',22.374,11.119,-76),
        rec('Tea-cup',21.608,10.788,68,.7503),rec('Flower-tub',20.534,13.37),rec('Flower-tub',20.402,16.798),
        rec('Bollard',7.985,2.276),rec('Bollard',7.979,1.319),rec('Bollard',7.964,.418),
        rec('Shade-tree',1.805,1.634,17),rec('Hoop-bench',3.967,1.306,21),rec('Route-post',6.206,1.699)]
    p+=[rec('Garden-bed',4.727,21.616),rec('Garden-bed',.716,24.631,90),
        rec('Garden-bed',22.25,9.324),rec('Garden-bed',1.501,.437),rec('Garden-bed',19.08,7.964),
        rec('Garden-bed',17.735,1.694,90),rec('Garden-bed',23.977,26.27)]
    return p+promenade()
def rental_row():
    p=deck(True)
    p+=[at_site(WORKS,0,0),at_site(HIRE,21,3,90),at_site(LAB,21,18,-90),at_site(CLUB,0,21,180)]
    p+=[at_site('Cycle-lane',12,3*i,90) for i in range(9)]
    for i in range(5):
        p+=[rec('Bike-stencil',14.061,1.581+i*5.976,90,.008),
            rec('Bike-stencil',12.948,1.568+i*5.976,-90,.008)]
    for i in (0,3,6,9,15,18,21,24):
        for side in [-1,1]:p.append(rec('Bollard',13.5+side*1.61,i+.862))
    for j in range(3):
        p+=dock_plan(18.463,6.012+3*j,-90,True,[(BELL,FOLD,None),(RIDGE,PORTER,SPRINT),(FOLD,None,BELL)][j])
    for j in range(2):
        p+=dock_plan(7.186,15.994+3*j,90,True,[(SPRINT,RIDGE,FOLD),(BELL,None,PORTER)][j])
    p+=[rec('Day-lockers',.712,9.32,90),rec('Day-lockers',.712,12.108,90),
        rec('Shade-tree',2.489,15.953),rec('Hoop-bench',3.933,14.866,-29),rec('Flower-tub',3.058,13.91),
        rec('Helmet-tree',22.035,9.931,20),rec('Open-sign',24.871,9.966,174),
        rec('Route-post',20.971,10.759,52),rec('Shade-tree',24.502,13.523,27),
        rec('Day-lockers',24.29,16.393),rec('Hoop-bench',21.713,16.343),
        rec('Water-stop',20.173,15.692),rec('Flower-tub',21.603,17.497),
        rec('Route-post',10.279,7.349,177),rec('Shade-tree',10.711,3.15,45),
        rec('Shade-tree',16.694,25.106,17),rec('Shade-tree',20.271,1.942,251),
        rec('Shade-tree',4.575,9.954,181),rec('Hoop-bench',3.421,8.215,11),
        rec('Hoop-bench',7.803,7.45),rec('Flower-tub',9.297,7.64),
        rec('Frame-rail',19.605,22.072,-90),rec('Paint-cart',18.641,19.184,-74),
        rec('Practice-cone',16.497,15.719),rec('Practice-cone',16.64,17.364),rec('Practice-cone',16.793,19.069),
        rec('Cycle-shelter',0,17.998),rec('Hoop-bench',1.53,20.12),rec('Club-table',1.62,19.138),
        rec('Tea-cup',1.411,19.163,0,.7503),rec('Ledger',1.729,18.986,0,.7503),
        rec('Shade-tree',10.137,23.468),rec('Water-stop',7.725,23.401),
        rec('Bollard',7.369,24.889),rec('Shade-tree',22.164,25.928,50),
        rec('Route-post',17.436,3.631),rec('Open-sign',1.41,-.683,17),rec('Flower-tub',8.526,-.687)]
    p+=service(8.576,10.718,41)
    p+=shift(8.576,10.718,41,[rec('Floor-pump',2.039,.32,-40),rec('Paint-cart',-1.928,.451,10),
                            rec('Open-sign',.316389,1.767506,152),rec('Flower-tub',1.696,1.726)])
    p+=trailer_set(15.802,9.518,85)
    p+=[rec(DECK,11.026,18.861,90),rec(DECK,15.826,3.424,94),rec(PORTER,6.238,23.891,-86)]
    p+=[rec('Garden-bed',4.26,11.863),rec('Garden-bed',1.476,15.827,90),
        rec('Garden-bed',25.862,13.498,90),rec('Garden-bed',23.351,11.926),rec('Garden-bed',24.729,26.311)]
    return p+promenade(True)

PLANS={'First-Ring':example,'Open-Bay':workshop,'Fleet':studio_fleet,'Test-Loop':loop_yard,'Hire-Row':rental_row}
BLOCKS=('Test-Loop','Hire-Row')
EAST='JOIN | Wheelhouse east'
WEST_EDGE=(82,148,*range(150,161))

def east_collection(roots):
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['wh_id'] in WEST_EDGE:
            assert r['wh_code'] in (ROAD,CROSS)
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

def heading(root,k,ang):
    if k=='Loop-end' and ang%360==180:
        root.rotation_mode='QUATERNION'
        root.rotation_quaternion=(0,0,0,1)
    else:root.rotation_euler.z=radians(ang)

def attach(g,k,ms,xyz=(0,0,0),ang=0.,num=None):
    meta=metadata(k)
    root=put(g,k,None,xyz)
    heading(root,k,ang)
    root.empty_display_type='PLAIN_AXES'
    root.empty_display_size=.136 if not meta.site else .38
    root['wh_code']=k
    if num is not None:root['wh_id']=num
    root['wh_category']=FAMILIES[meta.group]
    root['wh_origin']=meta.snap
    root['wh_note']=meta.description if k!=SERVICE else 'Workshop copy. Frame wear and lift height are specific to this pose.'
    put_layers(g,root,k,ms,k in BIKES)
    if k in BIKES:cycle_tags(root,BIKES[k])
    if k in ACTORS:hand_groups(root)
    return root
def lights(g,k,o):
    if k in HOUSES:
        h=HOUSES[k]
        for x in ((2.37,6.56) if h.w==9 else (1.714,4.274)):
            point(g,(x,2.852 if h.icon=='service' else 3,h.h-.786),98,.371,(1,.688,.391),o)
def batch(plan,library=False,lighting=True):
    cache={}
    groups={}
    roots=[]
    for i,r in enumerate(plan):
        k=r.code
        meta=metadata(k)
        family=FAMILIES[meta.group]
        if meta.group not in groups:groups[meta.group]=col(f'{meta.group+1:02} | {family}')
        g=groups[meta.group]
        if k not in cache:
            cache[k]=anchored(make(k),k)
            if library:
                asset=bpy.data.collections.new('WH | '+k)
                asset.use_fake_user=True
                attach(asset,k,cache[k])
                asset.asset_mark()
                asset.asset_data.author='Pajama Miniatures'
                asset.asset_data.description=meta.description
                asset.asset_data.tags.new(family)
        ob=attach(g,k,cache[k],(r.x,r.y,r.z),r.yaw,i+1)
        if lighting:lights(g,k,ob)
        roots.append(ob)
    ctx.view_layer.update()
    return roots
def catalog():
    # A clear grid for inspecting the complete collection, with deliberately large gaps.
    rows=[
        [(WORKS,0,22),(HIRE,10,22),(LAB,17,22),(CLUB,24,22),(SHED,31,22)],
        [(CROSS,0,14),(ROAD,7,14),(WALK,11,17),(TURN,15,17),(SQUARE,19,17),
         ('Loop-end',22,12),('Loop-pair',29,12),('Cycle-lane',33,17)],
    ]
    result=[rec(k,x,y) for row in rows for k,x,y in row]+[rec(CUT,33,12.4),rec(LAWN,34.551,21.245),rec('Garden-bed',34.436,4.065)]
    def line(codes,x,y,gap):
        for i,k in enumerate(codes):result.append(rec(k,x+gap*i,y))
    line([*BIKES],.634,11.817,3.434)
    line(['Shade-tree','Path-lamp','Route-post','Water-stop','Hoop-bench','Front-dock','Day-lockers','Loop-gate'],2.069,8.175,3.053)
    line(['Flower-tub','Open-sign','Practice-cone','Bollard','Finish-line','Bike-stencil'],25.421,8.187,1.557)
    line(['Repair-mat','Beech-bench','Tool-board','Frame-rail','Paint-cart','Hire-counter','Member-boxes','Return-keys','Route-map','Swatches'],1.653,3.999,3.184)
    line(['Mae','Otis','Post-stand','Shop-stool','Tyre-bin','Delivery-trailer','Floor-pump','Truing-jig','Helmet-tree','Club-table','Club-chair','Service-wheel','Spare-tyre'],1.528,.588,2.377)
    rest=[k for k in PARTS if k not in {r.code for r in result}]
    line(rest,.82,-1.193,1.133)
    assert sorted(r.code for r in result)==sorted(PARTS)
    return result
PLANS['Modules']=catalog

