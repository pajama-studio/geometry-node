"""Bellwater • placement plans. The first 169 rows of each block own its entire ground."""
from houses import *
from collections import namedtuple,Counter,defaultdict
import numpy as np
FAMILIES=['Fleet','Crew','Buildings','Apparatus','Kit','Interiors','Yard','Ground']
PARTS={}
TRUCKS={}
DEFS=namedtuple('Module','group factory label description site snap')
def add(key,group,factory,label,description,site=None,snap='Base centre'):
    assert key not in PARTS,key
    PARTS[key]=DEFS(group,factory,label,description,site,snap)
    return key
for key in MODELS:
    code=MODELS[key][0].replace(' ','-')
    TRUCKS[code]=Spec.preset(key)
    spec=TRUCKS[code]
    note={'WATCH':'Two pump stations, roof hose drum and hose shelves.',
        'SOUND':'Outboard skiff, oars, flotation rings, cradle and retaining bands.',
        'ROOF':'Two double ladders and a walk-around cabinet body.',
        'BROOK':'Round water tank with transfer pipes and a rear valve.',
        'PATH':'Slatted bed carrying equipment cases and a portable reel.',
        'QUAY':'A low timber tray. Drop your own cargo on the boards at Z 1.111 m.'}[key]
    add(code,0,lambda b,k=key:compose(Spec.preset(k))[0],'Chassis',note,None,'Below front axle, +X forward')
PUMPER,LAUNCH,LADDER,TANKER,SUPPLY,TRAY=TRUCKS
INEZ=add('Inez',1,lambda b:actor(b,0),'Portrait','Calls for a pause with one hand on the crank. Use Last Turn for the grip. Static.',None,'Between boots at ground level')
ROBIN=add('Robin',1,lambda b:actor(b,1),'Portrait','Lifts the branch while checking the loose strap. Seat on the field chest as in Last Turn. Static.',None,'Below hips at ground level')
for k,h in HOUSES.items():
    desc={'hall':'Two through bays with a bench, turnout gear, divider storage and the returns rack.',
          'bay':'Single through bay with a paddle, hose supply and a sea anchor crest.',
          'tower':'Dispatch room with handset, printed district map and switchboard. The clock case above is closed.',
          'mess':'Mess table set for two with the kettle on. Open entrance and glazed rear door.',
          'store':'Timber shed with a boat on a wheeled cradle, workshop and return supplies.'}[h.icon]
    add(k,2,lambda b,kk=k:building(b,kk),'Masonry',desc,(h.w,h.d),'Front left corner of plot')
HALL,BAY,TOWER,MESS,STORE=HOUSES
for k,f,desc,snap in [
    ('Winder',winder,'A take-up drum on a portable trestle. Inez holds the long handle.', 'Ground below reel axis'),
    ('Line-out',line_out,'Extended hose with a nozzle, grip and loose keeper. Keep with the winder and Robin for the original pose.', 'Last Turn group datum'),
    ('Pump-desk',gauge_board,'Three gauges, valve wheels and couplings. Back face mounts toward +Y.', 'Lower centre'),
    ('Hand-reel',reel,'Compact cradle with hand crank. Use on a truck or on a worktop.','Foot plate centre'),
    ('Skiff',rescue_boat,'Outboard boat with bench seats and stowed oars. Seat at Z 0.461 m on the launch trolley.', 'Bottom of hull, bow +X'),
    ('Slip-trolley',dolly,'Two trestles, an axle, tow ring and a front foot. Pair with the skiff.','Ground below hull, tow ring +X'),
    ('Portable-pump',portable_pump,'Brass outlet, starter grille and tubular handles.','Ground under frame'),
    ('Hose-dryer',hose_tower,'Raised airing frame and five hanging lines. Exactly one 3 m run.','Between the two stone feet')]:
    add(k,3,f,'Apparatus',desc,None,snap)
