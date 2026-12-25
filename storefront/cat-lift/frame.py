"""Carpenter's stock and fixed bearings. Scene front −Y."""
from rig import *
def timber(b):
 stock=json.loads(Path(__file__).with_name('stock.json').read_text())['parts']
 with b.part('Gantry',note='Two old stone feet and a re-spaced mill frame. Rear side faces the loft.'):
  for key,item in stock.items():
   end=-1 if key.endswith('L')else 1
   vertices=[]
   for x,y,z in item['vertices']:
    if key.startswith('Foot'):
     pos=(x+end*(POST-.609),y+BACK,z);mat='Foundation'
    elif key.startswith('Upright'):
     pos=(x+end*(POST-.609),y+BACK,z+(.601 if z>1. else 0.));mat='Paint'
    elif key.startswith('Brace'):
     pos=(x+end*(POST-.609),y+BACK,z+.586);mat='Oak'
    elif key=='Header':
     pos=(x+(.655 if x>0 else -.241),y+BACK,z+.593);mat='Sea'
    elif key=='Boom':
     # Turn the former cantilever into the fixed ladder arm, trimming the two ends.
     pos=((y+.249)*.798-1.235,BACK-x,z-1.018);mat='Timber'
    vertices.append(pos)
   b.raw(vertices,item['faces'],mat)
  for s in SIDES:
   x=s*POST;front=BACK-.0935
   # Chiselled plinth and bronze post shoe
   b.box((x,BACK,.323),(.259,.332,.063),'Limestone',.008)
   b.box((x,BACK,.371),(.213,.241,.068),'Rim',.007)
   b.box((x,BACK,.408),(.222,.253,.019),'Oxide',.003,True)
   b.box((x,BACK,.435),(.198,.215,.042),'Old',.004,True)
   for d in SIDES:b.stud((x+d*.066,BACK-.120,.375),.013)
   b.box((x,BACK,3.936),(.214,.223,.061),'Oak',.01)
   b.box((x,BACK,3.966),(.167,.174,.013),'LightGrain',.004,True)
   # A long burnished wear line and separate chips at the working side of the beam.
   for dx,z,w,h,t in [(-.071,.575,.017,.157,.47),(-.057,.822,.009,.065,.38),(.073,1.15,.009,.262,-1.07),(-.037,2.83,.007,.187,1.36),(-.076,3.017,.014,.106,-.41),(.07,3.427,.011,.094,.13)]:
    b.chip(x+dx*s,front,z,w,h,'Grain'if dx<0 else 'Teal',s*t)
   for h,w in [(1.704,.136),(3.396,.228)]:
    with b.at((x+s*.091,BACK,h),rot=s*pi/2):
     b.chip(.052,0.,0.,.019,w,'LightGrain',-.772)
   # Long through peg at the diagonal brace.
   for dx,z in [(0.,3.243),(0.,3.778)]:
    y=(front if z<3.5 else BACK-.153)
    b.pin((x,y-.003,z),.035,.025,'Iron',10)
    b.stud((x,y-.019,z),.021,'Brass')
   b.pin((s*.435,BACK-.155,3.746),.027,.012,'Oak',10)
   b.stud((s*.435,BACK-.164,3.746),.013)
   for z,mm in [(.137,'Limestone'),(.204,'Footing')]:
    b.chip(x+s*.063,BACK-.3955,z,.098,.012,mm,-.57*s)
  # Lengthwise drip cap of the beam and two hand-forged binding straps.
  b.box((.20,BACK,3.884),(2.604,.354,.039),'Timber',.007)
  b.box((.20,BACK,3.909),(2.563,.321,.027),'Grain',.008)
  b.box((.211,BACK-.153,3.70),(2.529,.009,.021),'LightGrain')
  for x in (-.996,1.42):
   b.box((x,BACK,3.789),(.077,.368,.284),'Rim',.011)
   for z in (3.718,3.848):b.stud((x,BACK-.185,z),.017,'Brass')
   b.box((x,BACK,3.931),(.043,.263,.015),'Matte',.003,True)
  for x in (-.663,-.501,.638):
   b.chip(x,BACK-.153,3.838,.113 if x<0 else .196,.012,'Drift'if x<-.6 else 'Teal',.145)
  # Cantilever supporting the outboard return wheel, brake pivot and rear weight guide.
  b.rod((POST,BACK,3.041),(1.327,BACK,3.707),.138,.153,'Oak',bevel=.007)
  b.box((1.223,BACK,3.581),(.158,.198,.355),'Rim',.009)
  b.box((1.223,.142,3.476),(.074,.218,.113),'Paint',.013)
  b.pin((1.222,-.082,3.475),.025,.238,'Iron',12)
  b.pin((1.222,-.14,3.475),.048,.058,'Oxide',12)
  b.stud((1.282,BACK-.078,3.621),.018,'Gold')
