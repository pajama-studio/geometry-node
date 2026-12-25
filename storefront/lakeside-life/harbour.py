"""Harbour Walk. A waterfront concert brings all eight shops onto one small square."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *

# Lower-left corners of reserved building sites. The open end of the mill race
# discharges into the cove. There are no through roads inside the pedestrian area.
LOT_ORDER={
 'Mill':(3,9,0),'Books':(18,9,0),'Inn':(30,9,0),
 'Tailor':(3,21,90),'Photo':(33,21,270),
 'Post':(3,33,0),'Railway':(15,33,0),'Glasshouse':(30,33,0)}
MAIN_KEYS={'Mill':'Mill-and-Oven','Books':'Ink-and-Paper','Inn':'Lakeside-Inn',
  'Tailor':'Needle-and-Thread','Photo':'Silverlight','Post':'Parcel-Post',
  'Railway':'Clockwater-Station','Glasshouse':'Palm-House'}
EXTRA_PROPS={
 'Mill':'Leat-Wheel Sluice-Gate Leat-Bridge Firewood Sack-Hoist Bakers-Truck Bread-Board Biscuit-Tray Tin-Loaf Braided-Bread Wheat-Sheaf Promenade-Lamp Robin-Perch',
 'Books':'News-Kiosk Book-Barrow Book-Poster Returns-Box Window-Cat Promenade-Lamp Park-Bin',
 'Inn':'Inn-Lantern Life-Ring Mooring-Cleat Rowing-Skiff Veranda-Table Morning-Tea Cane-Chair Quay-Gull Mute-Swan Mallard Pond-Yacht Boxwood-Trio',
 'Tailor':'Tailor-Tricycle Fabric-Wagon Window-Cat Promenade-Lamp',
 'Photo':'Studio-Sign Display-Easel Boxwood-Trio',
 'Post':'Dispatch-Bicycle Letter-Pillar Parcel-Pigeon Drop-Box Promenade-Lamp',
 'Railway':'Rail-stop Lake-Railcar Signal-Hut Platform-Canopy Platform-Name Platform-Signal Departure-Board Station-Trolley Tag-Suitcase Steamer-Trunk Platform-Clock Baggage-Cage Signal-Lantern Relay-Cabinet Pump-Trolley Water-Column Point-Levers',
 'Glasshouse':'Bay-Topiary Pelargonium Promenade-Lamp'}
def shop_parts(theme):
    pivot=site(MAIN_KEYS[theme],*LOT_ORDER[theme])
    items=vignette(theme)
    extra=EXTRA_PROPS[theme].split()
    rows=[]
    for r,z in zip(items,programme(items)):
        if z==MAIN_KEYS[theme] or r.code in PEOPLE or r.code in extra:
            if theme=='Post' and r.code=='Parcel-Pigeon' and r.x>9:continue
            rows.append(r)
    return group(rows,pivot.x,pivot.y,pivot.yaw)
def arrival():
    # A compact scene designed to be seen from the water as well as from the platform.
    q=Quilt(15,15)
    q.patch(LAKE,0,0,15,2).patch(JETTY,33,0,1,2)
    q.patch(JETTY,6,3).patch(JETTY,21,3)
    q.patch(RACE,12,6,1,5)
    q.patch(TRACK,12,42,6,1)
    for x,y,i,j in [(0,9,1,2),(0,18,2,1),(0,24,1,2),(0,36,1,3),(9,39,1,2),(15,9,1,2),(24,15,2,1),
               (42,12,1,2),(39,18,2,1),(42,24,1,2),(42,36,1,3),(27,21,1,1),(24,24,2,2),(12,24,1,2),
               (0,42,4,1),(30,42,5,1),(27,36,1,2),(27,12,1,1)]:
        q.patch(GRASS,x,y,i,j)
    q.patch(SQUARE,3,33,3,3)
    return q.render()
def fair():
    source=green_square()
    rows=[]
    # The band occupies the middle of the square. A smaller lawn catches the afternoon light.
    for r,z in zip(source,programme(source)):
        if z=='Concert-Pavilion' or r.code in ('Conrad-Conductor','Alma-Soloist'):
            rows.append(turned(r,6,12))
        if r.code in ('Sun-Parasol','Checkered-Blanket','Picnic-Basket','Festival-Kite','Theo-Picnic'):
            rows.append(turned(r,22.15,7.43))
        if r.code in ('Ice-Cream-Trike','Lina-Sundae'):rows.append(turned(r,9.61,10.32))
        if r.code in ('Joy-Walker','Shop-Spaniel'):rows.append(turned(r,6.46,12.543))
    return rows+[
      rec('Celia-Painter',16.871,6.818,19),rec('Display-Easel',16.013,6.824,97),
      rec('Bo-Balloons',13.481,22.087,-32),
      rec('Lewis-Reader',27.947,13.081,31),rec(BENCH,28.138,13.826,-17),
      rec('Bunting-6m',15.194,20.675),rec('Bunting-6m',24.735,29.891,-1),
      rec('Bunting-6m',11.518,23.063,90),rec('Bunting-6m',26.496,6.419),
      rec('Postal-Van',1.516,32.912,90),rec('Photo-Kiosk',42,24,-90),rec('Camera-Cart',29.963,23.469,144),
      rec('Town-Notices',8.194,19.378,-7),rec('Fingerpost',17.558,18.901,15),
      rec('Garden-Arcade',24,15),rec('Drinking-Trough',11.203,30.367,172),
      rec('Blue-Spruce',1.406,9.721),rec('Blue-Spruce',1.631,18.941,-53),
      rec('Blue-Spruce',1.501,43.486,20),rec('Blue-Spruce',1.319,25.091),
      rec('Pear-Tree',1.407,39.069,63),rec('Blue-Spruce',13.319,34.099),
      rec('Pear-Tree',16.719,13.751),rec('Blue-Spruce',28.571,16.869,18),
      rec('Blue-Spruce',43.515,15.356,-98),rec('Pear-Tree',40.521,19.665,53),
      rec('Blue-Spruce',43.427,26.154),rec('Blue-Spruce',43.585,39.855,-45),
      rec('Blue-Spruce',28.554,34.995,78),rec('Clover-Rabbit',42.803,37.181,112),
      rec('Pear-Tree',13.409,27.486),rec('Blue-Spruce',13.526,24.941),
      rec('Dovecote',29.343,26.841,94),rec('Robin-Perch',26.388,17.037,19),
      rec('Quay-Gull',6.723,4.315,28),rec('Mooring-Cleat',7.745,4.853,-90),
      rec('Rowing-Skiff',3.774,3.039,104,-.118),rec('Pond-Yacht',10.402,1.77,132,-.118),
      rec('Water-Lily',.839,4.97,37,-.118),rec('Water-Lily',1.293,4.247,3,-.118),
      rec('Mallard',9.717,4.325,44,-.118),rec('Mute-Swan',24.758,2.153,11,-.118),
      rec('Mallard',26.758,3.273,-133,-.118),rec('Mallard',25.457,3.441,-139,-.118),
      rec('Life-Ring',21.797,6.46,-12),rec('Quay-Gull',22.633,4.159,37),
      rec('Mooring-Cleat',23.362,5.036,31),rec('Blue-Spruce',43.435,10.954,-21),
      rec('Bunting-6m',.433,6.337),rec('Bunting-6m',35.86,6.332),
      rec(BENCH,1.411,7.247,-26),rec(BENCH,28.438,8.423,155),
      rec(BORDER,5.739,19.326,4),rec(BORDER,8.433,43.762,0),
      rec(BORDER,12.193,24.846,90),rec(BORDER,43.566,13.248,-93),
      rec(BORDER,33.885,30.71,8),rec(BORDER,31.359,19.682,-7),
      rec(BORDER,16.743,21.312),rec(BENCH,14.027,29.53,98),
      rec(LAMP,10.131,6.471,-23),rec(LAMP,19.088,6.647),rec(LAMP,42.896,6.673),
      rec(LAMP,24.423,19.611,-47),rec(LAMP,10.515,20.419),
      rec(LAMP,13.031,31.118,82),rec(LAMP,28.833,31.258,-97),
      rec(LAMP,31.087,27.391),rec(LAMP,31.171,21.571),rec(LAMP,37.005,18.758,87),
      rec('Pear-Tree',36.584,43.428),rec('Hazelnut-Squirrel',38.621,43.257,-56),
      rec('Watering-Can',42.206,33.248,-4),rec('Plant-Staging',43.376,34.225,-90),rec('Compost',43.851,36.203,81),
      rec('Hose-Reel',43.017,31.437,90),rec('Bell-Cloche',43.542,37.353,0),
      rec('Pigeon-Loft',3,42),rec('Parcel-Pigeon',6.733,43.564,-25),
      rec('Mail-Sack',6.463,42.617,7),rec('Porters-Dolly',8.051,42.768,135),
      rec('Dispatch-Pouch',7.145,42.513,-24),rec('Parcel-Pigeon',6.19,43.807,24),
      rec('Garden-Tap',43.443,32.133,79),rec('Dovecote',33.608,43.45,172)]
def route():
    places=[('Shore',arrival())]+[(caption(k),shop_parts(k)) for k in LOT_ORDER]+[('Summer concert',fair())]
    result=[]
    for title,items in places:
        for row in recipe(items):
            result.append(TownStep(*row[:5],title,row[-1]))
    assert Counter(r.code for r in result if r.code in PEOPLE)==Counter(PEOPLE)
    assert set(MAIN_KEYS.values())<=set(r.code for r in result)
    return result
def walkplan():return [Row(*r[:5]) for r in route()]
if __name__=='__main__':
    from survey import inspect_location
    clean()
    records=walkplan()
    roots=create(records)
    measured=Measured(roots)
    status=measured.inspect()
    print('PLACED',len(records),'PARTS',len(set(r.code for r in records)),flush=True)
    print('Bounds',measured.extents(),flush=True)
    for i,(lo,hi) in measured.boxes.items():
        if min(lo[:2])<-.0001 or max(hi[:2])>45.0001:print('Overhang',records[i],lo.round(3),hi.round(3),flush=True)
    for i,n,j,k,t,o in status['intersections']:print('COLLISION',i,records[i],j,records[j],o,flush=True)
    print('OFFSET',status['foot_offsets'],flush=True)
    status['physical']=inspect_location('Harbour',records,measured,True)
    print('FAILED',status['physical']['routes']['failed'],flush=True)
    (WORK/'check-harbour.json').write_text(json.dumps(status,indent=1))
    studio_for(roots,(.311,-1.27,.944),1060,760,1.05,'WarmPaper')
    render('Harbour',5,WORK/'draft')
