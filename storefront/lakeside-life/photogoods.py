"""Equipment for a portrait sitting and a small photographic print laboratory."""
from photoatelier import *
PALETTE.update(Darkroom='482C35',OldVelvet='854452',Sunprint='E6C996',GlassPlate='628590',Bulb='F8E7C1',
              WashTray='39726F',BlueBlack='284453',Fibre='EFBF92',Woven='AE7048',Scenery='5D9295')
def picture(b,x,y,z,w,h,index=0,frame=True):
    # Each print is a miniature relief on photographic paper.
    with b.at(x,y,z):
        if frame:frame_board(b,0,.031,0,w,h,'Walnut','Linen',.06*w)
        else:b.box('Linen',0,0,0,w,.012,h,.004)
        t=min(w*.879,h*.926)
        with b.at(matrix=pose(0,-.008,0)@Matrix.Diagonal((t,1,t,1.))):
            b.box('Sunprint' if index%2 else 'Scenery',0,-.004,.0,.974,.012,.962)
            if index%3==0:
                b.oval('Bone',-.269,-.011,.258,.114,.007,.114,12,7)
                b.profile('OliveLeaf',[(-.482,-.104),(-.482,.129),(-.157,.057),(.174,.19),(.477,.252),(.482,-.104)],-.016,-.008)
                b.box('InkBlue',0,-.015,-.261,.969,.009,.393)
                b.profile('Whitewash',[(-.266,-.237),(-.015,.323),(-.015,-.237)],-.027,-.012)
                b.profile('Lemon',[(.02,-.167),(.02,.213),(.278,-.167)],-.024,-.013)
                b.profile('Walnut',[(-.328,-.251),(.379,-.251),(.239,-.34),(-.229,-.34)],-.026,-.015)
            if index%3==1:
                b.oval('Sepia',0,-.011,.158,.195,.007,.233,13,8)
                b.profile('Sepia',[(-.394,-.461),(-.353,-.233),(-.086,-.141),(-.062,.077),(.094,.034),(.141,-.163),(.358,-.272),(.4,-.461)],-.017,-.009)
                b.profile('Sepia',[(-.069,.27),(-.244,.082),(-.145,.051)],-.016,-.009)
                b.profile('Linen',[(-.113,-.133),(-.092,-.276),(.021,-.192),(.124,-.267),(.126,-.139),(.021,-.179)],-.023,-.013)
            if index%3==2:
                b.box('InkBlue',0,-.009,-.277,.968,.016,.342)
                b.profile('Lace',[(-.213,-.274),(-.106,.267),(.088,.267),(.173,-.274)],-.026,-.013)
                b.box('Briar',-.013,-.029,.073,.258,.011,.066)
                b.box('Walnut',-.011,-.024,.266,.288,.02,.069)
                b.box('Cream',-.011,-.014,.336,.169,.014,.123)
                b.profile('Briar',[(-.173,.381),(.16,.381),(0,.461)],-.026,-.008)
def backdrop_sweep(b,w=3.626):
    path=[(-1.097,.011),(-.441,.011)]+[(-.441+.437*cos(t),.448+.437*sin(t)) for t in [-pi/2+pi*(i+1)/16 for i in range(8)]]+[(0,2.791)]
    b.loft('Scenery',[[(x,v+shift,z+dz) for x,shift,dz in [(-w/2,-.011,.012),(w/2,-.011,.012),(w/2,.011,-.011),(-w/2,.011,-.011)]] for v,z in path])
@photo('Portrait-Backdrop','Furniture','Curved painted studio sweep with a pair of tied-back velvet drapes.')
def backdrop(b):
    for s in (-1,1):
        b.box('Walnut',1.887*s,0,.053,.201,.739,.106,.019)
        b.rod('Brass',(1.884*s,0,.079),(1.884*s,0,2.916),.04,8)
        for k in range(5):
            x=s*(1.761-.116*k)
            path=[(x,-.168-.062*(k%2),2.85),(s*(1.784-.077*k),-.273,2.058),
                  (s*(1.764-.043*k),-.368,1.17),(s*(1.751-.072*k),-.484,.634),
                  (s*(1.73-.097*k),-.541-.081*(k%2),.056)]
            b.pipe('OldVelvet' if k%2 else 'Briar',path,[.12,.119,.062,.088,.111],9)
        b.box('Brass',1.674*s,-.346,1.157,.334,.211,.077,.033)
    b.rod('Brass',(-1.988,-.034,2.846),(1.988,-.034,2.846),.064,10)
    b.box('Briar',0,-.05,2.793,3.823,.26,.184,-.031)
    backdrop_sweep(b)
