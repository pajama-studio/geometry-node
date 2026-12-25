"""The village green. Town fixtures, a concert pavilion, fountain and planted walks."""
from neighbours import *
PALETTE.update(ParkGreen='335F58',ParkPine='224645',Harp='E7B567',ParkBench='BA6937',Ornament='EEE1AE',
    FountainBronze='427367',FountainDark='254E50',LakePearl='94BCBA',Foamy='BFDBCB',LakeMist='C5DED8')
def octagon(r,n=8):
    return [(r*cos((i+.5)*TAU/n),r*sin((i+.5)*TAU/n)) for i in range(n)]
def octskin(b,m,levels,n=8):
    b.loft(m,[[(x,y,z) for x,y in octagon(r,n)] for z,r in levels])
@common('Concert-Pavilion','Structure','Open octagonal bandstand with four stairways. Stage height 0.456 m. Separate copper roof and hanging lamps.',(9,9),
        ((4.51,4.52,3.044,176),))
def pavilion(b):
    with b.at(4.5,4.5,0):
        with b.section('Stage'):
            octskin(b,'DeepStone',[(0,3.933),(.113,3.942),(.217,3.846),(.363,3.841)])
            octskin(b,'Portland',[(.321,3.841),(.361,3.948),(.423,3.946)])
            octskin(b,'Maple',[(.414,3.878),(.445,3.867)])
            for q in range(8):
                with b.at(az=q*pi/4):
                    for j in range(5):
                        yc=3.2935-.556*j;t=.276
                        b.slab('Larch' if (q+j)%2 else 'Clinker',[(-.411*(yc-t),-yc+t),(.411*(yc-t),-yc+t),
                            (.411*(yc+t),-yc-t),(-.411*(yc+t),-yc-t)],.44,.456)
                    if q%2==0:
                        for j,(f,t,h) in enumerate([(-4.436,-4.146,.152),(-4.146,-3.861,.304),(-3.861,-3.574,.456)]):
                            b.block('BathStone',-1.236,1.236,f,t,.0,h,-.009)
                    else:
                        b.box('GazeboGreen',0,-3.561,.34,2.617,.129,.23,.013)
                        for j in range(8):
                            b.oval('Harp',.342*(j-3.5),-3.625,.337,.049,.016,.058,8,5)
            octskin(b,'Cedar',[(.438,.851),(.455,.852)])
        with b.section('Rails'):
            for j,(x,y) in enumerate(octagon(3.673)):
                b.turn('ParkGreen',x,y,[(.421,.154),(.556,.152),(.604,.117),(1.473,.109),(1.541,.131),
                        (1.593,.096),(3.438,.081),(3.486,.141),(3.561,.136),(3.628,.177),(4.002,.177)],12)
                for z,r in ((.605,.12),(1.46,.116),(1.595,.093),(3.467,.113),(3.571,.149)):
                    b.band('Harp',x,y,z,r,.018,12,5)
            for i in range(8):
                with b.at(az=i*pi/4):
                    y=-3.393
                    b.box('GazeboGreen',0,y,3.895,2.891,.179,.261,.011)
                    b.box('Harp',0,y-.091,3.886,2.914,.031,.067)
                    arch(b,'Harp',0,3.151,1.385,.633,.061,y-.036,.072)
                    for j in range(-4,5):
                        u=.281*j
                        zz=3.151+.587*sqrt(1-(u/1.385)**2)
                        b.rod('ParkGreen',(u,y,zz-.019),(u,y,3.814),.026)
                        b.oval('Buttermilk',u,y,zz+.063,.049,.039,.058)
                    for s in (-1,1):b.beam('ParkGreen',(s*1.376,y,3.065),(s*.841,y,3.803),.081,.093)
                    if i%2==1:
                        b.box('ParkGreen',0,y,1.378,2.791,.127,.094,.014)
                        b.box('Harp',0,y,1.427,2.792,.129,.024,.009)
                        b.box('ParkGreen',0,y,.625,2.793,.081,.079,.004)
                        for j in range(13):
                            u=.198*(j-6)
                            b.turn('ParkGreen',u,y,[(.63,.027),(.751,.029),(.899,.019),(1.12,.026),(1.209,.034),(1.347,.032)],7)
                            if j%2==0:b.oval('Harp',u,y,1.182,.044,.044,.055,8,5)
                    else:
                        for s in (-1,1):
                            b.turn('ParkGreen',s*1.16,-4.284,[(.136,.071),(.313,.076),(.842,.049),(1.165,.064)],9)
                            b.oval('Harp',s*1.16,-4.284,1.198,.084,.084,.093)
                            b.rod('ParkGreen',(s*1.16,-4.284,1.099),(s*1.383,y,1.396),.043)
        with b.section('Roof'):
            octskin(b,'Ornament',[(3.974,4.081),(4.128,4.116)])
            octskin(b,'ParkPine',[(4.108,4.256),(4.221,4.268)])
            profile=[(4.186,4.241),(4.311,3.704),(4.643,2.778),(5.261,1.384),(5.709,.683)]
            octskin(b,'RainGreen',profile)
            for i in range(8):
                az=(i+.5)*pi/4
                with b.at(az=az):
                    b.pipe('GazeboGreen',[(r,0,z+.019) for z,r in profile],.046,7)
                    b.oval('Gold',4.211,0,4.231,.092,.092,.113)
                    for u in (1/3,2/3):
                        b.pipe('CopperRoof',[(r*(1-u+u*.707106),r*u*.707106,z+.016) for z,r in profile],.023,6)
            octskin(b,'GazeboGreen',[(5.677,.773),(5.834,.781)])
            for x,y in octagon(.647):
                b.rod('Harp',(x,y,5.798),(x,y,6.317),.062,8)
            octskin(b,'BandRed',[(6.287,.877),(6.381,.877),(6.863,.257),(6.981,.084)])
            spire(b,0,0,6.972)
            b.rod('Harp',(0,0,7.076),(0,0,7.844),.041)
            b.profile('BandRed',[(0,7.332),(0,7.825),(1.071,7.578),(.633,7.559),(.867,7.341)],-.028,.028)
        with b.section('Ceiling lights'):
            hanging(b,0,0,4.021,.692)
            for x,y in ring(4):hanging(b,2.987*x,2.987*y,4.016,.694)

