"""Room-based floor plans. Rows grouped by plot are exported without baking transforms."""
from facilities import *
WINDOW_X=[.29,.25,-.067,.091,-.267,.076,0,.346]
LANDINGS={}
LAYERS={}
TABLES={}
PLOTS={}
def outside(j):
    window=WINDOW_X[j]
    return [rec('Window-Box',window,3,180,.128),rec('Sun-Louvres',window,3,180,2.647)]
class Plan:
    def __init__(self,key):
        self.key=key
        self.rows=[]
        self.areas=[]
        self.zones=[]
        self.rooms={}
    def put(self,key,x,y,a=0,z=0,area='Grounds',plot=-1):
        self.batch([rec(key,x,y,a,z)],area,plot)
    def batch(self,rows,area,plot=-1):
        self.rows.extend(rows)
        self.areas.extend([area]*len(rows))
        self.zones.extend([plot]*len(rows))
    def room(self,j,x,y,a=0,open=False,front=True,back=True):
        i=len(self.rooms)
        self.rooms[i]=dict(x=x,y=y,deg=a,theme=THEMES[j],cutaway=open,front=front,back=back)
        self.batch(group(RECORDS[THEMES[j]],x,y,a),f'{i+1:02d} {TITLES[j+1]}',i)
        if open:return
        q=[rec(EAST)]
        if front:q.append(rec(CLOSURES[j]))
        if back:q.extend(outside(j))
        q.append(rec(TOPS[j],z=WALLH))
        self.batch(group(q,x,y,a),f'{i+1:02d} {TITLES[j+1]}',i)
    def done(self):
        LAYERS[self.key]=self.areas
        TABLES[self.key]=self.zones
        PLOTS[self.key]=self.rooms
        return self.rows
def surround(x,y,a=0,sign=False):
    return group([rec(SIGN if sign else LATTICE,-6,0,-90),rec(LATTICE,6,0,90)],x,y,a)
def willow():
    p=Plan('Willow-House')
    put=p.put
    for i,j in enumerate((0,1,2,3,6,5,4,7)):
        x=(i%4-1.5)*6
        p.room(j,x,4.5 if i<4 else -4.5,0 if i<4 else 180)
        if i<4:
            put(LANE,x,0,area='Gallery')
            put(LANELID,x,0,z=WALLH,area='Gallery')
    put(PORT,-12,0,-90,area='Gallery')
    put(REAR,12,0,90,area='Gallery')
    for y in (-4.5,4.5):
        put(SIGN if y<0 else LATTICE,-12,y,-90,area='End walls')
        put(LATTICE,12,y,90,area='End walls')
    for x in range(-9,10,6):
        put('Hello-Mat',x+DOOR, .851,180,area='Gallery')
        put('Hello-Mat',x-DOOR,-.851,0,area='Gallery')
    for x,y,a,key in [(-9.821,.996,0,'Rooms-Directory'),(-5.62,.91,0,'Fern-Planter'),(-4.18,.945,0,'Acoustic-Seat'),
                      (-2.213,-1.014,180,'Rock-Garden'),(.863,.991,0,'Workshop-Board'),(3.921,-1.046,180,'Park-Seat'),
                      (7.718,1.027,0,'Path-Bollard'),(9.533,-1.002,180,'Court-Agave')]:
        put(key,x,y,a,area='Gallery')
    put(ACTORS[5],3.101,.949,-.1,area='Gallery')
    # Three metre paving tiles around a 24 by 15 metre building.
    for i in range(10):
        x=(i-4.5)*3
        for j in range(7):
            y=3*(j-3)
            if 0<i<9 and 0<j<6:continue
            n=0;a=0
            if i in (0,9) and j in (0,6):n=4;a=(90 if j==6 else 0)+(90 if i==0 and j==6 else -90 if i==0 else 0)
            elif i in (0,9):n=1 if j==3 else 0
            elif i in (2,7):n=5
            elif i in (3,6):n=3
            else:n=0
            put(TILES[n],x,y,a,area='Apron')
    for code,x,y,a in [
      ('Low-Ramp',-16.5,0,-90),('Low-Ramp',16.5,0,90),
      ('Aisle-Lantern',-14.351,1.446,0),('Aisle-Lantern',-14.351,-1.446,0),
      ('Pink-Cherry',-13.573,8.774,0),('Linden',13.43,-8.737,0),
      ('Tree-Seat',-13.573,8.774,0),('Tree-Seat',13.43,-8.737,0),
      ('Tall-Spruce',13.56,8.849,0),('Court-Agave',-13.985,-8.634,0),
      ('Park-Seat',-13.114,4.32,-90),('Litter-Bin',-13.17,2.677,-90),
      ('Daisy-Bed',-12.946,-4.229,90),('Heather-Bed',-13.077,-6.593,90),
      ('Orb-Lamp',-14.177,6.632,0),('Sun-Dial',13.507,3.048,0),
      ('Bistro',13.533,5.32,0),('Patio-Fold',13.58,6.259,0),('Patio-Fold',13.52,4.377,180),
      ('U-Rack',12.956,-4.541,90),('Staff-Bicycle',13.426,-4.563,-90),('Litter-Bin',13.04,-2.732,0),
      ('Clipped-Hedge',-10.53,-8.575,0),('Clipped-Hedge',10.49,8.688,0),
      ('Curve-Bench',-7.455,-9.12,180),('Curve-Bench',7.455,9.12,0),
      ('Tall-Spruce',.288,-9.304,0),('Gold-Birch',-.552,9.228,0),
      ('Daisy-Bed',4.331,-8.639,0),('Heather-Bed',-4.492,8.729,0),
      ('Court-Agave',7.712,-8.979,0),('Aisle-Lantern',-7.712,8.979,0),
      ('Shrub-Rail',4.342,10.217,0),('Shrub-Rail',-4.34,-10.217,0),
      ('Picket-Run',-10.51,10.223,0),('Picket-Run',10.457,-10.242,0)]:
        put(code,x,y,a)
    return p.done()
