"""A circle of chairs, a paper board and a small welcome shelf."""
from robin import *
def flipchart(b):
    for s in [-1,1]:
        b.rod('Teak',(.457*s,-.136,.028),(.38*s,.14,1.84),.021,10)
        disc(b,'Charcoal',.457*s,-.136,0,.037,.046)
    b.rod('Teak',(0,.482,.014),(0,.093,1.791),.022)
    disc(b,'Charcoal',0,.482,0,.037,.034)
    with b.at(0,-.065,.711,rx=-.149):
        b.box('Walnut',0,0,.62,.978,.053,1.254,-.012)
        b.box('Ivory',0,-.041,.669,.919,.033,1.103,-.006)
        pad(b,'Inkwood',0,-.043,1.198,.934,.122,.099,.024,.011)
        for s in (-1,1):angled_disc(b,'Brass',(.305*s,-.095,1.201),.022,.021)
        b.box('Teak',0,-.091,.081,.969,.199,.061,-.008)
        for j,c in enumerate(('Lido','Cayenne','Walnut')):
            b.rod(c,(-.336+.233*j,-.117,.124),(-.161+.233*j,-.117,.124),.014)
        with b.section('Board sketch'):
            letters(b,'TODAY',0,-.061,1.009,.092,'Cypress')
            for i,c in enumerate(('WoolRose','Saffron','Glaze')):
                z=.818-.236*i
                angled_disc(b,c,(-.292,-.057,z),.068,.008)
                for u in range(2):
                    b.box('Canal' if u==0 else 'Tweed',.047+.034*u,-.061,z+.02-u*.049,.451+.067*sin(i+u),.008,.018)
                letters(b,str(i+1),-.293,-.068,z,.061,'Ivory')
def talking_bowl(b):
    b.turn('Brass',0,0,[(0,.079),(.016,.084),(.037,.131),(.092,.166),(.158,.17),(.16,.157),(.094,.153),(.042,.117),(.023,.072)],29)
    b.band('Bronze',0,0,.096,.165,.006,27)
    b.band('Walnut',0,0,.139,.17,.005,29)
    disc(b,'Bronze',0,0,.0226,.044,.004,20)
def mallet(b):
    b.rod('Walnut',(-.106,0,.013),(.176,0,.013),.013,12)
    disc(b,'Walnut',.179,0,0,.022,.025,14)
    b.rod('Tweed',(.117,0,.013),(.175,0,.013),.0137)
    b.oval('Twill',-.137,0,.021,.043,.026,.021,14,8)
def chimes(b):
    pad(b,'Teak',0,0,.021,.498,.223,.042,.041,.009)
    for i,m in enumerate(['Cypress','Terra','Lido']):
        x=(i-1)*.132
        for s in (-1,1):
            b.box(m,x,.059*s,.054,.101,.031,.036,-.006)
        b.rod('Brass',(x,-.101+.009*i,.081),(x,.101-.009*i,.081),.016,13)
def quilt_roll(b,n=2):
    for j in range(n):
        with b.at(y=(j-(n-1)/2)*.177,z=.087,ry=pi/2):
            c=('Canal','Lichen','Terra')[j]
            disc(b,c,0,0,-.261,.084,.522,23)
            for t in range(3):
                b.band('Tusk',0,0,.26,.022+t*.021,.003,19)
            for s in [-1,1]:
                disc(b,'Leather',0,0,s*.165-.022,.087,.043,22)
def folded_chair(b):
    for s in [-1,1]:
        x=.238*s
        b.rod('Inkwood',(x,-.062,.022),(x,.069,1.147),.021)
        b.rod('Inkwood',(x,.081,.023),(x,-.049,.773),.021)
        for t in (-1,1):disc(b,'WalnutShade',x,t*.067,0,.026,.038)
        angled_disc(b,'Brass',(x,-.038,.442),.034,.024,12)
    with b.at(y=-.051,z=.469,rx=-.087):pad(b,'Teak',0,0,0,.471,.053,.464,.018,.011)
    with b.at(y=.048,z=1.056,rx=-.146):pad(b,'Maple',0,0,0,.501,.077,.213,.037,.023)
def knot(b):
    disc(b,'Walnut',0,0,0,.079,.021,18)
    for j,c in enumerate(('Terra','Glaze','Honey')):
        with b.at(z=.089,az=TAU*j/3,rx=1.026):
            b.band(c,0,0,0,.073,.014,19,9)
def group_cards(b):
    pad(b,'Tusk',0,0,.021,.177,.133,.042,.013,.007)
    for j,c in enumerate(['Tusk','Maroon','Glaze','CornSilk','Pimento']):
        with b.at(0,.025,.043+j*.004,az=.36*(j-2)):
            b.box(c,0,.046,0,.097,.169,.004,.005)
            disc(b,'Cream',0,.086,.002,.019,.002,12)