@common('Shell-Fountain','Structure','Octagonal basin, eight fixed water arcs, carved upper bowl and scallop finial.',(6,6))
def shell_fountain(b):
    with b.at(3,3,0):
        octskin(b,'Portland',[(0,2.714),(.091,2.774),(.17,2.713),(.216,2.459)])
        octskin(b,'BathStone',[(.195,2.576),(.341,2.442),(.523,2.469),(.601,2.557),(.719,2.552),(.745,2.252),(.327,2.177)])
        octskin(b,'NightLake',[(.29,2.251),(.402,2.242)])
        octskin(b,'PoolWater',[(.396,2.182),(.559,2.224)])
        b.turn('FountainDark',0,0,[(.267,.841),(.637,.826),(.754,.586),(.868,.437),(1.41,.326),(1.622,.581)],15)
        b.turn('FountainBronze',0,0,[(1.328,.347),(1.491,.616),(1.661,1.043),(1.773,1.189),(1.838,1.177),(1.864,1.069),(1.691,.409)],24,True)
        b.turn('PoolWater',0,0,[(1.647,.408),(1.838,1.091)],24)
        for j in range(8):
            with b.at(az=j*pi/4):
                b.oval('FountainBronze',.434,0,1.123,.145,.154,.234,9,6)
                b.oval('Harp',.557,0,1.117,.048,.087,.068)
                traj=[(.593+t*1.214,0,1.118+.729*t-1.296*t*t) for t in [i/10 for i in range(11)]]
                b.pipe('LakePearl',traj,[.033+.013*t/10 for t in range(11)],8)
                b.pipe('LakeMist',[(x,y-.024,z+.018) for x,y,z in traj],.009,5)
                b.band('Foamy',1.796,0,.561,.141,.012,16,5)
                b.oval('Foamy',1.799,0,.568,.116,.099,.049)
                b.oval('Foamy',1.847,.066,.604,.042,.035,.086)
                b.oval('FountainBronze',0,-2.269,.47,.194,.057,.102)
        b.turn('FountainDark',0,0,[(1.668,.397),(1.881,.314),(2.219,.166),(2.398,.257),(2.553,.283)],12)
        b.oval('Harp',0,0,2.603,.181,.179,.131)
        for a in range(-4,5):
            with b.at(0,0,2.591,ry=a*.267):
                b.oval('FountainBronze',0,0,.364,.136,.135,.421,9,6)
                b.oval('Harp',0,-.109,.376,.029,.038,.283,9,5)
