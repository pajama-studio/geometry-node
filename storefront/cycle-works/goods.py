"""Purpose-built bench equipment and reusable stock. All dimensions are metres."""
from actors import *
from typecase import letters
PALETTE.update(
    Charcoal='38474C', Rail='2D5854', Enamel='27746C',BottleGreen='164E4C',
    Copper='BE7546', Patina='548577', Verdigris='81A088', Tin='94A4A4', Rafter='75412D',
    Limestone='DFCBA6', Putty='E7CFAD', Plaster='F2DEB7', Calcite='E8DABB', 
    Terracotta='AB4934', ApricotTile='DF9161', Brick='AF533A', RedBrick='C06547',
    Buff='BF7851', Paprika='944134', ClayTile='C16847', Granite='9D9181', 
    CopperRoof='34665F', Shingle='67838B', Slate='48636E', Ridge='324D5C', 
    Sash='FEF2D3', Pane='93C9CE', Lamp='FFD08D', Filament='FFE1A1', Tile='EFCDA0',
    Hearth='574130', GreenGlass='4D7052', Cork='C08150', Wine='83322E', Velvet='5A2A27',
    Tide='1E635A', Mat='354D4A', Cove='32776D',Cedar='CD7B47', PaleWood='D59C66',
    Chamfer='DC955A', Smudge='86512F', Rub='E4BA83', Saw='F5DDA6', Lacquer='396977',
    CADRed='AD3624', Chart='EAD29B',Land='82A384',LakeBlue='80AAB1',
    EdgeBlack='252F32', RivetRed='A33523', River='46717F', Sand='DCBC86',
    Sidewall='AE7049', BirchPly='C6874D', Ochre='C88137', BarkCut='BD7441',
    Fire='B23C29', Chalk='F1E8CF', ClaySeal='855135',Twine='C4945D',
    PaintBlue='4286A1',PaintGold='FAC553',PaintRust='D45336', PaintLeaf='489573',
    Flower='DA553F',Bud='F2BA43', Foliage='889742', StemGreen='557140', 
    LeafDark='3E603D', Cat='C77637',CatChest='FFE5AB',CatStripe='844223',
    SteelBlue='476272',StoneBlue='62848A',Lichen='9AA189',Survey='DB9D42',
    ClothBlue='3C6D86',Cornsilk='F2CE84',Endgrain='AF6B3B',Bicycle='427A6F',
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
def bike_badge(b,x,y,z,k=1.,m='Vanilla',wing=False):
    with b.at(x,y,z):
        for s in (-1,1):
            torus(b,m,s*.174*k,0,-.028*k,.106*k,.012*k,22,5)
            if wing:
                for j in range(3):
                    b.rod(m,(s*(.263+j*.026)*k,0,(.104-j*.05)*k),(s*(.47-j*.056)*k,0,(.104-j*.05)*k),.011*k,6)
        for path in [[(-.174,-.028),(-.089,.086),(-.016,-.028),(-.174,-.028)],
                     [(-.09,.086),(.125,.075),(.174,-.028)],
                     [(-.016,-.028),(.125,.075),(.108,.13),(.146,.13)],
                     [(-.108,.132),(-.066,.045)],[(-.137,.132),(-.059,.132)]]:
            for a,d in zip(path,path[1:]):
                b.rod(m,(a[0]*k,0,a[1]*k),(d[0]*k,0,d[1]*k),.009*k,7)
def plate(b,x,y,z,w,h,label,ground='Well',ink='Linen',t=.023):
    b.box(ground,x,y,z,w,t,h,-.005)
    th=min(h*.605,w*.922/(.74*len(label)))
    letters(b,label,x,y-t*.5-th*.022,z,th,ink,.65,.073,.338)
def flat_ring(b,x,y,z,r,t,m='Smudge',n=24,a=0,d=TAU):
    path=[(x+r*cos(a+i*d/n),y+r*sin(a+i*d/n),z) for i in range(n+1)]
    b.pipe(m,path,t,6)
def scratch(b,a,z,angle,d=.09,w=.003,mat='Rub'):
    x,y=a
    def pt(f,v):return (x+f*d*cos(angle)-v*w*sin(angle),y+f*d*sin(angle)+v*w*cos(angle))
    b.slab(mat,[pt(0,0),pt(.28,-1),pt(.96,-.38),pt(1,.04),pt(.23,.69)],z-.0012,z+.00038)
def shop_floor(b):
    with b.section('Rubber base'):
        b.box('EdgeBlack',0,0,.010,3,2.04,.020,.091)
        b.box('Mat',0,0,.018,2.982,2.024,.012,.09)
        for s in (-1,1):
            b.box('Survey',s*1.432,0,.023,.019,1.854,.004,.005)
            b.box('Survey',0,s*.943,.023,2.826,.019,.004,.005)
            for j in range(3):
                b.box('EdgeBlack',s*1.38,0.072*j-.072,.024,.062,.031,.002,.01)
        for x,y,a in [(-1.25,.79,.08),(-1.12,.778,-.18),(-1.18,.757,.059),(.779,-.87,-.039),(.788,-.85,.016)]:
            scratch(b,(x,y),.024,a,.13,.0032,'Pad')
        for j in range(6):
            b.oval('Rubber',-.455+.047*cos(j),-.275+.112*sin(j*1.82),.023,.007+j*.001,.012,.0014,8,4)
    return b
def open_spanner(b,L=.26):
    b.rod('Silver',(0,.033,.0075),(0,L-.029,.0075),.007,9)
    b.box('Silver',0,L*.51,.006,.019,L-.058,.011,-.002)
    b.box('Hub',0,L*.5,.011,.009,L-.102,.004,.002)
    b.band('Silver',0,L-.023,.007,.018,.0071,12,6)
    b.slab('Alloy',[(-.019,.0),(-.012,.001),(-.009,.022),(.01,.022),(.013,0),(.019,.0),
                 (.026,.021),(.019,.035),(.0,.046),(-.022,.036),(-.026,.024)],0,.013)
    return b
def pliers(b):
    for s in (-1,1):
        b.pipe('Gunmetal',[(s*.012,.001,.012),(s*.019,.058,.012),(0,.092,.012),
               (-.032*s,.16,.012),(-.034*s,.23,.012)],.0091,8)
        b.pipe('Fire',[(-.022*s,.138,.012),(-.032*s,.16,.012),(-.034*s,.23,.012),
                (-.031*s,.246,.012)],.012,9)
    b.turn('Chrome',0,.092,[(0,.018),(.022,.017),(.026,.01)],10)
    return b
def hexkit(b):
    b.box('Oxblood',0,.011,.017,.146,.028,.024,-.004)
    for j in range(5):
        x=(j-2)*.029
        z=.046+.017*j
        path=[(x,-.03,.016)]+[(x-.011+.011*cos(i*pi/8),z+.011*sin(i*pi/8),.016) for i in range(5)]+[(x-.049,z+.011,.016)]
        b.pipe('Silver',path,.004+.0005*j,6,False)
    for s in (-1,1):b.box('Rubber',.056*s,.011,.006,.021,.026,.012,-.002)
    return b
def flat_driver(b):
    b.rod('Chrome',(0,0,.019),(0,.161,.019),.006,8)
    b.box('Chrome',0,.005,.019,.016,.021,.006,.001)
    b.pipe('Station',[(0,.124,.019),(0,.132,.019),(0,.167,.019),(0,.231,.019),(0,.257,.019)],
           [.014,.019,.014,.019,.014],12)
    b.rod('EdgeBlack',(0,.144,.019),(0,.154,.019),.019)
    b.rod('Tread',(0,.245,.019),(0,.251,.019),.018)
    return b
def oil(b,color='Tide'):
    b.turn(color,0,0,[(0,.036),(.006,.043),(.094,.043),(.117,.038),(.127,.018)],14)
    b.turn('Cream',0,0,[(.026,.0437),(.089,.0437)],14)
    b.turn('Gunmetal',0,0,[(.122,.021),(.14,.021),(.158,.008)],12)
    b.rod('Poppy',(0,0,.15),(.012,0,.188),[.009,.004],8)
    letters(b,'OIL',0,-.043,.06,.023,'Tide',.64,.073)
    return b
def glue(b):
    b.turn('Ink',0,0,[(0,.025),(.104,.026)],12)
    b.turn('Station',0,0,[(.011,.027),(.094,.027)],12)
    b.turn('Poppy',0,0,[(.099,.026),(.108,.025),(.12,.012),(.14,.012)],10)
    return b
def repair_tin(b):
    with b.section('Case'):
        b.box('Tin',0,0,.008,.399,.23,.016,.018)
        for s in (-1,1):
            b.box('Fire',.198*s,0,.042,.009,.221,.069,.002)
            b.box('Fire',0,s*.112,.042,.396,.01,.07,.003)
            b.box('Alloy',s*.122,-.117,.064,.034,.008,.031,-.002)
        b.box('Tin',.058,0,.034,.009,.22,.046,.001)
        with b.at(0,.108,.065,rx=.197):
            b.box('Fire',0,.016,.103,.404,.027,.226,.011)
            b.box('Cream',0,.002,.102,.374,.014,.193,.013)
            letters(b,'PATCH',0,-.005,.149,.047,'Poppy',.72,.077)
            letters(b,'KIT',0,-.005,.061,.042,'Well',.63,.075)
        for i in (-1,1):axle(b,'Steel',.131*i,.074,.084,.132,.011,9)
    with b.section('Patches'):
        with b.at(.124,.036,.016):glue(b)
        b.box('Hub',.12,-.071,.024,.088,.056,.017,.009)
        for j in range(3):
            for i in (-1,1):
                x=-.15+j*.079;y=.048*i
                b.turn('Rubber',x,y,[(.016,.036),(.038,.036)],14)
                b.turn('Paprika',x,y,[(.037,.03),(.04,.03)],14)
                b.turn('RedBrick',x,y,[(.039,.025),(.042,.025)],14)
    return b
def gauge(b,x,y,z,r=.061):
    axle(b,'Rubber',x,z,y-.032,y+.031,r,20)
    axle(b,'Cream',x,z,y-.035,y-.029,r*.866,20)
    for i in range(11):
        t=-.599+i*.4325
        b.rod('Fire' if i<3 else 'Charcoal',radial(x,y-.035,z,r*.69,t),radial(x,y-.035,z,r*.81,t),r*.028,5)
    axle(b,'Steel',x,z,y-.041,y-.034,.009,10)
    b.rod('Poppy',(x,y-.04,z),radial(x,y-.036,z,r*.647,2.146),[.004,.002],7)
    torus(b,'Alloy',x,y-.032,z,r*.914,.004,22,5)
def pump(b):
    with b.section('Pump'):
        b.box('Gunmetal',0,0,.016,.322,.147,.032,-.005)
        for i in (-1,1):
            b.box('Rubber',.101*i,0,.034,.106,.119,.012,.015)
            for k in range(4):b.box('Steel',.101*i,-.042+.028*k,.04,.084,.006,.004,.001)
        b.turn('Steel',0,0,[(.028,.049),(.067,.051),(.127,.039)],14)
        b.turn('Station',0,0,[(.097,.036),(.568,.035)],16)
        b.turn('Chrome',0,0,[(.545,.023),(.802,.023)],12)
        b.turn('Ink',0,0,[(.523,.037),(.573,.037),(.582,.026)],12)
        b.turn('Cream',0,0,[(.252,.0364),(.427,.0364)],18)
        with b.at(0,-.036,.344,ry=-pi/2):letters(b,'AIR',0,0,0,.051,'Tide',.61,.067)
        b.rod('Gunmetal',(-.182,0,.81),(.182,0,.81),.0235,12)
        for s in (-1,1):b.rod('Saddle',(.084*s,0,.81),(.199*s,0,.81),.029,12)
        b.rod('Hub',(0,0,.139),(0,-.073,.17),.016)
        gauge(b,0,-.071,.169,.067)
    with b.section('Hose'):
        b.rod('Gunmetal',(0,0,.113),(.069,0,.113),.014)
        pts=bez((.065,0,.113),(.284,.0,.064),(.196,.024,.631),(.106,.02,.626),11)
        pts+=bez(pts[-1],(.02,.02,.627),(.11,-.024,.451),(.097,-.015,.379),9)[1:]
        b.pipe('Rubber',pts,.009,8)
        b.rod('Gunmetal',pts[-1],(.091,-.014,.326),.016,10)
        b.rod('Brass',(.088,-.014,.333),(.12,-.014,.333),.012,8)
        b.rod('Steel',(.019,0,.36),(.102,-.014,.363),.008,8)
    return b

def vice(b):
    # Top surface anchor. Jaws face the viewer.
    with b.section('Casting'):
        b.turn('Gunmetal',0,0,[(0,.135),(.013,.143),(.044,.131),(.063,.1)],18)
        b.turn('Lacquer',0,0,[(.05,.107),(.071,.109),(.138,.092),(.189,.08)],16)
        b.box('Lacquer',0,-.016,.171,.193,.232,.096,-.016)
        b.box('Chrome',0,.128,.18,.148,.186,.043,-.008)
        b.box('Lacquer',0,.15,.153,.132,.147,.045,-.006)
        b.block('Lacquer',-.116,.116,-.051,.048,.184,.264,-.009)
        b.box('Bearing',0,-.035,.252,.245,.064,.044,-.006)
    with b.section('Screw'):
        b.box('Lacquer',0,-.185,.188,.186,.086,.15,-.012)
        b.box('Hub',0,-.169,.253,.244,.068,.044,-.006)
        axle(b,'Iron',0,.183,-.249,-.091,.028,14)
        axle(b,'Silver',0,.183,-.294,-.238,.045,12)
        b.rod('Chrome',(-.038,-.271,.024),(.027,-.271,.29),.0098)
        for x,z in ((-.038,.024),(.027,.29)):b.oval('Alloy',x,-.271,z,.015,.015,.016,9,6)
    return b
def stand_truer(b):
    with b.section('Jig'):
        b.box('Hub',0,0,.024,.448,.313,.048,-.007)
        b.box('Well',0,0,.055,.236,.228,.046,-.008)
        for s in (-1,1):
            b.pipe('Tide',[(0,s*.097,.054),(-.055,s*.105,.226),(-.018,s*.083,.363),(0,.073*s,.461)],
                   [.024,.019,.017,.015],10)
            axle(b,'Hub',0,.461,.06*s,.089*s,.025,10)
            bolt(b,0,.088*s,.461,s,.012)
            b.rod('Alloy',(-.155,.078*s,.038),(-.147,.058*s,.177),.011)
            axle(b,'Station',-.147,.173,.059*s,.032*s,.007,8)
    return b
def spare(b):
    with b.section('Wheel'):
        wheel(b,0,None,.35)
    b.hints['origins']={'Wheel':(0,0,.35)}
    return b
def road_tire(b,r):
    hoop(b,'Tread',0,0,[(r-.022+.022*cos(i*TAU/10),.025*sin(i*TAU/10)) for i in range(10)],44)
    for s in (-1,1):torus(b,'Sidewall',0,.02*s,0,r-.022,.0063,44,6)
def tire(b):
    with b.at(z=.351):road_tire(b,.351)
    return b
def folded_tube(b):
    for j in range(3):
        line=[(x,y,.017+.03*j) for x,y in rect(.247-.002*j,.116,.041)]
        b.pipe('Rubber',line+[line[0]],.017,8)
    b.box('Oat',0,0,.046,.062,.164,.092,-.009)
    letters(b,'28',0,-.082,.043,.029,'Seal')
    b.rod('Silver',(.06,-.048,.066),(.079,-.089,.118),.006,9)
    b.rod('Ink',(.076,-.085,.11),(.081,-.093,.126),.008,8)
    return b


BENCH=.914
def bench(b):
    with b.section('Frame and cabinets'):
        for i in (-1,1):
            for j in (-1,1):
                b.box('Hearth',1.043*i,.29*j,.034,.137,.134,.068,.015)
                b.box('Oak',1.043*i,.29*j,.441,.101,.098,.824,-.009)
                b.box('Iron',1.043*i,.29*j,.117,.107,.106,.066,.008)
            b.box('Endgrain',1.04*i,0,.721,.109,.664,.18,.008)
        b.box('Hearth',0,0,.729,2.081,.652,.163,-.012)
        b.box('Cut',-.647,.006,.415,.696,.606,.57,-.009)
        for i in range(3):
            z=.227+i*.18
            b.box('Tide',-.648,-.303,z,.676,.061,.165,-.008)
            for x in (-.258,.258):bolt(b,-.647+x,-.331,z,-1,.013)
            b.pipe('Brass',[(-.76,-.332,z+.018),(-.747,-.369,z+.018),(-.56,-.369,z+.018),(-.54,-.332,z+.018)],.0125,7)
        for i in range(4):
            b.box('Oak' if i%2 else 'OakDark',.345,(i-1.5)*.167,.142,1.424,.159,.05,.005)
        for i,x in enumerate([-.714,.002,.708]):
            b.box('PaintBlue' if i==1 else 'Port',x,-.325,.734,.681,.041,.142,-.008)
            b.box('Iron',x,-.351,.741,.131,.021,.062,.004)
            b.box('Brass',x,-.37,.756,.124,.038,.027,-.004)
            b.box('Oat',x,-.376,.725,.067,.036,.017,.002)
        b.box('Bronze',.717,-.349,.742,.133,.021,.069,.004)
    with b.section('Beech top'):
        b.box('Hearth',0,0,.828,2.286,.737,.066,.011)
        for i in range(5):
            b.box(['PaleWood','Cut','BirchPly','PaleWood','Cut'][i],0,(i-2)*.171,BENCH-.039,2.41,.170,.078,-.005)
        # A clamp edge, two broken oil rings, knife nicks and a marked ruler.
        b.box('OldCopper',-1.19,0,.871,.042,.869,.079,.008)
        for i in range(3):
            flat_ring(b,.312+.003*i,-.069-.001*i,BENCH-.0015,.063+.004*i,.0026,'Smudge',21,.12+i*.2,4.64)
        flat_ring(b,.49,.018,BENCH-.0013,.048,.0021,'Smudge',15,-.56,3.58)
        for x,y,ang,d in [(-.68,-.229,.493,.115),(-.627,-.219,.627,.096),(-.633,-.179,.47,.142),
              (.019,-.111,-.207,.217),(.105,-.126,-.32,.083),(.386,-.253,.064,.141),
              (-.671,.076,.27,.109),(-.655,.093,.09,.06),(-.83,-.323,-.173,.157)]:
            scratch(b,(x,y),BENCH,ang,d,.0022,'Rub')
        b.box('Brass',0,-.372,BENCH,.843,.057,.003,.002)
        for i in range(41):
            b.box('Edge',-.40+i*.02,-.391+.006*(i%5==0),BENCH+.001,.0018,.032 if i%5==0 else .017,.002)
        for i in range(4):
            b.box('Hub',.936+i*.052,-.426,.874,.016,.014,.048,.002)
    return b
def pegboard(b):
    with b.section('Board'):
        b.box('BirchPly',0,0,.422,1.83,.078,.844,-.01)
        b.box('Port',0,-.041,.43,1.756,.012,.743,.008)
        for x in (-.869,.869):
            for z in (.087,.753):bolt(b,x,-.045,z,-1,.017)
        for j in range(11):
            for i in range(27):
                if (i in (0,26) and j in (0,10)) or (i%3 and j%2):continue
                axle(b,'Panel',(i-13)*.063,.113+.063*j,-.048,-.0465,.009,6)
        for j in (-1,1):b.box('Ash',j*.859,-.056,.042,.08,.045,.08,.004)
        plate(b,.419,-.057,.677,.682,.151,'TOOLS','Station','Cream')
    with b.section('Tools and hooks'):
        for i,(x,kind,z) in enumerate([(-.701,open_spanner,.273),(-.519,open_spanner,.323),
              (-.282,pliers,.291),(-.064,flat_driver,.338),(.142,hexkit,.244),(.441,pliers,.19),(.681,flat_driver,.197)]):
            with b.at(x,-.065,z,rx=pi/2):kind(b)
            if kind==open_spanner:
                axle(b,'Gold',x,z+.226,-.104,-.04,.014,8)
                axle(b,'Bronze',x,z+.226,-.11,-.1,.02,10)
            elif kind==pliers:
                axle(b,'Gunmetal',x,z+.09,-.085,-.041,.012,10)
                for dx in [-.047,.047]:axle(b,'Rivet',x+dx,z+.132,-.101,-.038,.009,8)
            elif kind==flat_driver:
                axle(b,'Steel',x,z+.105,-.087,-.037,.016,10)
                b.box('Brass',x,-.089,z+.104,.042,.017,.012,.005)
            else:
                for side in (-1,1):axle(b,'Brass',x+side*.051,z+.008,-.087,-.043,.012,8)
        b.box('Hearth',-.355,-.103,.091,.901,.178,.048,.006)
        for i,color in enumerate(('Tide','Steel','Poppy')):
            with b.at(-.669+i*.149,-.127,.115):oil(b,color)
    return b
def paintpot(b,color='PaintBlue'):
    b.turn('Steel',0,0,[(0,.095),(.014,.096),(.018,.089),(.161,.089),(.168,.096),(.179,.096)],18)
    b.turn(color,0,0,[(.035,.09),(.143,.09)],18)
    b.turn('Tin',0,0,[(.178,.086),(.183,.084)],18)
    b.turn(color,0,0,[(.181,.063),(.184,.061)],18)
    pts=[(.093*cos(i*pi/13),-.062*sin(i*pi/13),.12+.109*sin(i*pi/13)) for i in range(14)]
    b.pipe('Hub',pts,.004,7)
    for s in (-1,1):
        b.rod('Alloy',(.082*s,0,.12),(.101*s,0,.12),.011,9)
    return b
def paint_cart(b):
    with b.section('Caster frame'):
        for s in (-1,1):
            for u in (-1,1):
                x=s*.331;y=u*.182
                torus(b,'Rubber',x,y,.058,.04,.018,16,8)
                axle(b,'Hub',x,.058,y-.026,y+.025,.029)
                b.box('Gunmetal',x,y-.018,.093,.037,.019,.085,.002)
                b.box('Tide',x,y,.451,.032,.034,.675,.005)
        for j in range(3):
            z=.128+.302*j
            b.box('Enamel',0,0,z,.772,.479,.035,-.005)
            for s in (-1,1):
                b.box('Rail',.38*s,0,z+.024,.021,.465,.056,.005)
                b.box('Rail',0,s*.229,z+.023,.764,.019,.058,.003)
            b.box('Iron',0,-.24,z+.026,.122,.013,.029,.003)
        b.pipe('Alloy',[(.362,-.156,.75),(.478,-.171,.877),(.493,-.142,.887),(.494,.149,.887),(.477,.172,.877),(.362,.166,.751)],.011,8)
    with b.section('Enamels'):
        for k,color in enumerate(('PaintGold','PaintRust','PaintLeaf','PaintBlue','Cream')):
            x=(k%3-1)*.212
            with b.at(x,.012,.1455+(k//3)*.302):paintpot(b,color)
        with b.at(-.188,.05,.7495):paintpot(b,'PaintGold')
        with b.at(.02,.083,.7495):oil(b)
        b.box('Tin',.155,-.081,.762,.277,.116,.027,.016)
        b.rod('Cut',(.058,-.094,.781),(.194,-.086,.781),.009,8)
        b.box('Alloy',.208,-.086,.782,.052,.048,.015,.004)
        b.box('Gold',.257,-.086,.782,.047,.047,.015,.005)
    return b
def frame_rack(b):
    with b.section('Rack'):
        for s in (-1,1):
            b.box('Gunmetal',s*.851,0,.038,.116,.733,.076,-.012)
            b.rod('Blued',(s*.851,0,.05),(s*.851,0,1.953),.042,12)
            for v in [-1,1]:b.rod('Hub',(s*.851,v*.31,.063),(s*.851,0,.281),.017,9)
        b.rod('Blued',(-.907,0,1.936),(.907,0,1.936),.039,12)
    with b.section('Wet frame'):
        p='PaintLeaf'
        a=(-.044,0,1.415)
        d=(-.436,0,.893)
        e=(-.128,0,.824)
        q=(.551,0,1.307)
        for u,v in [(a,e),(e,(.595,0,1.146)),(q,(.607,0,1.103)),(a,q)]:b.rod(p,u,v,.026,12)
        for s in (-1,1):
            p0=(-.512,s*.073,.893)
            b.rod(p,offset(a,y=.009*s),p0,.016,10)
            b.rod(p,offset(e,y=.042*s),p0,.015,10)
            axle(b,p,p0[0],p0[2],.064*s,.077*s,.026,10)
        axle(b,p,e[0],e[2],-.067,.067,.032)
        for x,z in [(-.042,1.414),(.552,1.307)]:
            b.rod('Tin',(x,0,z),(x,0,1.938),.006,7)
            b.turn('Gunmetal',x,0,[(1.849,.016),(1.907,.016)],9)
            b.turn('Hub',x,0,[(z-.012,.033),(z+.023,.033)],11)
    return b

def helmet(b,color='Fire'):
    # Lattice shell over a recessed lining, chin strap and a short sun peak.
    b.oval('EdgeBlack',0,-.006,.091,.129,.156,.082,18,10)
    form(b,color,[(.043,.13,.152,-.007),(.049,.14,.166,-.006),(.076,.143,.166,-.008),(.081,.139,.16,-.003)])
    hem(b,'Gunmetal',.043,.136,.156,.007,-.008,22)
    for k in range(-3,4):
        x=.036*k
        s=sqrt(1-(x/.142)**2)
        path=[]
        for i in range(13):
            a=pi*i/12
            path.append((x-.004*k*sin(a),-.006-s*.142*cos(a),.066+.104*s*sin(a)))
        b.pipe('Station' if k==0 else color,path,[.0195,.018,.017,.0153,.0142,.0128,.012,.0128,.0142,.0153,.017,.018,.0195],9)
    with b.at(0,-.156,.039,rx=.134):
        b.oval('EdgeBlack',0,0,.0,.115,.054,.011,16,5)
    for side in (-1,1):
        b.pipe('EdgeBlack',[(side*.121,-.035,.052),(side*.086,-.057,.012),(side*.038,-.063,.006)],.006,7)
        b.pipe('Rubber',[(side*.115,.049,.061),(side*.09,.017,.026),(side*.054,.018,.007),(side*.017,-.008,.006)],.006,7)
    b.box('Steel',0,-.061,.008,.094,.021,.016,.005)
    return b
def helmet_tree(b):
    with b.section('Stand'):
        b.turn('Iron',0,0,[(0,.217),(.019,.237),(.053,.172),(.095,.082)],16)
        b.turn('Tide',0,0,[(.071,.053),(.263,.044),(1.73,.039),(1.76,.022)],14)
        b.oval('Brass',0,0,1.739,.055,.055,.055)
        for i in range(5):
            s=(-1)**i
            b.rod('Iron',(0,0,.438+i*.255),(.247*s,0,.473+i*.255),.013,10)
            b.turn('Cut',.247*s,0,[(.469+i*.255,.096),(.49+i*.255,.122)],14)
    with b.section('Loan helmets'):
        for i,shade in [(0,'PaintBlue'),(1,'PaintGold'),(3,'Petrol'),(4,'Fire')]:
            with b.at(.247*(-1)**i,0,.49+i*.255,az=(-1)**i*.21):helmet(b,shade)
    return b
def counter(b):
    with b.section('Cabinets'):
        b.box('Hearth',0,0,.054,1.991,.627,.108,.027)
        b.box('Tide',0,0,.514,2.066,.643,.883,.025)
        for i in range(22):
            b.box('Rail' if i%4 else 'Tide',-.949+i*.0904,-.319,.51,.085,.024,.861,.009)
        for j in (-1,1):
            b.box('Rafter',j*1.021,0,.51,.061,.668,.875,.009)
            b.box('Verdigris',.479*j,.33,.507,.853,.017,.792,.015)
            b.box('Enamel',.479*j,.339,.512,.78,.013,.712,.006)
            b.rod('Brass',(.162*j,.341,.678),(.162*j,.37,.678),.022)
        for z in (.093,.874):b.box('Oak',0,-.33,z,2.05,.052,.077,.01)
        b.box('Cedar',0,0,.969,2.213,.733,.106,-.012)
        b.box('PaleWood',0,0,1.013,2.229,.748,.037,-.006)
        b.box('Gold',0,-.341,.512,1.204,.039,.356,-.009)
        plate(b,0,-.364,.512,1.158,.307,'BIKE HIRE','Well','Linen')
    return b

def key_board(b):
    with b.section('Oak frame'):
        b.box('Oak',0,0,.553,1.332,.086,1.106,-.011)
        b.box('Panel',0,-.051,.556,1.224,.027,1.026,.018)
        b.box('OldCopper',0,-.106,.045,1.241,.172,.038,.004)
        plate(b,0,-.068,.956,.827,.157,'RETURNS','Ochre','Cream')
    with b.section('Keys'):
        for k in range(12):
            x=(k%4-1.5)*.283
            z=.798-.238*(k//4)
            axle(b,'Brass',x,z,-.12,-.063,.011,8)
            if k in (1,5,6,11):continue
            torus(b,'Brass',x,-.101,z-.017,.025,.004,12,5)
            b.box('Station' if k%3 else 'Clay',x-.015,-.107,z-.079,.117,.017,.091,.016)
            letters(b,f'{k+1:02}',x-.015,-.116,z-.08,.046,'Linen',.71,.085)
            torus(b,'Silver',x+.018,-.098,z-.052,.015,.003,10,5)
            b.rod('Alloy',(x+.018,-.092,z-.066),(x+.03,-.092,z-.156),.006,6)
            b.box('Chrome',x+.04,-.094,z-.143,.024,.007,.022,.002)
    return b
def desk_bell(b):
    b.turn('Ink',0,0,[(0,.094),(.009,.099),(.022,.087),(.029,.057)],20)
    b.turn('Brass',0,0,[(.026,.079),(.031,.084),(.052,.08),(.084,.062),(.097,.034),(.102,.017)],24,True)
    b.turn('Chrome',0,0,[(.098,.008),(.12,.007),(.125,.021),(.13,.02)],10)
    b.band('Gold',0,0,.041,.081,.005,20,5)
    return b
def routes(b):
    with b.section('Case'):
        b.box('Saddle',0,0,.02,.39,.26,.04,.019)
        for j in (-1,1):
            with b.at(.095*j,0,.025,ry=.101*j):
                b.box('Mallow',0,0,.01,.184,.237,.02,-.003)
                b.box('Cream',0,0,.02,.181,.232,.009,-.003)
                for k in range(6):
                    b.box('Tide' if k==0 else 'Canvas',-.017,.079-k*.033,.024,.094 if k%2==0 else .113,.007,.002)
                    b.box('Seal' if k%2 else 'Lake',.056,.079-k*.033,.024,.016,.012,.002)
        b.rod('Station',(.087,-.1,.053),(.145,.081,.05),.006,6)
    return b


def wheel_bin(b):
    with b.section('Floor rack'):
        for s in (-1,1):
            b.box('Well',0,.249*s,.048,1.272,.093,.096,.009)
            b.box('Well',.578*s,0,.059,.089,.589,.093,.004)
        for i in range(7):
            x=-.474+i*.158
            b.pipe('Tin',[(x,-.257,.051),(x,-.221,.261),(x,-.151,.305),(x,.147,.305),
                          (x,.254,.261),(x,.257,.051)],.014,8)
        plate(b,0,-.305,.049,.59,.089,'TYRES','Tide','Sash')
    with b.section('Tyres'):
        for i in (0,1,3,4,5):
            with b.at((i-2.5)*.158,0,.3809,az=pi/2,rx=.052 if i%2==0 else -.044):
                road_tire(b,.351)
    return b
def pamphlet(b):
    b.box('Oak',0,0,.028,.467,.239,.056,.009)
    for s in (-1,1):b.box('OldCopper',.224*s,0,.134,.019,.234,.252,.007)
    b.box('Rafter',0,.111,.139,.454,.022,.242,.004)
    for j in range(3):
        y=.068-.074*j
        b.box('Rafter',0,y-.036,.118-.028*j,.431,.016,.173-.045*j,.002)
        for i in range(3):
            with b.at(.138*(i-1),y,.051,az=.024*(i-j),rx=-.036):
                b.box(['Cornsilk','LakeBlue','Marsh'][(i+j)%3],0,0,.128-.028*j,.127,.047,.258-.056*j,.009)
                b.box('Wash',0,-.023,.218-.056*j,.102,.007,.043,.003)
                b.box('Tide',0,-.025,.218-.056*j,.071,.005,.013,.003)
    return b
def sampleboard(b):
    b.box('Cedar',0,0,.481,1.362,.089,.962,.01)
    b.box('Plaster',0,-.045,.477,1.289,.021,.878,.016)
    letters(b,'ENAMEL',0,-.059,.814,.083,'PumpBlue',.82,.082)
    for j in range(3):
        for i in range(6):
            x=(i-2.5)*.199;z=.192+.218*j
            m=('PaintBlue','LightBlue','PumpBlue','Petrol','Verdigris','PaintLeaf','Fire','Seal','Poppy',
               'Pimento','RidgeRed','Tartan','Station','Sunshine','Sash','Lemon','Cornsilk','Honey')[i+6*j]
            if m=='Sunshine':m='Gold'
            b.box(m,x,-.068,z,.149,.04,.152,-.013)
            bolt(b,x,-.086,z+.047,-1,.009)
    return b

def mapboard(b):
    with b.section('Board'):
        b.box('OldCopper',0,0,.541,1.544,.099,1.082,.019)
        b.box('Well',0,-.043,.537,1.479,.032,1.025,.012)
        b.box('Chart',0,-.062,.461,1.392,.023,.767,.008)
        letters(b,'LAKE ROUTES',0,-.06,.939,.103,'Sash',.863,.069,.41)
        for s in (-1,1):
            for v in (-1,1):bolt(b,s*.671,-.072,.46+v*.349,-1,.009,'Brass')
    with b.section('Route'):
        b.profile('LakeBlue',[(-.672,.113),(.08,.113),(-.086,.279),(-.316,.313),(-.446,.552),(-.672,.615)],-.076,-.068)
        for i in range(4):
            b.box('Land',.114+.133*i,-.074,.685-.039*i,.067,.007,.113,.002)
            b.box('OldCopper',.112+.133*i,-.074,.603-.039*i,.018,.008,.064,.001)
        pts=[(-.518,.641),(-.322,.727),(-.091,.714),(.031,.515),(.289,.509),(.516,.417),(.596,.161),(.24,.182),(.131,.319),(-.205,.414)]
        pts.append(pts[0])
        for a,d in zip(pts,pts[1:]):b.rod('Tide',(a[0],-.081,a[1]),(d[0],-.081,d[1]),.012,7)
        for k in (0,3,6,7,9):axle(b,'Poppy',*pts[k],-.091,-.073,.028,11)
        bike_badge(b,-.45,-.0776,.214,.252,'Cream')
    return b
def round_table(b):
    b.turn('Well',0,0,[(0,.245),(.021,.251),(.061,.169),(.079,.099),(.112,.066),(.56,.051),(.668,.117),(.695,.18)],18)
    b.turn('Cut',0,0,[(.679,.338),(.697,.455),(.739,.449),(.75,.426)],28)
    b.band('Bronze',0,0,.717,.45,.006,32,6)
    b.turn('PaleWood',0,0,[(.747,.416),(.7503,.408)],28)
    return b
def mug(b):
    # A single closed profile with a hollow mouth.
    b.turn('Cream',0,0,[(0,.047),(.011,.055),(.121,.063),(.128,.061),(.128,.054),(.119,.052),(.024,.044)],20)
    b.turn('Tea',0,0,[(.022,.044),(.112,.052)],20)
    b.band('BlueTile',0,0,.113,.062,.004,18,6)
    line=[(.053+.048*sin(i*pi/12),0,.073+.037*cos(i*pi/12)) for i in range(13)]
    b.pipe('BlueTile',line,.008,8)
    return b
def club_chair(b):
    for i in (-1,1):
        for j in (-1,1):
            a=(.213*i,.212*j,.018)
            b.box('Rafter',a[0],a[1],.019,.048,.048,.038,.005)
            b.rod('Rafter',a,(.172*i,.168*j,.441),.024,10)
        b.rod('Oak',(.171*i,.164,.404),(.184*i,.256,.872),.0215,10)
    b.box('Oak',0,0,.408,.473,.466,.062,-.012)
    b.box('Fire',0,-.018,.45,.469,.436,.06,-.013)
    with b.at(0,.239,.782,rx=-.207):
        b.box('Oak',0,0,0,.467,.042,.191,-.008)
        b.box('Hide',0,-.02,.0,.414,.037,.146,-.007)
    return b
def cabinet(b):
    b.box('Cut',0,.173,.735,1.336,.036,1.439,.004)
    for s in (-1,1):b.box('Rafter',.659*s,0,.739,.077,.389,1.478,.007)
    for j in range(4):
        z=.144+.412*j
        b.box('Alder',0,0,z,1.338,.389,.033,.004)
        if j<3:
            for i in (range(6) if j!=1 else [0,1,4,5]):
                x=(i-2.5)*.195
                b.box(['PaintBlue','Lemon','Putty','Tide','LightBlue','Hide'][(i+j)%6],x,0,z+.118,.171,.298,.21,-.011)
                b.box('Linen',x,-.143,z+.117,.118,.032,.056,.004)
                b.box('Steel',x,-.164,z+.118,.046,.021,.016,.002)
            if j==1:
                with b.at(-.034,0,z+.0165):folded_tube(b)
    b.box('Tide',0,0,1.467,1.435,.438,.063,-.011)
    return b
def cat(b):
    # Curled up with one eye on the counter.
    b.oval('Cat',-.008,.033,.099,.223,.139,.099,18,10)
    with b.at(-.111,-.049,.171,az=-.171,rx=.081,ry=-.089):
        b.oval('Cat',0,0,0,.127,.108,.107,18,10)
        for s in (-1,1):
            b.oval('CatChest',s*.024,-.092,-.024,.042,.021,.032,10)
            # Tufted outer ear sweeps back and pinches to a round tip.
            rings=[(.069,-.006,.026,.054,.045),(.083,-.01,.072,.042,.035),
                   (.098,-.005,.118,.024,.02),(.106,.002,.146,.008,.007),(.106,.003,.15,.003,.003)]
            b.loft('Cat',[[(cx*s+rx*u,cy+ry*v,z) for u,v in ring(11)] for cx,cy,z,rx,ry in rings],True)
            folds=[(.078,-.038,.069,.021,.008),(.083,-.039,.079,.025,.009),
                   (.094,-.028,.107,.014,.006),(.102,-.015,.13,.003,.003)]
            b.loft('ClayRim',[[(cx*s+rx*u,cy+ry*v,z) for u,v in ring(10)] for cx,cy,z,rx,ry in folds],True)
            b.pipe('Eye',[(s*.021,-.106,.006),(s*.047,-.1,.014),(s*.072,-.087,.007)],.0054,6)
            b.oval('CatStripe',s*.038,-.088,.049,.008,.009,.022,9,5)
        b.oval('Cheek',0,-.117,-.016,.014,.011,.009,8,5)
    for x in (.008,.065,.125):
        rx=(x+.008)/.223
        zz=.099+.099*sqrt(1-rx*rx)
        b.oval('CatStripe',x,.058,zz-.009,.012,.075,.012,9,5)
    for i in range(2):b.oval('CatChest',-.141+.074*i,-.113,.036,.041,.074,.036,11,6)
    path=bez((.128,.101,.09),(.351,.067,.05),(.201,-.192,.045),(.01,-.087,.05),13)
    b.pipe('Cat',path,[.034-i*.00075 for i in range(14)],10)
    b.oval('CatChest',*path[-1],.031,.026,.024,10,6)
    for j in (4,7,10):sleeve(b,'CatStripe',path[j],path[j+1],.13,.86,.035-.00075*j,9)
    return b

