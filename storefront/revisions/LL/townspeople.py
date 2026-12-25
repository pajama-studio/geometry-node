"""Original residents of the eight locations and the central green. Separate portraits, clothing, sleeves, five-digit hands and held objects."""
from joinery import *
from hands import POSES,hand,HAND_SIZE
from postoffice import envelope_face
from tailors import spool
from photoatelier import lens
from glasshouse import flowerpot
PALETTE.update(SageCoat='557960',Pilot='233749',RussetCoat='994D34',BoneCoat='EFF0DF',
    PeaCoat='336874',Bracken='586B3B',MillerBlue='334F5C',ApronBlue='4A7C8A',
    Traveller='973B4D',SilkRose='E89B87',PostJacket='305675',BrownCoat='704336',
    HairBrown='6A3824',HairRed='99432A',HairBlack='302526',AshGrey='8F7566',Ginger='A9552B',
    IvyGreen='315A44',GreenCoat='226252',Pinafore='ECC387',SandBoots='9A5932',CharcoalCoat='45494A',
    CameraCoat='4B3543',Eggplant='6A4462',PowderBlue='88ADAE',PaleLilac='E0B3BC',Maroon='7C2B30',
    Wool='B98950',Tie='C0523E',HotelRed='963134',Bellhop='8A3235',Skirt='384A57',HatBlue='446F7E',
    PlaitBand='D49942',RainGreen='648A61',RiverMint='94B6A1',Field='76913D',WeatherBlue='6D9190')
NAMES=['Silas-Signal','Ada-Boarding','Iris-Delivery','Jules-Sorting','Liv-Binder','Otto-Printer',
       'Nell-Gardener','Remy-Botanist','Sol-Miller','Wren-Baker','Kit-Photographer','June-Sitter',
       'Bram-Tailor','Mai-Dressmaker','Ellis-Porter','Flora-Host']
BIO=['Stationmaster with a signal paddle and an outstretched hand.','Passenger offering a ticket, with a ribboned hat box.',
     'Postal carrier with an addressed envelope and a leather dispatch pouch.','Post clerk carrying twine-wrapped parcels in both hands.',
     'Bookbinder showing a volume with a finishing brush in the other hand.','Pressman holding a wood-handled ink brayer.',
     'Greenhouse gardener with a copper watering can.','Botanist carrying a tray of tender cuttings.',
     'Miller with a grain measure and one hand raised in greeting.','Baker presenting a board of fresh bread.',
     'Portrait photographer with a cable shutter release and a neck camera.','Studio sitter with a posy and a clasp purse.',
     'Tailor with a roll of pattern paper and a draped measuring tape.','Dressmaker sorting silk reels and a seam roll.',
     'Hotel porter carrying a guest case and offering a brass key.','Host greeting guests with a two-piece tea service.']
HAIR=['HairBlack','Ginger','HairBrown','HairBlack','HairRed','AshGrey','HairBlack','HairBrown',
      'CoffeeBrown','Curls','Toffee','HairBlack','AshGrey','HairBlack','Ginger','HairBrown']
OUTFIT=['Pilot','Traveller','PostJacket','Whitewash','IvyGreen','PowderBlue','ApronBlue','SageCoat',
        'Wool','BoneCoat','CameraCoat','Eggplant','CharcoalCoat','SilkRose','Bellhop','PeaCoat']
LINING=['LeafGold','SilkRose','PostRed','InkBlue','Cream','InkTeal','Egg','Mint','Claret','LeafGold',
        'Cornice','PaleLilac','Brass','Briar','LeafGold','Whitewash']
LEG=['Navy','Skirt','Cloth','Walnut','SageCoat','InkBlue','Cedar','Tweed','MillerBlue','Cellar','Pitch','Briar','Soot','Briar','Navy','PetrolBlue']
SCALE=[1.058,.969,.989,1.023,.963,1.055,.978,1.004,1.068,.975,1.013,.946,1.025,.992,1.041,.97]
TURN=[(.21,.01,.013),(-.347,.129,.011),(.227,.101,-.05),(-.076,.158,.013),(-.206,.248,.005),(-.332,.061,.036),
      (-.348,.068,.109),(.121,.19,.036),(.33,-.036,.041),(.165,.121,-.041),(-.208,.048,-.076),
      (-.176,.046,.039),(.356,.163,.027),(-.124,.167,-.088),(.333,.112,-.049),(.228,.024,.016)]
