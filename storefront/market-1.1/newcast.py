"""The terrace quartet. Individual posture, costume, equipment and calibrated contacts."""
from furnishings import *
from hands import GRIPS
PALETTE.update(Skin5='CA825F',Skin6='AF734F',Skin7='9B573C',Skin8='DF9464',
               Nail5='DEA07E',Nail6='CE8A69',Nail7='B7705B',Nail8='F1AF85',
               Barista='844235',SiennaRed='913E26',Beeswax='E7A237',Wader='28534C',SoftGold='F4CF7B',
               ShadowBlue='243C51',Curls='3A211D',CoffeeBrown='503022',Plait='652D22',
               HatFelt='BD5938',Raincoat='D68529',CloudGrey='A99682',GardenBlue='28737A',
               ApronClay='A55039',EnamelBlue='48788C',VioletBrown='6D434E',ShellPink='F1C9AD')
FABRIC=['Linen','PierBlue','Cloud','GardenBlue']
HAIR=['Plait','CoffeeBrown','Curls','SiennaRed']
def skin(j):return 'Skin'+str(5+j)

def portrait(b,j):
    face_mat,hair=skin(j),HAIR[j]
    body(b,face_mat,[(-.205,.071,.062,-.011),(-.185,.134,.121,-.023),(-.122,.186,.166,-.014),
         (-.058,.204,.19,-.003),(.016,.209,.191),(.113,.193,.177),(.176,.144,.134),(.222,.051,.06)],24)
    b.oval(face_mat,0,-.193,-.068,.033,.028,.029)
    for s in (-1,1):
        b.oval(face_mat,s*.199,-.003,-.036,.038,.039,.057)
        b.oval('Sienna',s*.217,-.017,-.039,.016,.023,.028)
        x=.079*s
        b.oval('Eye',x,-.181,-.022,.015,.014,.021,13,8)
        b.oval('Cloud',x-.004,-.194,-.014,.0048,.0034,.005,7,4)
        b.pipe(hair,[(s*.047,-.186,.032),(s*.074,-.18,.046+.006*(j==1)),(s*.104,-.165,.04),(s*.121,-.154,.032)],[.005,.009,.008,.004],8)
        if j in (0,3):
            for f in range(4):
                b.oval('Sienna',s*(.093+.012*f),-.169+.0078*f,-.059-.019*(f%2),.0043,.004,.0045,6,4)
        if j==2:
            b.oval('Gold',.22*s,-.015,-.089,.015,.013,.017)
            # Thin brass spectacles, open in front of the eyes.
            with b.at(.082*s,-.205,-.024,az=.125*s,rx=pi/2):trim(b,'Brass',0,.061,.005,24)
            b.pipe('Brass',[(.141*s,-.198,-.017),(.187*s,-.135,-.008),(.198*s,.005,.003)],.0046)
    if j==2:
        b.pipe('Brass',[(-.024,-.21,-.021),(0,-.214,-.007),(.024,-.21,-.021)],.0045)
    b.pipe('Chocolate',[(-.042,-.176,-.108),(-.02,-.182,-.117),(0,-.181,-.12),
                         (.019,-.182,-.115),(.04,-.176,-.103)],[.005,.006,.007,.006,.004],7)
    b.oval(hair,0,.082,.014,.211,.152,.211,19,10)
    for s in (-1,1):
        b.oval(hair,.178*s,-.032,.069,.041,.064,.083)
    if j==0:
        # Pleated veil rolled up, held against a straw sun hat.
        for i in range(4):
            b.oval(hair,-.127+.058*i,-.134,.114+.013*cos(i*1.74),.068,.053,.047)
        for s in (-1,1):
            for i in range(5):
                b.oval(hair,s*(.184+i*.005),.009+.024*cos(i*3),-.019-i*.043,.048-.005*i,.047,.059)
            b.oval('Mustard',.206*s,.031,-.177,.034,.043,.019)
        with b.at(0,.017,.134,0,-.111,.05):
            body(b,'Beeswax',[(-.018,.166,.17),(-.012,.323,.329),(.005,.331,.337),(.017,.235,.243),
                 (.139,.211,.211),(.168,.185,.186),(.179,.089,.082)],24)
            rib(b,'Oiled',0,.331,.337,.007)
            for i in range(4):rib(b,'Cream',.034+.013*i,.237-.003*i,.241-.003*i,.011)
            rib(b,'Ink',.092,.225,.227,.012)
            with b.at(.116,-.214,.096,.481,rx=pi/2):
                b.turn('Honey',0,0,[(-.014,.047),(.01,.046)],6)
                trim(b,'Gold',.011,.043,.004,6)
                b.oval('Eye',0,0,.016,.022,.012,.012)
                for s in (-1,1):b.oval('Cloud',s*.012,.014,.019,.011,.014,.006)
    if j==1:
        # Turned knit cuff and short bristly ginger-brown beard.
        for i in range(13):
            a=(i-6)*.223
            x=.191*sin(a);y=-.138*cos(a)
            b.oval(hair,x,y,-.144+.083*(1-cos(a)),.046,.045,.063+.007*cos(i*1.42))
        for s in (-1,1):
            b.pipe(hair,[(0,-.2,-.08),(.041*s,-.202,-.084),(.076*s,-.181,-.096),(.111*s,-.166,-.083)],[.012,.024,.017,.006],9)
        with b.at(0,.01,.086,-.13,-.076,-.029):
            body(b,'Raincoat',[(-.03,.218,.216),(.042,.228,.228),(.113,.213,.202),(.172,.176,.173,.029),
                 (.219,.126,.13,.058),(.242,.044,.058,.092)],24)
            body(b,'Maize',[(-.036,.211,.213),(-.027,.241,.239),(.047,.241,.238),(.059,.226,.226)],26)
            for i,(u,v) in enumerate(ring(39)):
                b.rod('Raincoat',(.239*u,.239*v,-.024),(.238*u,.237*v,.047),.006,5)
            b.box('Linen',.026,-.238,.009,.081,.02,.05,.008)
            b.box('Lake',.025,-.25,.009,.039,.008,.025,.004)
    if j==2:
        for i,(u,v) in enumerate(ring(15)):
            b.oval(hair,.17*u,.132*v-.006,.133+.017*cos(i*2.31)-.034*max(0,v),.078,.077,.091,11,6)
        for j0 in range(9):
            a=j0*2.4
            b.oval(hair,.108*cos(a),.078*sin(a)+.026,.155,.072,.067,.057)
        with b.at(.018,.13,.124,-.1,-.518,.134):
            body(b,'Wine',[(-.046,.204,.207),(.013,.243,.233),(.06,.223,.221),(.113,.156,.117),(.121,.061,.06)],24)
            rib(b,'Band',-.023,.223,.219,.014)
            b.oval('Brass',0,0,.131,.023,.024,.028)
    if j==3:
        for s in (-1,1):
            b.pipe(hair,[(s*.051,-.105,.164),(s*.124,-.119,.088),(s*.178,-.081,.044),(s*.197,-.043,-.061)],
                   [.047,.056,.036,.016],9)
        b.oval(hair,0,.202,-.014,.155,.121,.144,15,8)
        with b.at(0,.016,.109,.128,-.106,-.075):
            body(b,'Soda',[(-.042,.212,.216),(-.018,.238,.236),(.047,.234,.232),(.109,.201,.187),
                  (.155,.149,.13),(.169,.081,.079)],24)
            for i in (0,1):rib(b,'Slip',.012+i*.023,.237-i*.002,.235-i*.002,.0055)
            for s in (-1,1):
                with b.at(.102+.033*s,-.203,.083,ry=s*.62):
                    b.oval('GardenBlue',0,0,.037,.043,.032,.081)
            b.oval('Soda',.097,-.214,.068,.041,.033,.044)

