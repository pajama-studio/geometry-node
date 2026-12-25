"""Welcome lounge and check-in equipment."""
from objects import *
def counter(b):
    desk(b,2.483,.836,.778,'Teak','Cypress',4)
    b.box('Cypress',0,-.411,.459,2.013,.039,.332,-.012)
    letters(b,'WELCOME',0,-.434,.463,.14,'Ivory',.71,.065,.421)
    for s in (-1,1):
        for z in (.447,.477):b.box('Brass',s*.692,-.435,z,.319,.01,.008)
def service_bell(b):
    disc(b,'WalnutShade',0,0,0,.076,.022)
    b.turn('Brass',0,0,[(.022,.059),(.033,.066),(.04,.06),(.061,.057),(.074,.045),(.084,.018)],22,True)
    b.rod('Ironwork',(0,0,.08),(0,0,.114),.006)
    disc(b,'Brass',0,0,.109,.021,.009,18)
def card_holder(b,w=.19,c='Walnut',count=2):
    pad(b,c,0,0,.016,w,.128,.032,.013,.006)
    b.box(c,0,.053,.07,w,.013,.14,-.005)
    step=(w-.024)/count
    for i in range(count):
        x=(i-(count-1)/2)*step
        for j in range(3):
            with b.at(x,-.034+j*.024,.024,rx=-.165):
                b.box(('Cream','Cameo','Tusk')[(j+i)%3],0,0,.068,step-.013,.022,.136+j*.008,-.003)
                b.box(('SofaSage','Terra','Pond')[i%3],0,-.012,.103,step*.671,.003,.011)
                b.box('Walnut',0,-.0116,.083,step*.569,.002,.004)
    b.box(c,0,-.051,.042,w,.018,.066,-.006)
def clipboard(b,m='Walnut',pen=True,count=7):
    b.box(m,0,0,.008,.241,.312,.016,-.006)
    b.box('Ivory',0,0,.019,.219,.295,.007)
    b.box('Pewter',0,.137,.025,.097,.041,.011,-.002)
    b.box('Ironwork',0,.14,.031,.078,.009,.004)
    b.box('Cypress',-.033,.094,.023,.102,.015,.002)
    for i in range(count):
        y=.06-i*.028
        b.box('SkyGrey',-.004,y,.023,.143,.002,.001)
        b.box('Twill',-.087,y+.005,.023,.009,.009,.002)
    if pen:
        with b.at(x=.071,y=-.032,z=.029,az=-.19):
            b.rod('Lapis',(0,-.091,0),(0,.077,0),.007)
            b.rod('Brass',(0,.056,0),(0,.063,0),.0075)
def desk_phone(b):
    pad(b,'WalnutShade',0,0,.024,.226,.198,.048,.026,.012)
    with b.at(z=.04,rx=.203):
        pad(b,'SofaSage',0,0,.013,.212,.181,.021,.022,.008)
        b.box('Inkwood',.035,.052,.027,.119,.043,.01,-.004)
        for i in range(4):
            for j in range(3):b.box('Cream' if i!=3 else 'Terra',.033+(j-1)*.031,.008-.025*i,.02865,.023,.015,.011,-.003)
        b.pipe('Cypress',[(-.068,-.093,.061),(-.068,-.058,.084),(-.068,.055,.084),(-.068,.095,.066)],[.028,.023,.023,.027],11)
        for i in (-1,1):pad(b,'Cypress',-.068,i*.078,.051,.059,.059,.057,.021,.014)
    coil=[(-.136+.012*cos(t),-.09+.15*i/108,.016+.01*sin(t)) for i in range(109) for t in [-pi*.5+18*pi*i/108]]
    cord(b,[(-.076,-.093,.042),(-.099,-.121,.029),(-.132,-.12,.019),(-.149,-.107,.012),(-.146,-.094,.007)]+coil+[(-.119,.065,.011),(-.106,.073,.029)],'Ironwork',.0027)
