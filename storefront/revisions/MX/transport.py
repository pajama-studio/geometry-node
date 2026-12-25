"""Road and stall vehicles with usable, articulated-by-layer display parts. Static geometry."""
from trades import *
PALETTE.update(Tyre='333231',Tread='453D37',Trike='8A3130',CartBlue='38677E',Van='4F8F7A',CreamVan='F4E1B8',
    JadeDark='266355',TailLamp='A62420',Parcel='CE9956',Cargo='CAA170',PaperWrap='EAD8B2')

def cycle_wheel(b,x,y,r=.327,tyre=.026,spokes=14,mat='Steel'):
    with b.at(x,y,r,rx=pi/2):
        trim(b,'Tyre',0,r-tyre,tyre,24)
        trim(b,mat,0,r-2*tyre+.002,tyre*.497,24)
        b.turn(mat,0,0,[(-.066,.021),(-.047,.029),(.046,.029),(.066,.021)],10)
        for j,(u,v) in enumerate(ring(spokes)):
            b.rod('Pewter',(0,0,.03*(-1)**j),((r-2*tyre)*u,(r-2*tyre)*v,0),.0058,5)
        for s in (-1,1):
            b.rod('Brass',(0,0,.059*s),(0,0,.074*s),.021,9)

def cycle(b,trike=False):
    paint='Trike' if trike else 'CartBlue'
    with b.section('Wheels'):
        cycle_wheel(b,-.551,0)
        if trike:
            for s in (-1,1):cycle_wheel(b,.679,.539*s,.291)
            b.rod('Iron',(.679,-.615,.291),(.679,.615,.291),.027,9)
        else:
            cycle_wheel(b,.554,0)
        with b.at(-.551,0,.327):arch(b,paint,0,0,.375,.375,.031,-.047,.094,16,.55,2.86)
        if not trike:
            with b.at(.554,0,.327):arch(b,paint,0,0,.373,.373,.027,-.044,.088,16,.846,2.819)
    with b.section('Frame'):
        for s in (-1,1):
            b.rod(paint,(-.551,s*.056,.327),(-.191,0,.817),.016)
            b.rod(paint,(-.551,s*.056,.327),(-.068,0,.27),.016)
            if not trike:
                b.pipe(paint,[(.554,s*.048,.327),(.441,s*.056,.497),(.359,.037*s,.729),(.327,0,.799)],.019,7)
        hub=(-.068,0,.27)
        front=.254 if not trike else .171
        b.rod(paint,hub,(-.182,0,.802),.026)
        if trike:
            b.pipe(paint,[hub,(.131,0,.233),(.682,0,.264)],.039)
            b.rod(paint,(.193,0,.235),(.171,0,.821),.032)
        else:
            b.rod(paint,hub,(.352,0,.724),.026)
            b.rod(paint,(.36,0,.699),(.29,0,.951),.031,8)
        b.beam(paint,(-.176,0,.779),(.171 if trike else .304,0,.846),.038,.035)
        b.rod('Steel',(-.176,0,.774),(-.216,0,.961),.018)
        b.oval('Leather',-.208,0,.967,.151,.099,.042,14,7)
        b.rod('Pewter',(.171 if trike else .294,0,.808), (front,0,1.087),.021)
        b.pipe('Pewter',[(front-.094,-.35,1.129),(front-.074,-.24,1.128),(front,-.167,1.096),
             (front,.167,1.096),(front-.074,.24,1.128),(front-.094,.35,1.129)],.019,9)
        for s in (-1,1):b.rod('Oiled',(front-.078,s*.237,1.128),(front-.099,s*.36,1.13),.027)
        b.oval('Brass',front-.035,-.193,1.133,.037,.037,.021)
        with b.at(-.068,0,.27,rx=pi/2):
            trim(b,'Iron',.071,.096,.012,18)
            for u,v in ring(5):b.rod('Iron',(0,0,.071),(.098*u,.098*v,.071),.008,6)
            b.rod('Iron',(0,0,-.104),(0,0,.104),.021)
        for s in (-1,1):
            b.rod('Steel',(-.068,-.093*s,.269),(-.133*s-.068,-.109*s,.269+.043*s),.012)
            b.box('Iron',-.133*s-.068,-.144*s,.269+.043*s,.083,.108,.026,.005)
            b.rod('Tyre',(-.551,-.061,.327+.028*s),(-.068,-.07,.27+.095*s),.006,6)
        if not trike:
            b.rod('Steel',(-.294,0,.306),(-.397,.249,.012),.013)
            b.box('Iron',-.397,.249,.009,.053,.037,.018)
    if trike:
        with b.section('Bread chest'):
            b.box('Oak',.694,0,.369,.882,1.034,.131,.018)
            b.box('Grain',.704,0,.692,.815,.952,.557,.016)
            for s in (-1,1):
                b.box('Wine',.705,.471*s,.706,.819,.03,.567,.004)
                with b.at(.71,.47*s,.788,az=0 if s==-1 else pi):
                    placard(b,'BREAD',0,-.021,0,.745,.241,'Trike','Linen','Gold',.478)
            b.box('Oak',.69,0,.964,.867,1.011,.074,.012)
            for k in range(2):
                with b.at(.691,.221*(2*k-1),.993):box_tray(b,.711,.417,.184)
            for k in range(3):
                put_item(b,'Baguette',.694,-.341+k*.124,1.015,.014*sin(k),size=.918)
                with b.at(.506+.19*k,.221,1.014,az=pi*.49):loaf(b,.764)
    else:
        with b.section('Carrier'):
            for s in (-1,1):
                b.rod('Steel',(-.551,.066*s,.327),(-.689,.123*s,.741),.012)
                b.rod('Steel',(-.17,0,.796),(-.571,.107*s,.729),.013)
                b.box('Steel',-.576,.108*s,.732,.536,.026,.027)
            with b.at(-.582,0,.744):
                box_tray(b,.539,.376,.217)
                put_item(b,'Parcel-stack',.012,0,.022,.029,size=.619)
        b.rod(paint,(.339,0,.738),(.39,0,.84),.018)
        b.oval('Iron',.391,0,.849,.061,.056,.054)
        b.oval('Lamp',.439,0,.851,.026,.043,.044)