def footwear(b,j):
    for s in (-1,1):
        y=s*(.084,-.11,.114,-.091)[j]
        x=s*(.125,.147,.137,.134)[j]
        trouser=('Sand','ShadowBlue','Chocolate','Denim')[j]
        with b.at(x,y,0,az=s*(.154 if j==1 else .096)):
            shoe=('Leather','Wader','Oiled','Boot')[j]
            b.oval('Sole',0,-.046,.036,.11,.175,.036,14,6)
            b.oval(shoe,0,-.052,.086,.11,.166,.076,13,7)
            body(b,shoe,[(.068,.097,.097),(.131,.095,.105),(.189,.089,.085)],14)
            body(b,trouser,[(.154,.086,.091),(.226,.094,.099),(.426,.094,.104,-y*.43-.028),
                (.577,.098,.103,-y*.685,-s*.015),(.716,.109,.124,-y,-s*.031),(.759 if j!=3 else .832,.09,.098,-y,-s*.046)],14)
            if j==1:
                body(b,'Wader',[(.106,.105,.111),(.224,.11,.119,-.01),(.366,.115,.136,-y*.387)],14)
                rib(b,'Maize',.363,.117,.137,.011,-y*.387)
            else:
                for i in range(3):b.rod('Sand',(-.039,-.094-i*.016,.156-i*.007),(.039,-.094-i*.016,.156-i*.007),.006,6)
                if j==0:rib(b,'Cream',.218,.094,.099,.01)
    if j==2:
        body(b,'VioletBrown',[(.314,.304,.261),(.341,.313,.268),(.526,.276,.203),(.721,.213,.156),(.828,.203,.134)],24)
        rib(b,'Wine',.337,.315,.269,.009)

