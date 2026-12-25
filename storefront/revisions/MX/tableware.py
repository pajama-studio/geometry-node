"""Tin, porcelain and glazed stoneware vessels. Revolutions include the hollow walls."""
from larder import *
PALETTE.update(Porcelain='FFF6D8',Kelp='375A56',Slip='FFF0D0',ClayBody='B26045',Glaze='429694',
               WhiteSlip='EFE1BC',Tea='914829',Cerulean='3C6892',Woad='305773',Marine='3F758D',
               Ember='B3462C',Zinc='959F98',SteelGrey='566663',SageGlass='A9BCAC',Flint='9CC6C2',SeaGlass='76A9A7',SlateBlue='5B7B93')

def hollow(b,mat,profile,wall=.005,n=24,smooth=True):
    # Radii are given from the flat foot to the lip.
    bottom=profile[0][0]
    last=profile[-1]
    inner=[(z,max(wall,r-wall)) for z,r in profile[1:][::-1] if z>bottom+wall*1.6]
    inner+=[(bottom+wall*1.4,max(wall,profile[0][1]-.72*wall))]
    b.turn(mat,0,0,profile+inner,n,smooth)

def trim(b,key,z,r,t=.003,n=24):
    b.band(key,0,0,z,r,t,n,5)
def handle(b,key,points,r=.009):
    b.pipe(key,[(x,0,z) for x,z in points],r,9)

def petal_band(b,mat,r,z,n=8,k=.012):
    for i in range(n):
        with b.at(az=i*TAU/n):
            b.profile(mat,[(-k,z),(0,z+k*1.4),(k,z),(0,z-k*1.4)],-r-.001,-r+.003)

@item('Espresso-cup','Small demitasse with a dark coffee surface and a saucer.')
def espresso(b):
    b.turn('Linen',0,0,[(0,.032),(.003,.048),(.009,.07),(.013,.072),(.016,.069),(.007,.044)],20,True)
    trim(b,'Jade',.014,.07,.002)
    with b.at(0,0,.007):
        hollow(b,'Porcelain',[(0,.022),(.009,.028),(.036,.036),(.058,.038)],.004)
        b.turn('Mocha',0,0,[(.04,.032),(.049,.033)],18)
        trim(b,'Biscuit',.048,.031,.0024)
        trim(b,'Jade',.056,.038,.002)
        handle(b,'Porcelain',[(.033,.045),(.048,.048),(.057,.041),(.056,.029),(.048,.021),(.028,.02)],.0055)

def lid(b,mat,cap,h,r):
    b.turn(mat,0,0,[(h-.004,r*.9),(h+.002,r*1.017),(h+.008,r*1.014),(h+.018,r*.742),
                          (h+.028,r*.282),(h+.029,r*.12)],22,True)
    trim(b,cap,h+.006,r,.0032)
    b.turn(cap,0,0,[(h+.022,r*.139),(h+.036,r*.184),(h+.039,r*.252),(h+.048,r*.195)],14,True)
def spout(b,mat,points,radii,lip):
    handle(b,mat,points,radii)
    u,v=points[-1]; x,z=points[-2]
    with b.at(u,0,v,ry=atan2(u-x,v-z)):
        trim(b,lip,0.,radii[-1],.003,14)
        b.turn('Shadow',0,0,[(0,radii[-1]*.716),(.0008,radii[-1]*.716)],14)
@item('Teapot','Celadon teapot with a curved spout, white slip and lift-off lid.')
def teapot(b):
    hollow(b,'Glaze',[(0,.064),(.009,.07),(.032,.093),(.074,.109),(.109,.104),(.146,.069),(.156,.061)],.007)
    for h,r in ((.035,.096),(.041,.099),(.125,.091)):trim(b,'Slip',h,r)
    petal_band(b,'Slip',.108,.082,13,.012)
    spout(b,'Glaze',[(-.081,.044),(-.124,.061),(-.151,.099),(-.158,.137),(-.186,.161),(-.207,.165)],[.037,.032,.024,.018,.018,.024],'Slip')
    handle(b,'Glaze',[(.065,.138),(.119,.155),(.159,.146),(.172,.112),(.167,.08),(.147,.049),(.091,.038)],.013)
    with b.section(b.layer+' lid'):lid(b,'Glaze','Slip',.157,.073)