def hanging_rack(b):
    b.box('Teak',0,-.035,.471,.689,.069,.942,-.007)
    for j in range(3):
        z=.061+j*.273
        for k in [-1,1]:
            b.box(('Petra','Tusk','Agave')[j],.148*k,-.107,z+.167,.238,.046,.279,-.006)
            b.box('Canal',.148*k,-.137,z+.241,.162,.017,.041)
        b.box('Tweed',0,-.101,z,.638,.132,.031,-.004)
        b.box('Walnut',0,-.154,z+.069,.644,.029,.148,-.009)
def timer_board(b):
    b.box('Teak',0,-.031,.147,.531,.062,.294,-.012)
    for i in range(2):
        x=.116*(-1)**i
        b.box('Inkwood',x,-.062,.148,.211,.017,.217,-.009)
        letters(b,['30','10'][i],x,-.076,.146,.135,'Tusk')
    for s in [-1,1]:angled_disc(b,'Brass',(0,-.061,.149+.034*s),.008,.019)
def dispenser(b):
    b.turn('Ridge',0,0,[(0,.124),(.021,.132),(.149,.125),(.159,.113)],24)
    b.turn('Steel',0,0,[(.127,.112),(.146,.134),(.399,.134),(.43,.106)],24)
    disc(b,'Inkwood',0,0,.422,.138,.042,22)
    disc(b,'Inkwood',0,0,.46,.044,.027,16)
    for s in [-1,1]:
        b.pipe('Ironwork',[(s*.115,0,.384),(s*.18,0,.384),(s*.18,0,.324),(s*.116,0,.324)],.012)
    b.pipe('Ironwork',[(0,-.103,.19),(0,-.183,.19),(0,-.183,.144)],.014)
    pad(b,'Lido',0,-.183,.211,.034,.043,.034,.013,.005)
def cup_stack(b,n=5):
    for i in range(n):
        with b.at(z=i*.0213):
            b.turn('Tusk',0,0,[(0,.031),(.098,.051),(.098,.048),(.008,.028)],17)
            b.band('Cypress',0,0,.094,.05,.003,17)