def clothing(b,j):
    mat=FABRIC[j]
    if j==1:
        # A broad knit pullover with six blue mariner stripes.
        profile=[(.716,.18,.123),(.832,.201,.139),(1.011,.229,.172),(1.144,.248,.177),
                 (1.198,.243,.152),(1.263,.172,.136),(1.286,.126,.116)]
    else:
        profile=[(.713,.193,.159),(.77,.218,.173),(.91,.197,.145),(1.064,.224,.166),
                 (1.183,.232,.149),(1.244,.195,.126),(1.273,.128,.107)]
    body(b,mat,profile,22)
    b.turn(skin(j),0,0,[(1.215,.087),(1.38,.088)],16,True)
    body(b,'Cream' if j!=1 else 'Navy',[(1.219,.147,.129),(1.252,.157,.134),(1.307,.112,.107)])
    if j==0:
        body(b,'Maize',[(.708,.23,.186),(.763,.233,.186),(.81,.226,.178)],18)
        b.box('Oiled',.055,-.179,.773,.084,.034,.059,-.006)
        for x in (-.101,.101):
            b.box('Canvas',x,-.148,1.045,.136,.037,.145,-.011)
            b.box('Sand',x,-.173,1.1,.136,.018,.039,.009)
            b.oval('Brass',x,-.183,1.098,.01,.009,.011)
        for k in range(7):
            b.oval('Cut',0,-.153, .854+.059*k,.012,.022,.013)
        rib(b,'Maize',1.242,.157,.134,.018)
    if j==1:
        for z,w,h in ((.985,.234,.178),(1.042,.236,.175),(1.112,.245,.178),(1.182,.248,.164)):
            body(b,'Linen',[(z-.014,w,h+.002),(z+.014,w+.002,h)],20)
        body(b,'ShadowBlue',[(.575,.264,.237),(.79,.254,.201),(.956,.239,.192)])
        for s in (-1,1):
            b.pipe('Wader',[(s*.139,-.151,.905),(s*.133,-.169,1.115),(s*.139,-.096,1.232),
                      (s*.161,.019,1.258),(s*.136,.133,1.138),(s*.081,.173,.931)],.021)
            b.oval('Maize',s*.139,-.197,.941,.021,.009,.022)
        b.box('Wader',0,-.186,.947,.297,.026,.079,-.011)
        b.box('Navy',.056,-.191,.779,.186,.041,.149,-.015)
        b.box('String',.056,-.214,.814,.16,.008,.019)
    if j==2:
        body(b,'Barista',[(.753,.238,.185),(.821,.229,.173),(1.039,.232,.181),(1.146,.245,.169),(1.198,.231,.146)],20)
        b.profile('Cloud',[(-.102,1.224),(.114,1.224),(0,1.041)],-.179,-.131)
        for s in (-1,1):
            with b.at(.043*s,-.185,1.21,ry=.24*s):
                b.oval('Wine',0,0,0,.047,.022,.032)
        b.oval('Band',0,-.19,1.209,.026,.022,.024)
        for k in range(4):b.oval('Brass',0,-.181,.857+.058*k,.012,.011,.012)
        body(b,'Linen',[(.708,.264,.203),(.803,.256,.20),(.847,.247,.193)])
        b.loft('Cream',[[(r*sin(a),-d*cos(a)+t,h) for t,w in ((0,range(-6,7)),(.012,range(6,-7,-1))) for k in w for a in [k*.115]] for r,d,h in ((.311,.252,.451),(.307,.248,.472),(.279,.216,.651),(.259,.212,.776))],True)
        b.pipe('Wine',[(.31*sin(k*.115),-.251*cos(k*.115),.47) for k in range(-6,7)],.0055,6)
    if j==3:
        body(b,'ApronClay',[(.521,.278,.243),(.578,.269,.228),(.789,.239,.186),(.896,.223,.17)],20)
        b.box('ApronClay',0,-.148,1.004,.283,.044,.299,-.021)
        b.box('ClayRim',0,-.205,.719,.26,.033,.141,-.016)
        for k in range(3):b.rod('Ash',((k-1)*.06,-.202,.747),((k-1)*.078,-.191,.865+.029*cos(2*k)),.008)
        for s in (-1,1):
            b.pipe('ApronClay',[(s*.114,-.155,1.123),(s*.168,-.061,1.245),(s*.161,.02,1.257),(s*.124,.144,1.103),(s*.083,.166,.889)],.019)
            b.oval('Brass',s*.118,-.171,1.124,.014,.01,.014)
        for x,y,z,r in ((-.063,-.216,.711,.027),(.118,-.199,.608,.017),(.066,-.17,.976,.012)):
            b.oval('Sash',x,y,z,r,.012,.83*r)
        rib(b,'Kelp',1.257,.157,.135,.02)