@photo('Posing-Chair','Furniture','Bentwood seat with a scalloped back, curved arms and a buttoned cushion.')
def posing_chair(b):
    for s in (-1,1):
        for q in (-1,1):
            b.beam('Mahogany',(.309*s,.297*q,.018),(.263*s,.228*q,.58),.059,.071)
        b.pipe('Mahogany',[(s*.289,-.226,.446),(s*.303,-.226,.742),(s*.254,.033,.773),(s*.25,.251,.766),(s*.26,.303,1.214)],.041,10)
    b.box('Walnut',0,0,.469,.689,.637,.112,.071)
    b.oval('OldVelvet',0,0,.58,.344,.324,.105,16,8)
    b.oval('Mahogany',0,.312,1.034,.346,.061,.367,18,8)
    b.oval('Briar',0,.269,1.04,.303,.051,.319,16,9)
    for x,y in ring(6):b.oval('GoldFoil',.171*x,.229,1.054+.188*y,.018,.019,.022,8,4)
@photo('Portrait-Reflector','Equipment','Oval silvered reflector on a tilt frame with a weighted base.')
def mirror_stand(b):
    b.turn('Iron',0,0,[(0,.343),(.063,.336),(.102,.067),(.91,.036)],13)
    for s in (-1,1):b.pipe('Iron',[(0,0,.763),(s*.498,0,.942),(s*.492,0,1.581)],.034,7)
    b.rod('Brass',(-.541,0,1.521),(.541,0,1.521),.037,9)
    with b.at(0,0,1.518,rx=.177):
        b.oval('Mahogany',0,0,0,.463,.055,.81,20,10)
        b.oval('Silver',0,-.032,0,.447,.041,.789,20,10)
@photo('Studio-Flood','Equipment','Focusing stage lamp with a curved bowl, bright face and side adjusters.')
def studio_lamp(b):
    tripod(b,1.682,.517)
    for s in (-1,1):
        b.pipe('Iron',[(0,0,1.686),(s*.404,0,1.751),(s*.414,0,2.126)],.027)
    b.rod('Brass',(-.449,0,2.123),(.452,0,2.123),.043)
    with b.at(0,0,2.123,rx=pi/2-.251):
        b.turn('PewterBlue',0,0,[(-.373,.113),(-.336,.162),(-.142,.163),(.113,.308),(.229,.398),(.286,.401),(.286,.367),(.249,.369),(.059,.206)],18)
        b.turn('Candle',0,0,[(.201,.35),(.237,.358)],16)
        b.oval('Lamp',0,0,.242,.153,.154,.088,11,7)
        b.band('Tin',0,0,.279,.396,.017,18)
@photo('Darkroom-Booth','Structure','Removable-roof lab booth with a curtained entry, partition and a red work light.',(3,3),
       ((1.323,1.36,2.183,33),))
def darkbooth(b):
    for x in (.15,2.85):b.box('Darkroom',x,1.5,1.452,.113,2.76,2.904,.009)
    b.box('Darkroom',1.5,2.825,1.452,2.727,.112,2.904,.008)
    b.box('BlueBlack',1.037,.164,1.428,1.846,.134,2.843,.009)
    b.box('BlueBlack',2.428,.164,2.577,.935,.134,.583)
    b.rod('Brass',(1.881,.203,2.199),(2.873,.203,2.199),.028)
    for i in range(6):
        x=2.739-.119*i
        b.pipe('Briar' if i%2 else 'Darkroom',[(x,.184,2.203),(2.794-i*.069,.156,1.641),(2.752-i*.051,.134,.87),(2.707-i*.093,.219,.031)],[.093,.078,.061,.094],9)
    placard(b,'DARKROOM',1.017,.085,2.244,1.606,.34,'Darkroom','Cream','Brass')
    b.turn('Safelight',1.647,.148,[(2.33,.107),(2.598,.117)],10)
    b.box('Iron',1.648,.153,2.621,.263,.274,.119,.021)
    with b.section('Roof'):
        b.box('FilmBlack',1.5,1.49,2.897,2.925,2.889,.136,.028)
        b.rod('Iron',(1.43,1.521,2.461),(1.43,1.521,2.861),.031,8)
        b.turn('Safelight',1.43,1.521,[(2.247,.123),(2.511,.123)],10)
        b.turn('Iron',1.43,1.521,[(2.477,.251),(2.614,.052)],11)