def skin(j):return 'Skin'+(str(j%8+1) if j%8 else '')
def cap_hat(b,j,cloth,trim,badge,visor=True):
    body(b,cloth,[(-.023,.196,.192),(.047,.219,.221,-.013),(.108,.254,.229,-.016),
         (.134,.247,.228,-.018),(.153,.201,.199,-.01),(.174,.07,.093)],24)
    if visor:
        b.oval('Sole',0,-.154,-.002,.21,.143,.022,21,6)
        b.oval('Leather',0,-.186,.011,.191,.108,.014,16,6)
    rib(b,trim,.032,.22,.216,.017,-.009)
    rib(b,trim,.123,.252,.23,.008,-.02)
    if badge=='letter':envelope_face(b,0,-.253,.083,.109,.069,'Brass','Pilot',False)
    else:
        with b.at(0,-.239,.081,rx=pi/2):
            b.turn('Brass',0,0,[(-.036,.046),(.006,.046),(.012,.04)],10)
            b.oval(badge,0,0,.015,.027,.026,.01,9,5)
def picture_hat(b,j,straw,band,trim,r=.315):
    body(b,straw,[(-.041,.179,.175),(-.03,r-.005,r-.008),(-.018,r,r),(-.006,r*.736,r*.742),
        (.099,.203,.21),(.135,.177,.172),(.147,.101,.094)],28)
    rib(b,trim,-.021,r,r,.008)
    body(b,band,[(.006,max(.226,r*.735),max(.232,r*.744)),(.014,max(.225,r*.73),max(.231,r*.737)),
          (.057,max(.222,r*.677),max(.225,r*.682))],28)
    rib(b,trim,.057,max(.222,r*.677),max(.225,r*.682),.005)
    for u in (-1,1):
        with b.at(.177+u*.03,-.164,.04,az=u*.454,ry=u*.314):
            b.oval(band,0,0,0,.054,.025,.039)
    b.oval(trim,.174,-.188,.044,.027,.019,.025)
    if j==11:
        for t,c in [(-.23,'Daisy'),(.2,'SilkRose')]:
            b.pipe(c,[(.164+t*.023,-.158,.049),(.217+t*.041,-.111,.158),(.248+t*.19,-.066,.281)], [.014,.026,.004],8)
    if j==6:
        rib(b,'Oat',.079,.217,.219,.006)
def bonnet(b,j):
    if j in (0,2):
        with b.at(0,0,.138,az=-.06 if j else .02,rx=-.037 if j else .013,ry=.058 if j else 0):
            cap_hat(b,j,OUTFIT[j],LINING[j],'letter' if j else 'PostRed')
    if j in (1,6,11):
        with b.at(0,.016,.168,az=-.25 if j==11 else -.068,rx=-.091,ry=.103 if j==1 else -.075):
            picture_hat(b,j,'Ash' if j==6 else 'Lace' if j==1 else 'Eggplant',
                'IvyGreen' if j==6 else 'Traveller' if j==1 else 'SilkRose','Brass' if j!=11 else 'PaleLilac',.342 if j in (6,11) else .307)
    if j==8:
        with b.at(.008,-.014,.111,rx=-.04,ry=.08):
            b.oval('MillerBlue',0,0,.066,.239,.241,.137,18,9)
            b.oval('MillerBlue',0,-.147,.036,.215,.171,.056,16,6)
            rib(b,'Cloth',.045,.222,.221,.013)
            b.oval('Brass',0,0,.198,.021,.022,.017)
    if j==9:
        with b.at(0,.031,.147,rx=-.094,ry=.029):
            body(b,'BoneCoat',[(-.052,.215,.212),(.059,.214,.217),(.115,.222,.234),(.24,.108,.093)],20)
            for i,(u,v) in enumerate(ring(8)):
                b.oval('Cream',.152*u,.139*v,.155+.019*cos(2.7*i),.106,.101,.114+.033*sin(2*i),12,7)
            b.oval('Cream',0,0,.212,.18,.153,.105)
            rib(b,'Oat',-.01,.216,.217,.011)
    if j==10:
        with b.at(-.026,.014,.147,rx=-.074,ry=-.216):
            body(b,'Briar',[(-.056,.187,.184),(-.036,.211,.212),(.046,.264,.251),(.103,.227,.228),(.152,.076,.083)],21)
            rib(b,'CameraCoat',-.031,.212,.212,.014)
            b.rod('Briar',(0,0,.121),(-.007,.019,.176),.021,8)
    if j==14:
        with b.at(0,.031,.143,rx=.034,ry=.074):
            b.turn('Bellhop',0,0,[(-.026,.187),(-.001,.196),(.158,.202),(.177,.179)],20)
            for z in (.014,.144):b.band('LeafGold',0,0,z,.2,.013,20)
            with b.at(0,-.195,.084,rx=pi/2):
                b.turn('Brass',0,0,[(-.021,.041),(.006,.041)],10)
                b.oval('PostRed',0,0,.009,.027,.027,.008)
    if j in (4,13,15,17,23):
        for sign in (-1,1):
            with b.at(sign*.044,.205,.244,ry=sign*-.39):
                b.oval(LINING[j],0,0,0,.059,.031,.041)
        b.oval(OUTFIT[j],0,.178,.239,.028,.029,.026)

