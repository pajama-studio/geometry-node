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