@photo('Print-Sink','Furniture','Deep enamel sink with brass taps, a waste pipe and a wooden draining rack.')
def washing(b):
    board(b,0,0,1.409,.649,.688,'InkBlue','Walnut',.07,False,True)
    b.loft('Porcelain',[[(x,y,z) for x,y in rect(w,d,.045)] for w,d,z in [(1.27,.59,.671),(1.457,.753,1.031),(1.328,.633,1.037),(1.167,.451,.759)]])
    b.turn('Zinc',0,0,[(.036,.061),(.778,.058)],10)
    for x in (-.116,.116):
        b.pipe('Brass',[(x,.322,.89),(x,.334,1.278),(x,.284,1.307),(x,.067,1.312),(x,.048,1.249)],.026,8)
        b.rod('Brass',(x-.087,.321,1.142),(x+.087,.321,1.142),.017)
    for i in range(5):b.box('Larch',-.669+i*.078,0,1.057,.057,.743,.044,.007)
@photo('Photo-Enlarger','Equipment','Height-adjustable enlarger with a red filter, head column and bordered print easel.')
def enlarger(b):
    b.box('Polish',0,0,.033,.568,.61,.066,-.009)
    b.box('Ink',0,-.061,.071,.397,.388,.034,.008)
    b.box('Cream',0,-.074,.092,.289,.344,.012)
    b.rod('Zinc',(0,.236,.061),(0,.236,1.041),.028)
    b.box('Steel',0,.097,.784,.119,.342,.117,.009)
    b.turn('FilmBlack',0,-.043,[(.478,.076),(.548,.072),(.601,.118),(.776,.154),(.844,.186),(.981,.119),(1.019,.044)],14)
    b.box('Tin',0,-.037,.599,.417,.271,.026,.017)
    b.turn('Safelight',0,-.043,[(.464,.067),(.493,.061)],13)
    hand_wheel(b,.058,.124,.781,.063,'Brass',4,.012)
@photo('Negative-Line','Furniture','Film and print line on its own timber uprights.')
def negative_line(b):
    for x in (-.736,.736):
        b.box('Walnut',x,0,.96,.069,.083,1.92,.008)
        b.box('Walnut',x,0,.057,.123,.419,.114,.011)
    for k in (-1,1):
        z=1.438+.369*k
        b.rod('Twine',(-.746,0,z),(.746,0,z),.011)
        for i in range(4):
            x=(i-1.5)*.347
            with b.at(x,0,z,ry=sin(i+k)*.1):
                b.box('Cedar',0,0,-.033,.041,.044,.102,.004)
                if k==1:picture(b,0,-.011,-.187,.269,.316,(i+2)%3,False)
                else:
                    b.box('FilmBlack',0,0,-.398,.136,.019,.746)
                    for j in range(4):b.box('Sepia',0,-.012,-.126-.171*j,.108,.007,.133)
@photo('Print-Worktop','Furniture','Darkroom table with divided storage and a waterproof work surface.')
def print_table(b):board(b,0,0,2.389,.823,.886,'BlueBlack','Mahogany',.077,True,True)
@photo('Sitting-Screen','Furniture','Self-supporting three-fold dressing screen with inset fabric.')
def posing_screen(b):
    def leaf():
        b.box('OldVelvet',0,0,1.034,.751,.067,1.836,.022)
        for x in (-.364,.364):b.box('Walnut',x,0,.986,.059,.088,1.972,.014)
        for z in (.173,1.929):b.box('Walnut',0,0,z,.742,.09,.081,.006)
        b.box('Fibre',0,-.045,1.048,.594,.033,1.574,.014)
        b.oval('Briar',0,-.064,1.391,.204,.021,.187)
        b.rod('Walnut',(0,-.079,.425),(0,-.079,1.298),.011)
        for s in (-1,1):blade(b,'Jungle',(0,-.073,.763),(.247*s,-.069,1.085),.072,.027)
    leaf()
    for s in (-1,1):
        with b.at(.364*s,0,0,-s*.636):
            with b.at(.364*s,0,0):leaf()