@item('Delivery-bike','Step-over bicycle with kickstand, bell and a rear parcel rack.')
def bicycle(b):cycle(b)
@item('Bread-trike','Three-wheel bakery carrier with two open bread bins.')
def tricycle(b):cycle(b,True)

def street_cart(b,cold=False):
    trimc='Mint' if cold else 'Cherry'
    dark='JadeDark' if cold else 'Oxblood'
    with b.section('Carriage'):
        b.rod('Iron',(.323,-.538,.349),(.323,.538,.349),.031,10)
        for s in (-1,1):
            cycle_wheel(b,.323,s*.451,.349,.032,12,'Oiled')
            b.box('Oiled',0,s*.271,.394,1.406,.068,.094,.007)
            b.beam('Oiled',(-.484,s*.283,.405),(-.576,s*.321,.036),.062,.063,.006)
            b.box('Iron',-.576,s*.321,.029,.082,.085,.058,.008)
            b.beam('Oiled',(-.417,s*.273,.389),(-.979,s*.322,.803),.047)
        b.rod('Oiled',(-.979,-.366,.803),(-.979,.366,.803),.036,10)
    with b.section('Cabinet'):
        b.box(trimc,0,0,.647,1.411,.733,.438,.022)
        b.box('Cream',0,0,.886,1.487,.813,.077,-.011)
        for s in (-1,1):
            with b.at(-.179,.364*s,.648,az=0 if s==-1 else pi):
                placard(b,'ICES' if cold else 'TEA',0,-.016,0,.723,.307,dark,'Linen','Brass',.578)
            for j in (-1,1):
                b.box(dark,.672*s,.341*j,.654,.058,.063,.441,.003)
    if cold:
        with b.section('Cold counter'):
            for x in (-.393,.0,.388):
                b.turn('Pewter',x,0,[(.921,.161),(.955,.163),(.971,.139),(.982,.066)],15)
                b.oval('Grain',x,0,.992,.049,.031,.03)
        with b.section('Shade'):
            for s in (-1,1):b.rod('Pine',(.651*s,.317,.896),(.651*s,.317,2.166),.033)
            b.rod('Oiled',(-.749,.313,2.163),(.755,.313,2.163),.034)
            for i in range(11):
                x=(i-5)*.156
                m='Rose' if i%2 else 'Linen'
                panel(b,m,x,.156,-.57,.31,1.98,2.21,.033)
                panel(b,m,x,.156,.31,.545,2.21,2.105,.033)
                hem(b,m,x,.156,-.562,1.974,.128)
            for s in (-1,1):
                b.beam('Grain',(s*.65,.321,1.664),(s*.65,-.504,1.969),.036)
    else:
        with b.section('Service'):
            b.turn('Brass',.357,0,[(.924,.153),(.964,.147),(.987,.093),(1.041,.174),
                      (1.319,.187),(1.415,.169),(1.448,.122)],17,True)
            with b.at(.357,0,1.441):lid(b,'Copper','Brass',0,.143)
            b.rod('Brass',(.357,-.142,1.124),(.357,-.247,1.124),.02)
            b.rod('Brass',(.357,-.246,1.128),(.357,-.246,1.064),.02)
            b.box('Oiled',.357,-.217,1.164,.147,.031,.027)
            b.rod('Steel',(.357,-.217,1.121),(.357,-.217,1.166),.01)
            put_item(b,'Tea-service',-.249,.012,.924,size=.923)

