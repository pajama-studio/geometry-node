"""Small ready-to-use sets. All recipes refer to public part IDs."""
from catalogue import *
def rail_deck():
    return plane(-3,-3,6,4)+plane(-3,9,6,1,'Station-track-3x3')
def rail_lot():
    return rail_deck()+[
        rec('Clockwater-Station'),rec('Rail-stop',-2.193,10.5,180,.166),rec('Rail-stop',14.19,10.5,0,.166),
        rec('Lake-Railcar',7.602,10.5,0,.166),site('Signal-Hut',12,6,-90),
        rec('Platform-Canopy',0,6),rec('Platform-Canopy',3,6),rec('Platform-Canopy',6,6),
        rec('Platform-Name',10.63,7.785,180),rec('Platform-Signal',-2.034,7.795,90),
        rec('Ticket-Office',2.661,3.126,90,.129),
        rec('Waiting-Bench',8.652,1.478,180,.129),rec('Waiting-Bench',8.663,4.632,0,.129),
        rec('Platform-Rack',10.696,3.007,90,.129),
        rec('Departure-Board',8.628,-.675,-7),rec('Station-Trolley',2.339,-.994,10),
        turned(rec('Tag-Suitcase',.622,0,0,.5765),2.339,-.994,10),
        turned(rec('Steamer-Trunk',-.295,0,0,.5765),2.339,-.994,10),
        rec('Ticket-Drawers',1.116,3.126,90,.129),rec('Booking-Phone',4.396,4.786,0,.129),
        rec('Date-Stamp',3.159,3.158,0,1.1645),rec('Return-Tickets',3.429,2.961,-21,1.1645),
        rec('Queue-Cord',4.423,1.913,90,.129),rec('Luggage-Scale',1.371,1.367,-2,.129),
        rec('Round-Hatbox',1.372,1.238,0,.3835),rec('Umbrella-Pot',7.211,1.188,-60,.129),
        rec('Travel-Satchel',10.674,3.385,90,.4515),rec('Conductors-Cap',10.689,2.652,-59,1.9835),
        rec('Travel-Flask',10.661,2.633,0,.4515),
        rec('Silas-Signal',4.566,-.615,39),rec('Ada-Boarding',5.638,-1.454,-112),
        rec('Platform-Clock',11.132,-.503,-3),rec('Baggage-Cage',13.083,4.589,89),
        rec('Signal-Lantern',2.516,7.481,180),rec('Relay-Cabinet',-1.638,4.363,-38),
        rec('Pump-Trolley',.114,10.5,0,.166),rec('Water-Column',-1.122,7.126,90),
        rec('Crossing-Gate',12,0),rec('Rail-Crossing',12.463,2.197,-7)]
LOTS={'Railway':rail_lot}

def mill_deck():
    return plane(-3,-3,4,5)+plane(9,-3,1,5,'Leat-3x3')+plane(12,-3,1,5)
