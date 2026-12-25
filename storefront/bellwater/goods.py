"""Portable station stores, office furniture and yard fixtures."""
from actors import *
from ground import *
PALETTE.update(
    Rail='2D5854', Enamel='27746C',BottleGreen='164E4C',
    Copper='BE7546', Patina='548577', Verdigris='81A088', Rafter='75412D',
    Limestone='DFCBA6', Putty='E7CFAD', Plaster='F2DEB7', Calcite='E8DABB', 
    Terracotta='AB4934', ApricotTile='DF9161', Brick='AF533A', RedBrick='C06547',
    Buff='BF7851', Paprika='944134', ClayTile='C16847', Granite='9D9181', 
    CopperRoof='34665F', Shingle='67838B', Slate='48636E', Ridge='324D5C', 
    Sash='FEF2D3', Tile='EFCDA0',
    Hearth='574130', Cork='C08150', Wine='83322E', Velvet='5A2A27',
    Tide='1E635A', Mat='354D4A', Cove='32776D',Cedar='CD7B47', PaleWood='D59C66',
    Chamfer='DC955A', Smudge='86512F', Rub='E4BA83', Saw='F5DDA6', Lacquer='396977',
    CADRed='AD3624', Chart='EAD29B',Land='82A384',LakeBlue='80AAB1',
    EdgeBlack='252F32', RivetRed='A33523', River='46717F',
    Sidewall='AE7049', BirchPly='C6874D', Ochre='C88137', BarkCut='BD7441',
    Fire='B23C29', ClaySeal='855135',Twine='C4945D',
    PaintBlue='4286A1',PaintGold='FAC553',PaintRust='D45336', PaintLeaf='489573',
    Flower='DA553F',Bud='F2BA43', Foliage='889742', StemGreen='557140', 
    LeafDark='3E603D', Cat='C77637',CatChest='FFE5AB',CatStripe='844223',
    SteelBlue='476272',StoneBlue='62848A',Lichen='9AA189',Survey='DB9D42',
    ClothBlue='3C6D86',Cornsilk='F2CE84',Endgrain='AF6B3B',
    Panel='264949',Port='285E59',BellRed='C3432D', Track='A45E43', PaintWhite='FBECCE',
    Grass='74834B', DarkGrass='536537',Rain='50706D',Cement='B09D81',CanvasTan='D9B780')
PALETTE.update(
    Oatstone='E2D2A9', Gilt='E1AF52',Wash='F5E6C2', PuttyPink='DC9876',
    LightBrick='CF7851', BrownBrick='994127',AshBrick='B45532',Chimney='7F3D2B',
    ShadowLine='4E3629',BlueTile='497784', DryWood='A55D37', Alder='CC8854',
    OatSash='F9E7BB', ClockFace='F4E4C5', Cane='C88B4E',SageTile='93A587',
    RoomFloor='BF9D75', OldOak='99633F',Pearl='FFF2D5', Leatherleaf='596F54',
    PaintBoard='98B5A6', TimberRed='AC5036', BayGreen='275850', SoftSlate='536C7A',
    DeepSlate='374C54',GlassEdge='689F9F',ClayRed='C86145',RidgeRed='914334',
    SnowWhite='FFF4D7',BirchWall='EAC188',Ceramic='507A7A', PumpBlue='375E71',
    Garage='335B50',Lemon='F7CB6B',Order='B44937', Porcelain='F0E4C5',
    Tea='A35336', MintCup='669A92', Marsh='78948B', GardenTile='ADB893',
    Waterproof='496D69', Rainbarrel='457467',Underlay='5B5350', PewterLamp='54716C')
PALETTE.update(BrickPath='B96848',Dust='B17E5B',CreamLine='FCDE9C',Seed='B47339',
             Tulip='DE5538',Sunflower='F1B738',Green='718945', FernGreen='769348',
             Sapling='537441', Willow='556E3D',SoftLeaf='8A9B43',Lime='A4AB42',
             PineShadow='3B583B',OakTree='785035',Wind='CB7C43',Ironwork='24464A',BagBlue='1C5664',
             MossWood='71663B',MintStone='AFAB8F',Sun='F8D666',Flame='CF543C',
             RustRail='A64D2B',RainSteel='516971',Box='733F24',PumpPost='B7472E',
             GrassGreen='7C8947',SpruceTip='7DA75D',Dirt='685239',Sparrow='C97233')
def plate(b,x,y,z,w,h,label,ground='Well',ink='Linen',t=.023):
    b.box(ground,x,y,z,w,t,h,-.005)
    th=min(h*.605,w*.922/(.74*len(label)))
    letters(b,label,x,y-t*.5-th*.022,z,th,ink,.65,.073,.338)
def bench_park(b):
    with b.section('Cast frame'):
        for x in (-.638,.638):
            for s in (-1,1):
                b.box('Ironwork',x,.214*s,.039,.125,.114,.078,-.011)
                b.beam('Ironwork',(x,.213*s,.056),(x,.129*s,.424),.078,.067,.012)
            b.box('Ironwork',x,0,.396,.093,.552,.062,-.006)
            b.pipe('Ironwork',[(x,.035,.391),(x,.16,.399),(x,.213,.477),(x,.301,.952)],.032,10)
            b.pipe('Ironwork',[(x,-.204,.411),(x,-.202,.638),(x,-.133,.681),(x,.192,.681),(x,.252,.647)],.026,10)
        b.rod('Tide',(-.649,.007,.412),(.649,.007,.412),.022,10)
    with b.section('Timber'):
        for i in range(4):
            b.box('Cedar' if i%2 else 'Cut',0,(i-2)*.12,.448,1.763,.114,.053,-.008)
        for i in range(3):
            with b.at(0,.196+.025*i,.585+.137*i,rx=-.196):
                b.box('PaleWood' if i==2 else 'Alder',0,0,0,1.755,.054,.121,-.009)
                for s in (-1,1):bolt(b,.638*s,-.026,0,-1,.014,'Brass')
    return b