@photo('Window-Portfolio','Furniture','Timber gallery panel with three framed studies of local scenes.')
def portfolio(b):
    for x in (-1.144,1.144):
        b.box('Walnut',x,0,1.063,.084,.09,2.126,.019)
        b.box('Walnut',x,0,.047,.173,.514,.094,.009)
    b.box('Lyric',0,0,1.314,2.284,.095,1.454,.021)
    for i in range(3):picture(b,.72*(i-1),-.112,1.408,.633,.796,i)
    label_plate(b,'PORTRAITS',0,-.059,.836,1.329,.262,'FilmBlack','Cream')

@photo('Photo-Kiosk','Structure','Walk-up photo booth with built-in stool, aperture, side screen and access steps.',(3,3))
def kiosk_photo(b):
    b.box('Iron',1.5,1.5,.131,2.706,1.741,.262,.046)
    b.box('Mahogany',1.5,1.5,.256,2.624,1.722,.067,.026)
    b.box('PewterBlue',.742,1.5,1.361,1.062,1.639,2.411,.034)
    b.box('PewterBlue',1.5,2.282,1.36,2.581,.143,2.408,.019)
    b.box('PewterBlue',2.71,1.5,1.367,.141,1.685,2.401,.011)
    b.box('Cream',2.633,1.475,1.458,.061,1.429,1.916,.017)
    b.box('Tin',.742,.671,1.458,.829,.101,1.959,.021)
    lens(b,.746,.61,1.91,.311)
    b.box('Ink',.744,.599,.966,.612,.051,.159,.013)
    b.box('Linen',.768,.568,.908,.454,.024,.147)
    b.box('Brass', .439,.61,1.282,.073,.051,.183)
    label_plate(b,'PRINTS',.78,.612,1.242,.503,.24,'BlueBlack','Cream')
    b.rod('Iron',(2.228,1.512,.271),(2.228,1.512,.881),.083)
    b.turn('OldVelvet',2.228,1.512,[(.829,.241),(.866,.26),(.948,.242)],14)
    b.rod('Brass',(1.229,1.516,1.531),(1.436,1.516,1.531),.116,13)
    b.rod('Lens',(1.416,1.516,1.531),(1.45,1.516,1.531),.092,16)
    b.rod('Brass',(1.145,.69,2.369),(2.746,.69,2.369),.041)
    for j in range(5):
        x=2.636-j*.123
        b.pipe('Briar' if j%2 else 'OldVelvet',[(x,.7,2.397+.006*(j%2)),(x,.741,1.721),(.21*x+2.051,.76,.96),(x,.69,.357)],[.094,.096,.086,.097],9)
    b.box('Zinc',1.996,.506,.073,1.615,.491,.146,.022)
    with b.section('Roof'):
        b.box('PewterBlue',1.5,1.5,2.597,2.786,1.95,.218,.043)
        b.box('Lyric',1.5,1.5,2.771,2.912,2.038,.176,.037)
        placard(b,'PHOTO BOOTH',1.508,.517,2.592,2.507,.393,'InkBlue','Cream','Brass')
@photo('Camera-Cart','Vehicle','Two-wheeled case for field photography with an elevated folding camera.')
def camera_cart(b):
    for s in (-1,1):
        trolley_wheel(b,.129,.417*s,.333,.333,'Iron','Oak',9,.031)
        b.box('Walnut',-.474,.301*s,.224,.063,.077,.448,.009)
        b.rod('Oak',(-.497,s*.299,.521),(-.977,s*.354,.832),.027)
    b.rod('Iron',(.129,-.496,.333),(.129,.496,.333),.043)
    b.rod('Leather',(-.977,-.374,.832),(-.977,.374,.832),.033)
    b.box('Mahogany',0,0,.612,1.168,.723,.565,.019)
    b.box('Walnut',0,0,.874,1.211,.786,.125,.015)
    for x in (-.466,.466):b.box('Brass',x,0,.632,.053,.749,.601,.009)
    b.turn('Iron',0,0,[(.916,.184),(1.066,.093),(1.211,.092)],11)
    b.box('Walnut',0,0,1.19,.664,.384,.089,.019)
    with b.at(0,0,1.398,az=pi/2):bellows(b)