def mill_lot():
    return mill_deck()+[rec('Mill-and-Oven'),rec('Leat-Wheel',9,0),rec('Sluice-Gate',9,9),
        rec('Leat-Bridge',9,-3),rec('Flour-Weathercock',12.693,8.22,-6),rec('Grain-Cart',13.356,4.832,82),
        *group([rec('Wheat-Sack',u,v,0,.741) for u in (-.744,0,.744) for v in (-.268,.268)],13.356,4.832,82),
        rec('Wheat-Sheaf',12.911,.187),rec('Wheat-Sheaf',13.532,-.32,48),rec('Wheat-Sheaf',13.875,.488,71),
        rec('Firewood',-.809,2.473,88),rec('Sack-Hoist',-.973,6.529,90),
        rec('Bakers-Truck',1.998,-.736,-7),rec('Bread-Board',7.414,-.658,-14),
        *group([rec('Biscuit-Tray',0,0,0,1.0415),rec('Tin-Loaf',.323,0,11,1.5815),rec('Braided-Bread',-.318,0,-7,1.5815)],1.998,-.736,-7),
        rec('Wren-Baker',4.771,-.756,38),rec('Sol-Miller',6.06,-1.696,-64),
        mov('Bread-Counter',2.428,2.845),mov('Cooling-Rack',1.256,1.583,90),
        mov('Baguette-Basket',3.153,1.434),mov('Pretzel-Pole',2.292,1.463),
        mov('Bread-Oven',2.099,7.078,0),mov('Kneading-Table',2.079,5.039,0),
        mov('Sack-of-Flour',1.395,4.974,0,.973),mov('Dough-Bowl',2.094,5.081,0,.973),
        mov('Baking-Jug',2.874,5.241,-31,.973),mov('Rolling-Pin',2.691,4.758,-3,.973),
        mov('Grist-Mill',7.098,4.506,-90),mov('Flour-Bin',7.041,7.587,-6),mov('Bolting-Screen',6.751,1.807,178),
        mov('Wheat-Sack',7.583,6.184,-21),mov('Wheat-Sack',6.917,6.366,5),mov('Oat-Measure',6.448,6.022,37)]
LOTS['Mill']=mill_lot

FLOOR=.129
def mov(k,x,y,a=0,z=FLOOR):return rec(k,x,y,a,z)
def post_deck():return plane(-3,-3,6,5)
def post_lot():
    return post_deck()+[rec('Parcel-Post'),rec('Postal-Van',12.066,1.686,-8),
          rec('Dispatch-Bicycle',1.698,-.842,-6),rec('Letter-Pillar',6.79,-.684,-9),
          rec('Iris-Delivery',5.935,-.753,-29),rec('Jules-Sorting',4.329,-1.373,93),
          rec('Pigeon-Loft',9,6),rec('Parcel-Pigeon',9.748,5.623,-51),rec('Parcel-Pigeon',9.919,5.18,43),
          rec('Parcel-Pigeon',.734,-1.882,114),rec('Letter-Cart',11.916,4.151,-18),
          rec('Porters-Dolly',-1.267,5.261,-66),rec('Dispatch-Notice',-1.381,-.511,-6),
          rec('Mail-Sack',10.11,4.066,5),rec('Mail-Sack',10.43,3.317,-18),
          mov('Post-Counter',4.384,4.453),mov('Letter-Scale',3.173,4.286,0,1.2275),
          mov('Service-Bell',4.134,4.199,0,1.2275),mov('Stamp-Folio',4.783,4.174,2,1.2275),
          mov('Stamp-Rack',5.648,4.317,0,1.2275),
          mov('Private-Boxes',7.876,2.903,-90),mov('Route-Map',1.137,2.092,90),
          mov('Sorting-Cases',1.173,6.774,90),mov('Correspondence-Desk',6.959,1.224,180),
          mov('Mailbag-Frame',5.346,6.324,90),mov('Parcel-Weigher',7.27,7.473,-10),
          mov('Twine-Parcel',7.27,7.473,-7,1.1285),mov('Sorting-Table',3.24,6.369,-6),
          mov('Outgoing-Bin',2.634,6.642,-6,1.011),mov('Bound-Letters',3.234,6.205,-3,1.011),
          mov('Mail-Register',3.919,6.106,1,1.011),mov('Parcel-Tags',2.56,6.296,0,1.011),
          mov('Clerks-Stool',3.448,5.437),mov('Mail-Sack',2.382,7.664,8),
          mov('Clerks-Stool',6.983,1.989),mov('Dispatch-Pouch',6.519,4.901,32)]
LOTS['Post']=post_lot