@item('Tea-wagon','Tea service and a brass urn on a wheeled cart.')
def tea_wagon(b):street_cart(b)
@item('Ice-cream-cart','Three chilled tubs below a pink striped canopy.')
def ice_cart(b):street_cart(b,True)

@item('Wheelbarrow','An empty zinc tray on a single rubber wheel.')
def barrow(b):
    with b.section('Frame'):
        cycle_wheel(b,.538,0,.209,.046,9,'Jade')
        for j in (-1,1):
            b.pipe('Grain',[(.566,j*.062,.207),(.302,j*.216,.392),(-.422,j*.256,.396),(-.911,j*.267,.711)],.038,8)
            b.rod('Wader',(-.776,j*.26,.622),(-.984,j*.274,.764),.043,9)
            b.pipe('Iron',[(-.411,j*.218,.441),(-.423,j*.218,.026),(-.291,j*.218,.026),(-.177,j*.218,.422)],.026,7)
        b.box('Oiled',0,0,.414,.734,.556,.049)
    with b.section('Tray'):
        b.loft('Zinc',[[(x+dx,y,z) for x,y in rect(w,d,.069)] for z,dx,w,d in
              ((.426,-.021,.724,.542),(.759,.018,1.178,.712),(.767,.018,1.14,.677),(.443,-.021,.69,.508))])
        for s in (-1,1):
            b.box('Steel',.018,s*.351,.759,1.054,.031,.027,.006)


def vanwheel(b,x,s):
    with b.at(x,s*.719,.333,rx=-s*pi/2):
        b.turn('Tyre',0,0,[(-.113,.262),(-.098,.318),(-.073,.333),(.065,.333),(.097,.309),(.101,.279),(.092,.191)],28,True)
        b.turn('JadeDark',0,0,[(.083,.226),(.114,.225),(.131,.141)],24)
        trim(b,'CreamVan',.108,.226,.012,24)
        b.turn('Pewter',0,0,[(.129,.142),(.148,.118),(.167,.052)],17,True)
        for u,v in ring(6):
            b.turn('Brass',u*.167,v*.167,[(.117,.013),(.134,.013)],7)
    with b.at(x,.706*s,.333):
        arch(b,'JadeDark',0,0,.429,.429,.052,-.159,.318,20,-.08,pi+.08)
        arch(b,'Van',0,0,.427,.427,.019,s*.159-.015,.03,20,-.08,pi+.08)

