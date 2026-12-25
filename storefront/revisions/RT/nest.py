"""The Play Loft | props, jointed wooden toys and a reading tent."""
from robin import *
def animal(b,m='Tweed',trim='Terra',scale=1,species='Bear'):
    with b.at(matrix=Matrix.Scale(scale,4)):
        for s in [-1,1]:
            b.oval(m,s*.079,-.065,.064,.068,.116,.064,14,8)
            b.oval('Tusk',s*.079,-.168,.069,.042,.017,.041,12)
            b.oval(m,s*.119,-.028,.192,.067,.058,.095,14,7)
        b.oval(m,0,.004,.149,.122,.108,.149,16,9)
        b.oval('Tusk',0,-.071,.151,.088,.04,.095,13)
        b.oval(m,0,-.012,.347,.154,.133,.135,22,11)
        for s in [-1,1]:
            if species=='Rabbit':
                with b.at(.073*s,.024,.529,ry=s*.189):
                    b.oval(m,0,0,0,.045,.033,.164,13,7)
                    b.oval(trim,0,-.022,.015,.027,.017,.128,12,7)
            elif species=='Bear':
                b.oval(m,s*.115,.0,.452,.064,.042,.066,14)
                b.oval('Twill',s*.115,-.033,.455,.04,.014,.036,14)
            else:
                with b.at(s*.103,.006,.421,ry=s*.237):
                    b.turn(m,0,0,[(0,.071),(.114,.004)],11)
                    b.profile('Tusk',[(-.04,.017),(.044,.017),(.004,.091)],-.032,-.024)
            b.oval('Eye',s*.063,-.136,.373,.011,.011,.014)
            b.oval('Ivory',s*.064,-.145,.378,.003,.003,.003,7,4)
        b.oval('Tusk',0,-.123,.316,.071,.043,.052,15)
        b.oval('WalnutShade',0,-.161,.327,.027,.018,.018)
        b.pipe('WalnutShade',[(-.028,-.159,.304),(-.009,-.165,.297),(0,-.166,.304),(.012,-.165,.297),(.026,-.159,.304)],.0025)
        rib(b,trim,.243,.108,.096,.022)
        for s in [-1,1]:b.oval(trim,s*.037,-.112,.238,.033,.019,.027,10)
def tent_house(b):
    # A pitched textile canopy with an open gable.
    for s in [-1,1]:
        for t in [-1,1]:
            b.beam('Beech',(.813*s,.647*t,.009),(-s*.102,.647*t,1.683),.051,.05,.008)
            disc(b,'Cork',.817*s,.647*t,0,.047,.028)
        b.beam('Maple',(.769*s,-.729,.103),(.769*s,.729,.103),.051,.047,.006)
        for i in range(8):
            y=-.723+.181*(i+.5)
            b.beam('Oatmilk' if i%2 else 'Straw',(.784*s,y,.09),(0,y,1.52),.181,.026,.004)
        b.pipe('Jute',[(.78*s,-.735,.095),(.402*s,-.743,.925),(0,-.733,1.52)],.013)
    b.rod('Teak',(0,-.825,1.521),(0,.788,1.521),.039,13)
    b.profile('Tusk',[(-.764,.079),(.764,.079),(0,1.47)],.681,.703)
    b.pipe('Jute',[(-.35,-.715,.951),(0,-.766,.881),(.35,-.715,.951)],.006)
    for i,c in enumerate(('Terra','Cypress','Honey','Pond','Maroon')):
        x=(i-2)*.123;z=.883+abs(x)*.197
        y=-.766+.1457*abs(x)
        b.profile(c,[(x-.051,z),(x+.051,z),(x,z-.124)],y-.006,y+.006)