def garden():
    p=Plan('Garden-Practice')
    put=p.put
    occupied=set()
    for k,pair in enumerate(((1,3),(5,4),(7,0),(6,2))):
        a=-90*k
        u=turned(rec(None,-1.5,10.5),0,0,a)
        p.batch(surround(u.x,u.y,a),'End walls')
        for i,j in enumerate(pair):
            v=turned(rec(None,-4.5+6*i,10.5),0,0,a)
            p.room(j,round(v.x,3),round(v.y,3),a)
            for s in [-1,1]:
                for t in [-1,1]:
                    occupied.add((round(v.x+1.5*s),round(v.y+1.5*t)))
    assert len(occupied)==32
    for x in range(-15,16,3):
        for y in range(-15,16,3):
            if (x,y) in occupied:continue
            i=0;a=0
            if min(abs(x),abs(y))>=9:i=2
            if max(abs(x),abs(y))==15:i=0
            if max(abs(x),abs(y))==6:i=1
            if abs(x)==3 and abs(y)==3:i=2
            if min(abs(x),abs(y))==0 and max(abs(x),abs(y))==3:i=5
            if x==0 and y==0:i=0
            if x in (-6,6) and abs(y)>=9:i=0
            if y==-9 and x in (-12,-9):i=3
            if x==12 and y==9:i=6;a=90
            put(TILES[i],x,y,a,area='Court tiles')
    for k,x,y,a in [
      ('Willow-Fountain',0,0,0),('Curve-Bench',0,3.911,0),('Curve-Bench',0,-3.911,180),
      ('Linden',-3,3,0),('Pink-Cherry',3,-3,0),('Gold-Birch',-3,-3,0),('Tall-Spruce',3,3,0),
      ('Tree-Seat',-3,3,0),('Tree-Seat',3,-3,0),('Rock-Garden',1.976,2.186,0),
      ('Rock-Garden',-3.913,-2.14,0),('Garden-Post',-4.489,-1.387,0),
      ('Aisle-Lantern',4.113,1.834,0),('Aisle-Lantern',-4.217,1.811,0),
      ('Daisy-Bed',-4.181,.138,90),('Heather-Bed',4.155,-.264,90),
      ('Rose-Arch',-6,-13.81,0),('Garden-Sign',-8.213,-14.216,0),
      ('Path-Bollard',-7.175,-10.506,0),('Path-Bollard',-4.817,-10.506,0),
      ('Low-Ramp',-6,-18,0),('Low-Ramp',6,18,180),
      ('U-Rack',-2.937,-14.238,0),('Staff-Bicycle',-3.016,-14.774,0),
      ('Daisy-Bed',1.383,-14.418,0),('Daisy-Bed',3.523,14.618,0),
      ('Hedge-Turn',-14.877,-14.879,180),('Hedge-Turn',14.877,14.879,0),
      ('Aisle-Lantern',-13.261,-14.967,0),('Litter-Bin',-10.497,-14.711,0),
      ('Pear-Pergola',-11.182,-11.982,0),('Bistro',-11.182,-11.982,0),
      ('Patio-Fold',-12.157,-11.982,90),('Patio-Fold',-10.227,-11.982,-90),
      ('Bird-Box',-8.977,-11.523,0),('Rock-Garden',-8.351,-9.521,0),
      ('Park-Seat',-11.243,-8.871,180),('Orb-Lamp',-13.376,-8.934,0),
      ('Pear-Pergola',9.24,12.01,0),('Swing-Seat',12.042,12.0,-32),
      ('Park-Seat',9.263,12.51,0),('Clipped-Hedge',9.272,14.047,0),
      ('Court-Agave',9.15,9.02,0),('Orb-Lamp',11.929,14.221,0),
      ('Pink-Cherry',-11.911,12.131,0),('Tree-Seat',-11.911,12.131,0),
      ('Tall-Spruce',-8.741,9.321,0),('Tall-Spruce',-8.741,12.377,0),
      ('Sun-Dial',-11.981,9.0,0),('Gallery-Rail',-15.712,11.911,90),
      ('Linden',11.83,-11.89,0),('Park-Seat',8.918,-11.828,90),
      ('Tall-Spruce',9.141,-9.368,0),('Pink-Cherry',11.98,-8.982,0),
      ('Orb-Lamp',10.267,-14.583,0),('Shrub-Rail',12.449,-15.957,0),
      ('Picket-Run',-11.739,16.211,0),('Picket-Run',-8.754,16.211,0),
      ('Litter-Bin',5.036,12.479,0),('Garden-Post',6.877,9.781,170)]:
        put(k,x,y,a)
    put(ACTORS[5],2.016,1.094,148)
    put(ACTORS[22],-9.31,-9.609,88)
    return p.done()