for k,f,desc in [
    ('Line-pack',pack,'Folded and belted hose pack with a brass coupling.'),
    ('Branch-pipe',line_nozzle,'A freestanding nozzle with a side handle.'),
    ('Stow-case',case,'Two catches, end handles and a paper label.'),
    ('Extinguisher',extinguisher,'Red cylinder with a gauge and a black discharge line.'),
    ('Air-set',airpack,'Paired cylinders with a harness.'),
    ('Roof-ladder',timber,'A loose timber ladder with brass ends, 2.25 m long.'),
    ('Float-board',board,'Strapped board with six side grips.'),
    ('Paddle',paddle,'A loose oar with a painted blade and wrapped grip.'),
    ('Life-ring',buoy,'Ring with grab line, four wraps and edge loops.'),
    ('Radio',radio,'Handset with speaker grille and short aerial.'),
    ('Storm-lamp',lantern,'Table lantern with a wire cage.'),
    ('Helmet',hardhat,'Red station helmet with a separate number from Inez.'),
    ('Coat',coat,'Turnout coat on a brass hook. Use against an open locker.'),
    ('Boots',boot_pair,'Pair of sea boots, stored off duty.')]:
    add(k,4,f,'Stores',desc)
for k,f,desc in [
    ('Field-chest',box_seat,'Use the lid at 0.455 m as a seat.'),
    ('Locker',rack,'One open compartment, one closed. Separate coat, boots and helmet layers.'),
    ('Tool-bench',workbench,'Tool hooks, spanners, gauge and a 0.892 m worktop.'),
    ('Return-rack',hose_tree,'Three shelves of folded hoses.'),
    ('Map',dispatch_map,'Wall-mounted district map with route and three pins.'),
    ('Dispatch',desk,'Wired receiver, lamp and note pad.'),
    ('Chair',chair,'Spindle chair with painted legs.'),
    ('Mess-table',cafe_table,'A striped runner on a two-place mess table. Surface at 0.768 m.'),
    ('Pantry',shelf,'Kitchen shelves with bins, stacking plates and bowls.'),
    ('Galley',cookline,'Stove and sink along one wall. The hob is at 0.905 m.'),
    ('Kettle',kettle,'Red enamel kettle with a timber handle.'),
    ('Tea-break',tea,'Tea, spoon and saucer.'),
    ('Logbook',logbook,'Open station book with a pencil and ribbon marker.')]:
    add(k,5,f,'Furnishings',desc)
for k,f,desc in [
    ('Hydrant',hydrant,'Street casting with three capped outlets and a loose chain.'),
    ('Call-box',bell_pull,'A freestanding red call point with glazed pull cover.'),
    ('Windsock',wind,'Full-height striped yard indicator, pointing along +X.'),
    ('Cone',flare,'Weighted foot with two pale bands.'),
    ('Barrier',barrier,'Striped timber board on A-frames with beacons.'),
    ('Fence',railing,'3 m cast rail between capped brick pillars. Chain centres 3 m apart.'),
    ('Waypost',sign,'Directions to the quay and station.'),
    ('Street-lamp',lamp_post,'Curved enamel street fixture with a brass brace.'),
    ('Park-bench',bench_park,'Timber seat on two cast frames.'),
    ('Bollard',bollard,'Painted iron kerb post.'),
    ('Shade-tree',tree,'Canopy over a stone surround. Allow about 3.5 m across the crown.'),
    ('Flower-tub',tub,'Ringed oak pot with leaves and small flowers.')]:
    add(k,6,f,'Street',desc)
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
for k,pivot in {'Fence':'Midpoint of run','Map':'Lower frame centre, front to -Y','Waypost':'Post foot',
    'Windsock':'Pole foot','Street-lamp':'Post foot, light to -Y','Paddle':'Under shaft, blade +X',
    'Boots':'Floor between heels','Coat':'Hem centre','Roof-ladder':'Midpoint, long axis X'}.items():
    PARTS[k]=PARTS[k]._replace(snap=pivot)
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
    if row:
        cuts={0:{1,2},1:{3,4,5,6},2:set(),3:{2,3,4,5}}
        greens={(0,0),(0,1),(0,2),(8,0),(8,1),(8,2),(8,8),(7,7),(8,7)}
        pads={(i,j) for i in range(9) for j in range(3,7)}
    else:
        cuts={0:{2,3,4,5},1:{0,1,3,5,6},2:{3,4},3:set()}
        greens={(0,0),(0,1),(1,0),(1,1),(0,5),(1,5),(0,6),(1,6),(6,8),(7,8),(8,8)}
        pads={(i,j) for j in (0,1,4,5,6) for i in range(2,6)}|{(7,3),(8,3),(7,4),(8,4),(6,3)}
    result=[rec(LAWN if (i,j) in greens else PAD if (i,j) in pads else SQUARE,3*i,3*j) for j in range(9) for i in range(9)]
    for i,(x,y) in enumerate(((0,0),(27,0),(27,27),(0,27))):
        result.extend(shift(x,y,i*90,[rec(CROSS,-9,-9),rec(TURN,-3,-3)]+
            [rec(ROAD,-3+3*k,-9) for k in range(11)]+[rec(CUT if k in cuts[i] else WALK,3*k,-3) for k in range(9)]))
    return result