@common('Garden-Arcade','Structure','Through arch on four posts with a lattice of cross rails and flowering vines. Repeat along Y.',(3,3))
def garden_arcade(b):
    for x in (.291,2.709):
        for y in (.243,2.757):
            b.box('ParkPine',x,y,1.332,.172,.181,2.664,.012)
            b.box('BathStone',x,y,.172,.334,.314,.344,.022)
            b.box('Harp',x,y,.381,.224,.225,.074,.007)
            b.box('Harp',x,y,2.41,.217,.22,.144,.01)
        b.box('ParkGreen',x,1.5,2.598,.177,2.982,.216,.013)
        b.box('GazeboGreen',x,1.5,1.829,.072,2.527,.081,.006)
        for i in range(5):
            y=.196+i*.607
            b.pipe('GardenFern',[(x,y,1.806),(x+.046*cos(i),y+.123,2.613),(x+.153,y+.07,2.946)],.029)
            for j in range(5):
                z=2.964-.211*j
                q=x+.103*sin(j*1.734+i*2.43)
                b.oval('PottedMoss' if j%2 else 'Moss',q,y+.063,z,.139,.194,.168,8,5)
                if (i+j)%3:
                    b.oval('Honeysuckle',q-.054,y-.032,z+.029,.107,.125,.101,9,5)
    for y in (.244,2.759):arch(b,'SpruceDoor',1.5,2.134,1.241,.533,.106,y-.061,.122)
    for j in range(7):
        b.box('Larch',1.5,.202+j*.428,2.747,2.964,.156,.189,.011)
    for x in (.696,1.463,2.231):b.box('Polish',x,1.5,2.873,.071,2.95,.089,.004)

def rail_pierson(b,x):
    b.box('Portland',x,0,.101,.334,.383,.202,.011)
    b.box('BathStone',x,0,.67,.281,.29,1.041,.006)
    b.box('Cornice',x,0,1.183,.322,.331,.13,.013)
    b.box('ParkPine',x,0,1.27,.309,.306,.065,.011)
    b.oval('Harp',x,0,1.359,.079,.08,.09)
@common('Garden-Fence-3m','Street','Three-metre iron fence. Start at the left foot and extend along X.')
def green_fence(b):
    for x in (.167,2.833):rail_pierson(b,x)
    b.box('Portland',1.5,0,.061,2.613,.227,.122,.008)
    for u in (.249,.883):b.box('ParkPine',1.5,0,u,2.531,.074,.067,.006)
    for j in range(12):
        x=.421+.196*j
        b.turn('ParkGreen',x,0,[(.221,.021),(1.021,.023),(1.095,.043),(1.171,.006)],7)
        b.oval('Gold',x,0,.924,.031,.031,.057,8,5)
@common('Garden-Gate-3m','Street','Open gateway with two leaves fixed at 90 degrees. The sideposts match the park fence.')
def green_gate(b):
    b.box('BathStone',1.5,0,.019,2.707,.297,.038,-.008)
    for s in (-1,1):
        x=1.5+s*1.333
        rail_pierson(b,x)
        for z in (.249,.883):b.rod('Brass',(x,0,z),(x-.254*s,0,z),.041)
        u=x-.223*s
        for z in (.249,.883):b.box('ParkPine',u,.544,z,.064,1.158,.061,.006)
        for i in range(7):
            y=i*.186
            h=1.188-.108*sin(i*pi/6)
            b.turn('ParkGreen',u,y,[(.158,.023),(h-.104,.024),(h-.062,.046),(h,.009)],7)
            b.oval('Gold',u,y,.907,.031,.031,.048,8,5)
        b.beam('ParkGreen',(u,.015,.265),(u,1.082,.883),.039,.041)
