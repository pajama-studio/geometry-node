"""Side by Side | an upholstered pair, shared prompts and a quiet tea shelf."""
from foyer import *
def oval_table(b,w=1.163,d=.644,h=.452,m='Walnut',leg='WalnutShade',style=0):
    if style==0:
        for s in (-1,1):
            x=s*w*.266
            disc(b,leg,x,0,0,d*.277,.038)
            b.turn(leg,x,0,[(.038,d*.191),(.112,d*.135),(h-.068,d*.123),(h-.021,d*.18)],22)
            b.band('Brass',x,0,.112,d*.135,.006,24)
    elif style==1:
        feet(b,w*.711,d*.646,h-.049,leg,.042,.048,.03,True)
    else:
        disc(b,leg,0,0,0,d*.381,.069)
        b.turn(leg,0,0,[(.06,d*.232),(.124,d*.166),(h-.126,.121),(h-.039,d*.227)],24)
        for i in range(11):
            with b.at(az=i*TAU/11):b.rod(m,(.108,0,.105),(.1,0,h-.104),.01)
    ell(b,leg,0,0,h-.069,w*.46,d*.46,.028,40)
    ell(b,m,0,0,h-.049,w*.5,d*.5,.049,48)
def cue_card(b,c='Lido',illustration=0,n=1,w=.098,d=.152):
    # Every face is geometry. Simple shapes keep cards legible in a small scene.
    for j in range(n):
        with b.at(0,0,.004*j,az=.062*sin(j*3.741)):
            b.box(c if j%2==0 else 'Ivory',0,0,.002,w,d,.00407,.005)
    z=n*.004
    b.box('Ivory',0,0,z+.0005,w-.007,d-.007,.001,.004)
    with b.at(0,d*.102,z+.001):
        if illustration==0:
            for k in range(3):disc(b,('Pimento','Tusk','Glaze')[k],.014*(k-1),.009*sin(k*3.1),.001*k,w*.17,.001,15)
        elif illustration==1:
            for s in (-1,1):disc(b,c,s*w*.148,0,0,.159*w,.001,16)
            b.slab(c,[(-.305*w,0),(.305*w,0),(0,-.326*w)],.001,.002)
        elif illustration==2:
            for j in (0,1):bow(b,c,.008*j,-.009,.002,.025-.008*j,.002,.041,pi-.041,15)
            disc(b,'Saffron',0,0,0,.009,.001,17)
        elif illustration==3:
            for i in range(8):disc(b,c,.023*cos(i*pi/4),.023*sin(i*pi/4),0,.008,.001,9)
            disc(b,'Saffron',0,0,-.00004,.012,.0011,17)
        else:
            for i in range(3):b.pipe(c,[(-.027+.009*k,-.021+i*.014+.004*sin(1.4*k),.001) for k in range(7)],.0012,5)
    for j in range(2):b.box(c,0,-d*(.213+.077*j),z+.0015,w*(.584-.158*j),.003,.001)
def ring_pair(b):
    pad(b,'Walnut',0,0,.021,.374,.184,.042,.037,.009)
    with b.at(-.072,.0,.181,rx=pi/2):b.band('Brass',0,0,0,.142,.023,32,10)
    with b.at(.069,0,.166,az=.93,rx=pi/2):b.band('Glaze',0,0,0,.12,.024,32,10)
def token_wood(b):
    b.rod('Teak',(-.117,0,.027),(.119,0,.027),.022,17)
    for s in [-1,1]:
        b.oval('Walnut',s*.114,0,.027,.036,.027,.027,14)
        for j,c in enumerate(('Cypress','Tusk','Cayenne')):b.rod(c,(s*(.051+j*.009),0,.027),(s*(.058+j*.009),0,.027),.023,13)
def kettle(b,c='Glaze',wood='Walnut',var=0):
    b.turn(c,0,0,[(0,.072),(.02,.088),(.043,.103),(.076,.111),(.14,.103),(.177,.069)],27,True)
    b.turn(wood,0,0,[(.171,.083),(.182,.083),(.195,.03)],23)
    b.oval('Brass',0,0,.199,.019,.019,.018)
    b.pipe(c,[(-.087,0,.061),(-.126,0,.082),(-.166,0,.147),(-.192,0,.168)],[.041,.035,.014,.019],13)
    if var==0:
        b.pipe(wood,[(.12*cos(a*pi/18),0,.113+.174*sin(a*pi/18)) for a in range(19)],.012,11)
        b.pipe('Rattan',[(.12*cos(a*pi/36),0,.113+.174*sin(a*pi/36)) for a in range(13,24)],.016,12)
    else:
        b.pipe(wood,[(.087,0,.134),(.164,0,.147),(.178,0,.097),(.145,0,.039),(.077,0,.045)],.015,9)