@photo('Plate-Stand','Equipment','Low ash tripod with a screw plate for the field camera.')
def portable_tripod(b):
    tripod(b,1.051,.396,.037)
    b.box('Mahogany',0,0,1.096,.382,.331,.077,-.019)
    b.turn('Brass',0,0,[(1.122,.019),(1.171,.017)],7)
@photo('Lens-Trunk','Luggage','Hinged case with felt lining and dividers for three lenses.')
def lens_trunk(b):
    b.box('Leather',0,0,.093,.761,.466,.186,-.029)
    b.box('Briar',0,0,.178,.702,.418,.044,.022)
    for j in (-1,0,1):
        with b.at(.213*j,0,.196):
            b.turn('Iron',0,0,[(-.013,.072),(.079,.076),(.103,.078)],13)
            b.band('Brass',0,0,.091,.077,.009,13)
            b.turn('Lens',0,0,[(.093,.067),(.112,.069)],13)
    with b.at(0,.204,.198,rx=-.269):
        b.box('Leather',0,0,.221,.758,.102,.481,-.017)
        b.box('Briar',0,-.043,.221,.714,.053,.407,-.013)
    with b.at(0,-.211,.108,rx=pi/2):handles(b,.288,0,.059)
@photo('Twin-Lens','Cameras','Twin-lens reflex with a waist-level finder and winding crank.')
def twin_lens(b):
    b.box('FilmBlack',0,0,.177,.24,.2,.354,-.014)
    for z in (.103,.254):lens(b,0,-.101,z,.071,'Tin','Lens')
    b.box('Zinc',0,0,.346,.249,.219,.023,.005)
    b.box('GlassBlue',0,0,.359,.176,.149,.009,.009)
    for x in (-.093,.093):b.box('Soot',x,0,.393,.019,.164,.083)
    b.box('Soot',0,.081,.392,.19,.019,.086)
    b.rod('Brass',(.081,.021,.177),(.158,.021,.177),.044)
    b.rod('Iron',(.15,.021,.177),(.151,.071,.117),.014)
@photo('Pocket-Camera','Cameras','Compact rangefinder body with silver trim, shutter button and front ocular.')
def compact_camera(b):
    b.box('Soot',0,0,.089,.308,.153,.176,-.013)
    b.box('Zinc',0,0,.179,.311,.157,.054,.012)
    lens(b,.022,-.082,.084,.073,'Brass')
    b.box('FilmBlack',-.097,-.083,.181,.066,.024,.032)
    b.turn('Iron',.093,0,[(.191,.039),(.228,.037)],12)
    b.turn('Brass',-.067,0,[(.196,.019),(.224,.02)],10)
@photo('Glass-Plate-Holder','Cameras','Dark slide and plate holder with a protruding pull tab.')
def film_holder(b):
    b.box('FilmBlack',0,0,.023,.438,.342,.046,.011)
    b.box('GlassPlate',0,0,.041,.397,.308,.024,.008)
    b.box('Iron',-.167,0,.057,.192,.321,.024,.006)
    b.box('Brass',-.294,0,.051,.137,.13,.044,.026)
@photo('Petzval-Lens','Cameras','Loose portrait lens with a focusing gear and front hood.')
def portrait_lens(b):
    b.turn('Brass',0,0,[(0,.116),(.027,.116),(.043,.083),(.209,.086),(.233,.107),(.277,.106)],16)
    for z in (.067,.19,.251):b.band('Bronze',0,0,z,.092 if z<.21 else .103,.012,16)
    b.rod('Brass',(.063,0,.151),(.148,0,.151),.017,9)
    b.rod('Bronze',(.117,0,.151),(.145,0,.151),.035,12)
    b.turn('Lens',0,0,[(.267,.091),(.283,.091)],16)
    b.oval('LensBlue',.034,-.034,.284,.027,.013,.009)