def lamp_post(b):
    with b.section('Column'):
        b.turn('Ironwork',0,0,[(0,.197),(.049,.211),(.105,.169),(.186,.137),(.454,.109),
          (.473,.133),(.536,.129),(.578,.078),(2.799,.058),(2.837,.083),(2.918,.051)],12)
        b.turn('Gilt',0,0,[(.466,.126),(.488,.134)],14)
        for j in range(2):b.band('Bronze',0,0,2.517+.131*j,.065,.011,14,5)
        b.pipe('Ironwork',[(0,0,2.798)]+bez((0,0,2.91),(0,0,3.312),(0,-.582,3.3),(0,-.582,2.931),11),.043,12)
        b.pipe('Ironwork',[(0,-.032,2.602),(0,-.231,2.701),(0,-.334,2.87),(0,-.277,3.189)],.016,8)
        with b.at(0,-.191,2.971,az=pi/2):torus(b,'Bronze',0,0,0,.158,.015,21,6)
    with b.section('Lantern'):
        b.turn('Garage',0,-.582,[(2.765,.311),(2.795,.316),(2.902,.12),(2.985,.079)],20)
        b.oval('Lamp',0,-.582,2.746,.147,.147,.146,16,8)
        b.band('Gold',0,-.582,2.786,.313,.011,20,6)
        b.turn('Brass',0,-.582,[(2.606,.034),(2.632,.077)],12)
    return b
def bollard(b):
    b.turn('Ironwork',0,0,[(0,.156),(.023,.168),(.066,.129),(.11,.081),(.712,.073),
           (.768,.096),(.801,.099),(.84,.079),(.878,.028)],13)
    b.turn('Cream',0,0,[(.576,.079),(.687,.077)],14)
    b.band('Brass',0,0,.747,.084,.011,14)
    return b

def blade(b,mat,a,d,r,wobble=.0):
    a,d=Vector(a),Vector(d)
    v=(d-a).normalized()
    norm=(v.cross(Vector((0,0,1))) if abs(v.z)<.97 else v.orthogonal()).normalized()
    up=norm.cross(v).normalized()
    cs=[(.0,.066,.0),(.31,.89,.037),(.56,1.,.058),(.76,.72,.043),(1.,.063,.0)]
    b.loft(mat,[[a.lerp(d,f)+norm*(u*r*w)+up*(wobble*f*f+hk+r*w*.184*v0)
                for u,v0 in [(1,0),(0,1),(-1,0),(0,-.49)]] for f,w,hk in cs],True)

def tree(b):
    with b.section('Stone and soil'):
        b.turn('Ironwork',0,0,[(0,.584),(.072,.584),(.084,.523)],20)
        b.turn('Soil',0,0,[(.073,.464),(.103,.446)],18)
        for k,(u,v) in enumerate(ring(14)):
            with b.at(.498*u,.498*v,.093,az=k*TAU/14):
                b.box('Limestone' if k%3 else 'Granite',0,0,.012,.166,.214,.143,-.011)
        for i in range(16):
            with b.at(az=i*TAU/16):
                b.oval('Moss' if i%3 else 'Willow',.273+.037*cos(i*3),0,.1,.083,.074,.047,7,4)
    with b.section('Trunk'):
        b.pipe('OakTree',[(0,0,.07),(.021,-.016,.197),(-.04,.009,.449),(-.036,-.008,.954),
            (.077,.021,2.203),(.088,-.023,2.591),(.013,.023,3.037),(-.12,.068,3.731),(-.07,.153,4.193)],
            [.223,.183,.143,.111,.096,.084,.071,.052,.026],11)
        for i in range(6):
            a=i*TAU/6+.27
            b.rod('OakTree',(.011,-.014,.319),(.273*cos(a),.283*sin(a),.104),[.089,.037],8)
    for k in range(12):
        a=.417+k*2.399
        d=1.038-.005*k-(.267 if k>=7 else 0)-(.715 if k==11 else 0)
        z=2.945+k*.134+.112*cos(k*2.76)
        station=[(.077,.021,2.203),(.088,-.023,2.591),(.013,.023,3.037),(-.12,.068,3.731),(-.07,.153,4.193)]
        p=Vector(station[0])
        for v0,v1 in zip(station,station[1:]):
            if v0[2]<=z-.757<v1[2]:
                p=blend(v0,v1,(z-.757-v0[2])/(v1[2]-v0[2]))
        v=Vector((cos(a),sin(a),0));t=Vector((-sin(a),cos(a),0))
        cp=p+v*d+Vector((0,0,.757))
        with b.section('Trunk'):
            b.pipe('OakTree',[p,p+v*(d*.43)+Vector((0,0,.226)),cp-v*.15-Vector((0,0,.131)),cp],[.056,.048,.033,.019],8)
        for j in range(3):
            u=cp+(j-1)*t*.32+v*(.093 if j==2 else -.083)+Vector((0,0,.247 if j==1 else -.032))
            with b.section('Trunk'):
                b.rod('OakTree',cp-v*.08-Vector((0,0,.108)),u,.027,7)
            with b.section('Foliage'):
                m=('Willow','SoftLeaf','PineShadow','Willow','Green','Sapling')[(k+j*3)%6]
                b.oval(m,*u,.394+.037*cos(a),.321+.029*j,.347-.044*cos(a),9,6,False)
                for l in range(7):
                    t0=l*2.399+j*.628+a
                    v2=Vector((cos(t0),sin(t0),.351+.592*cos(3*t0)))
                    start=u+v2*.143
                    stop=u+v2*(.495+.049*sin(t0+l))
                    b.rod('Wind' if l==0 else m,start,stop,.011,5)
                    shade=('Lime','Green','Sapling','SoftLeaf','FernGreen','Olive')[(j+k*4+l*3)%6]
                    blade(b,shade,u+v2*.209,stop+Vector((.027,.036,-.01)),.087,-.043)
    return b