@item('Coffee-pot','Octagonal stovetop coffee brewer with a hinged lid.')
def moka(b):
    b.turn('Pewter',0,0,[(0,.061),(.013,.065),(.105,.045),(.115,.047),(.123,.041),
        (.206,.072),(.215,.075),(.221,.044)],8)
    trim(b,'Steel',.111,.047,.005,8)
    b.box('Iron',.061,0,.216,.067,.031,.024,.004)
    b.rod('Brass',(.085,-.021,.217),(.085,.021,.217),.006,9)
    handle(b,'Iron',[(.08,.217),(.104,.2),(.109,.156),(.093,.125)],.013)
    b.profile('Pewter',[(-.055,.176),(-.102,.219),(-.061,.217)],-.014,.014)
    b.turn('Pewter',0,0,[(.216,.075),(.231,.027)],8)
    b.turn('Iron',0,0,[(.224,.009),(.248,.014)],9)

@item('Kettle','Copper kettle with a high timber grip.')
def kettle(b):
    b.turn('Copper',0,0,[(0,.092),(.017,.114),(.052,.126),(.087,.125),(.12,.111),(.155,.073)],21,True)
    trim(b,'Brass',.021,.116,.005)
    spout(b,'Copper',[(-.108,.049),(-.159,.067),(-.187,.118),(-.196,.154)],[.031,.03,.022,.024],'Brass')
    for s in (-1,1):
        b.box('Brass',.104*s,0,.138,.032,.045,.067,.004)
        b.rod('Steel',(.113*s,-.026,.148),(.113*s,.026,.148),.009)
    handle(b,'Iron',[(.11,.149),(.116,.21),(.095,.271),(.064,.285),(-.064,.285),(-.095,.271),(-.116,.21),(-.11,.149)],.008)
    b.rod('Oiled',(-.068,0,.285),(.068,0,.285),.016,11)
    lid(b,'Copper','Iron',.155,.078)

@item('Milk-jug','Cream jug with a pinched pouring lip.')
def jug(b):
    profiles=[(0,.045),(.013,.058),(.074,.066),(.118,.048),(.158,.048),(.164,.055),(.165,.049),(.158,.041),(.118,.041),(.074,.058),(.015,.051),(.009,.04)]
    b.loft('Porcelain',[[(r*u-.024*(max(0,-u))**10*max(0,h-.118)/.047,r*v,h+.012*(max(0,-u))**15*max(0,h-.122)/.05) for u,v in ring(24)]
                         for h,r in profiles],True)
    handle(b,'Marine',[(.045,.137),(.077,.147),(.096,.126),(.092,.091),(.061,.063)],.008)
    trim(b,'Marine',.027,.061,.003)
    petal_band(b,'Marine',.066,.07,11,.009)

def plate(b,r=.163,height=.032,mat='Cloud',line='Delft'):
    b.turn(mat,0,0,[(0,.63*r),(.19*height,.78*r),(.66*height,.996*r),(height,r),
        (height,.927*r),(.54*height,.836*r),(.46*height,.628*r)],28,True)
    trim(b,line,height,r*.943,.0025,28)

@item('Serving-platter','Broad oval serving plate with a hand-painted rim.')
def platter(b):
    with b.at(matrix=Matrix.Diagonal((1.38,1.,1.,1.))):
        plate(b,.167,.033,'Porcelain','Glaze')
        trim(b,'Glaze',.018,.119,.002)
        for a,d in ring(22):b.oval('Glaze',.149*a,.149*d,.024,.004,.004,.003,7,4)

