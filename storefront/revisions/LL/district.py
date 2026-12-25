"""The nine independent courtyards and the road loop used to assemble them."""
from editions import *
from workrooms import *
from surfaces import SQUARE,ROAD,TURN,WALK,CROSS
GRASS='Meadow-3x3'
PATH='Stroll-3x3'
BEND='Bend-3x3'
FOUR='Paths-3x3'
LAKE='Cove-3x3'
JETTY='Jetty-3x3'
RACE='Leat-3x3'
TRACK='Station-track-3x3'
BUSH='Boxwood-Trio'
BORDER='Perennial-Border'
BENCH='Promenade-Seat'
LAMP='Promenade-Lamp'
WALL='Seat-Wall-3m'
RAIL='Garden-Fence-3m'
GATE='Garden-Gate-3m'
HEDGE='Clipped-Hedge-3m'
DISTRICTS=THEMES+['Common']
class Quilt:
    def __init__(self,w=9,d=9,k=SQUARE):
        self.cells={(i,j):(k,0) for i in range(w) for j in range(d)}
    def patch(self,kind,x,y,w=1,d=1,a=0):
        assert all(n%3==0 for n in (x,y)),(kind,x,y)
        for u in range(int(x//3),int(x//3)+w):
            for v in range(int(y//3),int(y//3)+d):
                assert (u,v) in self.cells,(kind,u,v)
                self.cells[u,v]=kind,a
        return self
    def place(self,rows):
        items=[]
        for r in rows:
            if r.code in SURF:
                w,d=PARTS[r.code].lot
                assert w==d==3
                ref=turned(rec('',1.5,1.5),r.x,r.y,r.yaw)
                self.patch(r.code,round(ref.x-1.5,3),round(ref.y-1.5,3),a=r.yaw)
            else:items.append(r)
        return items
    def render(self):
        return [site(k,3*i,3*j,a) for (i,j),(k,a) in sorted(self.cells.items(),key=lambda p:p[0][::-1])]
def dressing(key):
    if key=='Railway':
        return [rec('Blue-Spruce',-1.52,1.557),rec(BORDER,13.538,-.573,1),rec(LAMP,9.85,-1.467),
                rec(BENCH,-1.818,-.911,-32),rec('Park-Bin',-.418,-.739)]
    if key=='Post':
        return [rec('Pear-Tree',-1.547,7.672,93),rec('Blue-Spruce',13.417,9.429),rec(BORDER,2.847,10.289,-2),
                rec(BENCH,11.466,-1.859,163),rec(LAMP,8.694,-1.35),rec('Park-Bin',13.378,-1.432)]
    if key=='Books':
        return [rec('Pear-Tree',-1.436,7.378,-5),rec('Blue-Spruce',10.415,7.482),rec(BENCH,8.571,8.586,-84),
                rec('Window-Cat',1.724,-.497,47),rec(LAMP,5.873,-1.431),rec(BORDER,10.669,2.771,-90),
                rec('Park-Bin',6.539,2.563,33)]
    if key=='Glasshouse':
        return [rec('Blue-Spruce',-1.534,7.428,58),rec('Pear-Tree',16.478,10.449,132),rec(LAMP,11.793,-1.327),
                rec('Clover-Rabbit',-.664,7.121,93),rec(BENCH,-1.575,4.943,-90),rec(BORDER,3.059,10.056,0)]
    if key=='Mill':
        return [rec('Blue-Spruce',-1.551,10.365,68),rec('Pear-Tree',13.516,10.557,-21),rec(LAMP,8.774,-1.831),
                rec(BENCH,1.389,10.528,147),rec('Robin-Perch',-.187,-.914,16),
                rec(BORDER,6.891,10.233,0)]
    if key=='Photo':
        return [rec('Pear-Tree',-1.51,6.718,39),rec('Blue-Spruce',13.466,6.351),rec(BORDER,6.051,10.023,0),
                rec(BENCH,11.053,8.713,14),rec(LAMP,8.932,-1.571),rec(BUSH,1.922,9.899,0),rec(BUSH,7.492,-.611)]
    if key=='Tailor':
        return [rec('Pear-Tree',-1.435,4.373,-16),rec('Blue-Spruce',10.427,7.436,13),rec(BENCH,10.791,3.119,-90),
                rec(LAMP,3.427,-1.811),rec(BORDER,6.574,7.133,0),rec(BUSH,-1.187,.304,72),
                rec('Window-Cat',7.332,-.492,-34)]
    if key=='Inn':
        return [rec('Blue-Spruce',-1.551,6.471),rec('Pear-Tree',13.395,7.661,43),rec(BENCH,13.622,3.118,-90),
                rec(BUSH,1.962,-.427),rec(BUSH,10.032,9.638,180),rec(BUSH,1.792,9.602,180),
                rec('Quay-Gull',6.795,-2.656,64),
                rec('Mute-Swan',13.492,-6.232,-34,-.118),rec('Mallard',10.641,-6.818,46,-.118),
                rec('Mallard',9.972,-5.935,-19,-.118),rec('Pond-Yacht',-.741,-7.677,67,-.118)]
    raise KeyError(key)
def vignette(key):
    if key=='Common':return green_square()
    tiles=LOTS[key]()
    plots={
        'Railway':[(-3,0)],'Post':[(-3,6),(12,9)],'Books':[(-3,6),(9,6)],
        'Glasshouse':[(-3,6),(15,9)],'Mill':[(-3,9),(12,9)],
        'Photo':[(-3,6),(12,6)],'Tailor':[(-3,3),(9,6)],'Inn':[(-3,6),(12,6)]}
    return [rec(GRASS,r.x,r.y) if r.code==SQUARE and (r.x,r.y) in plots[key] else r for r in tiles]+dressing(key)+last_details(key)

def furnish(k,variation=0):
    if k=='Rose-Cottage':
        return [mov('Cabin-Bed',3.451,4.483,0),mov('Rocking-Chair',4.473,2.217,-58),
                mov('Kitchen-Range',1.347,3.591,90),mov('Braided-Mat',3.171,2.916,2),
                mov('Coal-Bin',1.396,2.442,110),mov('Pine-Cradle',3.308,1.41,10)]
    if k=='Tide-House':
        return [mov('Plate-Dresser',1.239,4.361,90),mov('Kitchen-Drainer',4.721,5.883,-90),
            mov('Kitchen-Range',4.686,7.446,-90),mov('Farm-Table',2.433,6.217),
            mov('Ladder-Chair',2.363,7.113),mov('Ladder-Chair',2.366,5.346,180),
            mov('Cabin-Bed',1.589,2.055,90),mov('Rocking-Chair',4.527,3.24,-82),
            mov('Braided-Mat',3.263,3.676,58)]
    if k=='Alder-Pair':
        return [mov('Plate-Dresser',1.248,4.171,90),mov('Kitchen-Range',3.931,4.243,-90),
           mov('Farm-Table',1.399,2.049,90),mov('Ladder-Chair',2.361,2.419,-79),
           mov('Cabin-Bed',7.413,3.42,-90),mov('Rocking-Chair',5.346,3.701,48),
           mov('Braided-Mat',6.799,1.667,0)]
    if k=='Coach-House':
        if variation in SHOPS:return workshop(variation)
        if variation==1:return [mov('Farm-Table',1.44,3.823,90),mov('Ladder-Chair',2.343,3.791,-71),
            mov('Pine-Cradle',4.469,2.837,89),mov('Coal-Bin',4.527,1.358)]
        return [mov('Touring-Car',2.397,2.984,90),mov('Coal-Bin',4.721,2.319)]
    if k=='Park-Lodge':return [mov('Ladder-Chair',1.604,2.291,158),mov('Parlour-Clock',1.572,4.298,5,.958),
                               mov('Farm-Table',1.517,4.075,90)]
    raise KeyError(k)

def address(k,x=0,y=0,a=0,v=0):
    home=site(k,x,y,a)
    return [home]+group(furnish(k,v),home.x,home.y,home.yaw)
def feature_green():
    h=.456
    return [rec('Concert-Pavilion',9,9),rec('Shell-Fountain',18,0),
        rec('Garden-Arcade',12,0,0,-.007),site('Garden-Arcade',12,24,180,-.007),
        site('Garden-Arcade',24,12,90,-.007),
        rec('Conrad-Conductor',12.925,12.411,55,h),rec('Alma-Soloist',14.336,11.855,-15,h),
        rec('Concert-Drum',11.762,14.337,21,h),rec('Reed-Organ',13.391,15.682,8,h),
        rec('Ladder-Chair',13.479,14.626,173,h),rec('Tubular-Bells',15.637,15.644,-47,h),
        rec('Cello-on-Stand',15.437,13.863,-29,h),rec('Fiddle-Case',15.681,12.877,-11,h),
        rec('Celtic-Harp',11.49,12.494,43,h),rec('Concert-Cornet',12.121,13.372,51,h)]
def green_square():
    q=Quilt(k=GRASS)
    q.patch(SQUARE,9,9,3,3).patch(SQUARE,18,0,2,2).patch(SQUARE,6,0,1,2).patch(SQUARE,18,6,3)
    q.patch(SQUARE,9,6,3).patch(SQUARE,9,18,4).patch(SQUARE,6,9,1,3).patch(SQUARE,21,18,2,3)
    q.patch(SQUARE,0,12,2,1).patch(SQUARE,0,15,2,1).patch(SQUARE,0,18,1,1)
    q.patch(LAKE,0,6,2,2).patch(LAKE,0,3,2)
    q.patch(PATH,12,0,1,2).patch(PATH,12,21,1,2).patch(PATH,18,12,3,1,90)
    q.patch(FOUR,6,12).patch(PATH,0,12,2,1,90)
    q.patch(PATH,6,3,1,3).patch(PATH,6,15,1,4)
    q.patch(PATH,18,15,1,1).patch(FOUR,18,12)
    q.patch(BEND,18,15).patch(PATH,21,15,1,1,90)
    rows=feature_green()+address('Park-Lodge',21,18,0)+[
       rec('Town-Notices',24.957,18.592,38),rec('Fingerpost',19.557,7.387,23),
       rec('Lewis-Reader',4.499,14.138,37),rec(BENCH,3.966,14.837,-14),
       rec('Water-Lily',.549,9.523,12,-.118),rec('Water-Lily',.792,8.217,-32,-.118),rec('Pond-Yacht',2.179,5.411,166,-.118),rec('Mute-Swan',3.354,9.046,62,-.118),
       rec('Mallard',1.799,10.331,53,-.118),rec('Mallard',1.451,9.732,53,-.118),
       rec('Waterside-Willow',3.178,2.57,-33),rec('Quay-Gull',4.476,12.368,133,-.007),
       rec('Linden',2.942,22.583),rec('Silver-Birch',10.076,24.146,33),rec('Blue-Spruce',24.881,4.439,17),
       rec('Pear-Tree',16.476,21.812),rec('Pear-Tree',24.739,24.947,126),rec('Perennial-Border',16.462,2.448,94),
       rec(BORDER,17.272,25.793),rec('Waterside-Willow',23.956,8.898,38),
       rec('Dovecote',.989,18.184),rec(BENCH,2.942,17.141,181),
       rec('Hazelnut-Squirrel',3.937,22.439,43),rec('Clover-Rabbit',16.922,20.589,-61),
       rec('Sun-Parasol',2.923,19.489,28),rec('Checkered-Blanket',4.716,19.425,-8),
       turned(rec('Picnic-Basket',.178,.014,19,.0195),4.716,19.425,-8),
       rec('Festival-Kite',5.087,20.826,-7),rec('Theo-Picnic',5.546,17.862,132),
       rec('Bo-Balloons',9.593,8.196,-19),rec('Joy-Walker',15.664,7.114,-83),
       rec('Shop-Spaniel',14.436,7.264,89),rec('Lina-Sundae',19.597,9.088,61),
       rec('Ice-Cream-Trike',18.436,10.952,17),rec('Celia-Painter',17.809,4.626,76),
       rec('Bunting-6m',9.016,6.486),rec('Bunting-6m',10.722,20.415,0),
       rec(LAMP,9.408,18.811),rec(LAMP,17.644,8.121),rec(LAMP,7.076,1.028),
       rec('Park-Bin',5.679,15.559),rec('Drinking-Trough',20.053,19.528,88),
       rec(BENCH,21.519,5.885),rec(BORDER,21.079,11.451,3),rec('Town-Notices',24.487,15.627,27),
       rec('Robin-Perch',5.064,16.324,-47),
       rec(HEDGE,9.505,1.269,90),rec(BORDER,10.606,4.857,-76),
       rec(WALL,6.339,6,90,-.007),rec(WALL,6.339,9,90,-.007),rec(GATE,6,.307),rec(HEDGE,18,26.538),rec(HEDGE,21,26.538),rec(HEDGE,24,26.538),
       rec(RAIL,.517,18,90),rec(RAIL,.517,21,90),rec(RAIL,.517,24,90),
       rec(WALL,26.479,0,90),rec(WALL,26.479,3,90)]
    return q.render()+rows

# Block recipes. Each court is complete on its own 27 m square. A street loop
# is added separately, allowing two neighbouring courts to share one roadway.
ROSE,TIDE,PAIR,COACH,LODGE=WALLS
OFFSETS={'Railway':(6,3),'Mill':(6,3),'Books':(9,3),'Post':(3,3),
    'Glasshouse':(3,3),'Photo':(6,3),'Tailor':(9,3),'Inn':(6,9)}
HOUSES={
    'Railway':[(LODGE,0,6,0),(COACH,21,3,90),(PAIR,0,21,180),(TIDE,12,18,180),(ROSE,21,21,90)],
    'Post':[(COACH,18,0,0),(ROSE,0,18,270),(TIDE,9,18,180),(PAIR,21,15,90)],
    'Books':[(ROSE,0,0,0),(LODGE,24,3,180),(PAIR,0,15,270),(COACH,9,21,180),(TIDE,18,18,180)],
    'Glasshouse':[(TIDE,21,0,0),(PAIR,0,18,270),(COACH,9,21,180,1),(ROSE,21,21,180)],
    'Mill':[(ROSE,0,0,270),(LODGE,21,6,0),(COACH,21,15,90),(PAIR,0,21,180),(ROSE,9,21,180)],
    'Photo':[(COACH,0,0,270),(ROSE,21,0,0),(PAIR,0,21,180),(TIDE,18,18,180),(LODGE,24,12,0)],
    'Tailor':[(TIDE,0,0,0),(ROSE,21,0,90),(PAIR,0,18,270),(ROSE,9,21,180),(COACH,21,18,90)],
    'Inn':[(LODGE,0,9,0),(ROSE,0,21,270),(PAIR,9,21,180),(TIDE,21,15,0)]
}
# x, y are the lower left corner, then tile counts in X/Y.
POCKETS={
    'Railway':[(0,0,1,2),(0,12,1,2),(6,15,2,1),(18,15,3,2),(21,9,2,1),(9,21,1,2),(18,21,1,2)],
    'Post':[(18,6,3,2),(24,0,1,2),(0,15,2,1),(6,18,1,3),(15,18,2,3),(0,24,2)],
    'Books':[(0,6,2,2),(21,0,1,3),(21,9,2,2),(6,15,2),(0,24,3),(15,18,1,3),(24,18,1,3)],
    'Glasshouse':[(21,9,2,2),(0,15,2),(9,15,1,2),(18,15,2,2),(6,18,1,3),(15,21,2,2)],
    'Mill':[(21,0,2,2),(24,6,1,2),(0,6,1,3),(0,15,3,1),(9,15,2,2),(18,15,1,2),(18,21,3,2)],
    'Photo':[(0,6,1,3),(21,6,2,2),(0,15,3,1),(9,21,2,2),(15,15,2,1),(24,18,1,3)],
    'Tailor':[(21,6,2,1),(0,9,2,2),(21,9,2,2),(6,15,2,1),(15,15,2,3),(6,21,1,2),(21,24,2)],
    'Inn':[(21,0,2,1),(0,6,1,1),(0,15,1,2),(6,21,1,2),(18,21,1,2),(21,24,2)]
}
def extras(key):
    if key=='Railway':
        return [rec('Blue-Spruce',1.878,2.786),rec('Linden',23.714,17.998,52),
            rec('Silver-Birch',8.926,17.231,-65),rec('Pear-Tree',10.629,24.478),
            rec('Perennial-Border',24.339,10.327,-7),rec(BUSH,4.49,18.924),
            rec('Gramophone',22.913,12.609,-14,.829),rec('Farm-Table',22.991,12.596,-14),
            rec(BENCH,25.661,13.116,-90),rec('Town-Notices',1.321,15.149,65),
            rec('Fingerpost',6.027,16.517),rec('Quay-Gull',11.42,15.631,42),
            rec(BORDER,3.429,20.121),rec(BORDER,15.332,17.003),rec('Window-Cat',25.811,9.665,62),
            rec(RAIL,.205,0,90),rec(RAIL,.205,3,90),rec(LAMP,20.774,15.387),rec(LAMP,2.878,19.113),
            rec(HEDGE,18.74,22.736,90),rec(HEDGE,26.437,16.563,90)]
    if key=='Post':
        return [rec('Linden',22.533,9.447),rec('Pear-Tree',7.448,21.527,26),
            rec('Blue-Spruce',25.519,3.711,46),rec('Silver-Birch',17.222,24.134,74),
            rec('Garden-Arcade',15,15),rec('Dovecote',4.846,16.961),
            rec('Parcel-Pigeon',5.491,16.731,115),rec('Parcel-Pigeon',5.904,16.345,28),
            rec(BENCH,19.247,11.446,35),rec('Drinking-Trough',24.777,14.067,180),
            rec(BORDER,4.212,25.03,-5),rec(BORDER,1.052,16.233,86),rec(BORDER,16.213,20.18,93),
            rec(BUSH,8.046,16.987),rec(BUSH,13.727,17.005),rec('Hazelnut-Squirrel',20.807,9.419,42),
            rec(LAMP,26.051,12.211),rec(LAMP,7.274,25.986),rec(LAMP,17.391,2.229),
            rec(HEDGE,8.68,22.396,90),rec(WALL,1.064,26.453),rec(RAIL,17.904,6.409),rec(RAIL,20.904,6.409)]
    if key=='Books':
        return [rec('Linden',23.22,12.228),rec('Silver-Birch',3.114,8.662),rec('Pear-Tree',16.51,19.481,24),
            rec('Blue-Spruce',7.511,24.742),rec('Sun-Parasol',8.287,16.449,0),
            rec('Farm-Table',9.291,17.037,19),turned(rec('Open-Folio',-.408,0,14,.829),9.291,17.037,19),
            turned(rec('Tides-Volume',.271,.122,-9,.829),9.291,17.037,19),rec('Ladder-Chair',9.41,17.89,-9),
            rec(BENCH,4.352,13.282,-11),rec('Town-Notices',19.021,17.067,-19),
            rec(BORDER,8.063,21.264,94),rec(BORDER,16.153,24.073,89),rec(BUSH,20.234,3.055,92),
            rec(BUSH,1.392,24.779),rec('Clover-Rabbit',22.164,10.879,49),
            rec(LAMP,20.825,15.477),rec(LAMP,1.289,12.48),rec(LAMP,16.556,26.019),rec(LAMP,7.279,1.115),
            rec(HEDGE,.489,9,90),rec(HEDGE,24.529,19.16,90),rec(HEDGE,24.529,22.16,90),
            rec(WALL,22.449,1.149,90),rec('Park-Bin',12.825,19.527)]
    if key=='Glasshouse':
        return [rec('Linden',20.753,17.84,-117),rec('Silver-Birch',17.196,24.593,57),
            rec('Blue-Spruce',7.534,25.171),rec('Pear-Tree',10.495,17.154,-89),
            rec('Garden-Arcade',12,15),rec('Garden-Arcade',12,18),rec('Dovecote',25.26,13.508),
            rec(BENCH,17.292,18.438,64),rec('Drinking-Trough',2.18,16.18,0),
            rec(BORDER,7.224,20.439,92),rec(BORDER,19.688,22.898,90),rec(BORDER,22.838,12.227),
            rec(BUSH,22.612,9.791),rec(BUSH,4.77,17.197),rec('Hazelnut-Squirrel',23.107,17.098,-41),
            rec(LAMP,8.292,16.174),rec(LAMP,25.662,16.867),rec(LAMP,16.512,20.718),
            rec(RAIL,26.576,9.133,90),rec(RAIL,26.576,12.133,90),rec(HEDGE,17.626,14.692),
            rec('Garden-Tap',7.315,22.832,145),rec('Potting-Bench',12.002,25.694,0,.129)]
    if key=='Mill':
        return [rec('Linden',23.754,24.376),rec('Silver-Birch',24.161,3.313),
                rec('Pear-Tree',1.521,11.635),rec('Blue-Spruce',1.527,7.451),
                rec('Waterside-Willow',12.281,17.981,58),rec('Town-Notices',7.124,17.993,37),
                rec('Leat-Bridge',15,18),rec('Sluice-Gate',15,24),rec('Flour-Weathercock',25.536,12.628,-15),
                rec('Grain-Cart',23.081,13.271,16),rec('Wheat-Sheaf',25.244,8.769),
                rec('Firewood',20.358,19.052,88),rec('Park-Bin',5.062,18.421),
                rec(BENCH,5.216,16.492,172),rec(BORDER,19.581,22.308,0),
                rec(BORDER,10.783,20.374,0),rec(BUSH,25.838,6.576,-91),
                rec('Clover-Rabbit',13.156,16.773,88),rec(LAMP,19.555,15.651),rec(LAMP,8.228,19.862),
                rec(RAIL,.46,12,90),rec(RAIL,.46,15,90),rec(WALL,22.67,26.586),rec(HEDGE,21.161,.662)]
    if key=='Photo':
        return [rec('Linden',5.033,17.118),rec('Silver-Birch',24.71,8.231,-59),
            rec('Pear-Tree',1.511,8.569,15),rec('Blue-Spruce',10.596,23.763),
            rec('Photo-Kiosk',12,15),rec('Bunting-6m',9.562,19.214),rec('Fingerpost',19.619,16.581,-5),
            rec(BUSH,2.615,19.852),rec(BUSH,21.28,6.536),rec(BORDER,25.567,24.226,90),
            rec(BORDER,13.527,22.39,-7),rec(BENCH,17.21,16.151,23),rec('Drinking-Trough',1.331,12.594,-74),
            rec(LAMP,7.831,18.018),rec(LAMP,21.929,12.684),rec(LAMP,15.776,25.525),
            rec('Window-Cat',23.457,9.174,15),rec('Festival-Kite',9.262,16.245,10),rec(HEDGE,.48,6,90),
            rec(HEDGE,.48,9,90),rec(WALL,26.48,20.078,90),rec(WALL,26.48,23.078,90)]
    if key=='Tailor':
        return [rec('Linden',23.366,11.602,-73),rec('Silver-Birch',17.944,20.17,83),
                rec('Blue-Spruce',7.471,25.045,6),rec('Pear-Tree',4.757,11.334),
                rec('Pear-Tree',1.536,11.428,63),rec('Garden-Arcade',12,15),
                rec(BORDER,7.643,15.424,-1),rec(BORDER,15.873,24.889,90),rec(BUSH,25.115,24.988,5),
                rec(BUSH,9.637,20.499),rec(BENCH,18.615,17.196,25),
                rec('Dovecote',24.267,7.429),rec('Drinking-Trough',6.982,21.884,96),
                rec('Town-Notices',4.138,16.102,-13),rec('Park-Bin',15.825,17.181),
                rec('Clover-Rabbit',25.474,11.704,-57),rec(LAMP,20.515,15.236),rec(LAMP,1.375,15.073),rec(LAMP,9.116,13.109),
                rec(HEDGE,0,13.845),rec(HEDGE,3,13.845),rec(RAIL,26.415,9,90),rec(RAIL,26.415,12,90),
                rec(WALL,11.961,19.196)]
    if key=='Inn':
        return [rec('Waterside-Willow',24.151,5.14),rec('Blue-Spruce',1.548,7.364,94),
            rec(BORDER,19.025,18.692,3),rec('Pear-Tree',7.423,23.791,28),
            rec(BENCH,23.104,9.954,-27),rec(BORDER,25.638,12.487,97),
            rec(BORDER,1.524,19.062,85),rec(BUSH,19.731,21.991,86),
            rec('Life-Ring',22.319,7.437,179),rec('Quay-Gull',1.612,6.265,-73),rec('Quay-Gull',24.832,6.616,108),
            rec('Pond-Yacht',23.901,1.128,88,-.118),rec('Mallard',1.918,3.635,39,-.118),
            rec('Fingerpost',24.515,14.137,16),rec('Park-Bin',19.54,24.76),
            rec('Drinking-Trough',5.235,19.832,15),rec(LAMP,4.783,7.871),rec(LAMP,25.844,7.866),
            rec(LAMP,7.582,20.723),rec(LAMP,19.771,19.788),rec(HEDGE,.464,16.452,90),rec(WALL,22.284,25.439)]
    raise KeyError(key)
def courtyard(k):
    if k=='Common':return green_square()
    q=Quilt()
    for patch in POCKETS[k]:q.patch(GRASS,*patch)
    x,y=OFFSETS[k]
    pieces=q.place(group(vignette(k),x,y,0))
    if k=='Mill':pieces=[r._replace(y=7.143) if r.code=='Firewood' else r for r in pieces]
    for arg in HOUSES[k]:
        anchor=site(arg[0],arg[1],arg[2],arg[3])
        width,depth=PARTS[anchor.code].lot
        if arg[3]%180:width,depth=depth,width
        q.patch(SQUARE,arg[1],arg[2],int(width/3),int(depth/3))
        if arg[0]==COACH and k in SHOPS:pieces.extend(address(*arg[:4],k))
        else:pieces.extend(address(*arg))
    if k=='Mill':q.patch(RACE,15,15,1,4)
    if k=='Inn':q.patch(LAKE,0,0,1,2).patch(LAKE,21,0,2,1).patch(GRASS,24,3).patch(GRASS,18,15,1,2)
    return q.render()+pieces+extras(k)

def road_ring():
    rows=[]
    for x,y,a in ((0,0,0),(27,0,90),(27,27,180),(0,27,270)):
        rows+=group([rec(CROSS,-9,-9),rec(TURN,-3,-3)]+[rec(ROAD,-3+3*i,-9) for i in range(11)]+[
             rec(WALK,3*i,-3) for i in range(9)],x,y,a)
    return rows
TRAFFIC={'Common':('Touring-Car',16.5,270),'Railway':('Scenic-Omnibus',12.45,0),'Post':('Postal-Van',11.22,0),
        'Mill':('Orchard-Lorry',6.264,0),'Inn':('Touring-Car',12.39,90),
        'Photo':('Touring-Car',8.892,0),'Tailor':('Scenic-Omnibus',11.817,180),
        'Glasshouse':('Orchard-Lorry',18.572,270),'Books':('Postal-Van',13.218,270)}
def traffic(k):
    name,u,side=TRAFFIC[k]
    dx,dy=((0,0),(27,0),(27,27),(0,27))[int(side/90)]
    return [turned(rec(name,u,-4.489,0,-.132),dx,dy,side)]
def promenade(k):
    posts=[rec(LAMP,2.447,-2.304),rec(LAMP,24.332,-2.316),rec(LAMP,29.298,24.377),rec(LAMP,-2.301,23.388)]
    street={
        'Railway':[rec('Town-Notices',18.387,-2.146,180),rec(BENCH,8.637,-2.17,180),rec('Park-Bin',10.202,-2.196)],
        'Post':[rec('Dispatch-Bicycle',-2.101,8.926,90),rec('Parcel-Pigeon',-1.339,10.312,102),rec('Parcel-Pigeon',-1.448,10.98,18)],
        'Books':[rec('Letter-Pillar',7.806,-2.206,178),rec(BORDER,21.392,29.197,-2),rec('Window-Cat',23.215,29.225,-49)],
        'Glasshouse':[rec(BORDER,8.977,-2.21,1),rec(BORDER,12.739,-2.221,-3),rec('Park-Bin',14.486,-2.227)],
        'Mill':[rec(BENCH,9.884,29.235),rec('Robin-Perch',9.078,28.463),rec('Town-Notices',20.83,-2.201,180)],
        'Photo':[rec('Dispatch-Bicycle',22.911,29.082),rec('Fingerpost',29.286,17.372,-87)],
        'Tailor':[rec(BENCH,29.122,17.37,-90),rec('Park-Bin',29.146,15.802),rec(BORDER,6.647,-2.208,-2)],
        'Inn':[rec('Quay-Gull',8.069,-2.46,-12),rec('Quay-Gull',18.279,-1.811,79),rec(BENCH,20.656,-2.142,180)],
        'Common':[rec('Fingerpost',5.127,-2.17,169),rec('Town-Notices',-2.177,9.917,90)]
    }
    return posts+street[k]
def block(k):return courtyard(k)+road_ring()+traffic(k)+promenade(k)

from layout import *
LAYOUTS={MASTER:PRIMARY,ALTERNATE:SECOND}
CANOPY={'Roof','Gables','Ceiling lights','Trusses'}
HOUSE_IDS=set(BUILDINGS)|{'News-Kiosk','Photo-Kiosk','Concert-Pavilion'}
def programme(entries):
    homes=[(i,r) for i,r in enumerate(entries) if r.code in HOUSE_IDS]
    for i,r in enumerate(entries):
        kind=PARTS[r.code].kind
        if r.code in SURF:yield 'Ground';continue
        if r.z<-.13 and kind=='Vehicle':yield 'Traffic';continue
        if kind=='People':yield 'People';continue
        if r.code in HOUSE_IDS:yield r.code;continue
        room=None
        if r.z>.07:
            for ix,home in homes:
                w,d=PARTS[home.code].lot
                point=turned(rec('',r.x-home.x,r.y-home.y),a=-home.yaw)
                if .005<point.x<w-.005 and .005<point.y<d-.005:
                    room=home.code
                    break
        if room:yield room
        elif kind=='Vehicle':yield 'Transport'
        elif kind in ('Plants','Wildlife','Animals','Leisure'):yield 'Gardens'
        else:yield 'Street life'

def recipe(entries):
    # Quantise poses to 0.001 mm for portable JSON. Avoid introducing fractional
    # artefacts when a court is turned or when the same plan is built in a browser.
    return [[r.code,*[round(float(n),6) if round(float(n),6) else 0 for n in r[1:]],s] for r,s in zip(entries,programme(entries))]
def district_recipes():return {SHORT[k]:recipe(block(k)) for k in SETS}

@lru_cache(None)
def steps_for(key):
    if key==HARBOUR:
        from harbour import route
        return route()
    if key in SETS:return [TownStep(*row[:5],SHORT[key]+'0',row[-1]) for row in recipe(vignette(key))]
    return compose(LAYOUTS.get(key,key),district_recipes())
def plans(key):return [Row(*r[:5]) for r in steps_for(key)]

def layer_name(zone,code,z,layer,light_height=None):
    if zone not in HOUSE_IDS:return zone
    if layer=='Roof' and code=='Darkroom-Booth':return 'Roof'
    if code==zone:
        if layer in CANOPY:return 'Roof'
        if layer=='Upper floor' or (code=='Lakeside-Inn' and light_height is not None and light_height>=INN_LEVEL):return 'Upper level'
        return 'Shell'
    if zone=='Lakeside-Inn' and z>=INN_LEVEL-.0001:return 'Upper level'
    return 'Furnishings'

def direct(roots,records,key):
    steps=steps_for(key)
    assert len(steps)==len(roots)
    owners={}
    groups={}
    was=set()
    def folder(labels):
        if not labels:return ctx.scene.collection
        if labels not in groups:
            groups[labels]=col(' | '.join(labels),folder(labels[:-1]))
        return groups[labels]
    for root,r,step in zip(roots,records,steps):
        assert r==Row(*step[:5])
        label=step.plot
        zone=step.zone
        if key==HARBOUR:title=label
        elif key in SETS:title=caption(key)
        else:
            k=next(k for k in SETS if SHORT[k]==label.split()[-1][0])
            title=label[:2]+' '+caption(k)
        root['ll_plot']=step.plot
        root['ll_zone']=zone
        for ob in [root,*root.children]:
            layer=ob.get('ll_layer')
            bucket=layer_name(zone,r.code,r.z,layer,ob.location.z if ob.type=='LIGHT' else None)
            labels=(title,zone,bucket) if bucket!=zone else (title,zone)
            src=ob.users_collection[0]
            was.add(src)
            dest=folder(labels)
            src.objects.unlink(ob)
            dest.objects.link(ob)
    for old in was:
        assert not old.objects
        bpy.data.collections.remove(old)
    if key in LAYOUTS:ctx.scene['ll_plan']=LAYOUTS[key]
    ctx.view_layer.update()