def event(x=0.,y=0.,yaw=0):
    return shift(x,y,yaw,[rec(code,piv[0],piv[1],ang*180/pi,piv[2]) for code,fn,piv,ang in scene_spec()])
def trolley(x,y,a):
    return shift(x,y,a,[rec('Slip-trolley'),rec('Skiff',0,0,0,.461)])
def sample():
    return [rec(PAD,-1.5,-1.5)]+event(.13,.115)
def fleet():
    r=[]
    for j,k in enumerate(TRUCKS):
        c=Fit(TRUCKS[k])
        r.append(rec(k,(j%3-1)*7.204-(c.front+c.back)/2,(-1 if j<3 else 1)*2.351,0))
    return r
def shift_change():
    return ([rec(PAD,3*i,3*j) for j in range(0,5) for i in range(4)]
      +[rec(HALL,0,6),rec(PUMPER,3,1.386,-90),rec(LAUNCH,9,9,-90,Z),
        rec('Hydrant',.64,1.904),rec('Bollard',.61,5.579),rec('Bollard',11.336,5.614),
        rec('Return-rack',11.162,4.273,83),rec('Cone',10.706,1.604),rec('Cone',11.434,1.159),
        rec('Flower-tub',.709,4.119),rec('Stow-case',10.979,2.497,7),rec('Portable-pump',11.151,3.136,13),
        rec('Air-set',6.001,4.817),rec('Line-pack',6.854,4.282,24)]
      +event(6.227,2.877,-7))
def promenade(row=False):
    p=[rec('Street-lamp',-1.946,-1.918,134),rec('Street-lamp',28.866,-1.871,-142),
       rec('Street-lamp',28.858,28.713,-44),rec('Street-lamp',-1.908,28.751,47)]
    if not row:
        p.extend([rec('Hydrant',4.719,-1.762),rec('Call-box',-1.633,7.364,-90),rec('Hydrant',17.532,28.651,180),
             rec('Waypost',28.729,22.19,92),rec('Street-lamp',-1.462,21.237,-90),rec('Bollard',28.932,14.507),
             rec('Bollard',28.872,21.472),rec('Street-lamp',19.127,-1.836),rec('Park-bench',10.339,28.31,180)])
    else:
        p.extend([rec('Hydrant',1.583,-2.305),rec('Call-box',16.743,-1.716),rec('Waypost',25.506,28.387,180),
            rec('Hydrant',28.729,7.344,90),rec('Street-lamp',-1.939,22.638,-90),
            rec('Park-bench',-1.164,5.966,-90),rec('Bollard',28.801,21.492),rec('Bollard',-1.24,8.436)])
    return p