def tent(b,word='OPEN',color='Walnut',w=.277,h=.151):
    for s in (-1,1):
        with b.at(y=s*.035,z=.008,rx=s*.455):
            b.box(color,0,0,h/2,w,.012,h,-.004)
            if s<0:letters(b,word,0,-.009,h*.5,w/(len(word)+1),'Ivory')
    b.box(color,0,0,.007,w,.084,.014,-.004)
def pen_cup(b,c='Tusk',n=5,height=.121,clr=None):
    b.turn(c,0,0,[(0,.047),(.01,.054),(height,.059),(height,.053),(.008,.043)],21)
    b.band('Brass',0,0,height,.057,.004,22)
    for j,(u,v) in enumerate(ring(n)):
        with b.at(.017*u,.017*v,.008,az=j*TAU/n,ry=.133+.073*sin(j)):
            h=height+.078+.017*cos(j*.811)
            colors=clr or ('Maroon','Cypress','Teak','Storm','Turmeric','Walnut')
            b.rod(colors[j%len(colors)],(0,0,0),(0,0,h),.0071,8)
            b.turn('Birch',0,0,[(h,.0071),(h+.015,.002)],8)
            b.rod('Charcoal',(0,0,h+.014),(0,0,h+.018),.002,6)
def coat_tree(b):
    disc(b,'Walnut',0,0,0,.243,.048)
    disc(b,'Brass',0,0,.048,.114,.019)
    b.turn('Walnut',0,0,[(.059,.068),(.149,.059),(.218,.033),(1.519,.029),(1.593,.051),(1.73,.026)],18,True)
    b.oval('Walnut',0,0,1.743,.053,.053,.057)
    for k in range(6):
        with b.at(az=k*TAU/6):
            z=1.496-.271*(k%2)
            b.pipe('Cherrywood',[(0,0,z-.086),(.123,0,z),(.184,0,z+.026),(.207,0,z+.098)],.017,10)
            b.oval('Brass',.207,0,z+.101,.025,.025,.025)
    with b.at(.195,0,1.562,az=pi/2):
        for j in (-1,1):
            b.pipe('Terra',[(0,0,.009),(.033*j,0,-.099),(.031*j,0,-.635-j*.057)],[.039,.034,.047],12)
def umbrella(b):
    b.turn('Pond',0,0,[(0,.141),(.047,.136),(.457,.142),(.49,.153),(.49,.132),(.016,.12)],26)
    b.band('Brass',0,0,.484,.151,.009,28)
    for j,c in enumerate(['Turmeric','Cypress']):
        with b.at(x=(j-.5)*.065,z=.049,ry=(j-.5)*.269):
            b.rod('WalnutShade',(0,0,0),(0,0,.889),.013)
            b.turn(c,0,0,[(.211,.034),(.549,.058),(.636,.049),(.732,.081)],12)
            b.band('Brass',0,0,.626,.054,.009)
            b.pipe('Teak',[(.047*(1-cos(i*pi/12)),0,.886+.05*sin(i*pi/12)) for i in range(13)],.015,9)
def jug_dispenser(b):
    pad(b,'Cypress',0,0,.05,.425,.418,.1,.048,.017)
    pad(b,'Oatmilk',0,0,.397,.412,.407,.621,.043,.016)
    pad(b,'Cypress',0,.051,.835,.411,.303,.369,.044,.013)
    b.box('Ironwork',0,-.102,.828,.288,.009,.244,-.004)
    pad(b,'Cypress',0,0,1.005,.419,.415,.083,.041,.017)
    for s in (-1,1):
        c='Cayenne' if s<0 else 'Lido'
        b.pipe('Pewter',[(s*.074,-.104,.927),(s*.074,-.162,.927),(s*.074,-.167,.887)],.012,9)
        b.box(c,s*.074,-.174,.944,.042,.068,.014,-.005)
    b.turn('SeaGlass',0,0,[(1.046,.056),(1.123,.058),(1.175,.163),(1.492,.17),(1.532,.141)],23,True)
    for z in [1.19,1.282,1.465]:b.band('SeaGlass',0,0,z,.165,.011,24)
    disc(b,'Pane',0,0,1.171,.154,.217)