@common('Seat-Wall-3m','Street','Low red brick garden wall with a broad stone seat, 3 m between ends.')
def seatwall(b):
    b.box('Mortar',1.5,0,.221,3,.419,.442,.011)
    for j in range(3):
        for i in range(8):
            left=max(0,i*.431-j%2*.216);right=min(3,(i+1)*.431-j%2*.216)
            if left+.02<right:
                b.block(('Russet','KilnBrick','ClayTile')[(i+j*2)%3],left+.003,right-.003,-.224,.224,j*.141+.006,(j+1)*.141,.004)
    for i in range(5):b.box('BathStone',.303+.598*i,0,.467,.593,.534,.103,-.011)
@common('Bunting-6m','Street','Six metres of two-colour bunting, with the lowest point above 2.6 m.')
def flag_string(b):
    for x in (.209,5.791):
        b.turn('ParkPine',x,0,[(0,.209),(.095,.199),(.139,.104),(.727,.083),(.808,.049),(3.661,.049)],10)
        b.oval('Harp',x,0,3.685,.083,.086,.094)
    def p(t):return (.209+t*5.582,0,3.552-1.812*t*(1-t))
    b.pipe('Loop',[p(i/40) for i in range(41)],.018,7)
    for i in range(14):
        x,y,z=p((i+.129)/14);u,_,v=p((i+.866)/14)
        b.profile('Honeysuckle' if i%2 else 'Buttermilk',[(x,z),(u,v),(.5*(x+u)+.067,(v+z)*.5-.431)],-.012,.012)
@common('Promenade-Lamp','Lighting','Fluted street lantern on a cast base. The Blender scene includes a warm practical light.',lights=((0,0,3.351,12.6),))
def promenade(b):
    b.turn('ParkPine',0,0,[(0,.206),(.064,.221),(.141,.169),(.227,.149),(.921,.126),(1.141,.075),
           (2.852,.057),(2.907,.117),(3.029,.124),(3.112,.252)],13)
    for x,y in ring(8):
        b.rod('ParkGreen',(.142*x,.142*y,.284),(.112*x,.112*y,.88),.022,6)
    for z,r in ((.222,.147),(.941,.124),(1.141,.077),(2.919,.121)):b.band('Harp',0,0,z,r,.021,14,6)
    b.turn('Lemon',0,0,[(3.077,.199),(3.182,.204),(3.583,.286)],8)
    for x,y in ring(8):b.rod('ParkPine',(.19*x,.19*y,3.092),(.29*x,.29*y,3.584),.023,6)
    b.turn('ParkGreen',0,0,[(3.563,.318),(3.621,.332),(3.743,.191),(3.807,.09),(3.878,.058)],8)
    b.oval('Brass',0,0,3.911,.057,.056,.079)
@common('Drinking-Trough','Street','Narrow stone trough with a brass tap, water inset and drain grille.')
def trough(b):
    b.box('DeepStone',0,0,.102,1.903,.866,.204,.073)
    b.box('Portland',0,0,.351,1.801,.791,.434,.092)
    b.box('LakeSide',0,0,.579,1.686,.651,.033,.111)
    b.box('PoolWater',0,0,.607,1.694,.669,.039,.087)
    for s in (-1,1):
        b.box('BathStone',s*.859,0,.596,.127,.862,.178,.029)
        b.box('BathStone',0,s*.364,.596,1.661,.134,.178,.019)
    b.turn('ParkGreen',-.825,0,[(.604,.141),(.876,.13),(.921,.07),(1.466,.067),(1.557,.118),(1.621,.097)],10)
    b.pipe('Brass',[(-.854,0,1.427),(-.532,0,1.427),(-.483,0,1.351),(-.483,0,1.239)],.031,8)
    b.rod('Brass',(-.676,0,1.421),(-.676,0,1.516),.021)
    b.rod('Tarnish',(-.694,-.129,1.527),(-.694,.129,1.527),.024)
    for i in range(5):b.rod('Iron',(.361+i*.094,-.314,.684),(.361+i*.094,.314,.684),.016)