def tub(b):
    with b.section('Oak tub'):
        b.turn('Hearth',0,0,[(0,.209),(.071,.219),(.393,.266),(.419,.251),(.399,.219),(.091,.192)],16)
        for i,(u,v) in enumerate(ring(14)):
            with b.at(.237*u,.237*v,.219,az=i*TAU/14,ry=.145):
                b.box('Alder' if i%3 else 'Cut',0,0,0,.039,.106,.395,.008)
        for z,r in ((.105,.244),(.361,.28)):b.band('Ironwork',0,0,z,r,.016,16,6)
        b.turn('Soil',0,0,[(.277,.235),(.389,.244)],14)
    for k in range(15):
        a=k*2.399
        m=Vector((cos(a),sin(a),.0))
        z=.638+.165*sin(k*1.287)+(.138 if k<5 else 0)
        p=m*(.084 if k<5 else .146)+Vector((0,0,.346))
        q=m*(.149 if k<5 else .294)+Vector((0,0,z))
        with b.section('Flower bed'):
            b.rod('StemGreen',p,q,.009,6)
            for i in (-1,1):
                u=Vector((cos(a+.743*i),sin(a+.743*i),.477))
                blade(b,'Willow' if k%2 else 'SoftLeaf',p.lerp(q,.41),p.lerp(q,.41)+u*.184,.048,-.07)
            with b.at(*q,az=a,ry=.652):
                if k%4:
                    for i,(u,v) in enumerate(ring(6)):
                        b.oval('Tulip' if k%3 else 'Cream',u*.038,v*.038,.0,.033,.032,.019,7,4)
                    b.oval('Sunflower',0,0,.006,.033,.033,.031,8,4)
                else:b.oval('Sunflower',0,0,.02,.038,.038,.056,10,5)
    return b

def case(b):
    with b.section('Box and clasps'):crate_box(b)
    return b
def gauge_board(b):
    with b.section('Control panel'):panel(b,'Steel')
    return b
def rescue_boat(b):
    with b.section('Hull and motor'):tender(b,'Float','Ivory')
    return b
def timber(b):
    with b.section('Rungs and rails'),b.at(z=.002):ladder(b)
    return b
def reel(b):
    with b.section('Hand reel'):drum(b)
    return b
def pack(b):
    with b.section('Hose pack'):folded(b)
    return b
def hardhat(b):
    with b.section('Helmet'):
        helmet(b,'Poppy','3')
        b.turn('Night',0,.033,[(0,.159),(.012,.178),(.079,.169)],20)
    return b
def buoy(b):
    with b.section('Life ring'),b.at(z=.0021991):ringfloat(b)
    return b
def flare(b):
    with b.section('Weighted base'):
        b.box('Gunmetal',0,0,.026,.354,.354,.052,-.012)
        b.turn('Carrot',0,0,[(.04,.153),(.095,.145),(.517,.045),(.529,.037)],16)
        for z in [.181,.346]:
            r=.145-(z-.095)*.1/.422
            b.turn('Ivory',0,0,[(z,r+.003),(z+.072,r-.014)],16)
    return b
def hydrant(b):
    with b.section('Casting'):
        b.turn('Ironwork',0,0,[(0,.238),(.077,.232),(.098,.197),(.216,.168)],16)
        b.turn('Poppy',0,0,[(.119,.178),(.16,.208),(.203,.206),(.238,.146),(.777,.147),(.785,.186),
                (.825,.183),(.834,.161),(.909,.137),(.963,.081)],18)
        b.band('Gold',0,0,.806,.179,.013,18,6)
        for x,y in ring(8):stud(b,x*.183,y*.183,.201,'Steel',.016)
        b.turn('Brass',0,0,[(.945,.069),(1.017,.061)],6)
    with b.section('Outlets'):
        for i in [-1,0,1]:
            with b.at(az=i*pi/2):
                z=.529 if not i else .648
                inlet(b,0,-.116,z,.106 if i else .119)
        b.pipe('Bronze',[(-.094,-.229,.528),(-.13,-.226,.386),(-.202,-.171,.311),(-.253,-.13,.362),(-.241,-.064,.565)],.008)
    return b
def bell_pull(b):
    with b.section('Call box'):
        b.turn('Ironwork',0,0,[(0,.183),(.126,.181),(.164,.142),(.244,.104),(1.086,.071),(1.219,.133)],12)
        b.band('Gold',0,0,.23,.112,.016)
        b.box('SealRed',0,0,1.43,.501,.357,.556,-.033)
        b.box('Poppy',0,-.18,1.429,.425,.054,.487,-.021)
        for s in (-1,1):
            with b.at(s*.136,0,1.744,ry=s*.373):
                b.box('SealRed',0,0,0,.331,.437 if s<0 else .431,.089,-.014)
        b.profile('Poppy',[(-.248,1.678),(.248,1.678),(0,1.805)],-.178,.172)
        plate(b,0,-.202,1.579,.329,.122,'FIRE','Ivory','SealRed')
        b.box('Iron',0,-.211,1.372,.19,.033,.207,-.01)
        b.pipe('Brass',[(-.061,-.221,1.429),(-.061,-.243,1.352),(.061,-.243,1.352),(.061,-.221,1.429)],.014,8)
        b.box('Clear',0,-.264,1.365,.219,.012,.244)
        for s in [-1,1]:b.box('Brass',s*.112,-.239,1.37,.016,.067,.268,-.004)
    return b

PALETTE.update(Wharf='4A786C',Pier='447268',EdgeCream='FADFAC',StationRed='B7402E',Ginger='C48142',WarmSteel='74776B',Oar='D79644')
def lantern(b):
    with b.section('Lens and cage'):
        b.turn('Night',0,0,[(0,.136),(.032,.149),(.06,.133),(.088,.11)],16)
        b.turn('Lamp',0,0,[(.073,.114),(.26,.114),(.311,.065)],14,True)
        b.turn('Tide',0,0,[(.26,.136),(.295,.14),(.353,.081),(.385,.08)],16)
        b.band('Gold',0,0,.282,.136,.009)
        for x,y in ring(6):b.rod('Iron',(.121*x,.121*y,.058),(.121*x,.121*y,.276),.009)
        b.pipe('Hide',[(-.136,0,.25),(-.156,0,.406),(-.109,0,.501),(.104,0,.501),(.156,0,.406),(.136,0,.25)],.012)
    return b