def circle_set():
    s=room_set(6)
    p=s.piece;on=s.on
    p('Circle-Rug','Rug','Circular gathering carpet with three open arcs.',study_rug,(0,0),4.022,4.022,'Twill','Canal','Pond',7)
    seats=[('Oak-Backing','Beech','Canal',4,.661,.981),('Cantilever','Inkwood','Terra',3,.624,.864),('High-Ladder','Teak','Lichen',2,.659,1.113),('Bay-Seat','Walnut','CreamWall',1,.63,.882)]
    chairs=[]
    for j in range(8):
        code,m,c,style,w,h=seats[j%4]
        a=TAU*(j/8+.0625)
        loc=(1.432*cos(a),1.432*sin(a),.016,math.degrees(a)-90)
        if j<4:r=p(code,'Seating','A single group chair on the 455 mm seating datum.',meeting,loc,m,c,style,w,h)
        else:r=s.put(code,loc)
        chairs.append(r)
    for idx,j in enumerate([3,0,1]):
        person(s,idx,on(chairs[j]),['Speaking with two open hands.','A seated member glancing to one side.','Seated, holding a cup on a saucer.'][idx])
    t=p('Middle-Plinth','Table','Round timber centre table with a lower rail, 380 mm high.',roundtable,(0,0,.016),1.072,.38,'Teak',2,'Walnut')
    p('Tone-Bowl','Activity','Spun brass listening bowl.',talking_bowl,on(t,-.112,.109,.38))
    p('Felt-Striker','Activity','Felt-ended striker to place alongside the bowl.',mallet,on(t,-.2,-.095,.38,-9))
    p('Open-Cards','Activity','Fanned set of five painted cards.',group_cards,on(t,.233,.018,.38,27))
    p('Knot','Activity','Small interlocking talking piece.',knot,on(t,.103,-.281,.38))
    p('Paper-Board','Office','Timber easel with marker ledge and removable agenda graphics.',flipchart,(-2.227,1.669,0,38))
    p('Spare-Fold','Seating','Folded spare chair for storage or a wall stack.',folded_chair,(-2.498,.204,0,90))
    s.put('Spare-Fold',(-2.246,.213,0,90))
    s.wall('Circle-Handouts','Three wall-mounted leaflet bins.',hanging_rack,(-2.82,-1.225,1.083,90))
    s.wall('Circle-Time','Flip-style wall clock with number tiles.',timer_board,(2.175,2.82,1.757))
    s.wall('Circle-Lake','Quiet landscape above the spare chairs.',wall_art,(-2.82,.169,1.483,90),1.044,.827,0,'Teak')
    c=p('Tea-Bar','Storage','Wide hospitality cabinet. Top at 830 mm.',shelving,(.178,2.279),2.742,.483,.83,'Walnut','Canal',5,2,4,'closed')
    p('Tea-Urn','Drink','Steel tea urn with a serving tap.',dispenser,on(c,-.927,.004,.83,5))
    p('Nested-Cups','Drink','Stack of five paper cups.',cup_stack,on(c,-.591,-.098,.83))
    s.put('Nested-Cups',on(c,-.555,.061,.83))
    p('Pepper-Tea','Drink','Teapot with a side handle.',kettle,on(c,.579,.031,.83,-3),'Terra','Walnut',1)
    p('Circle-Light','Light','Fluted shade on a green ceramic foot.',cradlelamp,on(c,1.081,-.067,.83),'Cypress','Tusk',.551,2,lights=((0,0,.244,6),))
    p('Circle-Tissues','Personal','Wide low tissue dispenser.',tissue,on(c,.122,-.097,.83),'Tusk','Canal',.303,.133,.11,3)
    p('Honey-Jar','Drink','Glass jar with a simple blank label.',bottle,on(c,-.279,.026,.83),'SeaGlass','Teak',.17,.081)
    p('Group-Fig','Plant','Sculpted tree in an ochre pot.',plant,(2.221,2.106),0,1.357,'Honeysuckle','Vine',52)
    right=p('Circle-Cart','Storage','Low cart with two open shelves. Top at 640 mm.',shelving,(2.437,.124,0,-90),1.937,.435,.64,'Beech','Lido',0,2,3,'empty')
    p('Three-Chimes','Activity','Three metal bars on a solid wood base.',chimes,on(right,-.533,0,.64))
    p('Session-Timing','Time','Low desk dial with a red marked sector.',dial,on(right,.639,.019,.64,-17),.133,'Canal',4)
    p('Mat-Basket','Storage','Low wide bin with a flat lid.',woven_bin,(-2.403,-1.013,0,90),.676,.463,.335,True,'Teak','Twill')
    p('Rolled-Quilts','Textile','Two tightly rolled mats in leather ties.',quilt_roll,(-2.403,-1.013,.366,90))
    p('Group-Fern','Plant','Soft fern in a banded planter.',plant,(-2.251,-2.042),1,1.041,'Clay','Dill',395)
    p('Name-Folds','Office','Three blank tent cards for group names.',plain_names,on(right,-.073,.061,.64,81))
    p('Studio-Floor-Lamp','Light','Bronze pole, wide dome shade and brass cap.',talllamp,(2.385,-1.422),1,'Bronze','Loquat',1.538,.24,lights=((0,0,1.257,17),))
    s.wall('Paper-Fan','Folded wall fan in three colours.',fan_art,(-2.181,2.82,1.988))
    p('Chair-Bag','Personal','Small carry bag for one of the spare seats.',pouch,on(chairs[5],0,-.037,.455,-4),'Glaze','Walnut',.942,True)
    p('Book-of-Turns','Books','Worn pair of notebooks.',stack,on(chairs[7],0,-.021,.455,7),('Saffron','Petrol','Maroon'),.319,.214,.024)
    p('Guide-Pad','Office','Loose lined clipboard with a short blank list.',clipboard,on(chairs[2],0,-.039,.455,13),'Teak',False,4)
    p('Travel-Cup','Drink','Cylindrical lidded travel mug.',travel_cup,on(c,.074,.11,.83))
    return s
def plain_names(b):
    for i in range(3):
        with b.at(0,.064*(i-1),0,az=.046*i):
            for s in (-1,1):
                with b.at(y=s*.024,rx=s*.316):b.box('Ivory',0,0,.039,.146,.004,.079)
def travel_cup(b):
    b.turn('Glaze',0,0,[(0,.043),(.017,.047),(.183,.052)],22)
    disc(b,'Cork',0,0,.05,.052,.078,23)
    disc(b,'Walnut',0,0,.182,.055,.019,21)
    pad(b,'Brass',0,-.027,.202,.046,.018,.008,.008,.003)
def fan_art(b):
    for j in range(21):
        a=j*pi/21;u=(j+1)*pi/21;r=.36+.017*(j%2)
        b.profile(('Cypress','Pond','CreamWall','Saffron','Terra')[j%5],[(0,0),(r*cos(a),r*sin(a)),(r*cos(u),r*sin(u))],-.045-(j%2)*.017,0)
    angled_disc(b,'Tweed',(0,-.041,.012),.071,.034)
circle=circle_set()