@common('Promenade-Seat','Furniture','Wide slatted park seat with two fluted iron end frames and a dedication plate.')
def park_seat(b):
    bench_seat(b,2.352,'ParkBench','ParkGreen',True)
    for x in (-1.001,1.001):
        with b.at(x,.03,.589,pi/2):hand_wheel(b,0,0,0,.147,'ParkPine',5,.017)
    with b.at(0,.214,.784,rx=-.2):
        b.box('Brass',0,0,0,.42,.031,.108,.008)
        b.box('ParkPine',0,-.016,.006,.288,.009,.012)
@common('Park-Bin','Street','Slatted park bin with a curved rain hood and dark inner liner.')
def park_bin(b):
    b.turn('ParkPine',0,0,[(0,.236),(.066,.236),(.098,.187),(.843,.234),(.896,.258),(.899,.203),(.687,.197)],14)
    for x,y in ring(12):
        b.rod('ParkGreen',(.194*x,.194*y,.086),(.23*x,.23*y,.833),.032,7)
    b.band('Harp',0,0,.812,.246,.014)
    arch(b,'ParkGreen',0,.881,.269,.278,.049,-.167,.334,14)
@common('Town-Notices','Street','Glazed noticeboard with pinned broadsheets, brass catches and a pitched hood.')
def notices(b):
    for u in (-.821,.821):
        b.box('ParkPine',u,0,1.214,.116,.149,2.428,.009)
        b.box('BathStone',u,0,.161,.226,.249,.322,.017)
        b.box('Harp',u,0,.398,.151,.162,.081,.009)
    frame_board(b,0,0,1.548,1.655,1.323,'ParkGreen','LodgeWall',.104)
    for j,(x,z,t) in enumerate(((-.488,1.614,-.06),(-.026,1.323,.071),(.46,1.482,.185),(.02,1.86,-.149))):
        with b.at(x,-.049,z,ry=t):
            b.box(('Bone','Buttermilk','Cream','Cornice')[j],0,0,0,.401,.021,.481,.009)
            b.box('Honeysuckle' if j%2 else 'LakeShade',0,-.012,.066,.34,.009,.211)
            for i in range(3):b.box('NightWood',-.029,-.012,-.086-.046*i,.27-.021*i,.006,.012)
            b.oval('Brass',0,-.02,.193,.014,.016,.017)
    b.box('Pane',0,-.088,1.549,1.593,.023,1.297)
    for s in (-1,1):
        b.box('Brass',s*.775,-.081,1.657,.054,.061,.179,.009)
        with b.at(0,s*.174,2.374,rx=-.327*s):b.box('ParkPine',0,0,0,2.126,.427,.091,.013)
    b.rod('Harp',(-1.066,0,2.474),(1.066,0,2.474),.041)
@common('Fingerpost','Street','Arrow signs pointing to the lake, station and park, with raised lettering.')
def signs(b):
    b.turn('ParkPine',0,0,[(0,.184),(.074,.186),(.197,.085),(.907,.081),(1.021,.052),(3.187,.053),(3.266,.084)],10)
    b.oval('Harp',0,0,3.291,.098,.096,.096)
    for j,(label,s,z) in enumerate((('LAKE',1,2.237),('PARK',-1,2.61),('STATION',1,2.961))):
        with b.at(az=.249*j-.227):
            b.profile('ParkGreen' if j!=1 else 'BandRed',[(-.114*s,z-.144),(1.151*s,z-.144),
               (1.338*s,z),(1.151*s,z+.144),(-.114*s,z+.144)],-.088,-.031)
            letters(b,label,s*.588,-.088,z,.165,'Buttermilk')
            b.oval('Gold',0,-.092,z,.027,.011,.028)
@common('Dovecote','Street','Two rings of nesting holes and perches beneath a flared copper roof.')
def dovecote(b):
    b.turn('Polish',0,0,[(0,.223),(.103,.199),(.316,.083),(1.899,.081),(2.042,.312),(2.161,.5)],12)
    b.turn('GabledCream',0,0,[(2.132,.426),(3.132,.428)],8)
    for j in range(8):
        with b.at(az=(j+.5)*pi/4):
            for h in (2.307,2.779):
                b.oval('NightWood',0,-.394,h+.127,.082,.014,.109)
                b.rod('Cedar',(0,-.329,h),(0,-.566,h),.024)
    b.turn('SpruceDoor',0,0,[(3.076,.559),(3.168,.556),(3.491,.271),(3.846,.039)],8)
    spire(b,0,0,3.788)