def book_deck():return plane(-3,-3,5,5)
def book_lot():
    return book_deck()+[
        rec('Ink-and-Paper'),rec('News-Kiosk',6,3),rec('Book-Barrow',8.109,-.421,-19),
        rec('Book-Poster',.732,-.873,23),rec('Reading-Stand',-1.032,.829,-21),rec('Returns-Box',6.561,1.718,15),
        rec('Liv-Binder',2.599,-.596,31),rec('Otto-Printer',3.851,-1.509,-67),
        mov('Display-Bench',2.218,1.174,180),mov('Island-Bookshelf',2.718,3.82,0),
        mov('Reference-Shelves',1.071,3.393,90),mov('Library-Steps',1.956,2.776,90),
        mov('Bookseller-Counter',4.629,3.459,90),
        mov('Iron-Handpress',1.691,7.387,0),mov('Type-Cabinet',3.364,7.745,0),
        mov('Proofing-Bench',4.71,5.989,-90),mov('Drying-Rack',1.119,5.444,90),
        mov('Binding-Press',4.714,5.439,-90,1.088),mov('Moveable-Type',4.678,6.203,-90,1.088),
        mov('Hand-Brayer',4.764,6.758,-92,1.088),
        mov('Library-Lamp',4.572,3.949,90,1.246),mov('Open-Folio',4.564,3.405,95,1.246),
        mov('Fountain-Pen',4.804,3.23,89,1.246),
        mov('Study-Globe',1.615,1.14,0,.803),mov('Bookends',2.402,1.151,0,.803),
        mov('Dictionary-Stack',3.02,1.124,-7,.803),
        mov('Illustrated-Atlas',2.607,3.811,1,1.184),
        rec('Gazette-Bundle',7.164,3.706,-7,1.024),rec('Tides-Volume',7.898,3.722,5,1.024)]
LOTS['Books']=book_lot

def garden_deck():return plane(-3,-3,7,5)
def garden_lot():
    return garden_deck()+[rec('Palm-House'),site('Potting-Lodge',15,3,-90),
        rec('Nell-Gardener',4.436,-.991,42),rec('Remy-Botanist',5.901,-1.507,-68),
        rec('Bay-Topiary',3.469,-.531),rec('Bay-Topiary',8.529,-.531),
        rec('Pelargonium',1.57,-.511,-3),rec('Pelargonium',10.591,-.503,3),
        rec('Cold-Frame',13.421,.862),rec('Cold-Frame',16.394,.856),
        rec('Barrow',14.37,-1.197,-17),rec('Hose-Reel',12.763,2.477),rec('Garden-Tap',14.503,2.341,12),
        rec('Climbing-Rose',12.791,4.906,-87),rec('Climbing-Rose',12.819,6.946,-93),rec('Garden-Rack',-1.13,2.571,-89),
        rec('Compost',15.45,2.147,-7),rec('Compost',13.729,2.227,9),
        mov('Lily-Pool',6,4.491),mov('Potted-Palm',4.601,2.289,162),mov('Potted-Palm',7.562,6.669,-34),
        mov('Heron-Statue',6.163,5.933,46),mov('Garden-Settee',3.798,4.897,92),
        mov('Banana-Plant',1.904,2.106,51),mov('Citrus-Tree',10.171,1.916,-119),
        mov('Plant-Staging',10.353,4.707,-90),mov('Orchids',10.84,4.681,-68,1.243),
        mov('Barrel-Cactus',10.352,4.101,-90,.905),mov('Aloe',10.324,5.187,-121,.905),
        mov('Sword-Fern',3.89,7.662,32,.129),mov('Echeveria',9.867,5.296,-62,.567),
        mov('Monstera',10.216,7.118,37),mov('Bird-of-Paradise',7.909,1.818,-51),
        mov('Specimen-Label',4.19,1.665,14),mov('Specimen-Label',7.48,5.633,33),
        mov('Orchid-Pedestal',4.117,6.809),mov('Orchids',4.117,6.809,-12,1.057),
        mov('Potting-Bench',1.411,5.222,90),
        mov('Bell-Cloche',1.515,4.621,0,1.061),mov('Propagation-Tray',1.508,5.456,90,1.061),
        mov('Clay-Pots',1.524,6.043,0,1.061),mov('Watering-Can',1.708,7.421,0),
        mov('Compost',16.813,7.643),mov('Clay-Pots',15.989,7.763),mov('Watering-Can',14.182,7.415,90,0),
        mov('Propagation-Tray',16.539,4.101,0),mov('Propagation-Tray',16.612,5.682,-3,.958)]