def first_visit():
    p=Plan('First-Visit')
    p.room(0,-3,0,open=True)
    p.room(1,3,0,open=True)
    p.batch([rec(TILES[0],-4.5+3*i,-4.5) for i in range(4)],'Entry court')
    p.batch([
        rec('Aisle-Lantern',-5.46,-4.19),rec('Workshop-Board',-4.578,-3.649,11),
        rec('Daisy-Bed',-2.557,-3.66,0),rec('Path-Bollard',-.04,-4.416,0),
        rec('Park-Seat',1.483,-3.779,6),rec('Fern-Planter',3.133,-3.873),
        rec(ACTORS[5],-3.478,-4.622,-33),rec('U-Rack',5.23,-4.333,90),rec('Staff-Bicycle',4.831,-4.361,90)],'Entry court')
    return p.done()
def clubhouse():
    p=Plan('Kit')
    def add(code,x,y,a=0,z=0):p.put(code,x,y,a,z,'Open day')
    for x in (-4.5,-1.5,1.5,4.5):
        for y in (-3,0,3):add(TILES[0 if y==0 else 5 if x<0 else 1],x,y)
    for k,x,y,a in [
        ('Pear-Pergola',-4.5,3,0),('Pear-Pergola',-1.5,3,0),
        ('Study-Carrel',-4.515,3.36,0),('Focus-Chair',-4.515,2.494,180),
        ('Felt-Divider',-2.959,2.961,90),('Acoustic-Seat',-1.532,3.213,0),
        ('Throw-Ladder',-.677,2.486,34),('Little-Harp',-2.219,2.266,9),
        ('Fern-Planter',-5.46,.893,0),('Path-Bollard',-3.527,1.107,0),
        ('Colour-Wheel',1.076,3.382,0),('Workshop-Board',2.666,3.543,-12),
        ('Lectern',1.916,2.437,0),('Linden',4.629,2.797,0),
        ('Tree-Seat',4.629,2.797,0),('Coffee-Island',-4.412,-2.434,0),
        ('Staff-Bicycle',-4.393,-4.017,0),('U-Rack',-4.344,-3.538,0),
        ('Garden-Sign',-1.663,-3.085,0),('Court-Agave',-2.971,-2.639,0),
        ('Bird-Box',-5.627,-3.511,0),('Bistro',4.334,-2.522,0),
        ('Patio-Fold',5.293,-2.523,-90),('Patio-Fold',3.363,-2.511,90),
        ('Rose-Arch',1.126,-3.778,0),('Orb-Lamp',-.547,-3.991,0)]:
        add(k,x,y,a)
    add(ACTORS[23],-4.515,2.494,180)
    add('Notebook-Computer',-4.515,3.362,0,.736)
    add('Library-Lamp',-5.033,3.415,27,.736)
    add(ACTORS[22],2.714,2.403,-21)
    add(ACTORS[5],-4.48,-1.611,12)
    add('Tea-Urn',-4.755,-2.405,0,.901)
    add('Nested-Cups',-4.207,-2.452,0,.901)
    return p.done()
def plans(key):
    if key in THEMES:
        p=Plan(key);p.room(THEMES.index(key),0,0,open=True)
        return p.done()
    return {'First-Visit':first_visit,'Garden-Practice':garden,'Willow-House':willow,'Kit':clubhouse}[key]()