PALETTE.update(Lawn='A0AF68',LawnTip='AEB978',GreenSward='91A565',ParkSoil='6F553E',
    LindenGold='A8AE49',LindenShade='64782F',LindenTip='C5BD60',LindenLeaf='81993F',BirchBark='ECE0B9',
    OrchardLeaf='4E783C',OrchardTip='7E9A43',BlueSpruce='326555',SpruceLight='4A846E',
    TulipRed='D45336',HedgeLeaf='71934A',HedgeShade='477744',WillowLight='9AAD67',WillowShade='65884D')
def lawn(b,exits=()):
    b.block('Bed',.001,2.999,.001,2.999,-.345,-.123)
    b.block('Lawn',0,3,0,3,-.131,-.007 if exits else 0)
    if exits:
        b.block('Paving',.789,2.211,.789,2.211,-.028,-.001)
        for i in range(3):
            for j in range(3):b.box('Path' if (i+j)%2 else 'Paving',1.025+i*.475,1.025+j*.475,-.009,.468,.468,.018,.006)
        for a in exits:
            with b.at(1.5,1.5,0,a*pi/2):
                b.block('Flag',-.714,.714,-1.498,-.712,-.029,-.003)
                for i in range(3):
                    for j in range(2):b.box('Paving' if (i+j)%2 else 'Path',.475*(i-1),-1.303+.393*j,-.013,.469,.386,.026,.009)
    for i in range(4):
        with b.at(1.5,1.5,0,i*pi/2):
            for j in range(3):
                b.oval(('LawnTip','GreenSward','LawnTip')[(i+j)%3],.897+.189*j,.929+.281*((i*2+j)%3)*.637,-.011 if exits else -.0044,.073+.021*j,.046,.005,7,4)
@floor_tile
@common('Meadow-3x3','Ground','Level grass tile with softly mottled corners. Paving height at Z = 0.',(3,3))
def meadow(b):lawn(b)
@floor_tile
@common('Stroll-3x3','Ground','Straight garden walk along Y, with two grass verges.',(3,3))
def walk_g(b):lawn(b,(0,2))
@floor_tile
@common('Bend-3x3','Ground','Garden path turning from south to east.',(3,3))
def turn_g(b):lawn(b,(0,1))
@floor_tile
@common('Paths-3x3','Ground','Crossroads for four garden paths. Each path is 1.428 m wide.',(3,3))
def cross_g(b):lawn(b,(0,1,2,3))

def mound(b,r):
    b.turn('ParkSoil',0,0,[(0,r),(.042,r*.948),(.099,r*.698),(.178,r*.337)],17)
    for i,(u,v) in enumerate(ring(7)):
        b.oval('GardenFern' if i%2 else 'GreenSward',r*u*.631,.634*r*v,.074,r*.345,r*.29,.081,8,5)
def bough(b,x,y,z,r,shades,seed=1):
    # Bounded, branching masses. Small differentiated leaflets catch the edge light.
    b.oval(shades[0],x,y,z,r*.88,r*.854,r*.89,10,6,False)
    for i in range(6):
        a=seed*1.711+2.399*i;dx=cos(a);dy=sin(a)
        s=.531+.067*sin(i*5.238+seed)
        h=z+r*(.383*sin(i*1.54+seed)+.131)
        u=x+.548*r*dx;v=y+.548*r*dy
        b.oval(shades[1 if h>z else 0],u,v,h,r*s,r*(s+.012),r*(s+.059),9,5,False)
        if i%2:
            b.oval(shades[-1],u+.322*r*dx,v+.332*r*dy,h+r*.332,r*.265,r*.293,r*.277,8,5,False)
@common('Linden','Plants','A full street linden with a forked trunk and warm summer crown.')
def linden(b):
    mound(b,.809)
    b.pipe('VillageBark',[(0,0,.012),(.061,.021,.417),(.119,.11,2.006),(-.092,.05,3.517),(-.252,-.144,5.303)],
            [.348,.217,.164,.121,.067],11)
    for j in range(6):
        a=j*2.396;x=1.199*cos(a);y=1.173*sin(a)
        z=3.361+j*.412
        b.pipe('VillageBark',[(.046,.064,1.79+.323*j),(.711*x,.484*y,z-.799),(x,y,z)],[.127,.086,.049],8)
        bough(b,x,y,z,1.107+.128*cos(j*2.21),('LindenShade','LindenLeaf','LindenGold'),j)
    bough(b,-.029,-.146,5.857,1.241,('LindenLeaf','LindenGold','LindenTip'),5)