LOTS['Glasshouse']=garden_lot

def photo_deck():return plane(-3,-3,6,5)
def photo_lot():
    return photo_deck()+[
        rec('Silverlight'),rec('Photo-Kiosk',9,3),rec('Studio-Sign',3.785,-.791,6),
        rec('Camera-Cart',11.733,-.348,166),rec('Display-Easel',.449,-.656,13),rec('Camp-Stool',10.278,1.476,-18),
        mov('Portrait-Backdrop',6.091,7.768),mov('Portrait-Camera',5.961,3.931,180),
        mov('Kit-Photographer',5.778,2.757,189),mov('June-Sitter',6.061,6.062,4),
        mov('Portrait-Reflector',7.565,5.431,-59),mov('Posing-Chair',7.139,6.214,-29),
        mov('Studio-Flood',4.696,4.571,139),mov('Posing-Plinth',4.789,6.236),
        mov('Window-Portfolio',5.357,1.249,0),mov('Sitting-Screen',1.387,3.718,90),
        mov('Darkroom-Booth',.84,5.155),mov('Print-Worktop',2.351,7.404),
        mov('Photo-Enlarger',1.724,7.316,0,1.016),mov('Print-Baths',2.656,7.431,0,1.016),
        mov('Red-Safelight',3.386,7.452,0,1.016),mov('Print-Tongs',2.673,7.102,-2,1.016),
        mov('Print-Sink',1.486,6.153,90),mov('Negative-Line',2.829,4.789,0),
        mov('Lens-Trunk',7.67,2.673,-66),mov('Plate-Stand',7.517,3.863,-11)]
LOTS['Photo']=photo_lot

def tailor_deck():return plane(-3,-3,5,4)
def tailor_lot():
    return tailor_deck()+[rec('Needle-and-Thread'),rec('Tailor-Tricycle',1.246,-1.249,-9),
        rec('Bram-Tailor',5.016,-.642,34),rec('Mai-Dressmaker',6.236,-1.468,-96),
        rec('Fabric-Wagon',8.364,-.862,16),
        mov('Curtained-Fitting-Room',1.806,4.29),mov('Foot-Pouf',1.965,4.03),
        mov('Cheval-Mirror',1.308,2.637,79),mov('Measurement-Stand',2.358,2.983,-28),
        mov('Tea-Dress',1.788,1.309,11),mov('Evening-Coat',2.846,1.281,-11),
        mov('Oxford-Shoes',2.298,1.143,-1),mov('Garment-Rail',4.316,4.726,-2),
        mov('Fabric-Bolts',6.857,4.833),mov('Treadle-Machine',7.677,3.799,-90),
        mov('Cutting-Table',6.113,3.069,-90),
        mov('Folding-Counter',6.889,1.244),mov('Dress-Form',7.712,2.347,-71),
        mov('Bobbin-Chest',3.197,2.958,90),
        mov('Embroidery-Hoop',3.169,2.591,39,1.426),mov('Frame-Handbag',3.178,3.042,83,1.426),
        mov('Cloche-Hat',3.189,3.474,63,1.426),
        mov('Notions-Display',6.431,1.203,0,1.171),mov('Silk-Rack',7.362,1.235,0,1.171),
        mov('Washing-Hamper',4.888,3.786,4)]+group([
        rec('Unrolled-Tweed',-.782,.007,0,1.064),rec('Paper-Pattern',-.611,.004,-3,1.076),
        rec('Tailor-Shears',-.029,-.319,-14,1.064),rec('Tomato-Pincushion',-.088,.149,0,1.064),
        rec('Marking-Chalk',.197,.357,8,1.064),rec('Button-Card',.198,-.053,13,1.064),
        rec('Sewing-Box',.699,.247,0,1.064),rec('Folded-Shirts',1.084,-.202,-13,1.064),
        rec('Swatch-Fan',.562,-.237,18,1.064),rec('Seam-Gauge',.106,-.46,0,1.064)],6.113,3.069,-90)