@item('Soup-bowl','Glazed bowl with a raised foot.')
def soup_bowl(b):
    hollow(b,'Cloud',[(0,.049),(.01,.049),(.017,.069),(.052,.096),(.091,.11),(.096,.114)])
    trim(b,'Cerulean',.092,.111,.004)
    trim(b,'Cerulean',.078,.106,.002)
    trim(b,'Cerulean',.071,.104,.002)

@item('Water-glass','Clear tumbler with a thick fluted base.')
def tumbler(b):
    hollow(b,'Flint',[(0,.03),(.011,.032),(.082,.039),(.136,.04)],.003)
    for u,v in ring(12):
        b.rod('SeaGlass',(.03*u,.03*v,.009),(.036*u,.036*v,.073),.0022,5)
    trim(b,'SeaGlass',.134,.04,.0017)

@item('Goblet','Stemmed glass goblet with a gold rim.')
def goblet(b):
    b.turn('SeaGlass',0,0,[(0,.042),(.005,.042),(.013,.013),(.031,.005),(.091,.006),(.107,.016)],16,True)
    with b.at(0,0,.101):
        hollow(b,'Flint',[(0,.012),(.02,.037),(.059,.049),(.088,.043),(.105,.039)],.0027)
        trim(b,'Brass',.105,.039,.0013)

@item('Lidded-crock','Wide earthenware crock with a separate lid.')
def crock(b):
    hollow(b,'ClayBody',[(0,.083),(.014,.097),(.07,.117),(.161,.112),(.202,.101),(.218,.109)],.009)
    for h,r in ((.036,.106),(.151,.114),(.162,.112),(.211,.106)):trim(b,'Cream',h,r,.004)
    petal_band(b,'Cream',.116,.096,17,.017)
    with b.section(b.layer+' lid'):lid(b,'Clay','Cream',.219,.11)

@item('Vinegar-cruet','A pair of dressing bottles in a bent-wire carrier.')
def dressing(b):
    b.box('Oiled',0,0,.011,.21,.102,.022,-.005)
    for s in (-1,1):
        b.rod('Brass',(0,.04*s,.016),(0,.04*s,.235),.004)
        with b.at(s*.049,0,.022):
            b.turn('Honey' if s==1 else 'Wine',0,0,[(0,.033),(.016,.041),(.081,.038),(.108,.016),(.146,.014),(.152,.018)],14,True)
            b.turn('Cork',0,0,[(.149,.012),(.171,.014)],9)
            trim(b,'Porcelain',.069,.039,.004)
            trim(b,'Brass',.046,.041,.004)
    b.rod('Grain',(0,-.044,.233),(0,.044,.233),.009)

@item('Utensil-jar','Stoneware utensil cup, wooden spoons and a slotted turner.')
def tools_jar(b):
    hollow(b,'WhiteSlip',[(0,.053),(.012,.06),(.116,.061),(.134,.066),(.14,.063)])
    trim(b,'Glaze',.128,.065)
    for i in range(4):
        with b.at((i-1.5)*.009,.017*(-1)**i,.004,az=.21*(i-1),ry=(i-1.5)*.208):
            b.rod('Grain',(0,0,0),(0,0,.252+.023*i),.008)
            if i<3:b.oval('Birch',0,0,.256+.023*i,.025,.011,.044)
            else:
                b.box('Cut',0,0,.325,.069,.009,.078,-.002)
                for k in (-1,0,1):b.box('Oiled',k*.016,-.005,.331,.006,.002,.042)

@item('Amphora','Double-handled urn with a narrow neck.')
def urn(b):
    hollow(b,'ClayBody',[(0,.076),(.031,.113),(.178,.171),(.258,.165),(.307,.122),
        (.334,.068),(.414,.064),(.445,.082),(.451,.086)],.012)
    for s in (-1,1):
        handle(b,'ClayRim',[(s*x,z) for x,z in ((.058,.391),(.131,.411),(.171,.378),(.171,.313),(.148,.276))],.016)
    for r,h in ((.164,.168),(.169,.24),(.166,.251),(.078,.438)):trim(b,'Ink',h,r,.006)
    petal_band(b,'Ink',.17,.205,14,.018)

