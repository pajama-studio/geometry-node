"""Eight new residents at the village green. Hand frames and held props share coordinates."""
from townspeople import *
from hands import stick,greet,easy,carry,both,invite,support
PALETTE.update(Conductor='1D394C',SoloRed='992F38',Columbine='BF5573',Tulip='D66C48',
    JacketCyan='338294',WalkerGold='CC873A',PicnicVest='3C706D',ReaderSuit='806044',
    GalleryBlue='426381',BerryJam='682F43',Candied='ED775D',Parade='97B9A6',CoralRibbon='B82F29',
    SpruceCoat='3D6C63',BandPolish='E3AC4F',Baton='F9E5C8',Fuchsia='BF4464')
VISITORS=['Conrad-Conductor','Alma-Soloist','Bo-Balloons','Celia-Painter',
          'Lewis-Reader','Lina-Sundae','Theo-Picnic','Joy-Walker']
NAMES.extend(VISITORS)
BIO.extend(['Bandmaster lifting the baton on an upbeat.','Singer with a ribbon microphone and a welcoming hand.',
    'Balloon carrier with three strings tied to a bobbin.','Painter balancing a loaded palette and a fine brush.',
    'Reader in round spectacles balancing an open book.','Visitor with a three-scoop ice cream and a raised hand.',
    'Walker carrying a lidded picnic hamper.','Dog walker with a looped lead and a treat on her palm.'])
HAIR.extend(['AshGrey','CoffeeBrown','HairRed','HairBlack','Ginger','HairBrown','HairBlack','HairBrown'])
OUTFIT.extend(['Conductor','SoloRed','JacketCyan','GalleryBlue','ReaderSuit','Parade','PicnicVest','WalkerGold'])
LINING.extend(['BandPolish','Poppy','Silk','Sky','HoneySilk','CoralRibbon','Harp','SpruceCoat'])
LEG.extend(['Conductor','BerryJam','Claret','SpruceCoat','Forest','Candied','MillerBlue','SpruceDoor'])
SCALE.extend([1.013,1.005,.966,.988,1.06,.943,1.048,.994])
TURN.extend([(-.318,.114,.01),(.209,-.081,-.051),(.313,-.188,.066),(.394,.191,-.026),
             (.045,.371,.081),(-.358,.164,-.093),(-.182,.047,.049),(.322,.297,.023)])