def portrait(b,j):
    t=skin(j);hair=HAIR[j]
    chin=.203 if j in (0,3,5,8,12,16,20,22) else .19
    body(b,t,[(-chin,.084,.073,-.018),(-.17,.152,.133,-.021),(-.102,.194,.177,-.008),
         (-.043,.206,.19),(.027,.208,.191),(.119,.186,.172),(.197,.124,.127),(.221,.047,.049)],24)
    b.oval(t,0,-.187,-.063,.03 if j%2 else .035,.031,.031)
    for s in (-1,1):
        b.oval(t,s*.198,-.011,-.033,.036,.043,.054)
        b.oval('Sienna' if j%8!=2 else 'Toffee',s*.22,-.028,-.036,.014,.022,.028)
        if j in (1,4,7,11,13,15,17,19,21):b.oval('Brass',.215*s,-.025,-.077,.016,.013,.017)
        x=.081*s
        b.oval('Eye',x,-.178,-.019,.017,.014,.021 if j in (1,2,6,11,15,19,21,23) else .019,14,9)
        b.oval('Cream',x-.004,-.191,-.013,.004,.003,.004,7,5)
        b.pipe(hair,[(.044*s,-.187,.031),(.078*s,-.177,.038+.007*cos(j+s)),(.104*s,-.165,.037),(.122*s,-.149,.031)],
            [.004,.009,.008,.004] if j%3 else [.006,.011,.01,.005],8)
        if j in (1,2,7,13,14,18,21):
            for k in range(3):
                b.oval('Sienna',s*(.1+.012*k),-.164+.008*k,-.062-.013*(k%2),.0042,.006,.0042,7,4)
        if j in (3,4,10,12,20,23):
            with b.at(.084*s,-.205,-.023,az=.15*s,rx=pi/2):b.band('Brass' if j!=12 else 'Iron',0,0,0,.06,.0056,21,5)
            b.pipe('Brass' if j!=12 else 'Iron',[(.141*s,-.195,-.015),(.196*s,-.132,-.007),(.198*s,.01,.007)],.0054)
    if j in (3,4,10,12,20,23):b.pipe('Brass' if j!=12 else 'Iron',[(-.028,-.211,-.022),(0,-.213,-.007),(.028,-.211,-.022)],.0055)
    b.pipe('Chocolate',[(-.041,-.172,-.106),(-.02,-.178,-.116),(0,-.181,-.12),(.02,-.178,-.115),(.043,-.172,-.106-.008*sin(j))],[.005,.006,.006,.006,.004],7)
    if j in (0,5,8,12,16,22):
        for s in (-1,1):
            b.pipe(hair,[(0,-.187,-.087),(.037*s,-.186,-.092),(.066*s,-.176,-.109),(.093*s,-.164,-.105 if j in (0,12) else -.127)],
                [.013,.021,.016,.007],9)
        if j==5:
            body(b,hair,[(-.235,.058,.074,-.05),(-.211,.112,.115,-.042),(-.167,.156,.157,-.024),(-.147,.152,.151,-.023)],17)
    b.oval(hair,0,.072,.021,.21,.163,.21,19,11)
    b.oval(hair,0,.014,.151,.202,.196,.102,18,8)
    for s in (-1,1):
        b.oval(hair,.173*s,-.049,.068,.043,.068,.087)
        if j in (1,4,6,7,9,11,13,15,17,19,21,23):
            for k in range(4 if j in (6,11) else 3):
                b.oval(hair,s*(.188+.008*cos(k)),.026+.037*sin(k*2.8),-.02-.044*k,.046,.068,.061)
            if j==6:
                for k in range(4):
                    b.oval(hair,s*(.187+.016*sin(k*2)),.064,-.181-.042*k,.045-.005*k,.056-.005*k,.053)
                b.oval('Egg',s*.186,.054,-.288,.044,.047,.018)
    if j in (2,5,7,10,11,14,16,17,18,22):
        for k in range(7):
            x=(k-3)*.049
            b.oval(hair,x,-.136+.033*abs(x)/.15,.115+.014*sin(k*2+j),.061,.071,.062,10,6)
    else:
        with b.at(-.064 if j%2 else .057,-.135,.132,ry=.177 if j%2 else -.266):
            b.oval(hair,0,0,0,.132,.059,.065,14,7)
    if j in (4,13,15,17,23):
        b.oval(hair,.005,.204,.125,.133,.116,.128)
        for h in (.116,.155):rib(b,'Umber',h,.126,.115,.009,.204)
    if j==7:
        with b.at(0,0,.091,rx=-.172):
            rib(b,'Marmalade',0,.208,.191,.027)
            for r in (-1,1):b.oval('Marmalade',-.108+.046*r,-.166,.052,.057,.051,.032)
    bonnet(b,j)