def clock_box(b):
    pad(b,'Walnut',0,0,.026,.342,.154,.052,.03,.012)
    b.box('Rosewood',0,0,.132,.251,.112,.198,-.012)
    angled_disc(b,'Rosewood',(0,.055,.226),.126,.113)
    with b.at(0,-.057,.075):timepiece(b,'Brass',.099)
    b.box('Brass',0,-.059,.073,.149,.012,.023,-.004)
def privacy_sound(b):
    b.turn('Ivory',0,0,[(0,.102),(.011,.122),(.071,.117),(.087,.107)],25)
    disc(b,'Tweed',0,0,.087,.104,.011,28)
    for i in range(5):b.band('Walnut',0,0,.098,.023+i*.015,.003,26)
    angled_disc(b,'Glaze',(0,-.114,.041),.023,.016)
    for s in (-1,1):angled_disc(b,'Brass',(s*.046,-.106,.041),.012,.011)
def letterbox(b):
    pad(b,'Tweed',0,0,.099,.391,.211,.198,.034,.01)
    pad(b,'Cypress',0,0,.21,.411,.219,.032,.033,.009)
    b.box('WalnutShade',0,0,.227,.231,.024,.004,.002)
    with b.at(0,0,.218,rx=-.168):
        b.box('Tusk',0,0,.041,.193,.012,.086)
        b.pipe('Terra',[(-.096,-.007,.082),(0,-.007,.03),(.096,-.007,.082)],.003,5)
        angled_disc(b,'Pimento',(0,-.006,.035),.015,.006)
    angled_disc(b,'Brass',(0,-.104,.152),.026,.019)
def switch_tile(b):
    b.box('Ivory',0,-.018,.083,.153,.036,.166,-.011)
    for s in [-1,1]:
        with b.at(.029*s,-.041,.083,rx=.171*s):b.box('Twill',0,0,0,.053,.026,.084,-.009)
        b.oval('Lido',s*.029,-.053-.0029*s,.099,.007,.004,.005)
def paired_candles(b):
    ell(b,'Walnut',0,0,0,.158,.091,.021)
    for i,m in enumerate(('CornSilk','Tusk')):
        x=.066*(i-.5)*2;h=.101+i*.058
        disc(b,m,x,0,.02,.049,h,21)
        b.rod('WalnutShade',(x,0,.02+h),(x,0,.038+h),.002)