HAND_SIZE.extend([1.015,.984,.953,.974,1.039,.932,1.034,.971])
POSES.extend([
    [stick(-1,.437,-.437,1.282,.36,.033),invite(1,.332,-.444,1.207,.198,'wave')],
    [greet(-1,1.365,-.013),stick(1,.211,-.407,1.217,-.363)],
    [easy(-1),stick(1,.41,-.354,1.157,.253,.035)],
    [stick(-1,.351,-.415,1.209,.08,.012),support(1,.299,-.425,1.028,-.149)],
    both(-.407,1.079,.339,.546),
    [stick(-1,.329,-.391,1.097,-.184,.005),greet(1,1.488,-.041)],
    [carry(-1,.534,-.169,.931),invite(1,.335,-.449,1.137,.116,'wave')],
    [carry(-1,.455,-.143,.939),support(1,.377,-.384,.958,.207)]
])
def hats(b,j):
    if j==16:
        with b.at(.003,.041,.106,rx=.083):
            body(b,'Conductor',[(-.022,.197,.19),(.067,.219,.211),(.274,.202,.201),(.293,.184,.183)],21)
            rib(b,'BandPolish',.084,.219,.213,.013)
            rib(b,'Brass',.26,.209,.203,.011)
            b.oval('Soot',0,-.18,.041,.214,.139,.026)
            with b.at(0,-.21,.162,rx=pi/2):b.band('Gold',0,0,0,.052,.016,15,6)
            b.rod('Cream',(0,-.152,.274),(.041,-.146,.414),.024)
            b.oval('CoralRibbon',.031,-.139,.454,.073,.074,.149)
    elif j==17:
        with b.at(0,0,.123,rx=.279,ry=-.194):
            rib(b,'Columbine',0,.218,.197,.019)
            for i,(u,v) in enumerate(ring(5)):
                b.oval('CoralRibbon',-.171+u*.051,-.111,.026+v*.054,.048,.031,.049)
            b.oval('Butterfly',-.171,-.141,.035,.042,.037,.041)
    elif j==18:
        with b.at(0,.013,.197,rx=-.009,ry=.121):
            body(b,'Cedar',[(-.016,.291,.298),(.014,.304,.31),(.027,.22,.228),(.175,.201,.204),(.181,.187,.188)],22)
            rib(b,'Silk',.072,.218,.221,.027)
            rib(b,'CoralRibbon',.109,.214,.211,.009)
    elif j==19:
        with b.at(.057,.014,.201,rx=.149,ry=.331):
            body(b,'GalleryBlue',[(-.046,.206,.184),(.032,.234,.216),(.057,.248,.233),(.107,.176,.144),(.123,.061,.058)],21)
            b.rod('Harp',(0,0,.112),(0,.019,.167),.019)
    elif j==20:
        with b.at(.016,.003,.161,rx=.011):
            body(b,'ReaderSuit',[(-.009,.208,.194),(.043,.242,.239),(.169,.221,.226),(.213,.255,.239),(.231,.247,.217)],25)
            rib(b,'Walnut',.041,.23,.238,.028)
            b.oval('ReaderSuit',0,0,.004,.293,.314,.021,19,7)
    elif j==21:
        with b.at(0,.041,.153,rx=-.291):
            rib(b,'CoralRibbon',.014,.217,.229,.018)
            for s in (-1,1):
                b.rod('CoralRibbon',(.172*s,0,.012),(.218*s,0,.019),.017)
            for s in (-1,1):
                with b.at(-.138+s*.053,-.166,.108,az=.21,ry=.519*s):
                    b.oval('CoralRibbon',0,0,0,.063,.043,.093)
            b.oval('Candied',-.126,-.163,.071,.049,.054,.051)
            b.rod('CoralRibbon',(-.122,-.163,.044),(-.137,-.171,.008),.017)
    elif j==22:
        with b.at(0,.022,.17,ry=.031,rx=-.069):
            picture_hat(b,j,'Maple','PicnicVest','Oat',.337)
    elif j==23:
        with b.at(.017,.009,.151,ry=.073):
            body(b,'SpruceCoat',[(-.014,.211,.217),(.057,.22,.217),(.116,.181,.17),(.164,.059,.061)],21)
            for i in range(17):
                a=i*TAU/17
                b.rod('SpruceCoat',(.226*cos(a),.212*sin(a),-.006),(.097*cos(a),.095*sin(a),.146),.021)
            rib(b,'WalkerGold',.023,.228,.224,.024)
            b.oval('Harp',0,0,.201,.067,.062,.064)