def roll_call():
    p=deck()
    p+=[at_site(HALL,6,6),at_site(TOWER,0,6),at_site(BAY,18,15,90),
        at_site(STORE,21,0,90),at_site(MESS,0,21)]
    p+=[rec(PUMPER,9,1.386,-90),rec(LADDER,15,9.014,-90,Z),rec(LAUNCH,24,18,0,Z),
        rec(TANKER,11.926,24.869,90),rec(SUPPLY,22.31,10.761,0)]
    p+=event(12.228,2.881,-7)
    p+=trolley(19.321,7.856,-90)
    p+=[rec('Hose-dryer',20.37,22.878,180),rec('Return-rack',24.271,22.255,180),
        rec('Stow-case',18.472,23.62,7),rec('Cone',16.93,2.798),rec('Cone',16.788,1.306),
        rec('Stow-case',17.104,3.664,7),rec('Portable-pump',17.085,4.601,13),
        rec('Air-set',12.313,4.798),rec('Line-pack',13.082,3.902,16),
        rec('Bollard',6.586,5.561),rec('Bollard',17.476,5.592),
        rec('Flower-tub',1.662,5.183),rec('Flower-tub',4.437,5.181),
        rec('Hydrant',5.32,1.829),rec('Bollard',6.46,1.469),
        rec('Windsock',24.692,13.761,180),
        rec('Park-bench',2.965,3.913),rec('Park-bench',3.183,18.443,217),
        rec('Shade-tree',1.767,1.517),rec('Shade-tree',2.017,16.765),
        rec('Shade-tree',24.859,25.372),rec('Shade-tree',7.44,18.65),
        rec('Flower-tub',8.375,20.257),rec('Flower-tub',1.207,20.467),
        rec('Park-bench',21.417,25.441,180),rec('Flower-tub',19.389,25.589),
        rec('Fence',1.5,12.688),rec('Fence',4.5,12.688),
        rec('Fence',17.462,23.856,90),rec('Fence',23.805,14.769),rec('Fence',20.805,14.769),
        rec('Barrier',15.732,23.787,87),rec('Waypost',4.352,14.073,-11),
        rec('Hand-reel',2.938,13.615,-113),rec('Winder',19.479,2.043,-15),rec('Float-board',19.582,3.934,90)]
    return p+promenade()
def through_shift():
    p=deck(True)
    p+=[at_site(HALL,9,9,-90),at_site(BAY,3,0),at_site(TOWER,18,0,90),
        at_site(STORE,0,21),at_site(MESS,9,21,180)]
    p+=[rec(PUMPER,12,12,180,Z),rec(TANKER,12,18,180,Z),rec(LAUNCH,6,3,-90,Z),
        rec(TRAY,15.331,2.323),rec(SUPPLY,22.817,25.177),rec(LADDER,32.245,6.51,90,-.132)]
    p+=event(4.903,14.967,21)
    p+=trolley(3.582,20.19,0)
    p+=[rec('Windsock',25.519,8.042,122),rec('Hose-dryer',20.434,22.036,171),
        rec('Return-rack',23.556,22.674,166),rec('Winder',18.586,23.726,22),
        rec('Air-set',24.239,21.754),rec('Life-ring',25.412,22.294),
        rec('Cone',7.027,13.731),rec('Cone',7.493,16.072),
        rec('Field-chest',1.874,15.778,29),rec('Portable-pump',2.33,14.426,-18),
        rec('Line-pack',6.778,15.886,15),rec('Street-lamp',25.801,15.083,90),
        rec('Waypost',17.235,7.389,171),rec('Hydrant',8.127,9.646,90),
        rec('Shade-tree',25.418,2.326),rec('Shade-tree',14.227,6.294),
        rec('Shade-tree',1.403,4.897),rec('Shade-tree',25.184,24.016),
        rec('Park-bench',21.552,7.677,180),rec('Flower-tub',23.157,7.668),
        rec('Park-bench',12.17,6.683,173),rec('Flower-tub',10.681,6.759),
        rec('Barrier',24.42,9.625),rec('Stow-case',21.761,9.77),rec('Cone',18.854,13.854),
        rec('Cone',25.481,14.088),rec('Bollard',8.487,20.535),rec('Bollard',19.137,20.536),
        rec('Fence',10.674,.435),rec('Fence',13.674,.435),rec('Fence',16.674,.435),
        rec('Flower-tub',24.739,3.994),rec('Flower-tub',24.732,1.412)]
    return p+promenade(True)