@photo('Filter-Wallet','Cameras','Flat three-filter wallet in different tints.')
def filters(b):
    b.box('Leather',0,0,.018,.503,.188,.036,.012)
    for j,c in enumerate(('GreenGlass','Pane','Sepia')):
        x=(j-1)*.157
        b.turn(c,x,0,[(.033,.071),(.053,.072)],13)
        b.band('Brass',x,0,.043,.073,.008,13)
@photo('Light-Meter','Cameras','Pocket light meter with a selenium cell and an analogue display.')
def meter(b):
    b.box('FilmBlack',0,0,.041,.188,.269,.082,-.012)
    with b.at(0,.044,.081,rx=-pi/2):round_dial(b,0,0,0,.078,'Linen','Ink',.57)
    for j in range(6):b.box('Tin',.024*(j-2.5),-.074,.079,.019,.077,.021,.007)
@photo('Film-Reel','Cameras','Steel film spool with a wound strip between two spoke plates.')
def reel(b):
    b.turn('Sepia',0,0,[(.013,.124),(.086,.124)],19)
    for z in (.021,.084):
        with b.at(0,0,z,rx=pi/2):hand_wheel(b,0,0,0,.149,'Zinc',7,.016)
@photo('Negative-Strip','Cameras','Four-frame negative strip with sprocket markings along both edges.')
def strip(b):
    b.box('FilmBlack',0,0,.004,.498,.137,.008,.003)
    for i in range(4):
        b.box('Sepia',.121*(i-1.5),0,.009,.102,.091,.011,.005)
        for j in range(4):
            for s in (-1,1):b.box('Oat',.12*(i-1.5)+.028*(j-1.5),s*.056,.008,.016,.011,.005)
@photo('Folding-Camera','Cameras','Portable bellows camera on a flat focusing rail.')
def folding_cam(b):
    b.box('Polish',0,0,.031,.389,.536,.062,.013)
    with b.at(0,0,.222):bellows(b,.317,.326,.362,'Darkroom')
    for s in (-1,1):b.beam('Brass',(.149*s,-.189,.171),(.159*s,.101,.039),.023,.026)
@photo('Print-Baths','Darkroom','Two shallow developing baths with a half-washed print.')
def tray_set(b):
    b.box('Iron',0,0,.021,1.033,.448,.042,.013)
    for s in (-1,1):
        b.loft('WashTray',[[(x+.249*s,y,z) for x,y in rect(w,d,.038)] for w,d,z in [(.417,.354,.031),(.488,.418,.162),(.452,.392,.162),(.392,.321,.061)]])
        b.box('PoolWater',.249*s,0,.081,.414,.358,.069,.026)
    with b.at(-.244,0,.083,.029,rx=-pi/2):picture(b,0,0,0,.284,.266,2,False)
@photo('Print-Tongs','Darkroom','Long wood tongs with two bent ends.')
def tongs(b):
    b.box('Cedar',-.179,0,.021,.084,.057,.042,.006)
    for s in (-1,1):
        b.beam('Maple',(-.183,0,.021),(.199,.068*s,.024),.026,.041)
        b.box('Rubine',.197,.061*s,.021,.074,.039,.043,.008)
@photo('Solution-Caddy','Darkroom','Handled caddy with three labelled amber bottles.')
def chemicals(b):
    crate(b,.546,.29,.213,'Cedar','Walnut',False,2)
    for j in range(3):
        x=(j-1)*.139
        b.turn('Brownstone',x,0,[(.061,.061),(.336,.062),(.379,.03),(.431,.029)],11)
        b.turn('Ink',x,0,[(.393,.036),(.442,.036)],10)
        label_plate(b,'ABC'[j],x,-.064,.283,.094,.104,'Linen','Ink')
    for x in (-.242,.242):b.rod('Brass',(x,0,.113),(x,0,.529),.017)
    b.rod('Walnut',(-.249,0,.521),(.249,0,.521),.024)