def wardrobe(b,j):
    upper=OUTFIT[j];leg=LEG[j];trim=LINING[j]
    apron=j in (4,5,6,7,8,9,13,15,19)
    gown=j in (1,4,9,11,13,15,17,21,23)
    shoe='Boot' if j in (0,2,3,8,14,10,16,19,20,22) else 'SandBoots' if j in (1,6,7,12) else 'Sole'
    for s in (-1,1):
        y=s*(.086,-.123,.153,-.108,.061,-.059,.114,-.117,-.134,.083,.148,-.086,.113,-.104,.121,-.081,-.107,.111,-.147,.129,-.081,.118,.097,-.075)[j]
        x=s*(.127+.013*sin(j))
        with b.at(x,y,0,s*(.124+.061*sin(j+s))):
            b.oval('Sole',0,-.054,.038,.11,.176,.038,15,6)
            b.oval(shoe,0,-.05,.086,.109,.164,.079,14,7)
            body(b,shoe,[(.068,.098,.103),(.121,.098,.101),(.194,.089,.089)],16)
            cuffed=j in (2,6,7,8,19,23)
            body(b,leg,[(.173,.07,.064),(.195,.074,.075),
                  (.201,.083 if cuffed else .101,.081 if cuffed else .103),
                  (.294,.087 if cuffed else .099,.093 if cuffed else .105,-y*.21),(.439,.094,.103,-y*.493-.022),
                  (.584,.099,.103,-y*.706,-s*.015),(.751,.115,.117,-y,-s*.027),(.819,.105,.115,-y,-s*.051)],14)
            if j in (2,6,7,8,19,23):
                body(b,shoe,[(.111,.106,.11),(.264,.116,.126,-y*.169),(.352,.117,.134,-y*.39)],14)
                rib(b,trim,.343,.117,.134,.009,-y*.39)
            else:
                for k in range(3):
                    v=-.092-.019*k
                    high=.163-.007*k
                    b.pipe('Walnut' if j%2 else 'Oat',[(-.046,v,.117),(-.033,v,high-.005),(0,v,high),(.033,v,high-.005),(.046,v,.117)],.0055,7)
                rib(b,'Ink' if j in (0,10,12,14) else leg,.204,.102,.104,.011)
    body(b,leg,[(.647,.166,.141),(.72,.21,.161),(.791,.205,.148),(.863,.188,.135)],21)
    if gown:
        body(b,leg if j!=11 else upper,[(.284,.301,.249),(.314,.307,.25),(.502,.261,.204),
            (.688,.228,.182),(.796,.207,.151),(.849,.199,.145)],22)
        rib(b,trim,.32,.308,.25,.009)
        if j==11:
            for k in range(3):rib(b,'PaleLilac',.373+k*.03,.292-.005*k,.239-.009*k,.007)
    profile=[(.737,.203,.15),(.795,.222,.173),(.913,.203,.149),(1.068,.222,.168),
             (1.185,.231,.149),(1.255,.184,.122),(1.277,.122,.1)]
    body(b,upper,profile,23)
    b.turn(skin(j),0,0,[(1.216,.098),(1.377,.093)],16,True)
    body(b,'Cream' if j not in (0,14) else upper,[(1.235,.182,.137),(1.239,.197,.142),(1.252,.184,.136),(1.266,.159,.128),(1.316,.11,.103)])
    if apron:
        a=('Bone','Bone','Bone','Bone','Silk','InkTeal','IvyGreen','Pinafore','MillerBlue','ApronBlue','Briar','PowderBlue','Briar','Lace','Linen','Whitewash','Linen','Black','Linen','Ruffle')[j]
        # Sewn front panel. The curved upper edge follows the shirt.
        for s in (-1,1):
            b.pipe(a,[(.126*s,-.15,1.054),(.142*s,-.149,1.188),(.158*s,-.065,1.247),(.149*s,.041,1.259),
                    (.139*s,.096,1.216),(.133*s,.133,1.171),(.124*s,.151,1.082),
                    (.114*s,.15,.98),(.108*s,.148,.916),(.107*s,.169,.857),(.107*s,.172,.829)],.022,9)
        body(b,a,[(.643,.253,.208),(.778,.239,.196),(.873,.221,.179)],20)
        b.box(a,0,-.152,.991,.302,.061,.371,.018)
        b.box(trim,0,-.182,1.149,.286,.016,.026,.006)
        b.box(a,-.021,-.179,.809,.196,.052,.147,-.009)
        b.box(trim,-.021,-.208,.873,.192,.012,.025,.007)
        for s in (-1,1):b.oval('Brass',s*.126,-.19,1.116,.012,.009,.012,7,5)
        if j in (4,9,13,15):
            def drape(z,w,d):
                return [(w*sin(t),-d*cos(t),z) for t in [-.754+.09425*n for n in range(17)]]+[(w*sin(t),-(d-.039)*cos(t),z) for t in [.754-.09425*n for n in range(17)]]
            b.loft(a,[drape(.367,.321,.263),drape(.499,.289,.232),drape(.647,.246,.198),drape(.752,.222,.174)],True)
            b.loft(trim,[drape(.389,.325,.267),drape(.423,.316,.258)])
        if j in (5,13):
            b.beam('Pencil',(-.062,-.2,.814),(-.097,-.201,.981),.019,.017)
            b.box('Ink',-.097,-.202,.98,.017,.017,.024)
    else:
        if j in (0,1,2,3,10,12,14,16,18,20,23):
            cloth='Walnut' if j==3 else upper
            body(b,cloth,[(.627,.259,.216),(.749,.259,.214),(.881,.228,.176)],21)
            for s in (-1,1):
                b.box(cloth,s*.143,-.147,.741,.134,.06,.096,-.009)
                b.box(trim,s*.143,-.179,.772,.129,.016,.017,.006)
                b.profile('Cream' if j not in (0,14,10) else trim,[(.13*s,1.255),(.167*s,1.147),(.029*s,1.027),(.088*s,1.183)],-.167,-.092)
        for i in range(5):
            for dx in (-.069,.069) if j in (0,14) else (0,):
                b.oval('Brass' if j!=11 else 'Pearl',dx,-.161,.839+.069*i,.014,.023,.014,9,6)
    if j in (0,2,14):
        for s in (-1,1):
            b.box('Brass',s*.191,-.022,1.273,.136,.109,.029,.026)
            b.box(trim,s*.191,-.025,1.294,.094,.092,.019,.013)
        b.box('Cream',-.113,-.167,1.073,.109,.018,.039,.005)
    if j in (1,3,4,7,10,11,13,15,16,17,18,21,22):
        for s in (-1,1):
            with b.at(s*.051,-.137,1.222,0,ry=-.136*s):
                b.oval(trim,0,0,0,.054,.033,.042)
        b.oval(upper if j==11 else 'Tie',0,-.166,1.223,.031,.025,.03,9,6)
    else:
        rib(b,trim,1.282,.134,.119,.017)
        if j!=14:b.profile(trim,[(-.046,1.228),(0,1.156),(.046,1.228)],-.154,-.09)
    if j in (2,10,12):
        if j==2:
            b.pipe('Leather',[(-.157,.052,1.277),(-.153,-.05,1.274),(-.118,-.128,1.221),
                (-.063,-.178,1.14),(.005,-.196,1.066),(.09,-.17,.97),(.164,-.156,.881),
                (.21,-.079,.83),(.241,-.009,.814),(.221,.114,.803),(.145,.17,.867),
                (.084,.159,.953),(.007,.184,1.046),(-.064,.17,1.132),(-.111,.133,1.201),
                (-.157,.052,1.277)],.026,9)
            b.box('Leather',.19,-.091,.744,.194,.202,.228,-.022)
            b.box('Bronze',.191,-.198,.751,.071,.026,.068,-.005)
        if j==10:
            for s in (-1,1):
                b.pipe('Leather',[(.116*s,.034,1.299),(.13*s,-.123,1.226),(.094*s,-.224,.903)],.012,8)
            b.box('FilmBlack',0,-.202,.916,.263,.113,.184,-.017)
            b.box('Silver',0,-.208,.973,.269,.121,.069,.012)
            lens(b,0,-.268,.899,.072)
            b.rod('Brass',(.114,-.218,.978),(.15,-.218,.978),.018)
        if j==12:
            for s in (-1,1):
                b.beam('Tape',(.129*s,-.096,1.274),(.131*s,-.194,1.093),.034,.022)
                b.box('Tape',.131*s,-.194,.96,.039,.022,.361 if s==1 else .272,.005)
                for i in range(8):b.box('Ink',.121*s,-.207,.86+i*.03,.021 if not i%3 else .012,.006,.004)
                b.box('Brass',.131*s,-.195,.782 if s==1 else .826,.047,.022,.026)