def train(b,w=.473,style=0):
    pad(b,'Walnut',0,0,.102,w,.219,.048,.025,.007)
    for s in [-1,1]:
        for t in [-1,1]:
            y=t*.127
            with b.at(s*w*.329,y,.074,rx=t*pi/2):
                disc(b,'Pimento' if style==0 else 'Teal',0,0,-.009,.074,.04,18)
                disc(b,'Maple',0,0,-.014,.033,.009,15)
                disc(b,'Brass',0,0,-.018,.012,.007,12)
        b.rod('Brass',(s*w*.4,0,.102),(s*(w*.5+.047),0,.102),.011)
    if style==0:
        b.box('Cypress',.116,0,.243,.193,.195,.25,-.012)
        b.box('Terra',.117,0,.379,.224,.231,.04,-.011)
        for side in (-1,1):b.box('CornSilk',.122,side*.098,.277,.113,.011,.101,-.003)
        b.rod('Lido',(-.224,0,.198),(.041,0,.198),.095,19)
        b.turn('Teak',-.141,0,[(.262,.039),(.332,.033),(.359,.052),(.381,.051)],13)
        with b.at(-.215,0,.231,ry=-pi/2):disc(b,'Saffron',0,0,0,.04,.024,13)
    else:
        for s in [-1,1]:
            b.box('Beech',0,s*.092,.191,w-.013,.032,.174,-.007)
            b.box('Beech',s*(w*.5-.028),0,.191,.038,.173,.185,-.009)
        for j,c in enumerate(('Terra','Saffron','Glaze')):
            with b.at(x=(j-1)*.107,z=.244,ry=.137-.184*j):b.box(c,0,0,0,.099,.132,.111+j*.021,-.007)
def dollhouse(b):
    m='Maple'
    b.profile('Tusk',[(-.517,.018),(.517,.018),(.517,.809),(0,1.186),(-.517,.809)],.146,.183)
    for i in range(3):b.box(m,0,0,i*.392+.026,1.091,.371,.052,-.004)
    for s in [-1,1]:
        b.box(m,s*.518,0,.386,.033,.371,.769,-.006)
        b.beam('Terra',(.589*s,0,.774),(0,0,1.221),.443,.048,.006)
    for j in range(2):b.box(m,j*.3-.183,0,.212+j*.392,.029,.362,.361,-.004)
    with b.section('Tiny rooms'):
        for j,c in enumerate(('Cypress','Tweed','Lido')):
            with b.at((j-1)*.319,0,.8358 if j==1 else .4438):
                b.box(c,0,0,.042,.155,.149,.084,-.012)
                b.box(c,0,.055,.129,.152,.044,.134,-.006)
                b.box('Cream',0,-.027,.091,.135,.101,.021,-.004)
        b.box('TeaLeaf',.135,.073,.099,.484,.169,.096,-.012)
        b.box('Twill',.135,.03,.15,.483,.137,.031,-.009)
        b.box('Glaze',.135,.123,.166,.485,.056,.169,-.009)
        b.box('Tusk',-.337,.036,.128,.221,.169,.152,-.004)
        b.box('Lido',-.337,.031,.216,.234,.192,.028,-.004)
def abacus(b):
    pad(b,'Maple',0,0,.024,.617,.186,.048,.031,.009)
    for s in [-1,1]:pad(b,'Teak',.273*s,0,.235,.051,.089,.463,.016,.007)
    for j,c in enumerate(('Cayenne','Honey','Lido','Agave','Maroon')):
        z=.119+j*.077
        b.rod('Brass',(-.27,0,z),(.27,0,z),.006)
        for k in range(8):
            x=-.223+k*.048+(.104 if k>=3+(j*3)%5 else 0)
            b.oval(c,x,0,z,.021,.029,.029,11,6)
def ring_stacker(b):
    disc(b,'Beech',0,0,0,.127,.046,25)
    b.rod('Teak',(0,0,.036),(0,0,.311),.021,11)
    for j,c in enumerate(('Cayenne','Honey','Pond','Cypress','Damson')):b.band(c,0,0,.071+j*.0482,.107-.016*j,.0263,24,9)
    b.oval('Maple',0,0,.329,.037,.037,.042,15)