@common('Silver-Birch','Plants','Twin white stems with scarred bark and a loose upper crown.')
def birch(b):
    mound(b,.737)
    for s in (-1,1):
        h=5.19+.57*s
        b.pipe('BirchBark',[(0,0,0),(.211*s,.071,.831),(.441*s,.149*s,2.974),(.501*s,-.081,h)],[.207,.122,.098,.043],10)
        for j in range(6):
            z=1.106+j*.311
            u=(z-.831)/2.143
            b.oval('VillageBark',s*(.211+.23*u),.071+(.149*s-.071)*u-.101,z,.093,.035,.024,7,4)
        for j in range(4):
            u=s*(.939+.266*cos(j*2.17));v=.872*sin(j*2.764+.633*s);z=h-1.494+.621*j
            b.pipe('BirchBark',[(s*.421,0,z-1.426),(s*.63,.018,z-.527),(u,v,z)],[.081,.056,.031],7)
            bough(b,u,v,z,.749,('Moss','HedgeLeaf','FreshTip'),j+3*s)
    bough(b,.173,.114,6.124,.923,('LindenLeaf','LightFern','Sunlit'),3)
@common('Waterside-Willow','Plants','Leaning willow with drooping leaves for a pond or mill bank.')
def weeper(b):
    mound(b,.971)
    b.pipe('Bark',[(0,0,0),(.201,.091,.573),(.434,.072,1.244),(.098,.271,2.728),(-.313,.03,3.634)],[.333,.316,.217,.169,.079],11)
    for j in range(7):
        a=j*TAU/7;x=1.43*cos(a);y=1.527*sin(a)
        h=3.437+.413*sin(j*4.21)
        b.pipe('Bark',[(.191,.211,2.249),(.73*x,.631*y,h-.216),(x,y,h)],[.151,.096,.058])
        b.oval('WillowShade',x*.841,y*.793,h,.957,.984,.841,10,6,False)
        for k in range(8):
            t=a+.111*(k-3.5);rad=1.756+.292*cos(k*2.41+.478*j)
            z1=1.527+.754*sin(j*3.29+k*2.28)
            q=.076*sin(k*1.584+j)
            p=[(x*.881,y*.96,h+.342),(cos(t)*rad,sin(t)*rad,h+.113),
               (cos(t+q)*rad*1.114,sin(t+q)*rad*1.114,(z1+h)*.56),(cos(t+q*.72)*rad, sin(t+q*.72)*rad,z1)]
            b.pipe('WillowLight' if (j+k)%3 else 'WillowShade',p,[.17,.193,.111,.018],7)
            for l in range(2):
                u=t+(-.041 if l else .062)
                start=Vector(p[1]).lerp(Vector(p[2]),.488+.395*l)
                end=Vector((cos(u)*rad*1.13,sin(u)*rad*1.13,z1+.19-.544*l))
                b.pipe(('GreenSward','WillowLight','WillowShade')[(k+l)%3],[start,start.lerp(end,.407)+Vector((.089*cos(u),.084*sin(u),0)),end],[.078,.105,.007],6)
    bough(b,-.239,.098,4.038,1.411,('WillowShade','WillowLight','GreenSward'),6)