@item('Box-van','Three-door dairy van. Seats and steering wheel are visible through the glass.')
def van(b):
    with b.section('Axles'):
        for x in (-1.117,1.174):
            b.rod('Iron',(x,-.741,.333),(x,.741,.333),.057,9)
            for s in (-1,1):vanwheel(b,x,s)
        b.box('Iron',-.03,0,.43,3.662,1.036,.185,.036)
        for s in (-1,1):
            b.box('Steel',1.849*s,0,.378,.129,1.701,.122,-.019)
            b.box('Iron',.093,.697*s,.368,1.463,.328,.058,-.007)
            for k in (-1,1):
                b.box('Iron',1.755*s,k*.454,.387,.331,.085,.118,.009)
    with b.section('Body'):
        b.box('Van',-.002,0,.647,3.614,1.073,.329,-.062)
        for x,w in ((-1.696,.274),(.031,1.511),(1.678,.251)):
            b.box('Van',x,0,.641,w,1.392,.429,-.038)
        b.box('Van',-.959,0,.906,1.798,1.502,.313,-.042)
        b.box('CreamVan',-.958,0,1.493,1.784,1.493,.951,-.071)
        b.box('JadeDark',-.953,0,1.047,1.81,1.519,.048,.039)
        b.box('Van',-.95,0,1.982,1.844,1.55,.102,-.02)
        b.box('CreamVan',-.949,0,2.046,1.721,1.456,.081,-.016)
        for side in (-1,1):
            with b.at(-.943,.746*side,1.512,az=0 if side==-1 else pi):
                placard(b,'DAIRY',0,-.016,0,1.263,.452,'Van','Linen','Gold',.583)
                letters(b,'FRESH MILK',0,-.001,-.317,.083,'JadeDark',.661,.068)
            b.box('JadeDark',-1.855,.346*side,1.314,.075,.676,1.156,.012)
            b.box('Van',-1.896,.346*side,1.312,.031,.611,1.059,.012)
            b.box('Pewter',-1.927,.068*side,1.084,.044,.036,.226,.009)
            b.box('TailLamp',-1.848,.604*side,.637,.058,.117,.159,.02)
        b.box('Sash',-1.861,0,.604,.026,.453,.168,.012)
        with b.at(-1.875,0,.604,az=-pi/2):letters(b,'MD 02',0,-.002,0,.089,'Iron')
    with b.section('Cab'):
        b.box('Van',.474,0,.936,1.073,1.42,.376,-.029)
        b.box('JadeDark',.477,0,1.107,1.089,1.474,.05,.031)
        b.box('Oiled',.462,0,1.128,.95,1.361,.036,.015)
        for s in (-1,1):
            b.box('Van',.006,.681*s,1.416,.115,.093,.674,.018)
            b.beam('Van',(.977,.681*s,1.107),(.746,.681*s,1.728),.088,.084,.012)
            b.box('Van',.432,.681*s,1.716,.814,.082,.072,.012)
            b.box('Van',.398,s*.712,.764,.719,.038,.614,.015)
            b.box('JadeDark',.399,s*.734,.766,.657,.025,.538,.01)
            b.box('Van',.398,s*.751,.771,.631,.019,.513,.01)
            b.rod('Pewter',(.093,s*.786,.979),(.267,s*.786,.979),.015)
            for x in (.107,.254):
                b.rod('Pewter',(x,s*.787,.979),(x,s*.742,.979),.013)
            b.rod('Steel',(.917,.673*s,1.224),(.901,.909*s,1.381),.017)
            b.box('Iron',.903,.917*s,1.426,.053,.103,.185,-.011)
            b.box('Pewter',.872,.917*s,1.426,.016,.091,.154,.005)
        b.box('JadeDark',.384,0,1.767,.934,1.527,.089,-.019)
        b.box('CreamVan',.38,0,1.839,.895,1.481,.086,-.017)
        with b.at(.868,0,1.411,ry=-.354):
            b.box('Van',0,0,0,.067,.057,.68,.008)
            for s in (-1,1):
                b.rod('Iron',(.039,.087*s,-.297),(.041,.391*s,-.178),.009)
                b.rod('Iron',(.038,.186*s,-.181),(.038,.607*s,-.181),.013)
    with b.section('Glass'):
        for s in (-1,1):
            b.profile('Pane',[(.044,1.122),(.978,1.122),(.744,1.712),(.044,1.712)],.676*s-.01,.676*s+.01)
        with b.at(.868,0,1.411,ry=-.354):b.box('Pane',0,0,0,.027,1.337,.641)
    with b.section('Seats'):
        for s in (-1,1):
            b.box('Leather',.324,.326*s,1.174,.441,.526,.082,-.017)
            with b.at(.128,.326*s,1.337,ry=-.121):b.box('Leather',0,0,0,.109,.516,.428,-.018)
        b.box('Iron',.837,0,1.188,.228,1.33,.142,-.019)
        b.rod('Steel',(.796,.32,1.201),(.608,.32,1.34),.028)
        with b.at(.6,.32,1.346,ry=-1.008):
            trim(b,'OakDark',0,.167,.019,17)
            for x,y in ring(3):b.rod('Steel',(0,0,0),(.164*x,.164*y,0),.009,6)
    with b.section('Bonnet'):
        b.box('Van',1.381,0,.932,.879,1.367,.426,-.071)
        b.box('CreamVan',1.383,0,1.154,.842,1.318,.071,-.015)
        b.box('Iron',1.827,0,.811,.086,.784,.524,.031)
        for i in range(-6,7):
            b.box('Pewter',1.877,.057*i,.822,.028,.022,.451,.005)
        for z in (.583,1.046):b.box('Steel',1.871,0,z,.039,.781,.036,.009)
        for s in (-1,1):
            with b.at(1.769,.541*s,.878,ry=pi/2):
                b.turn('JadeDark',0,0,[(-.113,.079),(.04,.157),(.088,.144)],16)
                trim(b,'Pewter',.083,.131,.018,16)
                b.oval('Lamp',0,0,.089,.126,.126,.047,15,7)
            for i in range(5):
                b.box('JadeDark',1.107+.078*i,.681*s,.962,.039,.027,.153,.011)
        b.box('Cream',1.887,0,.487,.062,.47,.149,.009)
        with b.at(1.918,0,.487,az=pi/2):letters(b,'MD 02',0,-.002,0,.094,'Iron')