def rocker(b):
    for s in [-1,1]:
        pts=[(.435*cos(a),s*.147,.122-.091*sin(a)) for a in [.391+i*(pi-.782)/16 for i in range(17)]]
        b.pipe('Teak',pts,.031,9)
        for t in [-1,1]:
            b.beam('Maple',(.231*t,s*.147,.043),(.167*t,s*.101,.373),.064,.059,.005)
    b.oval('Maple',0,0,.358,.298,.117,.111,17,8)
    pad(b,'Cayenne',0,0,.459,.39,.301,.061,.066,.015)
    b.pipe('Maple',[(-.201,0,.377),(-.248,0,.568),(-.274,0,.692)],[.089,.079,.083],14)
    b.oval('Maple',-.336,0,.67,.178,.087,.085,17)
    b.rod('Walnut',(-.261,-.237,.577),(-.261,.237,.577),.018,12)
    for s in [-1,1]:
        b.oval('Maple',-.233,s*.047,.748,.026,.017,.065)
        b.oval('WalnutShade',-.342,s*.08,.698,.012,.008,.012)
    b.pipe('Walnut',[(.217,0,.399),(.312,0,.357),(.34,0,.197)],[.035,.032,.014],10)
    for i in range(6):b.oval('Walnut',-.184+i*.008,0,.701-i*.041,.038,.037,.036)