@common('Pear-Tree','Plants','Low trained fruit tree with a heavy side branch and twelve ripe pears.')
def pyrus(b):
    mound(b,.601)
    b.pipe('Walnut',[(0,0,0),(.076,-.096,.621),(.002,.076,1.151),(-.033,-.021,2.683)],[.207,.137,.116,.054])
    for j,(dx,dy) in enumerate(ring(5)):
        x=.751*dx;y=.689*dy;z=1.744+.361*sin(j*1.921)+.137*j
        b.pipe('Walnut',[(0,0,1.071),(.723*x,.621*y,z-.452),(x,y,z)],[.079,.05,.029])
        bough(b,x,y,z,.646,('OrchardLeaf','OrchardTip','FreshTip'),j)
        for k in range(2+(j in (0,3))):
            u=x+.58*dx+(.21-.313*k)*dy;v=y+.56*dy-(.21-.313*k)*dx
            b.rod('Walnut',(x,y,z),(u,v,z-.244),.017,6)
            with b.at(u,v,z-.448):
                b.turn('PearSun' if (j+k)%2 else 'Pear',0,0,[(0,.021),(.061,.092),(.124,.082),(.175,.047),(.218,.022)],9,True)
    bough(b,0,.014,2.938,.883,('OrchardLeaf','OrchardTip','FreshTip'),6)
@common('Blue-Spruce','Plants','Slim evergreen with scalloped tiers and tapered hanging branchlets.')
def spruce(b):
    mound(b,.576)
    b.turn('Bark',0,0,[(.014,.184),(.275,.159),(3.974,.069)],9)
    for j in range(5):
        z=1.067+j*.657;r=1.24-.155*j
        pts=[]
        for h,m in [(0,.781),(.104,1.),(.437,.659),(1.23 if j<4 else 1.377,.036)]:
            pts.append([(r*m*cos((i+j*.83)*pi/10),r*m*sin((i+j*.83)*pi/10),z+h-.211*(i%2)*m) for i in range(20)])
        b.loft('BlueSpruce' if j<3 else 'SpruceLight',pts)
        for i in range(6):
            with b.at(az=(2*i+j*.71)*.513):
                b.pipe('SpruceLight' if i%2 else 'BlueSpruce',[(.214,0,z+.711),(r*.61,0,z+.396),(r,0,z-.107)],
                  [.161*r,.174*r,.016*r],6)
@common('Perennial-Border','Plants','Curving bed of tulips and cream flowers in a low timber surround.')
def border(b):
    b.box('Larch',0,0,.124,2.688,.738,.248,.097)
    b.box('Soil',0,0,.246,2.603,.671,.035,.118)
    for i in range(15):
        x=(i-7)*.168;y=.159*(1 if i%2 else -1)
        h=.639+.17*sin(i*2.283)+.038*(i%3)
        b.oval('HedgeShade',x,y,.318,.173,.18,.154,8,5)
        if i%3:
            b.rod('HedgeLeaf',(x,y,.239),(x,y,h),.014,6)
            b.turn('TulipRed' if i%4 else 'Lemon',x,y,[(h-.072,.036),(h+.014,.113),(h+.114,.093),(h+.096,.046)],9)
            blade(b,'OrchardLeaf',(x,y,.271),(x-.108,y+.047,h-.008),.053)
        else:bloom(b,(x,y,.306),(x+.022,y-.021,h),'Daisy',.096)
@common('Clipped-Hedge-3m','Plants','Three metres of clipped privet with a shallow raised soil bed. Origin at left end.')
def hedge_g(b):
    b.box('ParkSoil',1.5,0,.095,3,.577,.19,.018)
    b.box('HedgeShade',1.5,0,.616,2.979,.687,1.057,-.132)
    for j in range(8):
        x=.239+j*.36
        b.box('ParkGreen' if j%3==0 else 'HedgeShade',x,0,.614,.458,.704,.918,-.089)
        b.box('HedgeLeaf',x,0,1.098,.452,.666,.244+.035*sin(j*2.5),-.054)
        for s in (-1,1):
            b.oval('HedgeLeaf',x+.068,s*.333,.93+.071*cos(j+s),.083,.057,.137,9,5)
@common('Boxwood-Trio','Plants','A low stone container planted with three rounded box shrubs of varied heights.')
def box_trio(b):
    b.box('Portland',0,0,.162,1.836,.661,.324,.057)
    b.box('Cornice',0,0,.316,1.904,.729,.088,.043)
    b.box('Soil',0,0,.361,1.793,.644,.037,.052)
    for j,x in enumerate((-.598,.073,.596)):
        h=(.827,1.014,.698)[j]
        b.rod('Bark',(x,0,.339),(x,0,h),.047)
        bough(b,x,0,h,(.327,.378,.296)[j],('HedgeShade','HedgeLeaf','FreshTip'),j)