def radio(b):
    with b.section('Receiver'):
        b.box('Iron',0,0,.123,.143,.073,.246,-.009)
        b.box('Gunmetal',0,-.034,.173,.119,.018,.074,-.006)
        b.box('Mint',0,-.043,.177,.092,.012,.051,-.005)
        b.box('Night',-.016,-.05,.178,.043,.008,.011,-.003)
        for j in range(4):b.box('Steel',0,-.038,.047+j*.019,.084,.009,.009)
        b.rod('Ink',(-.042,0,.234),(-.042,.0,.472),.009,9)
        b.turn('Signal',-.042,0,[(.24,.016),(.275,.016)])
        b.turn('Steel',.038,0,[(.241,.018),(.274,.021)])
        b.box('Poppy',.069,0,.178,.012,.03,.048,-.004)
    return b
def cylinder(b,m='Poppy'):
    b.turn('Iron',0,0,[(0,.119),(.029,.121),(.064,.106)],16)
    b.turn(m,0,0,[(.018,.112),(.054,.123),(.474,.123),(.514,.113),(.551,.061),(.559,.046)],18,True)
    b.turn('Brass',0,0,[(.544,.042),(.612,.044)],10)
    b.band('Steel',0,0,.494,.117,.009)
    b.box('Ivory',0,-.117,.314,.127,.024,.198,-.01)
    b.box('SealRed',0,-.131,.367,.095,.007,.037,-.003)
    for i in range(3):b.box('Iron',0,-.132,.294-i*.02,.076,.008,.008)
def extinguisher(b):
    with b.section('Shell'):cylinder(b)
    with b.section('Head and line'):
        meter(b,0,-.029,.587,.037,1.351)
        b.rod('Iron',(-.029,0,.601),(.149,0,.542),.016,7)
        b.rod('Iron',(-.042,0,.609),(.156,0,.628),.014,8)
        b.pipe('Rubber',[(-.021,0,.592),(-.121,0,.599),(-.171,0,.538),(-.17,0,.399),(-.151,0,.307)],.017)
        b.rod('Ink',(-.15,0,.324),(-.145,0,.163),[.021,.031],10)
        b.box('Steel',-.134,0,.261,.068,.049,.037,-.006)
    return b
def airpack(b):
    with b.section('Harness'):
        b.box('Night',0,.105,.377,.498,.14,.702,-.024)
        for x in [-.135,.135]:
            with b.at(x,-.063,0):cylinder(b,'Maize')
            b.box('Gunmetal',x,.055,.631,.134,.264,.078,-.008)
            b.pipe('Saddle',[(x,.083,.665),(x,.288,.704),(x,.357,.644),(x,.373,.482),(x,.278,.238),(x,.127,.152)],.028,9)
            b.box('Brass',x,.357,.42,.077,.049,.044,-.006)
        b.box('Hide',0,-.173,.171,.444,.049,.043,-.007)
        b.box('Brass',0,-.205,.169,.072,.021,.067,-.004)
        b.rod('Iron',(-.135,-.065,.575),(.135,-.065,.575),.021,8)
    return b
def line_nozzle(b):
    with b.section('Nozzle'):
        b.turn('Brass',0,0,[(0,.061),(.013,.066),(.038,.065),(.056,.047),(.115,.039),(.263,.042),
              (.296,.063),(.346,.067),(.413,.047),(.46,.046),(.466,.037)],18)
        b.turn('Ink',0,0,[(.105,.041),(.119,.051),(.222,.051),(.244,.04)],14)
        b.turn('Iron',0,0,[(.454,.029),(.469,.031)])
        for z in (.066,.259,.33,.434):
            b.band('Bronze',0,0,z,.044 if z!=.33 else .065,.009,16)
        b.pipe('SealRed',[(-.044,0,.317),(-.092,0,.307),(-.107,0,.244),(-.107,0,.138),(-.046,0,.122)],.011)
    return b
def paddle(b):
    with b.section('Handle'):
        b.rod('Ash',(-.811,0,.023),(.588,0,.023),.022,10)
        b.rod('Hide',(-.829,0,.026),(-.652,0,.026),.026,9)
        b.rod('Brass',(.291,0,.026),(.326,0,.026),.025,10)
        b.slab('Oar',[(.398,-.013),(.476,-.063),(.788,-.092),(.875,-.062),(.875,.062),(.788,.092),(.476,.063),(.398,.013)],0,.039)
        b.box('Poppy',.76,0,.038,.063,.173,.005,-.002)
    return b
def board(b):
    with b.section('Rescue board'):
        cast(b,'Safety',0,0,.036,1.902,.566,.072,.178,.018,5)
        cast(b,'Float',0,0,.067,1.796,.46,.042,.121,.014)
        cast(b,'Ivory',.612,0,.121,.443,.335,.075,.061,.016)
        for x in (-.583,.017,.486):
            b.box('Navy',x,0,.075,.066,.535,.039,-.007)
            b.box('Alloy',x,-.124,.102,.083,.075,.036,-.006)
        for x in (-.63,0,.63):
            for s in (-1,1):
                b.pipe('Iron',[(x-.1,.271*s,.035),(x-.074,s*.334,.035),(x+.073,s*.334,.035),(x+.10,s*.271,.035)],.014)
    return b