def blocks(b,style=0):
    if style==0:
        for s in [-1,1]:b.box('Teak',s*.113,0,.109,.119,.134,.218,-.011)
        b.box('Lido',0,0,.256,.365,.139,.076,-.011)
        for s in [-1,1]:
            b.turn('Saffron' if s<0 else 'Terra',s*.116,0,[(.294,.08),(.426,.003)],12)
    elif style==1:
        for j,c in enumerate(('Pimento','Honey','Oatmilk','Pond','Canal')):
            r=.317-.06*j
            arch(b,c,0,0,r,r,min(r*.82,.056),0,.127,29)
    else:
        w=.155
        for i,ch in enumerate('ABC'):
            with b.at((i%2-.5)*w if i<2 else -.011,0,.0775+w*(i//2),az=.227*i-.09):
                b.box(('Teal','Saffron','Terra')[i],0,0,0,w,w,w,-.012)
                letters(b,ch,0,-.078,0,.091,'Tusk',.692,.078)
def clouds(b,w,h):
    for u,v,r in [(-.286,.335,.158),(-.052,.471,.24),(.218,.34,.18)]:
        angled_disc(b,'Tusk',(w*u,-.002,h*v),r*w,.044+.019*(1-abs(u)),28)
    b.box('Cream',0,-.036,h*.254,w*.734,.072,.163,-.023)
    for j in range(5):
        x=(j-2)*w*.131
        y=h*(.33-.066*(j%2))
        b.rod('Tweed',(x,-.012,y),(x,-.009,.061),.003,6)
        b.oval('Glaze' if j%2 else 'Lido',x,-.023,.051,.036,.019,.051,11)
def kite_house(b):
    pad(b,'Teak',0,0,.023,.624,.529,.046,.039,.013)
    for j,(x,y) in enumerate(ring(5)):
        with b.at(.157*x,.127*y,.046,az=1.26*j):
            b.rod('Tweed',(0,0,0),(0,0,.031+j*.031),.016)
            b.box(('Glaze','Lido','Tusk','Maroon','Saffron')[j],0,0,.063+j*.031,.107,.084,.076,-.012)
    b.rod('WalnutShade',(0,0,.033),(0,0,.349),.018)
    b.turn('Cayenne',0,0,[(.331,.254),(.359,.254),(.5,.034)],16)
    b.oval('Teak',0,0,.505,.033,.033,.045)

def playroom():
    s=room_set(4)
    p=s.piece;on=s.on
    p('Pond-Rug','Rug','A low play mat with contrast stitching.',study_rug,(.026,-.736),3.921,3.069,'PaleWillow','Cypress','Turmeric',3)
    person(s,0,(-1.556,-.177,.016,43),'Standing guide in a green sweater, gesturing to the play table.')
    person(s,1,(-.812,-.934,.016,77),'Child holding three loose-looking blocks in a stack.')
    person(s,2,(1.121,-.26,.016,-58),'A waving child with a pair of soft hair buns.')
    p('Reading-Tent','Activity','Striped tent with crossed posts and a pennant string.',tent_house,(-1.721,1.712,0,9))
    p('Nest-Cushion','Textile','Low mattress for the tent.',cushion,(-1.706,1.615,0,9),'Tweed','Teak',1.238,1.195,.104,0)
    p('Brown-Bear','Toy','Seated bear in a bow tie.',animal,(-1.877,1.595,.09776,37),'Beech','Cayenne',1.341,'Bear')
    p('Fox-Friend','Toy','Pointed ears, a pointed collar and a soft muzzle.',animal,(-1.391,1.42,.09776,-7),'Terra','Glaze',.895,'Fox')
    p('Pocket-Rabbit','Toy','A toy rabbit with long ears.',animal,(1.619,-.855,.016,-25),'Cream','Petra',.776,'Rabbit')
    p('Tiny-Flat','Toy','Two storey open-front play house with miniature furniture.',dollhouse,(-2.394,-.024,0,90))
    p('Rocking-Pony','Toy','Wooden rocking horse with two shaped runners.',rocker,(-1.374,-1.683,.016,-18))
    p('Loco','Toy','Four wooden wheels and a little chimney.',train,(.243,-1.906,.016,12))
    p('Truck-of-Blocks','Toy','Wooden train wagon carrying three blocks.',train,(.777,-1.792,.016,12),.392,1)
    p('Red-Roof-Bridge','Toy','Building blocks with two towers.',blocks,(1.489,-1.481,.016,-16),0)
    p('A-B-C','Toy','Three painted blocks with raised letters.',blocks,(.582,.382,.016,21),2)
    p('Stack-the-Hoops','Toy','A small dowel with five coloured rings.',ring_stacker,(-.429,.223,.016))
    t=p('Mushroom-Table','Table','A low round play table. Surface at 454 mm.',roundtable,(.133,-.641,.016),1.122,.454,'Beech',3,'Cayenne')
    p('Tiny-Carousel','Toy','Hand-crank style carousel with five wooden cars.',kite_house,on(t,.048,-.038,.454,8))
    p('Rainbow-Arch','Toy','Five concentric painted arches.',blocks,(.408,2.171,.727,6),1)
    p('Counting-Frame','Toy','An abacus of forty sliding-style beads.',abacus,(1.202,2.183,.727,-6))
    p('Nest-Cubby','Storage','Two level storage for toys, 727 mm high.',shelving,(.827,2.246),2.576,.551,.727,'Maple','Agave',7,2,4,'books',81)
    p('Daybreak-Books','Books','Colourful stack of four little stories.',stack,(-.161,2.22,.727,4),('Maroon','YellowBook','Glaze','WoolRose'),.295,.216,.05)
    p('Sleepy-Beads','Activity','Three stones in a little warm clay saucer.',stacked_stones,(1.814,2.277,.727),.115,3,'Terra')
    s.wall('Rain-Mobile','Five blue drops under an ivory cloud.',clouds,(-2.82,-.076,1.594,90),1.314,1.032)
    s.wall('Nest-Hills','Bright view of the horizon.',wall_art,(-2.82,-1.391,1.167,90),.905,.685,0,'Teak')
    s.wall('Nest-Tiles','Hanging painted tile shapes.',mobile,(2.097,2.82,1.654),.832,.687,'Maple',3)
    p('Tiny-Stool','Seating','Low round seat with contrast ribbon.',ottoman,(1.413,.368,.016),'Pimento','Tusk',.569,.3,2)
    p('Grown-Up-Chair','Seating','Natural timber chair for a grown-up observer.',lounge,(1.865,1.24,0,-25),'Fennel','ReedLight','Teak',5,.869,.793,.91)
    p('Story-Hideaway','Storage','Linen-filled basket for storing toys.',woven_bin,(-2.4,-1.767),.384,.563,.403,True,'Lichen','Twill')
    p('Nest-Throw','Textile','Little blanket with two coloured bands.',blanket,(-2.4,-1.767,.434,90),'Tusk','Terra',.483,.326,2)
    p('Forest-Sapling','Plant','Bright window plant in a clay pot.',plant,(2.414,2.257),1,.739,'Saffron','Vine',64)
    p('Moon-Clock','Wall','Low-rimmed nursery clock.',timepiece,(-2.154,2.82,1.863),'Honey',.218,anchor='Back face, centred horizontally')
    p('Story-Pages','Books','Wide board book opened to a coloured illustration.',notebook_open,(-.415,-1.928,.016,-14),.493,.281,'Petra',1)
    p('Tiny-Flask','Drink','Short flask for play breaks.',bottle,(-2.364,-1.299),'Pond','Cayenne',.228,.056)
    p('Sun-Drum','Toy','Small drum with lacing and two crossed beaters.',drum,(1.336,-2.015,.016,21))
    p('Little-Boat','Toy','Single sail on a low wooden hull.',toy_boat,(-.484,-.371,.016,-26))
    p('Turtle','Toy','A small wheeled pull-along with a copper-coloured shell.',pull_turtle,(.065,.299,.016,-8))
    p('Moon-Lantern','Light','Low moon-shaped light on the shelf.',moon,(-.25,2.238,.927),lights=((0,-.157,.115,3),))
    p('Star-Hook','Wall','Five-point peg for a satchel.',star,(-2.7585,-2.392,1.084,90),anchor='Back face, lower centre')
    return s
def pull_turtle(b):
    b.oval('Vine',0,0,.077,.148,.114,.071,14)
    b.oval('Cayenne',0,0,.121,.125,.097,.066,16)
    for j in range(5):
        b.oval('Straw',.071*cos(j*1.257),.051*sin(j*1.257),.168,.023,.021,.009,9)
    b.oval('Vine',-.155,0,.112,.066,.056,.06,15)
    for s in [-1,1]:
        b.oval('Eye',-.18,.049*s,.122,.008,.008,.008)
        for t in [-1,1]:
            with b.at(s*.076,.118*t,.051,rx=pi/2):disc(b,'Teak',0,0,-.012,.051,.024,16)
    cord(b,[(-.182,0,.08),(-.239,-.065,.018),(-.312,-.052,.024)],'Tweed',.0035)
    b.oval('Dill',-.322,-.049,.023,.024,.024,.024)
def toy_boat(b):
    b.turn('Lido',0,0,[(0,.072),(.09,.119)],18)
    b.band('Tusk',0,0,.079,.114,.006)
    b.rod('Walnut',(0,0,.084),(0,0,.342),.008)
    b.profile('Tusk',[(-.133,.119),(-.006,.119),(-.006,.306)],-.006,.005)
    b.profile('Terra',[(.007,.123),(.086,.123),(.007,.262)],-.006,.005)
def drum(b):
    disc(b,'Pimento',0,0,.013,.149,.157,23)
    for k in range(2):disc(b,'Maple',0,0,.154*k,.163,.022,26)
    disc(b,'Tusk',0,0,.175,.147,.005)
    pts=[(.151*cos(j*pi/8),.151*sin(j*pi/8),.02+.14*(j%2)) for j in range(17)]
    b.pipe('Straw',pts,.005,6)
    for s in [-1,1]:
        with b.at(y=.026*s,z=.189+.008*s,az=.43*s):
            b.rod('Walnut',(-.108,0,0),(.121,0,0),.008)
            b.oval('Tweed',-.111,0,.003,.017,.017,.017)
def moon(b):
    pad(b,'Teak',0,0,.026,.234,.143,.052,.05,.007)
    with b.at(0,0,.139,rx=pi/2):
        bow(b,'Lamp',0,0,0,.112,.029,.934,5.679,21)
        b.oval('Lamp',.066,.09,0,.031,.031,.031)
def star(b):
    pts=[(r*cos(i*pi/5+pi/2),.106+r*sin(i*pi/5+pi/2)) for i,r in enumerate([.117,.056]*5)]
    b.profile('Butterscotch',pts,-.035,0)
    b.rod('Beech',(0,-.032,.106),(0,-.111,.106),.023)
    b.oval('Teak',0,-.113,.106,.033,.021,.033)
PALETTE['YellowBook']='FACA72'
nest=playroom()