def rack(b):
    for s in (-1,1):
        x=s*.294
        b.beam('Walnut',(x,-.212,0),(x,.136,.357),.034,.031,.004)
        b.beam('Walnut',(x,.212,0),(x,-.136,.357),.034,.031,.004)
        for t in [-1,1]:
            b.rod('Walnut',(x,-.13*t,.333),(x,.127*t,.336),.017)
    with b.at(z=.137):
        pad(b,'Tweed',0,0,.017,.559,.211,.032,.028,.013)
        for j,c in enumerate(('Terracotta','Tusk','Cypress','Straw','Fig')):
            with b.at(y=.077-j*.042,rx=.121*(j-2)):
                b.box(c,0,0,.139-.006*j,.38+.022*j,.027,.281-.015*j,-.006)
                b.box('Tusk',0,-.014,.188-.008*j,.303,.005,.058)
                b.box('Lido',0,-.017,.188-.008*j,.184,.003,.022)
        for s in [-1,1]:
            with b.at(0,.122*s,rx=-s*.353):pad(b,'Jute',0,0,.067,.569,.026,.198,.011,.01)
        b.box('Leather',0,-.17,.127,.212,.025,.068,-.006)
def cabinet_tray(b):
    for j in range(3):
        z=.095*j
        b.box('Teak',0,0,z+.011,.373,.285,.022,-.005)
        b.box('Ivory',-.012,.005,z+.037,.316,.243,.032,-.004)
        b.box(('Maroon','Lido','Twill')[j],-.011,.008,z+.055,.318,.241,.005)
        for s in (-1,1):b.box('Inkwood',s*.183,0,z+.044,.01,.276,.093,-.003)
        b.box('Inkwood',0,.138,z+.048,.375,.012,.094,-.003)