def maple_set():
    s=room_set(2)
    p=s.piece;on=s.on
    p('Arc-Wool','Rug','Oval wool rug with a ring of ticks.',study_rug,(0,0),4.554,3.812,'Tusk','Terra','Maroon',1)
    a=p('Cranberry-Chair','Seating','Piped swivel reading chair on a round metal base.',lounge,(-1.297,.098,.016,71),'Maroon','WoolRose','Walnut',3,.955,.858,1.089)
    sofa=p('Maple-Loveseat','Seating','Two separate pads under one curved back.',lounge,(1.207,.125,.016,-72),'Agave','Reed','Teak',7,2.06,.89,1.036,2)
    person(s,0,on(a),'Facilitator with an open hand and a loose jacket.')
    person(s,1,on(sofa,-.454,-.022),'Older listener with round glasses.')
    person(s,2,on(sofa,.454,-.022),'A speaker in a knitted cap.')
    t=p('Shared-Table','Table','Twin pedestal coffee table with a long oval surface at 455 mm.',oval_table,(-.064,-.192,.016,85),1.371,.713,.455,'Teak')
    p('Connect-Deck','Activity','A small stack of illustrated cue cards.',cue_card,on(t,.364,.064,.455,12),'Lido',0,9)
    p('Heart-Prompt','Activity','Single face-up heart card.',cue_card,on(t,.052,.016,.455,13),'Maroon',1)
    p('Sunrise-Prompt','Activity','Single face-up sunrise card.',cue_card,on(t,-.107,.013,.455,-16),'Cypress',2)
    p('Passing-Baton','Activity','Striped wooden token for taking turns.',token_wood,on(t,.079,-.173,.455,4))
    p('Little-Hourglass','Time','A short four post timer with rose sand.',sand_timer,on(t,-.432,.024,.455),.238,'Walnut','WoolRose',1)
    p('Lounge-Kleen','Personal','A box of soft white tissues.',tissue,on(t,-.251,.131,.455,87),'Twill','Maroon',.208,.124,.086,2)
    c=p('Maple-Credenza','Storage','Long book cabinet with two rows and a top at 740 mm.',shelving,(.0,2.301),2.378,.445,.74,'Teak','Rosewood',2,2,3,'books',113)
    p('Together-Rings','Art','A pair of interlinked glazed hoops.',ring_pair,on(c,-.802,-.021,.74,11))
    p('Envelope-Box','Office','Counter box with an envelope in the slot.',letterbox,on(c,.79,-.033,.74,-8))
    p('Duo-Clock','Time','Arched mantel clock and brass nameplate.',clock_box,on(c,.264,.015,.74,-9))
    p('Pair-of-Lights','Decor','Two unlit candles on an oval tray.',paired_candles,on(c,-.152,.057,.74))
    p('Soft-Sound','Sound','Countertop sound machine with concentric speaker grille.',privacy_sound,on(c,-.461,-.07,.74))
    p('Willow-Vase','Plant','Peach and cream blooms in a tall footed vase.',bouquet,(-2.439,.848,1.061,19),'Ivory',['Petra','Terra','Tusk'],.287,7,1)
    p('Tall-Fiddle','Plant','A sculpted ficus for a window corner.',plant,(-1.974,2.036),0,1.569,'Tusk','Laurel',71)
    p('Shade-Arc','Light','Brass floor lamp with a fluted shade.',talllamp,(1.957,2.213),2,'Copper','Tusk',1.723,.315,lights=((0,0,1.394,18),))
    s.wall('Double-Sun','Original relief print in a square rosewood frame.',wall_art,(-2.82,.015,1.379,90),1.128,1.113,3,'Rosewood')
    s.wall('Rosewood-Tiles','Seven hanging tiles with short and long strings.',mobile,(-2.066,2.82,1.631),.786,.767,'Rosewood',2)
    s.wall('Maple-Calendar','Small framed colour study.',wall_art,(2.031,2.82,1.348),.94,1.171,4,'Rosewood')
    s.wall('Switch-Twin','Two ivory rocker switches.',switch_tile,(-2.82,-1.769,1.066,90))
    p('High-Teabar','Table','Standing-height refreshment station. Top at 1.061 m.',desk,(-2.46,.005,0,90),2.189,.466,1.061,'Walnut','Agave',6)
    p('Matcha-Pot','Drink','A teapot with a bentwood handle.',kettle,(-2.448,-.474,1.061,83),'Agave','Walnut')
    p('Ivory-Saucer','Drink','Handled cup and wide saucer.',teacup,(-2.474,-.845,1.061,57),'Ivory',1,.094,True,'Coffee')
    p('Matcha-Canister','Drink','Short wide tea tin.',bottle,(-2.442,.541,1.061),'Saffron','Walnut',.196,.078)
    p('Pairing-Books','Books','Two clothbound matching workbooks.',stack,(-2.415,.096,1.061,84),('Rosewood','Ivory'),.311,.216,.062)
    p('Maple-Stool','Seating','A wide ottoman with splayed timber legs.',ottoman,(-1.006,-1.184,.016,-9),'Petra','Maroon',.602,.381,1)
    p('Couples-Pad','Office','A softcover journal with a dark wood pencil.',notebook,(-1.004,-1.136,.397,31),'Canal',.235,.164,False)
    p('Trellis-Basket','Storage','Lidded basket and a brass catch.',woven_bin,(-2.289,-2.274,0,13),.633,.449,.496,True,'Wicker','Straw')
    p('Wool-Pair','Textile','Two folded wool throws.',blanket,(-2.287,-2.264,.527,13),'Petra','Maroon',.571,.426,2)
    p('Leaf-End','Table','Pedestal end table with a warm timber top at 590 mm.',roundtable,(2.006,-1.686),.494,.59,'Walnut',0,'Rosewood')
    p('Night-Bloom','Light','Small ceramic table light. Soft pink shade.',cradlelamp,(2.006,-1.686,.59),'Terra','ClayPink',.438,2,lights=((0,0,.202,5),))
    p('Duo-Plant','Plant','Compact aloe in a broad pot.',plant,(-2.448,-1.462),2,1.012,'Glaze','Vine',51)
    p('Maple-Catch','Personal','Round tray of three tactile stones.',stacked_stones,(-2.448,.113,1.185),.085,3,'Tusk')
    return s
maple=maple_set()