def guides(b):
 with b.part('Runners',note='Fixed brass rails keep a loaded carrier square.'):
  for s in SIDES:
   x=s*GUIDE
   b.cyl((x,GY,1.686),.018,2.806,'Matte',9,smooth=True)
   for z in (.307,3.068):
    b.box((s*.745,GY+.046,z),(.22,.145,.045),'Rim',.006)
    b.box((s*.806,BACK-.107,z),(.076,.066,.127),'Patina',.007)
    b.cyl((x,GY,z),.043,.064,'Oxide',10)
    b.stud((s*.808,GY-.03,z),.016,'Brass')
  # Counterweight track and low stop, seated in the right plinth.
  t=1.305
  b.box((1.128,.212,.138),(.511,.138,.101),'Timber',.009)
  b.box((1.304,.134,.136),(.168,.546,.128),'Iron',.014)
  b.cyl((WX,0,.214),.102,.053,'Old',12,b=.007)
  b.box((1.293,.241,3.434),(.124,.133,.131),'Oak',.009)
  b.cyl((t,.222,1.789),.018,3.294,'Iron',10,smooth=True)
  for z in (.213,3.362):b.cyl((t,.222,z),.036,.06,'Brass',10)
  for z in (1.316,):
   b.box((POST,.153,z),(.12,.062,.15),'Rim',.009)
   b.rod((POST,.152,z),(POST,PULL_Y+.042,z),.044,.038,'Patina',bevel=.004)
   b.rod((POST,.182,z+.385),(POST,PULL_Y+.145,z),.029,.023,'Rim',bevel=.003)
   b.box((POST,.167,z+.368),(.078,.044,.116),'Patina',.006)
   b.stud((POST,.143,z+.379),.014,'Brass')
   b.bar((POST,PULL_Y+.073,z),(POST,PULL_Y+.12,z),.026,'Gold',9)
   b.ring((POST,PULL_Y,z),.052,.009,'Matte',12,6)
   for k in SIDES:b.stud((POST,.121,z+.05*k),.012,'Brass')
def ladder_rest(b):
 with b.part('WallBracket',note='Short pegged arm. Its fixed roller is the origin of both ladder versions.'):
  x,y,z=LADDER
  b.rod((-POST,BACK,1.807),(-1.517,BACK,2.296),.102,.103,'Oak',bevel=.008)
  b.box((-1.297,BACK,2.412),(.877,.275,.085),'Sea',.013)
  b.box((-1.309,BACK+.041,2.47),(.864,.346,.052),'Grain',.009)
  b.box((-1.302,BACK-.143,2.417),(.803,.019,.037),'Rim')
  for s in SIDES:
   a=x+s*.323
   b.box((a,.118,z-.032),(.056,.428,.135),'Paint',.011)
   b.stud((a,-.092,z-.055),.014)
   b.pin((a,.173,z-.082),.024,.152,'Brass',8)
  with b.at(LADDER,rot=pi/2):
   b.pin(Z,.033,.732,'Timber',12)
   for s in SIDES:
    b.pin((0.,s*.358,0.),.05,.026,'Brass',12,bevel=.004)
    b.pin((0.,s*.374,0.),.029,.014,'Gold',9)
  for x1,z1 in [(-POST,1.847),(-1.474,2.293)]:
   b.stud((x1,BACK-(.072 if x1<-1 else .096),z1),.026,'Oxide')
def build_frame(b):
 timber(b);guides(b);ladder_rest(b)
 b.add('LoftEdge',(0.,.630,FLOOR+RISE),note='Suggested lip of a separate loft at the default stop. Extend the floor away from the lift.')
 b.add('ShelfEdge',(LADDER[0],.481,FLOOR+RISE),note='Rear edge of the fixed ladder shelf. Butt the left return of the loft here.')