def dressing(b,j):
    if j==16:
        for s in (-1,1):
            b.box('BandPolish',s*.209,0,1.254,.114,.131,.051,.019)
            for i in range(5):
                b.rod('Brass',(s*.247,(i-2)*.023,1.261),(s*.272,(i-2)*.026,1.137),.009,6)
        for i in range(3):
            z=.841+.062*i
            b.box('BandPolish',0,-.167,z,.211,.014,.012,.004)
            for s in (-1,1):b.oval('Brass',.107*s,-.166,z,.015,.013,.017)
    elif j==17:
        for z,a,d in [(.357,.309,.253),(.422,.291,.241),(.476,.275,.22)]:
            rib(b,'SoloRed',z,a,d,.024)
        for i in range(12):
            a=i*.207-1.137
            b.oval('Towel',.192*sin(a),-.176*cos(a),1.229-.057*cos(a),.014,.018,.018,8,5)
        b.pipe('Gold',[(.192*sin(a),-.176*cos(a),1.229-.057*cos(a)) for a in [i*.207-1.137 for i in range(12)]],.006)
        rib(b,'Harp',.842,.219,.178,.014)
    elif j==18:
        for i in range(4):
            rib(b,'CoralRibbon' if i%2 else 'Cream',.885+.062*i,.216,.169,.014)
        b.box('Towel',-.094,-.178,1.074,.123,.016,.053,.01)
    elif j==19:
        for i,(x,z) in enumerate([(-.016,.841),(.092,1.071),(.034,1.047),(-.041,.915)]):
            b.oval(('Honeysuckle','JacketCyan','Moss','Briar')[i],x,-.202 if i==0 else -.184,z,.019,.015,.01+i*.005)
        b.rod('Cedar',(-.076,-.193,.811),(-.049,-.204,.957),.009)
    elif j==20:
        b.pipe('Harp',[(-.076,-.164,1.117),(-.127,-.166,.977),(-.166,-.159,.983),(-.183,-.15,1.079)],.008)
        with b.at(.113,-.153,1.098,rx=pi/2):b.band('Harp',0,0,0,.041,.01,13,5)
    elif j==21:
        rib(b,'CheckCream',.428,.281,.224,.019)
        for i in range(13):
            a=i*TAU/13
            b.oval('Sailcloth',.276*cos(a),.213*sin(a),.477,.021,.021,.021,8,5)
        rib(b,'LeafGold',.787,.211,.165,.019)
    elif j==22:
        b.box('Linen',0,-.148,1.147,.174,.042,.141,.066)
        rib(b,'Leather',.766,.22,.167,.023)
        b.box('Brass',0,-.182,.761,.076,.028,.063,.012)
        for s in (-1,1):b.box('Cream',s*.116,-.133,.957,.101,.034,.096,.007)
    else:
        rib(b,'RainGreen',1.239,.184,.144,.035)
        b.pipe('SpruceDoor',[(.108,-.109,1.218),(-.024,-.18,1.216),(-.083,-.189,1.14),(-.105,-.174,1.006)],[.052,.072,.061,.046])
        b.box('Harp',-.107,-.175,1.013,.09,.073,.026,.012)