@photo('Exposure-Timer','Darkroom','Countertop darkroom timer with a needle dial and brass switches.')
def shutter_time(b):box_dial(b,'FilmBlack','Iron',.394,.209,.348)
@photo('Developing-Tank','Darkroom','Closed film-processing cylinder and knurled winding knob.')
def tank(b):
    b.turn('Zinc',0,0,[(0,.132),(.024,.139),(.361,.137),(.375,.12)],14)
    b.turn('FilmBlack',0,0,[(.352,.15),(.416,.15),(.443,.103)],14)
    b.turn('Iron',0,0,[(.418,.039),(.48,.044)],11)
    for u,v in ring(12):b.rod('Silver',(.045*u,.045*v,.438),(.044*u,.044*v,.481),.006,5)
@photo('Display-Easel','Furniture','Tripod easel carrying a mounted lighthouse print.')
def easel(b):
    for s in (-1,1):b.beam('Polish',(.498*s,-.342,.014),(.057*s,.058,2.03),.061,.079)
    b.beam('Polish',(0,.459,.013),(0,.018,1.816),.079,.081)
    b.box('Cedar',0,-.218,.812,1.101,.231,.072,.012)
    with b.at(0,-.167,1.347,rx=-.182):picture(b,0,0,0,.861,1.069,2)
@photo('Family-Diptych','Desk','Hinged pair of photographs in sepia and blue-green inks.')
def diptych(b):
    for s in (-1,1):
        with b.at(.136*s,0,.168,az=-.237*s):
            picture(b,0,0,0,.287,.333,1 if s<0 else 0)
@photo('Contact-Sheets','Desk','Four mounted photographs in an open album.')
def photobook(b):
    b.box('Mahogany',0,0,.026,.702,.439,.052,.014)
    with b.at(0,0,.054,rx=-pi/2):
        for j in range(4):picture(b,.321*((j%2)-.5),0,.201*(j//2-.5),.279,.179,j%3,False)
@photo('Posing-Plinth','Furniture','Carved fluted stand with a dark velvet top for a portrait prop.')
def pose_ped(b):
    b.turn('Mahogany',0,0,[(0,.326),(.047,.318),(.123,.196),(.179,.237),(.231,.178),
         (.891,.151),(.972,.217),(1.037,.211),(1.119,.303)],16)
    for x,y in ring(12):b.rod('Braid',(.173*x,.173*y,.228),(.149*x,.149*y,.925),.014,7)
    b.turn('Briar',0,0,[(1.113,.321),(1.153,.329),(1.179,.295)],14)
@photo('Camp-Stool','Furniture','Fold-out timber stool with canvas seat, suitable for a location shoot.')
def camp_seat(b):
    for s in (-1,1):
        b.beam('Cedar',(.246*s,-.229,.016),(.246*s,.222,.543),.051,.053)
        b.beam('Walnut',(.244*s,.224,.016),(.244*s,-.228,.543),.051,.053)
        b.rod('Brass',(.207*s,0,.277),(.293*s,0,.277),.033)
    b.box('Canvas',0,0,.546,.609,.466,.049,-.011)
    for y in (-.201,.201):b.rod('Walnut',(-.328,y,.536),(.328,y,.536),.026)
@photo('Red-Safelight','Darkroom','A freestanding red laboratory lamp on a lacquered base.')
def red_safe(b):
    b.turn('Iron',0,0,[(0,.147),(.062,.147),(.084,.047),(.149,.044)],13)
    b.turn('Safelight',0,0,[(.107,.126),(.347,.126)],12)
    b.turn('Iron',0,0,[(.342,.143),(.384,.127),(.447,.044)],12)
    for u,v in ring(6):b.rod('Iron',(.13*u,.13*v,.091),(.13*u,.13*v,.369),.009,5)
    b.band('Iron',0,0,.126,.132,.015,13)
@photo('Studio-Sign','Street','Two-sided sign with a projecting camera and gold lettering.')
def photo_board(b):
    pole(b,1.392,'Iron',.066)
    for j in (0,1):
        with b.at(0,0,0,j*pi):
            placard(b,'SITTINGS',0,-.069,1.237,1.576,.387,'InkBlue','Cream','Brass')
            b.box('Mahogany',0,-.078,1.777,1.041,.168,.723,-.019)
            lens(b,0,-.169,1.778,.286)