def welcome_set():
    s=room_set(0)
    p=s.piece;on=s.on
    table=p('Welcome-Counter','Table','Two-height check-in desk. Worktop at 778 mm and counter at 1.026 m.',counter,(-.186,.631))
    a=p('Check-In-Chair','Seating','Adjustable-style chair with a five caster base.',meeting,on(table,-.102,.924,0,3),'Walnut','Terra',5,.613,1.014)
    person(s,0,on(a),'Seated at front desk with one hand extended.')
    person(s,1,(-.033,-.513,.016,-163),'New arrival in a scarf holding a folder.')
    sofa=p('Wren-Settee','Seating','Two seat upholstered waiting-room settee.',lounge,(-2.196,-.443,0,90),'Lido','Harbor','Walnut',2,1.924,.842,1.063,2)
    person(s,2,on(sofa,-.417,0,0,0),'Waiting with hands folded inward.')
    p('Lobby-Runner','Rug','Low striped runner laid in front of the counter.',study_rug,(.003,-.972),2.378,1.887,'OldPine','PaleWillow','Tweed',2)
    p('Brass-Bell','Office','Domed service bell.',service_bell,on(table,.866,-.259,1.026))
    p('Visitor-Info','Office','Twin rows of blank information cards.',card_holder,on(table,-.866,-.259,1.026),.293,'Walnut',2)
    p('Check-In-Sign','Office','Freestanding open sign.',tent,on(table,-.126,-.266,1.026),'OPEN','Lido',.307,.145)
    p('Blank-Intake','Office','Clipboard, lined blank sheet and pen.',clipboard,on(table,-.13,.057,.778,-4),'Walnut',True,7)
    p('Desk-Telephone','Office','Push-button telephone with a coiled cord.',desk_phone,on(table,-.598,.116,.778,177))
    p('Pencil-Pot','Office','Five sharpened pencils in a ceramic pot.',pen_cup,on(table,.191,.068,.778),'Tweed')
    p('Inbox-Trays','Storage','Three tier paper sorter.',cabinet_tray,on(table,.821,.1,.778,180))
    p('Salmon-Daisies','Plant','Bright cut flowers in a small blue pot.',bouquet,on(table,-1.02,.131,.778),'Lido',['Saffron','Ivory','Petra'],.217,7,2)
    p('Lounge-Trellis','Plant','Upright foliage in a terracotta pot.',plant,(-2.129,2.079),1,1.41,'Clay','Laurel',97)
    p('Check-In-Light','Light','Enamel reading lamp with a simple curved shade.',cradlelamp,on(table,.43,.152,.778),'Glaze','CornSilk',.501,1,lights=((0,-.135,.281,5),))
    p('Hook-Tree','Storage','Six hooks and a loose scarf by the entrance.',coat_tree,(-2.178,-2.223,0,19))
    p('Umbrella-Pot','Storage','Two crook handles on folded umbrellas.',umbrella,(-1.539,-2.271))
    p('Bottle-Station','Drink','Floor standing water unit with twin taps.',jug_dispenser,(2.29,-.907,0,-90))
    drink=p('Wren-Tea-Cabinet','Storage','Coffee shelf and louvred doors. Top at 860 mm.',shelving,(2.383,.133,0,-90),1.328,.508,.86,'Teak','Cypress',4,2,2,'books',24)
    p('Water-Tray','Drink','Raised walnut tray with small brass grips.',counter_tray,on(drink,.313,0,.86),'Walnut',.574,.317)
    p('Lounge-Pitcher','Drink','Opaque ceramic jug for the hospitality counter.',carafe,on(drink,.429,0,.884,14),'DelftWhite',True,.339,'Teak')
    p('Lounge-Cup','Drink','Empty turquoise cup.',tumbler,on(drink,.193,.063,.884),.126,.049,'Glaze',False)
    s.put('Lounge-Cup',on(drink,.193,-.053,.884))
    p('Mint-Tea','Drink','Small lidded tea container.',bottle,on(drink,-.143,.074,.86),'GreenGlass','Brass',.222,.087)
    p('Lounge-Napkins','Personal','Shallow square paper dispenser.',tissue,on(drink,-.447,0,.86,9),'Tusk','Saffron',.211,.204,.086,2)
    p('Elder-Armchair','Seating','Relaxed waiting chair with open wood arms.',lounge,(1.992,1.632,0,-36),'Terra','Tweed','Walnut',1,.908,.836,.947)
    p('Periodicals','Books','Cross frame rack and five magazines.',rack,(-2.116,.994,0,90))
    t=p('Teak-Drum','Table','Small brass-hooped lounge table. Top at 520 mm.',roundtable,(-1.83,-1.741),.572,.52,'Walnut',2,'Teak')
    p('Fern-Cutting','Plant','Small broad-leaf fern.',plant,on(t,.082,.058,.52),2,.659,'Twill','Vine',8)
    p('Waiting-Coffee','Drink','A small cup, handle to the left.',teacup,on(t,-.114,-.017,.52,37),'CeramicHoney',-1,.078,True)
    p('Indigo-Tote','Personal','Tote bag with two handles and a front pocket.',pouch,on(sofa,.454,-.091,.455,3),'Oatmilk','Lido',1.091,True)
    s.wall('Foyer-Abstract','Rainbow arch artwork.',wall_art,(-2.82,-.47,1.215,90),1.221,1.152,1,'Teak')
    s.wall('Foyer-Time','Large wall clock to the left of the window.',timepiece,(-1.933,2.82,1.683),'Teak',.242)
    s.wall('Lounge-Print','Graphic botanical relief in a green frame.',wall_art,(2.324,2.82,1.304),.747,1.105,2,'Cypress')
    back=p('Card-Archive','Storage','Locking-style low cabinets at the back of the desk.',shelving,(-.099,2.418),2.376,.421,.758,'Cherrywood','Tweed',6,2,4,'closed',57)
    p('Boxed-Files','Office','Three standing folders in a single tidy holder.',card_holder,on(back,-.942,0,.758),.401,'Cypress',3)
    p('Foyer-Clock','Time','Small mantel clock with a terracotta casing.',dial,on(back,.293,0,.758),.131,'Terra',0)
    p('Morning-Notices','Books','Five loosely aligned binders.',stack,on(back,.824,-.039,.758,-3),('Lido','Glaze','Tusk','Tweed','Storm'),.34,.23,.041)
    return s
PALETTE['CeramicHoney']='DC973C'
lobby=welcome_set()