def portable_pump(b):
    with b.section('Tubular frame'):
        for s in (-1,1):
            y=s*.258
            b.pipe('SealRed',[(-.314,y,.032),(-.361,y,.088),(-.361,y,.431),(-.3,y,.509),(.31,y,.509),(.364,y,.443),
              (.364,y,.088),(.311,y,.032),(-.314,y,.032)],.023,8)
            for x in (-.265,.265):
                b.box('Iron',x,y,.026,.089,.067,.052,-.008)
                if s==1:axle(b,'Steel',x,.067,-.26,.26,.021)
            axle(b,'SealRed',s*.238,.51,-.26,.26,.018)
        b.box('Gunmetal',0,0,.099,.642,.477,.066,-.008)
    with b.section('Engine'):
        b.box('Fire',-.114,0,.274,.373,.411,.31,-.029)
        b.box('Ivory',-.116,0,.431,.38,.344,.102,-.019)
        axle(b,'Iron',-.161,.253,-.239,-.192,.121,18)
        for j in range(3):torus(b,'Steel',-.161,-.238,.253,.058+j*.022,.004,14,5)
        b.box('Steel',.181,0,.239,.24,.317,.252,-.024)
        inlet(b,.178,-.151,.237,.089)
        b.turn('Iron',.172,0,[(.333,.068),(.441,.072)])
        b.turn('Brass',.172,0,[(.42,.099),(.466,.098)])
        b.turn('Steel',.172,0,[(.459,.063),(.469,.062)])
    return b

def tablebase(b,w,d,h,frame='Night',mat='Deck'):
    for x in (-w*.422,w*.422):
        for y in (-d*.398,d*.398):
            b.box(frame,x,y,(h-.048)/2,.079,.079,h-.048,-.007)
        b.box(frame,x,0,h-.116,.078,d-.055,.126,-.007)
    for y in (-d*.399,d*.399):
        b.box(frame,0,y,h-.106,w-.164,.077,.112,-.006)
    b.box(mat,0,0,h-.038,w,d,.076,-.011)
def workbench(b):
    with b.section('Trestle'):
        tablebase(b,2.04,.696,.892,'Garage','Alder')
        b.box('Rafter',0,0,.272,1.783,.582,.057,-.007)
        for s in [-1,1]:
            b.box('TimberRed',.855*s,0,1.002,.096,.663,.226,-.007)
            b.box('TimberRed',.854*s,.301,1.246,.093,.063,.866,-.005)
        b.box('Oak',0,.314,1.471,1.782,.074,.515,-.012)
        b.box('Linen',0,.271,1.464,1.659,.027,.408,-.007)
        b.box('Saddle',0,.151,1.718,1.866,.329,.047,-.006)
        for x in (-.49,.407):
            b.box('Hide',x,-.225,.697,.716,.117,.225,-.008)
            b.box('Fruitwood',x,-.29,.697,.684,.023,.182,-.007)
            b.box('Brass',x,-.305,.7,.211,.043,.033,-.006)
    with b.section('Wrenches'):
        for j in range(4):
            x=-.624+.258*j
            axle(b,'Brass',x,1.578,.201,.286,.014)
            torus(b,'Steel',x,.237,1.545,.043,.014,12,6)
            b.rod('Steel',(x,.236,1.515),(x,.236,1.311+j*.031),.021)
            hoop(b,'Steel',x,1.319+j*.031,[(.029,.224),(.029,.247),(.052,.247),(.052,.224)],11,-.949,4.916,False)
        meter(b,.462,.252,1.463,.142,2.14)
        b.box('Ink',.314,0,.893,.706,.456,.013,-.005)
        for x in (.187,.356,.558):
            b.turn('Brass',x,-.077,[(.898,.045),(.949,.049)],12)
            b.band('Steel',x,-.077,.941,.05,.009)
    return b
def boot_pair(b):
    for s in (-1,1):
        with b.section('Footwear'),b.at(.122*s,0,0,.077*s):
            cast(b,'Night',0,-.025,.028,.212,.319,.056,.071,.008)
            b.oval('Seaboot',0,-.056,.091,.108,.151,.082,14,8)
            b.turn('Seaboot',0,.017,[(.052,.081),(.18,.088),(.27,.097),(.294,.106),(.303,.093),(.166,.067)],14)
            b.band('Line',0,.017,.241,.096,.008,14)
    return b
def coat(b):
    with b.section('Hanging gear'):
        form(b,'Navy',[(0,.225,.116),(.083,.244,.129),(.523,.202,.116),(.673,.199,.139),(.742,.115,.101)],16)
        for z in [.099,.602]:
            hem(b,'Glow',z,.244 if z<.5 else .206,.128,.016)
        b.pipe('Line',[(0,-.116,.023),(0,-.126,.119),(0,-.114,.493),(0,-.129,.68)],.011)
        for s in (-1,1):
            b.pipe('Navy',[(s*.162,0,.648),(s*.222,0,.59),(s*.282,-.048,.262),(s*.247,-.108,.113)],[.097,.088,.082,.079],12)
            b.rod('Line',(s*.266,-.078,.196),(s*.254,-.096,.151),.085,12)
            b.box('Azure',s*.122,-.103,.236,.131,.038,.154,-.011)
            b.oval('Brass',s*.117,-.12,.28,.013,.009,.012)
        b.pipe('Brass',[(.0,0,.729),(.0,0,.777),(-.044,0,.834),(-.021,0,.874),(.03,0,.875),(.047,0,.829)],.012)
    return b
def rack(b):
    with b.section('Garage locker'):
        b.box('Night',0,0,.077,1.764,.609,.154,-.012)
        b.box('Ironwork',0,.269,1.034,1.732,.08,1.992,-.007)
        b.box('Garage',0,0,2.034,1.764,.624,.1,-.009)
        for x in (-.838,0,.838):
            b.box('Garage',x,0,1.025,.058,.57,2.041,-.006)
        for z in [.502,1.542]:
            b.box('Alder',0,0,z,1.709,.56,.058,-.008)
        b.box('Petrol',.417,-.277,1.035,.772,.052,1.883,-.017)
        b.box('BayGreen',.417,-.302,1.038,.689,.024,1.789,-.004)
        for j in range(6):b.box('Night',.42,-.318,1.491+j*.055,.416,.013,.028,-.006)
        plate(b,.416,-.319,.462,.399,.189,'08','Ivory','Night')
        b.box('Brass',.137,-.327,1.021,.046,.046,.192,-.009)
        b.rod('Steel',(-.828,.013,1.42),(-.014,.013,1.42),.027)
        b.box('Gold',0,-.308,2.03,1.668,.018,.033,-.005)
        for label,fun,pos in [('Coat',coat,(-.421,.014,.567)),('Boots',boot_pair,(-.413,-.044,.151)),
                ('Helmet',hardhat,(-.415,-.105,1.57))]:
            fit_part(b,fun,label,*pos)
    return b