def sunday_props(b,j):
    if j==16:
        p=rod_origin(b,j,-1,'MusicWalnut',.106,.119)
        with b.at(*p):
            b.rod('Harp',(0,0,.098),(0,0,.129),.016)
            b.pipe('IvoryKey',[(0,0,.102),(.009,0,.271),(.043,-.064,.531)],[.011,.009,.004],9)
    if j==17:
        p=rod_origin(b,j,1,'CastIron',.119,.159)
        with b.at(*p):
            b.turn('Brass',0,0,[(.112,.023),(.165,.025),(.181,.037)],12)
            b.box('Pewter',0,0,.243,.127,.112,.179,-.029)
            for t in (-1,1):
                for k in range(5):b.box('AutoBlack',0,.056*t,.243+.023*(k-2),.091,.014,.011,.005)
            b.box('Brass',0,-.061,.243,.014,.013,.139,.004)
    if j==18:
        p=rod_origin(b,j,1,'Maple',.126,.132)
        with b.at(*p):
            b.turn('Brass',0,0,[(.124,.031),(.142,.026),(.157,.013)],9)
            for q,(x,y,z,r,c) in enumerate([(.37,.033,1.193,.193,'Candied'),(-.009,-.092,1.591,.249,'Butterfly'),(-.15,.046,1.037,.198,'Parade')]):
                b.pipe('Towel',[(0,0,.144),(x*.486-.026,y*.443,.546),(x,y,z-r*1.137)],.0041,6)
                b.oval(c,x,y,z,r,r,r*1.174,16,11)
                b.oval('Towel',x-.056,y-r*.873,z+r*.397,.031,.021,.063)
                b.turn(c,x,y,[(z-r*1.306,.039),(z-r*1.111,.017)],8)
    if j==19:
        p=rod_origin(b,j,-1,'Bark',.111,.327)
        with b.at(*p):
            b.turn('Brass',0,0,[(.291,.016),(.355,.017)],9)
            b.turn('Cream',0,0,[(.351,.021),(.389,.027),(.413,.008)],9)
            b.oval('Poppy',0,0,.407,.014,.016,.022)
        with b.at(*flat_palm(b,j,1)):
            body(b,'Maple',[(0,.157,.112),(.017,.181,.142),(.031,.176,.135)],19)
            for i in range(6):
                t=i*.814
                b.oval(('Cream','JacketCyan','Poppy','Harp','LindenLeaf','Lilac')[i],.112*cos(t),.086*sin(t),.031,.034,.027,.014,9,5)
    if j==20:
        p=flat_palm(b,j,-1)
        w=.513
        h=max(v.z for v in b.layers['Left hand'][0] if abs(v.x)<w/2+.0001 and abs(v.y-p.y)<.151)
        with b.at(0,p.y,h-.00115):
            b.box('Briar',0,0,.009,w,.317,.018,.009)
            for s in (-1,1):
                b.box('Ruffle',.132*s,0,.039,.243,.299,.049,.009)
                b.box('Cream',.132*s,0,.067,.241,.287,.009,.009)
                for i in range(7):
                    b.box('BrownCoat',.132*s,(i-3)*.031,.071,.164 if i!=0 else .117,.006,.004)
            b.box('Harp',-.051,-.166,.047,.017,.091,.022)
    if j==21:
        p=rod_origin(b,j,-1,'Cumin',.104,.101)
        with b.at(*p):
            b.turn('Honey',0,0,[(.095,.013),(.168,.08),(.201,.084)],13)
            b.band('Basting',0,0,.181,.081,.009)
            for i,c in enumerate(('Cream','Rose','Mint')):
                b.oval(c,.011*sin(i*3.71),0,.219+i*.084,.081,.083,.071,13,8)
            b.oval('Cherry',0,0,.451,.021,.023,.022)
    if j in (22,23):
        p=rod_origin(b,j,-1,'Leather',.119,.119)
        with b.at(*p):
            for s in (-1,1):b.rod('Leather',(0,.109*s,0),(0,.177*s,-.152),.014)
            if j==22:
                b.box('Rush',0,0,-.291,.313,.481,.293,-.032)
                for i in range(6):b.box('Cedar' if i%2 else 'Maple',0,0,-.194-.04*i,.329,.493,.016,.036)
                b.box('Honeysuckle',0,0,-.158,.362,.517,.063,-.013)
                for s in (-1,1):
                    b.box('Towel',0,.13*s,-.158,.368,.044,.077,-.009)
                    b.box('Leather',0,.102*s,-.269,.336,.04,.313,-.011)
                    b.box('Brass',-.177,.103*s,-.233,.036,.046,.057,.006)
            else:
                for x in (-.024,.018):
                    with b.at(x,0,-.276,az=pi/2,rx=pi/2):
                        b.band('SpruceCoat',0,0,0,.192,.021,20,6)
                b.rod('Brass',(-.043,.181,-.181),(.041,.181,-.181),.023)
                with b.at(-.039,-.021,-.514,az=pi/2,rx=pi/2):
                    b.band('Harp',0,0,0,.056,.011,16,6)
        if j==23:
            with b.at(*flat_palm(b,j,1)):
                b.box('Towel',0,0,.005,.158,.123,.01,.024)
                b.box('Honey',0,.014,.027,.104,.029,.039,.01)
                for a in (-1,1):
                    for s in (-1,1):b.oval('Honey',.056*a,.014+.016*s,.029,.022,.023,.018)
def visitor(b,j):
    with b.section('Work clothes'):
        wardrobe(b,j)
        dressing(b,j)
    with b.section('Portrait'):
        with b.at(0,-.017,1.493,*TURN[j]):
            portrait(b,j)
            hats(b,j)
    with b.section('Sleeves'):
        for s,spec in zip((-1,1),POSES[j]):sleeves(b,j,s,spec)
    with b.section('Carried goods'):sunday_props(b,j)
    for vs,*_ in b.layers.values():
        for pt in vs:pt*=SCALE[j]
for q,n in enumerate(VISITORS):
    common(n,'People',BIO[q+16])(lambda b,j=q+16:visitor(b,j))