def sleeve(b,j,s,spec):
    e,w=map(Vector,spec[:2])
    a=Vector((s*.182,.007,1.181))
    u=(w-e).normalized()
    cloth=FABRIC[j]
    b.pipe(cloth,[a,a.lerp(e,.216),a.lerp(e,.577),a.lerp(e,.895),e,e+u*.042],
           [.081,.099,.091,.079,.075,.071],14)
    b.oval(cloth,*a,.084,.086,.087,13,8)
    if j==1:
        d=(e-a).normalized()
        for t,r in ((.262,.104),(.541,.101),(.746,.095)):
            p=a.lerp(e,t)
            b.pipe('Linen',[p-.016*d,p+.016*d],r,14)
    b.pipe(['Canvas','Navy','Cream','Kelp'][j],[e-.008*u,e+.021*u,e+.058*u,e+.07*u,e+.09*u],
           [.075,.085,.082,.077,.054],18)
    b.pipe(['Maize','Linen','Wine','Celadon'][j],[e+.042*u,e+.055*u],[.089,.087],18)
    hand(b,j+4,s,skin(j))

def hand_frame(j,s):
    e,w,y,z,kind=POSES[j+4][(s+1)//2]
    y=Vector(y).normalized()
    z=(Vector(z)-y*y.dot(Vector(z))).normalized()
    x=y.cross(z)*(-s)
    k=[1.01,1.031,.98,.957][j]
    return Vector(w),x,y,z,k

def knuckle_rod(j,s,up=.031,forward=.091):
    origin,x,y,z,k=hand_frame(j,s)
    return origin+k*(y*forward+z*up),x

def equipment(b,j):
    if j==0:
        with b.at(0,-.415,.9592):
            b.box('Birch',0,0,.014,.531,.247,.028,.008)
            for s in (-1,1):
                b.box('Grain',s*.199,0,-.0011,.079,.216,.0043,.005)
                b.box('Oak',0,s*.119,.024,.529,.012,.023,.003)
                b.box('Cut',.259*s,0,.024,.014,.223,.023,.003)
                b.beam('Birch',(.161*s,.073,.022),(.161*s,.003,.148),.023,.026)
            put_item(b,'Honeycomb',0,0,.026,rx=-.062)
            for k in range(3):
                x,y,z=(-.118+.094*k,-.013+.003*(k%2),.087+.057*(k%2))
                b.oval('Ink',x,y,z,.015,.01,.008,10,6)
                b.rod('Gold',(x,y-.008,z-.008),(x,y-.008,z+.007),.004,6)
                for s in (-1,1):b.oval('Mist',x+.009*s,y-.004,z+.011,.009,.005,.007,7,4)
    elif j==1:
        p,x=knuckle_rod(1,1)
        with b.at(*p):
            b.pipe('Iron',[(0,-.19,-.231),(0,-.184,-.123),(0,-.144,-.026),(0,-.109,0),
                         (0,.109,0),(0,.144,-.026),(0,.184,-.123),(0,.19,-.231)],.007,9)
            b.rod('Oiled',(0,-.093,0),(0,.093,0),.01264,12)
            for s in (-1,1):
                b.rod('Brass',(0,s*.158,-.217),(0,s*.197,-.217),.023,10)
            with b.at(0,0,-.558):
                hollow(b,'EnamelBlue',[(0,.119),(.021,.129),(.327,.177),(.363,.183),(.381,.184)],.012,18)
                for h,r in ((.019,.132),(.216,.163),(.359,.184)):trim(b,'Linen',h,r,.006,18)
                b.turn('Ice',0,0,[(.222,.151),(.291,.159)],14)
                for i in (-1,1):
                    put_item(b,'Trout',i*.059,.01,.322,pi/2+.23*i,rx=.64*i,ry=-1.24,size=.77 if i==1 else .69)
    elif j==2:
        with b.at(-.378,-.603,1.1471):
            b.turn('Oiled',0,0,[(-.0119,.091),(-.0119,.105),(0,.154),(.002,.169),(.01,.195),(.028,.201),(.031,.19),(.018,.175)],28)
            trim(b,'Brass',.026,.198,.004,28)
            put_item(b,'Espresso-cup',-.084,-.019,.018,.12)
            put_item(b,'Croissant', .036,.086,.02155,-.347,size=.665)
            put_item(b,'Milk-jug',.089,-.042,.018,-.64,size=.662)
        p,x=knuckle_rod(2,1)
        with b.at(matrix=Matrix.Translation(p)@x.to_track_quat('Z','Y').to_matrix().to_4x4()):
            b.rod('Birch',(0,0,-.142),(0,0,.152),.0123,13)
            for k in (-.11,.113):trim(b,'Gold',k,.013,.0027,12)
            b.turn('Wine',0,0,[(.121,.013),(.144,.019),(.162,.017)],12)
            b.turn('Oiled',0,0,[(-.203,.006),(-.133,.015)],10)
    elif j==3:
        with b.at(.157,-.47,1.06677):
            hollow(b,'WhiteSlip',[(0,.043),(.009,.047),(.042,.064),(.08,.061),(.109,.033),(.149,.029),(.161,.037)],.005,20)
            for h,r in ((.05,.065),(.057,.065),(.157,.037)):trim(b,'Glaze',h,r,.003)
            petal_band(b,'Cerulean',.064,.073,11,.008)
        p,x=knuckle_rod(3,-1)
        with b.at(matrix=Matrix.Translation(p)@x.to_track_quat('Z','Y').to_matrix().to_4x4()):
            b.rod('Grain',(0,0,-.19),(0,0,.14),.01214,11)
            b.turn('Gold',0,0,[(-.199,.0137),(-.146,.014)],11)
            b.turn('Glaze',0,0,[(-.236,.002),(-.206,.016),(-.191,.013)],11,True)

def vendor(b,j):
    with b.section('Work clothes'):
        footwear(b,j)
        clothing(b,j)
    with b.section('Portrait'):
        z,a,p,r=((1.491,-.114,.102,.054),(1.493,-.308,.016,-.12),(1.474,-.28,.132,-.04),(1.455,.108,.251,.014))[j]
        with b.at(0,-.017,z,a,p,r):
            portrait(b,j)
    with b.section('Sleeves'):
        for s,spec in zip((-1,1),POSES[j+4]):
            sleeve(b,j,s,spec)
    with b.section('Carried goods'):
        equipment(b,j)

for j,(code,note) in enumerate(zip(PLAN['People'],(
        'Rosa presents a frame of capped honeycomb on a carrying tray.',
        'Eli greets the crowd with two trout in an enamel pail.',
        'Mara serves a coffee, pastry and jug while carrying an order pencil.',
        'Noor paints a narrow-necked ceramic vase.'))):
    item(code,note,'Portrait')(lambda b,n=j:vendor(b,n))