def hose_tree(b):
    with b.section('Return rack'):
        for x in (-.623,.623):
            b.box('Ironwork',x,0,.844,.064,.066,1.592,-.008)
            b.box('Night',x,0,.042,.16,.55,.084,-.011)
            b.box('Brass',x,0,1.638,.081,.084,.064,-.007)
        for z in (.194,.618,1.04,1.455):
            b.box('Alder',0,0,z,1.327,.432,.05,-.008)
            b.box('Saddle',0,.194,z+.068,1.306,.042,.133,-.006)
        for i in range(3):
            with b.at(.041*(-1)**i,0,.217+.422*i):folded(b,1.019 if i else 1.124)
        plate(b,0,-.21,1.462,.684,.157,'RETURNS')
    return b
def fit_part(b,fun,label,x,y,z,az=0):
    # Preserve the host layer on original batches. Fitted contents can be moved
    # together as a single separate node in the library and in the buildings.
    source=fun(Builder())
    with b.section(label),b.at(x,y,z,az):
        for lay,(vs,fs,ids,smooth,slots) in source.layers.items():
            coords,polys,idx,flags,used=b.layers.setdefault(label,([],[],[],[],{}))
            off=len(coords)
            coords.extend(b.matrix@p for p in vs)
            polys.extend(tuple(u+off for u in face) for face in fs)
            lookup={v:used.setdefault(k,len(used)) for k,v in slots.items()}
            idx.extend(lookup[k] for k in ids)
            flags.extend(smooth)
        b.hints.setdefault('origins',{})[label]=tuple(b.matrix.translation)
def hose_tower(b):
    with b.section('Dryer'):
        for s in [-1,1]:
            b.box('Limestone',s*1.284,0,.193,.432,.879,.386,-.028)
            b.box('Ironwork',s*1.284,0,2.462,.154,.18,4.852,-.012)
            b.box('Saddle',s*1.284,0,4.853,.204,.255,.243,-.011)
            b.beam('Garage',(s*1.277,0,3.866),(s*.612,0,4.697),.095,.097,-.006)
            b.beam('Garage',(s*1.277,0,1.073),(s*1.277,.382,.286),.082,.063,-.007)
        b.box('Saddle',0,0,4.711,2.956,.174,.167,-.008)
        b.box('Garage',0,0,1.012,2.684,.094,.132,-.006)
        b.box('Brass',0,0,4.959,2.98,.076,.039,-.006)
        for s in (-1,1):
            b.box('Iron',s*1.337,0,4.909,.06,.097,.1,-.006)
    with b.section('Air drying'):
        for i,x in enumerate((-.878,-.578,-.142,.474,.757)):
            z=.58+.419*(i%2)+.129*i
            points=[(x-.083,-.146,z),(x,-.139,2.335+.03*i),(x,-.11,4.667),
                (x,-.107,4.752),(x,-.072,4.801),(x,.066,4.801),(x,.106,4.765),(x,.11,4.714),
                (x,.123,3.072),(x+.032,.162,z-.118)]
            b.pipe('Hose' if i%2 else 'Braid',points,.034,8)
            for xx,y,t in [points[0],points[-1]]:
                b.turn('Brass',xx,y,[(t-.051,.048),(t-.026,.05),(t+.053,.044)],12)
                b.band('Iron',xx,y,t+.029,.042,.009)
    return b
def dispatch_map(b):
    with b.section('Map and pegs'):
        b.box('Saddle',0,0,.546,1.858,.077,1.092,-.017)
        b.box('Oat',0,-.033,.544,1.768,.041,.978,-.004)
        b.profile('LakeBlue',[(-.863,.07),(.722,.07),(.47,.19),(.006,.239),(-.189,.486),(-.398,.412),(-.599,.66),(-.862,.754)],-.065,-.044)
        for j in range(8):
            col='Land' if j in (0,4,7) else 'Chamfer'
            b.box(col,-.268+j*.143,-.054,.641,.118,.017,.377,-.007)
            b.box(col,-.115+j*.119,-.054,.356,.1,.017,.146,-.005)
        b.pipe('Fire',[(-.744,-.067,.821),(-.421,-.067,.711),(.207,-.067,.67),(.247,-.067,.274),(.571,-.067,.261)],.011)
        for x,z in [(-.737,.82),(.21,.674),(.576,.265)]:
            axle(b,'Bronze',x,z,-.089,-.045,.013)
            b.oval('Poppy',x,-.089,z,.034,.023,.034)
        plate(b,-.351,-.059,.945,.873,.129,'LAKE DISTRICT')
        torus(b,'Ironwork',.633,-.055,.903,.096,.009)
        b.rod('Ironwork',(.632,-.056,.799),(.631,-.056,1.019),.006)
    return b