import tailoring
def sleeves(b,j,s,part):
    e,w=map(Vector,part[:2]);a=Vector((s*.183,.007,1.182))
    u=(w-e).normalized()
    cloth=OUTFIT[j]
    facing='Linen' if j in (2,5,7,8,9,12,15,16,18,19,21,22) else cloth
    tailoring.sleeve(b,a,e,w,cloth,facing,LINING[j],puffed=j in (1,4,11,13,15,17,21),braid=j in (0,2,14))
    hand(b,j,s,skin(j))


def grasp(j,s):
    e,w,y,z,kind=POSES[j][(s+1)//2]
    y=Vector(y).normalized()
    z=(Vector(z)-y*y.dot(Vector(z))).normalized()
    x=y.cross(z)*(-s)
    k=HAND_SIZE[j]
    return Vector(w)+k*(y*.091+z*.031),x,k
def rod_origin(b,j,s,material='Birch',l=.121,h=.121):
    p,axis,k=grasp(j,s)
    if axis.z<-.8:axis=-axis
    b.rod(material,p-axis*l,p+axis*h,.01252*k,15)
    return p
def flat_palm(b,j,s):
    # Get the actual upper surface of the fingers after subdivision. Use the
    # same point in each instantiated mesh so fingers meet the underside.
    e,w,u,z,grip=POSES[j][(s+1)//2]
    p=Vector(w)+Vector(u).normalized()*(.093*HAND_SIZE[j])
    coords=b.layers['Left hand' if s==1 else 'Right hand'][0]
    p.z=max(v.z for v in coords if (Vector((v.x,v.y))-Vector((p.x,p.y))).length<.103)-.0011
    return p
def carry_case(b,j,s):
    p=rod_origin(b,j,s,'Leather',.103,.103)
    with b.at(*p):
        for t in (-1,1):
            b.pipe('Leather',[(0,.087*t,0),(0,.119*t,-.021),(0,.12*t,-.12)],[.013,.016,.018],9)
            b.box('Brass',0,.121*t,-.119,.064,.052,.039,-.005)
        if j==1:
            b.turn('Traveller',0,0,[(-.391,.192),(-.369,.209),(-.165,.208),(-.148,.224),(-.109,.223)],16)
            for z in (-.374,-.156,-.116):b.band('Ash',0,0,z,.214 if z<-.2 else .223,.008,18,5)
            b.box('SilkRose',0,-.208,-.266,.064,.016,.203,.004)
            b.oval('Brass',0,-.219,-.22,.023,.019,.021)
        elif j==11:
            body(b,'Briar',[(-.331,.153,.107),(-.299,.171,.111),(-.192,.148,.096),(-.121,.104,.124)],16)
            b.box('Brass',0,0,-.128,.166,.28,.031,.026)
            b.oval('LeafGold',.071,0,-.104,.016,.016,.029)
            rib(b,'SilkRose',-.278,.171,.112,.009)
        elif j==6:
            b.turn('Copper',0,0,[(-.446,.16),(-.435,.18),(-.173,.177),(-.105,.126),(-.081,.124)],15)
            b.turn('IvyGreen',0,0,[(-.095,.096),(-.08,.096)],14)
            for z in (-.413,-.219,-.151):b.band('Brass',0,0,z,.178 if z<-.17 else .162,.009,16,5)
            b.pipe('Copper',[(0,-.14,-.391),(0,-.222,-.342),(0,-.406,-.143)],[.056,.044,.026],10)
            b.rod('Brass',(0,-.386,-.162),(0,-.442,-.108),.064,11)
            b.pipe('Copper',[(0,.14,-.172),(0,.251,-.203),(0,.256,-.349),(0,.138,-.384)],.021,9)
        elif j==8:
            b.turn('Weathered',0,0,[(-.434,.139),(-.4,.15),(-.128,.195),(-.11,.189)],14)
            b.turn('Chaff',0,0,[(-.118,.182),(-.1,.169),(-.073,.087),(-.067,.042)],14)
            for z,r in ((-.399,.151),(-.138,.197)):b.band('Iron',0,0,z,r,.011,15,4)
            for i in range(3):
                for x,y in ring(7):b.oval('Wheat',x*(.06+.042*i),y*(.06+.042*i),-.072-i*.013,.015,.009,.008,7,4)
        else:
            with b.at(0,0,-.115,az=-pi/2 if s<0 else pi/2):
                w,h,d=(.54,.361,.203) if j==2 else (.659,.413,.263)
                b.box('RussetLeather' if j==2 else 'Leather',0,0,-h*.5,w,d,h,-.029)
                for t in (-1,1):
                    b.box('Walnut',t*w*.332,0,-h*.5,.051,d+.018,h+.014,-.006)
                    b.box('Brass',t*w*.332,-d/2-.017,-h*.336,.052,.029,.056,.01)
                if j==2:envelope_face(b,0,-d*.5-.006,-.196,.194,.119,'Cornice','Walnut',False)
                else:
                    b.box('Ash',0,-d*.5-.013,-.183,.174,.041,.096,.007)
                    b.box('Brass',0,-d*.5-.038,-.183,.107,.021,.037,.007)
def carry_board(b,j):
    p,q=flat_palm(b,j,-1),flat_palm(b,j,1)
    w=.548 if j==9 else .513
    h=max(v.z for v in b.layers['Left hand'][0] if abs(v.x)<w/2+.0001 and abs(v.y-p.y)<.151)
    with b.at(0,p.y,h-.00117):
        b.box('Walnut' if j!=3 else 'PostJacket',0,0,.014,w,.304,.028,.012)
        for s in (-1,1):
            b.box('Maple',0,s*.143,.036,w-.029,.02,.038,.002)
            b.box('Cedar',s*(w/2-.007),0,.052,.018,.31,.071,.002)
        if j==3:
            with b.at(0,0,.028):paper_package(b,.454,.246,.203)
            with b.at(-.016,0,.231,.079):paper_package(b,.411,.194,.116,'PaperCream')
        if j==7:
            for k in range(3):
                with b.at(.172*(k-1),0,.028):
                    flowerpot(b,'Clay',.071,.097)
                    for i,(u,v) in enumerate(ring(5)):
                        b.rod('Leaf',(0,0,.095),(.061*u,.061*v,.173+.033*sin(k+i)),.004,5)
                        blade(b,'Basil' if i%2 else 'Thyme',(.028*u,.028*v,.125),(.089*u,.09*v,.202+.056*sin(k+i)),.039,i*.58)
        if j==9:
            for k in range(2):
                with b.at(.029*k-.014,.121*(k-.5),.092,.045-.073*k):
                    b.oval('HoneyLoaf',0,0,0,.258,.059,.065,13,8)
                    for i in range(-2,3):
                        with b.at(i*.077,0,.061-.0026*i*i,.752):
                            b.oval('Chaff',0,0,0,.02,.044,.009,8,5)

def single_tray(b,j,s):
    p=flat_palm(b,j,s)
    with b.at(*p):
        if j in (1,2):
            w,d=(.207,.117) if j==1 else (.241,.159)
            with b.at(0,0,.012,az=.148 if j==1 else -.281,rx=-pi/2):
                if j==2:
                    envelope_face(b,0,-.021,0,w,d,'Linen','PostJacket')
                else:
                    b.box('Butter',0,0,0,w,.024,d,.008)
                    for q in (-1,1):b.box('Claret',q*.084,-.014,0,.007,.006,.111)
                    b.box('Claret',0,-.014,.023,.107,.008,.015)
                    for i in range(3):b.box('Ink',-.015,-.014,-.01-.014*i,.08,.007,.006)
        elif j==4:
            b.box('Briar',0,0,.009,.222,.164,.018,.005)
            b.box('PaperCream',0,0,.041,.209,.152,.053,.004)
            b.box('Briar',0,0,.071,.222,.164,.013,.004)
            b.box('GoldFoil',0,0,.078,.143,.094,.006)
            b.box('Briar',0,0,.081,.136,.087,.005)
            b.box('Briar',-.101,0,.036,.021,.164,.069,.007)
        elif j==13:
            b.box('Larch',0,0,.019,.307,.241,.038,-.005)
            for i,t in enumerate(('Briar','TailorBlue','Peony')):
                spool(b,.09*(i-1),0,.038,.041,.125,t)
        elif j==14:
            b.turn('InnBlue',0,0,[(0,.12),(.018,.127),(.027,.138),(.034,.138)],16)
            b.band('Gold',0,0,.035,.133,.006,16,5)
            b.band('Brass',.058,0,.044,.034,.012,13,6)
            b.rod('Brass',(-.096,0,.044),(.038,0,.044),.011,9)
            for i in range(2):b.box('Brass',-.084+i*.026,.021,.044,.013,.045,.021,.004)
        elif j==15:
            b.turn('InnBlue',0,0,[(0,.163),(.014,.184),(.019,.194),(.039,.197),(.037,.183),(.021,.173)],23)
            b.band('Brass',0,0,.041,.193,.006,21,5)
            for i in (-1,1):
                with b.at(.092*i,0,.021):
                    b.turn('Porcelain',0,0,[(0,.061),(.009,.077),(.017,.082),(.016,.067),(.014,.056)],12)
                    b.turn('Porcelain',0,0,[(.011,.039),(.03,.05),(.106,.059)],13)
                    b.turn('CoffeeBrown',0,0,[(.1,.048),(.107,.049)],13)
                    b.band('Brass',0,0,.092,.059,.003,12,4)
                    with b.at(0,-.061,.063,ry=pi/2):b.band('Porcelain',0,0,0,.025,.007,11,5)
def carried(b,j):
    if j in (3,7,9):
        carry_board(b,j)
        return
    for s in (-1,1):
        part=POSES[j][(s+1)//2]
        if part[-1]=='tray':single_tray(b,j,s)
        if part[2]==(0,0,-1):carry_case(b,j,s)
    if j not in (0,4,5,10,11,12,13):return
    s=1 if j in (4,10,13) else -1
    p=rod_origin(b,j,s,'Brass' if j in (10,13) else 'Fiddle' if j==11 else 'Maple',.119,.194)
    with b.at(*p):
        if j==0:
            with b.at(0,0,.289,rx=pi/2):
                b.turn('Soot',0,0,[(-.012,.161),(.017,.161)],18)
                b.turn('Linen',0,0,[(.009,.154),(.026,.154)],18)
                b.turn('PostRed',0,0,[(.021,.122),(.03,.122)],18)
        if j==4:
            b.turn('Brass',0,0,[(.158,.014),(.189,.024),(.233,.024)],9)
            b.turn('HairBrown',0,0,[(.223,.022),(.272,.033),(.312,.012)],9)
        if j==5:
            b.box('Iron',0,0,.18,.221,.047,.041,.009)
            for sign in (-1,1):b.box('Iron',sign*.103,0,.226,.023,.026,.103,.004)
            b.rod('Iron',(-.13,0,.264),(.13,0,.264),.017,8)
            b.rod('Printer',(-.089,0,.264),(.089,0,.264),.063,15)
        if j==10:
            b.turn('Iron',0,0,[(.139,.027),(.178,.027),(.191,.019),(.212,.021)],9)
            b.oval('Crimson',0,0,.211,.021,.021,.014)
            b.pipe('Soot',[(0,0,-.1),(.019,.019,-.202),(-.029,.075,-.293),(-.078,.142,-.324),(-.116,.181,-.216),(-.147,.197,-.118)],.007,7)
        if j==11:
            for i,(dx,dy) in enumerate(ring(6)):
                bloom(b,(0,0,.145),(.091*dx,.089*dy,.281+.034*sin(i*2)),('Pink','Daisy','Rose')[i%3],.05,True)
            bloom(b,(0,0,.123),(0,0,.348),'Maize',.052)
            b.band('Lace',0,0,.159,.018,.009,9)
        if j==12:
            b.turn('Dune',0,0,[(.126,.054),(.188,.057),(.329,.064),(.357,.066)],14)
            b.band('Briar',0,0,.163,.056,.009,14)
            b.band('Lace',0,0,.358,.061,.007,14)
            b.turn('Loop',0,0,[(.346,.036),(.359,.036)],12)
        if j==13:
            spool(b,0,0,.108,.058,.169,'Briar')

def resident(b,j):
    with b.section('Work clothes'):wardrobe(b,j)
    with b.section('Portrait'):
        with b.at(0,-.017,1.494 if j%2==0 else 1.487,*TURN[j]):portrait(b,j)
    with b.section('Sleeves'):
        for s,spec in zip((-1,1),POSES[j]):sleeves(b,j,s,spec)
    with b.section('Carried goods'):carried(b,j)
    for vs,*_ in b.layers.values():
        for v in vs:v*=SCALE[j]
for j,name in enumerate(NAMES[:16]):
    part(THEMES[j//2],name,'People',BIO[j])(lambda b,j=j:resident(b,j))