@item('Tow-trolley','A two-wheel dolly with a toe plate for crates and sacks.')
def dolly(b):
    for s in (-1,1):
        with b.at(.293*s,.121,.136,ry=pi/2):
            b.turn('Tyre',0,0,[(-.036,.136),(.036,.136)],16)
            b.rod('Brass',(0,0,-.046),(0,0,.046),.054,9)
        b.rod('Rail',(.237*s,-.003,.027),(.237*s,.063,1.29),.024)
        b.pipe('Rail',[(.237*s,.048,1.183),(.237*s,.072,1.351),(.238*s,.26,1.368)],.023)
        b.rod('Oiled',(.237*s,.187,1.362),(.237*s,.327,1.376),.032)
        b.box('Steel',s*.229,.06,.129,.041,.184,.076,.009)
    b.rod('Iron',(-.331,.119,.136),(.331,.119,.136),.021)
    for h in (.189,.513,.836,1.193):b.box('Grain',0,.048*h,h,.509,.03,.082,.007)
    b.box('Steel',0,-.131,.021,.563,.337,.042,.004)

@item('Parcel-stack','Three individual tied paper parcels stacked for delivery.')
def parcels(b):
    for n,(x,y,h,w,d,t,a) in enumerate(((0,0,0,.529,.414,.201,.0),(-.05,.006,.206,.429,.292,.157,.076),(-.054,0,.368,.343,.232,.112,-.05))):
        with b.at(x,y,h,a):
            b.box(('Parcel','PaperWrap','Cargo')[n],0,0,.5*t,w,d,t,-.007)
            for j in range(2):
                with b.at(az=pi*.5*j):
                    ww=w if not j else d
                    b.pipe('Loop',[(0,0,.003),(-ww/2+.008,0,.003),(-ww/2,0,.009),(-ww/2,0,t-.006),
                         (-ww/2+.005,0,t),(.5*ww-.007,0,t),(.5*ww,0,t-.008),(.5*ww,0,.005),(.5*ww-.008,0,.003),(0,0,.003)],.0052,6)
            b.box('Cream',w*.226,-.068,t,.117,.069,.007,.006)
            for j in range(3):b.box('Oiled',w*.22,-.079+j*.015,t+.004,.079-.013*j,.004,.002)

@item('Postal-satchel','Leather mailbag with two buckles and a slung handle.')
def satchel(b):
    b.box('Oiled',0,0,.173,.448,.157,.346,-.029)
    b.box('Leather',0,-.024,.254,.459,.154,.207,-.027)
    for s in (-1,1):
        b.box('OakDark',.138*s,-.1,.191,.046,.019,.294,.006)
        b.box('Brass',.138*s,-.114,.151,.068,.016,.056,.006)
        b.box('OakDark',.138*s,-.124,.153,.043,.006,.032,.004)
    b.pipe('Grain',[(-.203,.014,.258),(-.249,.019,.423),(-.164,.041,.573),(.048,.021,.614),
           (.206,.036,.546),(.248,.011,.369),(.204,.006,.17)],.019,8)
    b.rod('Oiled',(-.083,0,.356),(.083,0,.356),.017,9)

@item('Fish-trug','Open trug with a rope handle, ice and three fish.')
def trug(b):
    for j in range(5):
        b.box('Grain',0,0,.017+j*.041,.62+j*.028,.404+j*.013,.041,.036)
        if j<4:b.box('Oak',0,0,.036+j*.041,.624+j*.028,.406+j*.013,.008,.036)
    b.box('Ice',0,0,.206,.686,.418,.036,.026)
    for j in range(3):put_item(b,'Trout',.024*(j-1),.134*(j-1),.226,.068*(j-1),size=.86)
    for side in (-1,1):
        b.pipe('Loop',[(.307*side,-.13,.164),(.401*side,-.133,.248),(.415*side,0,.287),(.401*side,.132,.248),(.307*side,.13,.164)],.019)
        for k in range(3):b.oval('SeaSalt',.274*side,.14*(k-1),.225,.06,.049,.024,6,4,False)