PLANS={'Last-Turn':sample,'First-Out':shift_change,'Fleet':fleet,'Roll-Call':roll_call,'Through-Shift':through_shift}
BLOCKS=('Roll-Call','Through-Shift')
EAST='JOIN | Bellwater east'
WEST_EDGE=(82,148,*range(150,161))

def east_collection(roots):
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['bw_id'] in WEST_EDGE:
            assert r['bw_code'] in (ROAD,CROSS)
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
    root.rotation_euler.z=radians(ang)
def attach(g,k,ms,xyz=(0,0,0),ang=0.,num=None):
    meta=metadata(k)
    root=put(g,k,None,xyz)
    heading(root,k,ang)
    root.empty_display_type='PLAIN_AXES'
    root.empty_display_size=.136 if not meta.site else .38
    root['bw_code']=k
    if num is not None:root['bw_id']=num
    root['bw_category']=FAMILIES[meta.group]
    root['bw_origin']=meta.snap
    root['bw_note']=meta.description
    put_layers(g,root,k,ms,k in TRUCKS)
    if k in TRUCKS:vehicle_tags(root,TRUCKS[k])
    if k in ACTORS:hand_groups(root)
    return root

def lights(g,k,o):
    if k in HOUSES:
        for x,y,z in HOUSES[k].lamps:
            point(g,(x,y,z-.169),207 if k in (HALL,BAY) else 113,.493,(1,.708,.428),o)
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
                asset=bpy.data.collections.new('BW | '+k)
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
    items=[rec(HALL,0,24),rec(BAY,13,24),rec(TOWER,20,24),rec(STORE,27,24),rec(MESS,37,24)]
    items += [rec(k,x,16) for k,x in [(CROSS,0),(ROAD,7),(WALK,11),(TURN,15),(SQUARE,19),(CUT,23),(LAWN,27),(PAD,31)]]
    items +=[rec('Shade-tree',37.8,18.6),rec('Hose-dryer',42.33,18),rec('Windsock',45.154,18.4)]
    items+=shift(23,12,0,[rec(p.code,(j-2.5)*7.683-(Fit(TRUCKS[p.code]).front+Fit(TRUCKS[p.code]).back)*.5,0) for j,p in enumerate(fleet())])
    def line(keys,x,y,gap):
        for j,k in enumerate(keys):items.append(rec(k,x+j*gap,y))
    line(['Line-out','Slip-trolley','Skiff','Roof-ladder','Float-board','Paddle','Winder','Field-chest','Inez','Robin','Hand-reel','Pump-desk','Boots','Coat','Helmet','Stow-case'],1.937,8.64,2.971)
    items=[rec(p.code,p.x-.401,p.y) if p.code=='Slip-trolley' else p for p in items]
    line([k for k,v in PARTS.items() if v.group==5 and k!='Field-chest'],1.968,5.782,3.738)
    line([k for k,v in PARTS.items() if v.group==6 and k not in [i.code for i in items]],2.081,2.813,4.033)
    missing=[k for k in PARTS if k not in {p.code for p in items}]
    line(missing,1.13,.73,1.93)
    assert sorted(p.code for p in items)==sorted(PARTS)
    return items
PLANS['Modules']=catalog