def desk(b):
    with b.section('Writing table'):
        tablebase(b,1.817,.801,.813,'Saddle','Cut')
        b.box('Rafter',-.572,.004,.519,.447,.619,.523,-.011)
        for z in [.416,.646]:
            b.box('Alder',-.576,-.317,z,.386,.045,.211,-.005)
            b.box('Brass',-.576,-.346,z,.113,.023,.034,-.005)
        b.box('Tide',-.029,-.109,.815,.551,.46,.016,-.005)
        b.box('Ivory',-.021,-.131,.829,.366,.278,.021,-.005)
        for j in range(7):b.box('Tin',.013,-.21+j*.029,.839,.227,.009,.003)
        b.rod('Ink',(-.24,-.281,.832),(-.23,-.033,.832),.011,8)
    with b.section('Switchboard'):
        b.box('Night',.581,.125,.948,.544,.413,.273,-.022)
        b.box('Steel',.582,-.086,.951,.508,.026,.227,-.007)
        for i in range(7):
            x=.396+i*.059
            axle(b,'Signal' if i in [0,4] else 'Ivory',x,.988,-.116,-.094,.018)
            axle(b,'Iron',x,.91,-.113,-.095,.022)
        b.pipe('Night',[(.349,.049,1.064),(.372,.064,1.151),(.407,.076,1.17),(.758,.077,1.17),(.801,.061,1.145),(.816,.05,1.064)],.035,10)
        b.pipe('Ink',[(.813,.053,1.129),(.887,.004,1.088),(.849,-.116,.861),(.778,-.147,.843),(.759,-.07,.872)],.011)
        b.turn('Garage',-.625,.123,[(.81,.138),(.833,.145),(.895,.065)])
        b.pipe('Brass',[(-.625,.123,.867),(-.625,.123,1.271),(-.548,.123,1.363),(-.427,.123,1.362),(-.408,.125,1.253)],.016)
        b.turn('Garage',-.408,.125,[(1.19,.141),(1.287,.074),(1.306,.036)])
        b.oval('Lamp',-.408,.125,1.198,.06,.065,.068)
    return b

def dolly(b):
    # Two profiled timber trestles follow the rise of the keel.
    with b.section('Cradle rails'):
        axle(b,'Steel',-.216,.246,-.721,.721,.034,10)
        for s in (-1,1):
            b.box('Petrol',-.012,.429*s,.303,1.856,.09,.092,-.012)
            b.beam('Petrol',(.812,.429*s,.303),(1.546,0,.303),.096,.081,-.008)
        b.box('Petrol',1.492,0,.305,.779,.096,.097,-.009)
        b.band('Brass',1.922,0,.301,.067,.023,12,7)
        b.box('Steel',1.368,0,.162,.063,.073,.268,-.008)
        b.box('Iron',1.367,0,.021,.124,.18,.042,-.006)
        for t in [-1,1]:
            x=t*.49
            b.box('Steel',x,0,.385,.119,1.13,.073,-.009)
            chock(b,x,.461,.4215,.102)
    for s in [-1,1]:
        y=s*.668
        with anchor(b,'Road wheel '+str(s),(-.216,y,.246)):
            torus(b,'Tread',-.216,y,.246,.184,.062,24,8)
            axle(b,'Cream',-.216,.246,y-.047,y+.047,.142,18)
            axle(b,'Fire',-.216,.246,y,y+s*.061,.097,16)
            bolt(b,-.216,y+s*.06,.246,s,.033,'Brass')
    return b
def cookline(b):
    with b.section('Enamel cabinets'):
        b.box('Ironwork',0,0,.386,2.43,.686,.772,-.015)
        b.box('Oat',0,0,.812,2.526,.744,.101,-.012)
        for i in range(4):
            x=-.9+i*.6
            b.box('Marsh',x,-.341,.413,.58,.078,.667,-.007)
            b.box('BayGreen',x,-.381,.391,.513,.022,.452,-.009)
            b.box('Brass',x,-.409,.69,.198,.062,.026,-.009)
        b.box('Ivory',0,.312,1.031,2.474,.092,.386,-.007)
        for k in range(8):
            b.box('Limestone',-1.039+.296*k,.261,1.038,.017,.023,.308)
        b.box('Limestone',0,.261,1.032,2.429,.021,.016)
    with b.section('Hob and sink'):
        b.box('Steel',-.713,-.036,.866,.78,.566,.036,-.006)
        for x in [-.911,-.521]:
            for y in [-.169,.089]:
                b.turn('Night',x,y,[(.879,.11),(.905,.123)],14)
                b.band('Gunmetal',x,y,.902,.071,.01)
        b.box('Alloy',.623,-.018,.872,.899,.517,.033,-.011)
        b.box('Steel',.623,-.018,.889,.812,.418,.019,-.008)
        b.turn('Ink',.551,-.033,[(.894,.044),(.9,.051)])
        b.pipe('Chrome',[(.706,.202,.847),(.706,.202,1.203),(.707,.167,1.248),(.707,.022,1.248),(.707,-.011,1.195)],.022)
        for x in [.561,.861]:b.turn('Brass',x,.193,[(.878,.034),(.931,.046)])
    return b
def kettle(b):
    with b.section('Enamel pot'):
        b.turn('Poppy',0,0,[(0,.105),(.012,.14),(.068,.153),(.139,.146),(.196,.079)],20,True)
        b.pipe('Poppy',[(.09,0,.077),(.176,0,.102),(.205,0,.174),(.234,0,.192)],[.051,.042,.024,.024],12)
        b.turn('Ironwork',0,0,[(.182,.092),(.213,.098),(.227,.039)],15)
        b.oval('OakDark',0,0,.242,.032,.031,.029)
        b.pipe('Ironwork',[(-.114,0,.128),(-.14,0,.268),(-.1,0,.324),(.102,0,.324),(.148,0,.268),(.122,0,.134)],.014)
        b.rod('Oak',(-.081,0,.324),(.084,0,.324),.024)
    return b
def tea(b):
    with b.section('Break time'):
        b.turn('Ivory',0,0,[(0,.083),(.013,.125),(.024,.126),(.026,.089),(.021,.067)],16)
        b.turn('MintCup',-.007,.012,[(.019,.058),(.093,.077),(.145,.078),(.15,.069),(.041,.05)],18,True)
        b.turn('Tea',-.007,.012,[(.085,.068),(.132,.068)],18)
        torus(b,'MintCup',.075,.012,.096,.042,.011,13,6)
        b.rod('Chrome',(-.073,-.071,.028),(.084,-.078,.032),.006)
        b.oval('Chrome',.082,-.078,.033,.022,.012,.008)
    return b
def cafe_table(b):
    with b.section('Mess table'):
        tablebase(b,1.863,1.032,.768,'TimberRed','Alder')
        b.box('Ivory',0,0,.769,.338,1.011,.008,-.002)
        for i in [-1,1]:b.box('Garage',.13*i,0,.772,.018,1.01,.005)
    return b