@item('Bud-vase','Tall bottle vase with a flared lip and cobalt decoration.')
def vase(b):
    hollow(b,'Porcelain',[(0,.037),(.032,.054),(.118,.061),(.164,.043),(.192,.023),(.271,.021),(.289,.033)],.005)
    for r,h in ((.048,.026),(.057,.083),(.059,.094),(.031,.287)):trim(b,'Cerulean',h,r,.004)
    petal_band(b,'Cerulean',.059,.124,11,.012)

@item('Fruit-bowl','Open ribbed ceramic compote on a pedestal.')
def compote(b):
    b.turn('Kelp',0,0,[(0,.088),(.012,.083),(.041,.031),(.097,.031),(.118,.094)],16,True)
    with b.at(0,0,.114):
        hollow(b,'Celadon',[(0,.085),(.021,.14),(.066,.177),(.093,.189),(.103,.19)],.009)
        trim(b,'Cream',.1,.19,.005)
        for u,v in ring(22):
            b.pipe('Slip',[(.08*u,.08*v,.001),(.14*u,.14*v,.021),(.173*u,.173*v,.065),(.186*u,.186*v,.091)],.0028,6)

@item('Hanging-colander','A handled metal strainer with a loop for hanging.')
def sieve(b):
    hollow(b,'Zinc',[(0,.064),(.015,.082),(.047,.109),(.084,.127),(.096,.132)],.004)
    trim(b,'Iron',.094,.131,.005)
    for j in range(3):
        r=(.092,.109,.122)[j]
        h=(.028,.047,.075)[j]
        for u,v in ring(24):
            b.oval('SteelGrey',u*r,v*r,h,.005,.005,.006,5,3)
    for s in (-1,1):
        with b.at(s*.151,0,.088):trim(b,'Steel',0,.025,.005,13)
    with b.at(0,.141,.09,ry=pi/2):trim(b,'Steel',0,.019,.003,11)

@item('Tagine','Conical cooker. The lid and base are separate meshes.')
def tagine(b):
    hollow(b,'ClayBody',[(0,.115),(.02,.137),(.054,.166),(.063,.162)],.008)
    with b.section(b.layer+' lid'):
        b.turn('Jade',0,0,[(.059,.157),(.077,.151),(.12,.095),(.212,.045),(.253,.036),(.269,.046),(.275,.047),
                       (.274,.033),(.211,.034),(.093,.106),(.072,.137),(.067,.143)],24,True)
        for r,h in ((.153,.072),(.124,.099),(.044,.215),(.044,.266)):trim(b,'Linen',h,r,.004)

@item('Preserving-pot','Twin-handled copper pan with dark stove marks.')
def copper_pot(b):
    hollow(b,'Copper',[(0,.118),(.012,.139),(.151,.154),(.16,.157)],.007)
    for z,r,m in ((.016,.14,'Iron'),(.154,.155,'Brass')):trim(b,m,z,r,.006)
    for s in (-1,1):
        b.pipe('Iron',[(s*.143,-.047,.132),(s*.191,-.064,.137),(s*.212,-.036,.137),(s*.212,.036,.137),(s*.191,.064,.137),(s*.143,.047,.132)],.011,7)
        for a in (-1,1):b.oval('Brass',s*.145,.048*a,.131,.014,.014,.014)

@item('Measuring-cup','Enamel jug with graduated cobalt lines.')
def measure_cup(b):
    hollow(b,'Cloud',[(0,.049),(.009,.058),(.119,.061),(.127,.063)])
    trim(b,'Delft',.123,.062,.004)
    for i in range(9):
        h=.024+.01*i
        w=.029 if i%4==0 else .019 if i%2==0 else .012
        b.box('Delft',w*.5-.012,-.058-.00038*i,h,w,.004,.003)
    handle(b,'Delft',[(.057,.106),(.088,.105),(.095,.092),(.095,.044),(.086,.032),(.054,.032)],.006)