LOTS['Tailor']=tailor_lot

def inn_deck():
    base=plane(-3,-3,6,5)
    for i in range(6):
        for j in range(2):
            base.append(rec('Jetty-3x3' if i==2 else 'Cove-3x3',i*3-3,j*3-9))
    return base

def inn_rooms():
    h=INN_LEVEL
    return [
        rec('Quilted-Double',2.176,3.671,90,h),rec('Bedside-Table',1.322,2.242,90,h),
        rec('Hurricane-Lamp',1.325,2.226,87,h+.711),
        rec('Guest-Wardrobe',4.485,2.132,-90,h),rec('Luggage-Rack',2.201,5.326,0,h),
        rec('Travelling-Valise',2.208,5.344,7,h+.5455),
        rec('Fireside-Chair',1.833,1.363,149,h),
        rec('Spindle-Daybed',5.979,3.661,0,h),rec('Bedside-Table',6.947,3.986,1,h),
        rec('Hurricane-Lamp',6.946,3.974,0,h+.711),
        rec('Marble-Washstand',8.791,4.298,-90,h),rec('Jug-and-Basin',8.717,4.345,231,h+.859),
        rec('Linen-Stack',8.782,4.251,-87,h+.2465),
        rec('Writing-Desk',8.663,2.186,-90,h),rec('Cane-Chair',7.668,2.247,96,h),
        rec('Sunset-Frame',8.547,1.721,-90,h+.814),
        rec('Luggage-Rack',6.12,1.431,174,h),rec('Embroidered-Pillow',6.113,1.418,181,h+.5455),
        rec('Bedside-Table',1.249,7.132,91,h),rec('Hurricane-Lamp',1.24,7.078,90,h+.711),
        rec('Luggage-Rack',2.436,7.639,0,h),rec('Linen-Stack',2.441,7.647,1,h+.5455)]

def inn_lobby():
    return [rec('Lakeside-Inn'),
        rec('Inn-Lantern',4.053,-.706,-6),rec('Life-Ring',3.127,-2.631,26),
        rec('Mooring-Cleat',1.142,-2.502,19),rec('Rowing-Skiff',2.069,-5.443,-84,-.118),
        rec('Flora-Host',9.593,-.682,-37),rec('Ellis-Porter',5.62,-1.032,34),
        rec('Veranda-Table',10.251,-1.785),rec('Morning-Tea',10.254,-1.699,6,.8143),
        rec('Cane-Chair',11.311,-1.756,-101),rec('Cane-Chair',9.247,-1.951,119),
        mov('Runner-Rug',6.191,4.663,0),mov('Reception-Desk',8.247,5.316),
        mov('Guest-Register',7.887,5.219,7,1.319),mov('Lobby-Handbell',7.176,5.197,0,1.319),
        mov('Brass-Room-Key',8.613,5.173,41,1.319),mov('Key-Cabinet',8.619,7.823),
        mov('Tea-Trolley',8.981,3.721,2),mov('Morning-Tea',8.923,3.724,-1,1.0575),
        mov('Upright-Piano',1.237,2.246,90),mov('Piano-Stool',2.263,2.184,93),
        mov('Music-Stand',3.109,1.544,118),
        mov('Tiled-Hearth',2.579,7.599),mov('Sunset-Frame',2.632,7.634,0,1.727),
        mov('Drawing-Room-Sofa',1.546,5.556,90),
        mov('Chess-Table',2.921,5.572),mov('Fireside-Chair',4.138,5.714,-61),
        mov('Fireside-Chair',2.977,4.382,144),mov('Hurricane-Lamp',1.743,7.661,0,1.727)]
def inn_lot():
    return inn_deck()+inn_lobby()+inn_rooms()
LOTS['Inn']=inn_lot