def chair(b):
    with b.section('Spindle chair'):
        tablebase(b,.504,.48,.459,'BottleGreen','Cut')
        for s in [-1,1]:
            b.rod('BottleGreen',(.211*s,.185,.42),(.211*s,.258,.958),.033)
            b.oval('Bronze',.211*s,.258,.953,.035,.034,.037,9,6)
        for x in [-.094,0,.094]:
            b.rod('Alder',(x,.184,.434),(x,.269,.878),.018,9)
        b.box('BottleGreen',0,.239,.877,.479,.064,.09,-.01)
    return b
def shelf(b):
    with b.section('Pantry'):
        for s in [-1,1]:b.box('OldOak',s*.7,0,.967,.069,.469,1.934,-.008)
        b.box('Cut',0,.216,.956,1.41,.061,1.818,-.007)
        for z in [.101,.561,1.016,1.466,1.916]:
            b.box('Ginger',0,0,z,1.508,.489,.062,-.005)
        for i in range(4):
            b.box('Alder',-.517+.343*i,-.031,.289,.319,.39,.323,-.009)
            b.box('Hearth',-.517+.343*i,-.225,.345,.156,.026,.041,-.006)
        for i in [-1,1]:
            for j in range(4):
                b.turn('Ivory',i*.335,0,[(.588+j*.041,.177),(.624+j*.041,.207),(.632+j*.041,.201)],14)
        for k in range(5):
            x=-.49+.24*k
            b.turn('MintCup' if k%2 else 'Ivory',x,0,[(1.039,.079),(1.128,.089),(1.229,.066)],14)
            b.turn('Cork',x,0,[(1.21,.05),(1.257,.056)])
        for k in range(3):
            x=-.409+k*.409
            b.turn('Ivory' if k!=1 else 'Garage',x,0,[(1.491,.081),(1.618,.172),(1.699,.17)],14)
            b.band('Gold',x,0,1.684,.168,.009)
    return b
def logbook(b):
    with b.section('Check marks'):
        b.box('Hide',0,0,.017,.401,.264,.034,-.006)
        for s in (-1,1):
            b.box('Ivory',s*.098,0,.037,.181,.239,.022,-.003)
            for j in range(7):
                b.box('Tin',s*.093,.08-.021*j,.048,.144,.005,.003)
            b.box('Night',.098*s,.096,.049,.131,.008,.004)
        for k in range(5):
            b.rod('Fire',(-.172,.083-.021*k,.049),(-.157,.088-.021*k,.049),.003)
        b.box('Poppy',.153,-.101,.032,.025,.114,.011)
        b.rod('Maize',(.08,-.082,.054),(.18,.065,.054),.007,6)
    return b
def wind(b):
    with b.section('Foundation'):
        b.turn('Granite',0,0,[(0,.27),(.066,.27),(.203,.167)],16)
        b.turn('Ironwork',0,0,[(.104,.125),(.426,.08),(4.411,.05),(4.572,.045)])
        b.oval('Gold',0,0,4.606,.069,.069,.075)
        for z in (.397,2.853,4.389):b.band('Gilt',0,0,z,.079 if z<1 else .053,.009)
        for t in (-1,1):
            b.rod('Steel',(0,.0,4.306),(.409,t*.199,4.282),.013)
    with b.section('Sock'):
        with b.at(.391,0,4.269,ry=pi*.557):
            b.band('Brass',0,0,0,.218,.019,18,6)
            for k in range(6):
                x=k*.252
                r=.213-k*.021
                with b.at(rx=pi/2):hoop(b,'Ivory' if k%2 else 'Safety',0,0,[(r,x),(r-.021,x+.253),(r-.027,x+.253),(r-.006,x)],16,smooth=False)
    return b
def barrier(b):
    with b.section('Timber barrier'):
        for s in (-1,1):
            for t in (-1,1):b.beam('Iron',(.721*s,.298*t,.019),(.721*s,.0,1.009),.081,.052,-.006)
            b.box('Ink',s*.721,0,.963,.097,.107,.159,-.007)
        b.box('Ivory',0,-.095,.783,1.879,.109,.219,-.015)
        for i in range(7):
            b.profile('Poppy',[(x+(i-3)*.252,z) for x,z in [(-.104,.686),(.003,.686),(.107,.884),(-.001,.884)]],-.157,-.145)
        for s in (-1,1):
            bolt(b,s*.72,-.156,.783,-1,.027)
            b.turn('Badger',.721*s,0,[(1.003,.063),(1.129,.052),(1.159,.031)])
            for t in (-1,1):
                b.box('Iron',s*.721,.298*t,.027,.103,.107,.054,-.007)
    return b
def railing(b):
    with b.section('Yard fence'):
        for s in (-1,1):
            x=1.381*s
            b.box('Limestone',x,0,.638,.213,.265,1.276,-.005)
            b.box('Brick',x,0,.611,.234,.272,.846,-.008)
            b.box('Limestone',x,0,1.257,.238,.302,.11,-.006)
        for z in (.243,1.042):b.box('BottleGreen',0,0,z,2.844,.088,.074,-.006)
        for i in range(13):
            x=(i-6)*.201
            b.rod('Ironwork',(x,0,.128),(x,.0,1.177),.021,7)
            b.oval('Brass',x,0,1.147,.032,.032,.052,7,5)
    return b
def sign(b):
    with b.section('Street directions'):
        b.turn('Garage',0,0,[(0,.194),(.142,.187),(.277,.075),(2.251,.066)],10)
        b.band('Gold',0,0,2.197,.071,.013)
        b.oval('Brass',0,0,2.257,.085,.085,.085)
        for z,label,a in [(1.685,'QUAY',0),(1.995,'STATION',pi/2)]:
            with b.at(0,0,z,a):
                b.profile('Garage',[(-.162,-.113),(1.013,-.113),(1.123,0),(1.013,.113),(-.162,.113)],-.051,.051)
                for s in (-1,1):
                    with b.at(.453,0,0,0 if s<0 else pi):
                        letters(b,label,0,-.052,0,.119,'Ivory',.694,.058,.389)
    return b
