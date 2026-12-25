"""Print, bind and sell books at Ink and Paper."""
from bookshop import *
@books('Iron-Handpress','Equipment','An iron press with bed rails, pressure screw, weighted pull bar and return springs.')
def handpress(b):
    for s in (-1,1):
        x=s*.656
        b.box('Iron',x,0,.077,.276,1.041,.154,.036)
        b.profile('Printer',[(x-.124,.129),(x+.124,.129),(x+.089,1.925),(x+.211,2.043),(x+.191,2.242),(x-.167,2.242),
                  (x-.182,2.065),(x-.089,1.928)],-.133,.153)
        for z in (.336,.803,1.093,1.837,2.113):b.box('Brass',x,0,z,.265,.304,.046,.024)
        b.box('InkTeal',s*.346,-.24,.858,.098,1.87,.189,.014)
        b.rod('Iron',(s*.489,0,1.219),(s*.489,0,2.177),.033)
        for j in range(8):b.band('Brass',s*.489,0,1.624+.045*j,.044,.014,9,4)
    b.box('Printer',0,0,.758,1.552,.473,.194,.022)
    b.box('Printer',0,0,2.128,1.578,.326,.226,.033)
    b.box('Walnut',0,-.376,1.002,1.123,1.263,.135,.014)
    b.box('Silver',0,-.593,1.098,.928,.708,.086,.012)
    b.box('PaperCream',0,-.632,1.148,.741,.517,.027,.007)
    b.box('Iron',0,0,1.427,1.116,.821,.157,.019)
    b.box('Pewter',0,0,1.352,.966,.719,.048,.011)
    b.turn('Soot',0,0,[(1.467,.183),(1.548,.134),(1.665,.087),(2.32,.089),(2.391,.173),(2.431,.16)],12)
    for j in range(6):b.band('Zinc',0,0,1.714+.051*j,.091,.014,12)
    b.rod('Brass',(0,0,1.886),(.312,-.993,1.667),.036,9)
    b.rod('Walnut',(.268,-.856,1.697),(.387,-1.243,1.607),.059)
    b.oval('Brass',.388,-1.249,1.606,.067,.069,.068)
    b.rod('Iron',(-.521,-1.069,.86),(.529,-1.069,.86),.026)
    with b.at(-.467,-1.069,.854,pi/2):hand_wheel(b,0,0,0,.184,'Oak',6,.024)
@books('Type-Cabinet','Furniture','Oak type case with twenty drawers and an inclined composing rack.')
def type_case(b):
    locker(b,1.497,.745,.986,'Cedar','Walnut',4,5)
    with b.at(0,.16,1.334,rx=-.344):
        b.box('Walnut',0,0,0,1.372,.146,.82,.019)
        for i in range(13):b.box('Clinker',.107*(i-6),-.083,0,.019,.069,.811)
        for j in range(6):b.box('Clinker',0,-.085,(j-2.5)*.148,1.369,.071,.023)
        for j in range(5):
            for i in range(12):
                if (i*3+j*7)%11<2:continue
                b.box('Tin' if (i+j)%3==0 else 'Steel',.107*(i-5.5),-.087,(j-2)*.148,.077,.061,.087,.008)
    for u in (-.602,.602):b.beam('Walnut',(u,.29,.91),(u,.197,1.569),.051,.084)
@books('Reference-Shelves','Furniture','Three bays of reference volumes, with spaces left for returns.')
def filled_books(b):
    rows=shelves(b,2.106,.383,2.267,5,'Walnut','Clinker',3)
    for j,h in enumerate(rows):
        for k in range(3):
            if j==3 and k==1:continue
            n=(7,6,8,4,5)[(k+2*j)%5]
            ledgers(b,(k-1)*.677-.269+.0315*n,-.041,h,n,.249,.063,.28+.03*((k+j)%2))
    b.box('Walnut',0,0,.071,2.149,.439,.142,.016)
@books('Island-Bookshelf','Furniture','Low open-backed island in green paint with two display levels.')
def book_island(b):
    shelves(b,1.639,.43,1.055,2,'InkTeal','Cedar',2,False)
    ledgers(b,-.485,-.021,.112,8,.244,.072,.328)
    ledgers(b,.557,-.031,.112,4,.262,.067,.307)
    ledgers(b,.371,0,.528,9,.223,.059,.266)
@books('Library-Steps','Furniture','Freestanding inclined library ladder with castors and handrails.')
def b_ladder(b):
    for s in (-1,1):
        x=.347*s
        b.beam('Polish',(x,-.507,.059),(x,.337,2.117),.076,.091)
        b.beam('Polish',(x,.531,.066),(x,.327,2.053),.076,.088)
        with b.at(x,.533,.116,pi/2):trolley_wheel(b,0,0,0,.116,'Iron','Brass',5,.016)
        b.rod('Brass',(x,.351,1.961),(x,.359,2.62),.027)
        b.rod('Brass',(x,.359,2.621),(x,-.21,1.227),.027)
        b.box('Iron',x,-.511,.057,.121,.133,.114,.019)
    for j in range(7):
        b.box('Clinker',0,-.464+j*.111,.253+j*.262,.751,.232,.048,.009)
    b.rod('Brass',(-.361,.354,2.621),(.361,.354,2.621),.033)
@books('Display-Bench','Furniture','Low table for facing out books at the front window.')
def display_low(b):board(b,0,0,2.036,.684,.673,'Cedar','InkTeal',.065,False,True)
@books('Book-Barrow','Vehicle','Mobile bookseller stand with a divided browse bin, handles and a two-colour canopy.')
def book_cart(b):
    b.box('InkTeal',0,0,.673,1.79,.862,.174,.02)
    for y in (-.514,.514):
        trolley_wheel(b,.379,y,.384,.384,'Iron','Oak',9,.032)
        b.rod('Walnut',(-.716,y*.61,.011),(-.701,y*.61,.646),.041,8)
        b.rod('InkTeal',(-1.32,y*.658,.791),(-.757,y*.658,.682),.036)
        for x in (-.799,.799):b.rod('Printer',(x,y*.741,.62),(x,y*.741,2.144),.039)
        b.box('Cedar',0,y*.741,.847,1.713,.091,.204,.007)
    for yy in (-.292,.292):b.box('Iron',.379,yy,.48,.097,.115,.312,.011)
    b.rod('Iron',(.379,-.616,.384),(.379,.616,.384),.045)
    b.rod('Polish',(-1.299,-.363,.786),(-1.299,.363,.786),.045)
    for x in (-.792,-.264,.264,.792):b.box('Cedar',x,0,.847,.065,.837,.204,.007)
    for j in range(3):ledgers(b,(j-1)*.531,-.069,.754,5+j,.226,.053,.326-.011*j)
    with b.section('Roof'):
        for j in range(9):
            x=(j-4)*.249;m='Cream' if j%2 else 'InkTeal'
            for s in (-1,1):
                panel(b,m,x,.249,0,s*.632,2.311,2.058,.047)
                hem(b,m,x,.249,s*.632,2.053,.138)
        b.rod('Walnut',(-1.162,0,2.294),(1.162,0,2.294),.041)
        for y in (-.381,.381):b.box('Printer',0,y,2.121,2.21,.084,.089,.013)
@books('Reading-Stand','Furniture','Carved lectern with an open leather folio and a foot rail.')
def reading_stand(b):
    b.turn('Polish',0,0,[(0,.319),(.073,.302),(.123,.141),(.204,.083),(.845,.07),(.952,.153),(1.071,.15)],13)
    b.band('Brass',0,0,.382,.279,.022,15)
    for u,v in ring(3):b.rod('Brass',(0,0,.296),(.279*u,.279*v,.383),.019)
    with b.at(0,0,1.093,rx=.329):
        b.box('Cedar',0,0,0,.788,.558,.092,-.014)
        b.box('Brass',0,-.239,.072,.719,.037,.068,.005)
        with b.at(0,0,.043):open_book(b,'Briar',.572,.394)
@books('Bookseller-Counter','Furniture','Bookseller checkout with a rounded timber top, display doors and a cash drawer.')
def books_counter(b):
    locker(b,1.694,.741,1.011,'InkTeal','Printer',3,1)
    b.box('Walnut',0,0,1.062,1.834,.859,.11,-.019)
    b.box('Brass',0,-.43,1.041,1.741,.019,.024,.008)
    b.box('Cedar',0,.359,.931,1.564,.083,.15,.013)
@books('Paper-Cutter','Equipment','Tabletop paper trimmer with a ruled board and pivoting handle.')
def trim_pages(b):
    b.box('PrintGreen',0,0,.039,.52,.664,.078,.019)
    for j in range(11):
        b.box('Cornice',0,.051*(j-5),.079,.436,.004,.004)
        b.box('Cornice',.041*(j-5),0,.079,.003,.531,.004)
    b.box('Brass',.218,0,.098,.039,.649,.035)
    b.beam('Iron',(.222,.263,.09),(.22,-.351,.297),.031,.044)
    b.beam('Polish',(.22,-.262,.266),(.22,-.461,.333),.058,.068)
    b.rod('Brass',(.179,.266,.091),(.279,.266,.091),.03)
@books('Binding-Press','Equipment','A nipping press for a stack of sewn books, with a dual-ended brass handle.')
def bindpress(b):
    b.box('InkTeal',0,0,.049,.706,.442,.098,-.013)
    for x in (-.288,.288):b.rod('Iron',(x,0,.062),(x,0,.674),.031)
    b.box('InkTeal',0,0,.631,.713,.142,.108,.017)
    b.box('Walnut',0,0,.312,.527,.397,.081,.013)
    b.turn('Brass',0,0,[(.344,.08),(.384,.042),(.814,.038),(.838,.061)],10)
    for j in range(5):b.band('Walnut',0,0,.401+j*.036,.043,.008,11)
    b.rod('Walnut',(-.317,0,.817),(.317,0,.817),.024)
    for x in (-.312,.312):b.oval('Brass',x,0,.817,.04,.039,.041)
@books('Drying-Rack','Furniture','Hanging print frame with loose sheets clipped at three levels.')
def drying(b):
    for x in (-.804,.804):
        b.box('Walnut',x,0,.051,.153,.64,.102,.017)
        b.box('Walnut',x,0,1.173,.078,.089,2.31,.007)
    for k in range(3):
        z=.816+.694*k
        b.rod('Twine',(-.804,0,z),(.804,0,z),.014)
        for i in range(3):
            if i==2 and k==0:continue
            x=(i-1)*.489
            with b.at(x,-.011,z,.049*sin(k+i)):
                b.box('Linen',0,0,-.267,.416,.016,.512)
                for s in (-1,1):b.box('Clinker',.143*s,0,-.02,.042,.058,.106,.006)
                b.box(('Briar','InkTeal','Brick')[(k+i)%3],0,-.012,-.226,.293,.009,.282)
                b.oval('PaperCream',0,-.017,-.226,.104,.008,.104,12,7)
                for j in (0,1):b.box('Ink',0,-.008,-.403-j*.041,.247,.009,.013)

@books('Composing-Stick','Type','Adjustable type holder with a line of movable slugs.')
def type_stick(b):
    b.box('Zinc',0,0,.019,.507,.124,.038,.009)
    b.box('Iron',0,.05,.056,.499,.036,.089,.007)
    for j in range(9):
        x=(j-4)*.039
        b.box('Tin',x,-.009,.064,.036,.071,.072,.003)
        with b.at(x,-.016,.0998,rx=-pi/2):letters(b,'LAKEPRESS'[j],0,0,0,.033,'Ink')
    b.box('Brass',.186,-.019,.068,.041,.143,.081,.009)
@books('Moveable-Type','Type','Tray of capital sorts with one empty compartment.')
def type_tray(b):
    crate(b,.589,.419,.08,'Cedar','Walnut',False,1)
    for j in range(15):
        if j==7:continue
        x=(j%5-2)*.09;y=(j//5-1)*.098
        b.box('Tin',x,y,.095,.085,.094,.075,.006)
        with b.at(x,y,.131,rx=-pi/2):letters(b,'ABCDEFGHIJKLMNO'[j],0,0,0,.067,'Iron')
@books('Hand-Brayer','Type','Single ink roller with triangular yoke and a beech handle.')
def brayer(b):
    b.rod('Ink',(-.151,.113,.064),(.151,.113,.064),.066,14)
    b.rod('Zinc',(-.184,.113,.064),(.184,.113,.064),.018)
    for s in (-1,1):b.pipe('Zinc',[(.173*s,.113,.064),(.149*s,-.008,.066),(0,-.09,.071)],.013,7)
    b.rod('Oak',(0,-.071,.072),(0,-.322,.038),.039,11)
@books('Ink-Tin','Type','Lipped printing ink can, open and ready for the roller.')
def ink_tin(b):
    b.turn('Zinc',0,0,[(0,.105),(.018,.109),(.153,.109),(.179,.116)],14)
    b.turn('Ink',0,0,[(.163,.102),(.184,.101)],15)
    b.turn('InkTeal',0,0,[(.033,.112),(.14,.112)],14)
    label_plate(b,'INK',0,-.106,.087,.143,.081,'Bone','Ink')
@books('Printing-Galley','Type','Locked-up form with borders, metal rules and relief lettering.')
def form_b(b):
    b.box('Soot',0,0,.028,.761,.496,.056,.007)
    with b.at(0,0,.053,rx=-pi/2):
        frame_board(b,0,.006,0,.677,.421,'Tin','Steel',.024)
        letters(b,'TIDE TABLE',0,-.032,.117,.068,'Cream')
        for j in range(5):
            for i in (-1,1):b.box('Zinc',i*.144,-.034,.036-j*.046,.241,.017,.013)
@books('Paper-Ream','Type','Deckle-edged unprinted sheets in a partly opened paper sleeve.')
def ream(b):
    for j in range(5):b.box('Oat' if j%2 else 'Cream',0,0,.013+.025*j,.52+.003*j,.319-.002*(j%2),.026,.008)
    b.box('Clinker',-.158,0,.062,.101,.336,.135,.009)
    b.box('Cream',-.158,0,.131,.061,.202,.008,.004)
@books('Book-Sewing-Frame','Equipment','Frame for sewing signatures onto three taut cords.')
def sewing_books(b):
    b.box('Polish',0,0,.031,.684,.363,.062,.011)
    for x in (-.296,.296):
        b.turn('Cedar',x,0,[(.047,.037),(.547,.031),(.616,.039)],10)
        b.band('Walnut',x,0,.537,.046,.018,12,4)
    b.box('Walnut',0,0,.512,.671,.084,.084,.011)
    for x in (-.181,0,.181):b.rod('Twine',(x,0,.029),(x,0,.535),.007,7)
    for j in range(6):b.box('Linen' if j%2 else 'Dune',0,-.09,.069+j*.013,.501-.002*(j%2),.179-.002*(j%2),.014,.004)
def bound_book(b,c='InkTeal',w=.197,d=.261,h=.06,title='TIDES'):
    b.box('Linen',0,0,h*.5,w-.014,d-.024,h-.006,.003)
    for z in (.004,h-.004):b.box(c,0,0,z,w,d,.009,.003)
    b.box(c,-w/2,0,h*.5,.019,d,h,.004)
    with b.at(0,0,h,rx=-pi/2):
        letters(b,title,0,-.0007,.016,min(w/(len(title)*1.191),.061),'Gold')
        for s in (-1,1):b.box('Brass',0,0,s*d*.363,w*.81,.005,.004)
@books('Tides-Volume','Books','Gilt-titled clothbound volume of tide tables.')
def book_closed(b):bound_book(b)
@books('Open-Folio','Books','Opened reading copy with separate leaves on either side of the spine.')
def b_open(b):open_book(b,'InkTeal',.447,.306)
@books('Dictionary-Stack','Books','Stack of three dictionaries with offset spines and individual titles.')
def dicts(b):
    for j,(c,t) in enumerate([('Walnut','WORDS'),('Briar','NAMES'),('BookBlue','PLACES')]):
        with b.at(.008*j,0,.083*j,.11*sin(j*4)):bound_book(b,c,.256-j*.011,.331,.086,t)
@books('Illustrated-Atlas','Books','Oversize sea atlas with an inset map district on both pages.')
def atlas(b):
    b.box('Briar',0,0,.031,.652,.432,.062,-.005)
    for s in (-1,1):
        b.box('Linen',s*.157,0,.071,.306,.413,.059,.006)
        b.box('RiverMint',s*.158,.036,.101,.261,.267,.006,.005)
        for u,v in ((-.037,.029),(.044,-.047),(.006,.081)):
            b.oval('Lemon',s*.164+u,v+.017,.105,.057,.041,.006,8,4)
        for j in range(3):b.box('Ink',s*.157,-.124-j*.02,.102,.232,.008,.004)
@books('Map-Roll','Books','Paper roll with a red ribbon around the middle.')
def roll_b(b):
    b.rod('Linen',(-.288,0,.054),(.286,0,.054),.052,11)
    b.rod('Briar',(-.033,0,.054),(.033,0,.054),.056,11)
    for u in (-.29,.29):b.rod('Cedar',(u*.953,0,.054),(u,0,.054),.028,10)
@books('Lake-Print','Books','Unframed lakeside print with a printed sail and two sloping hills.')
def poster_b(b):
    b.box('Cream',0,0,.008,.42,.591,.016,.006)
    with b.at(0,0,.014,rx=-pi/2):
        b.box('Pool',0,.001,.039,.367,.011,.411)
        b.profile('Fennel',[(-.18,.04),(-.18,.13),(-.056,.214),(.051,.085),(.143,.139),(.185,.099),(.185,.04)],-.009,-.003)
        b.profile('Linen',[(0,-.082),(.003,.155),(-.116,-.079)],-.014,-.002)
        b.profile('PostRed',[(-.131,-.083),(.123,-.083),(.084,-.119),(-.079,-.119)],-.014,-.003)
        letters(b,'LAKE',0,-.003,-.218,.066,'Printer')
@books('Bookends','Furniture','A row of case-bound volumes between turned timber bookends.')
def bookends(b):
    b.box('Clinker',0,0,.017,.624,.288,.034,.006)
    for x in (-.281,.281):
        b.box('Walnut',x,0,.124,.056,.275,.242,.009)
        b.oval('Cedar',x,0,.243,.046,.109,.061)
    ledgers(b,-.01,0,.033,7,.233,.067,.296)
@books('Magnifier','Desk','Reading lens in a brass rim with a wooden grip.')
def magnify(b):
    b.turn('Pane',-.068,0,[(.017,.101),(.032,.101)],17)
    b.band('Brass',-.068,0,.026,.102,.009,17)
    b.rod('Brass',(.031,0,.025),(.119,0,.025),.016)
    b.rod('Polish',(.083,0,.025),(.283,0,.025),.024)
@books('Library-Lamp','Desk','Banker lamp with a green shade and warm bulb.')
def lamp_b(b):
    b.turn('Brass',0,0,[(0,.137),(.026,.137),(.048,.108),(.076,.026),(.331,.023)],13)
    for s in (-1,1):
        b.pipe('Brass',[(0,0,.283),(.192*s,0,.336),(.201*s,0,.426)],.016,7)
    b.rod('Brass',(-.223,0,.418),(.223,0,.418),.013)
    b.rod('Lamp',(-.144,-.006,.371),(.144,-.006,.371),.044,10)
    for u in (-.168,.168):b.rod('Brass',(u,0,.412),(u,0,.509),.018)
    with b.at(az=pi/2):arch(b,'InkTeal',0,.395,.153,.124,.046,-.19,.38,11)
@books('Fountain-Pen','Desk','Fountain pen with a nib, clip and cap band.')
def pen_b(b):
    b.rod('Printer',(-.136,0,.014),(.096,0,.014),.014,10)
    b.rod('Brass',(-.043,0,.014),(-.031,0,.014),.016,10)
    b.rod('Brass',(-.124,0,.029),(-.066,0,.029),.006)
    b.pipe('Gold',[(.084,0,.014),(.144,0,.014)],[.014,.002],7)
@books('Feather-Ink','Desk','Long goose quill and a squat glass ink pot.')
def quill_b(b):
    b.turn('Printer',0,0,[(0,.072),(.076,.084),(.111,.054),(.136,.046)],10)
    b.band('Brass',0,0,.132,.041,.009)
    b.rod('Dune',(0,0,.119),(.203,.013,.513),.009)
    blade(b,'Linen',(.061,.003,.254),(.233,.01,.586),.062,.07)
@books('Readers-Compass','Desk','A little brass compass with a red north point.')
def compass(b):
    b.turn('Brass',0,0,[(0,.094),(.048,.094)],16)
    b.turn('Linen',0,0,[(.046,.083),(.054,.084)],16)
    b.slab('PostRed',[(-.023,-.012),(.007,.083),(.021,-.011)],.05,.06)
    b.slab('Iron',[(-.023,.007),(-.017,-.083),(.021,.009)],.051,.059)
    b.oval('Brass',0,0,.061,.009,.009,.007)
    b.band('Brass',0,-.106,.032,.024,.006,12)
@books('Study-Globe','Desk','Tilting classroom globe on a brass meridian and turned timber stand.')
def globe(b):
    b.turn('Polish',0,0,[(0,.169),(.042,.147),(.098,.051),(.246,.041)],13)
    with b.at(0,0,.432,0,ry=.336):
        b.oval('BookBlue',0,0,0,.228,.228,.228,20,13)
        for j in range(10):
            with b.at(az=2.399*j,rx=.72*sin(j*2.19)):
                b.oval('Fennel',0,-.216,0,.083+.022*sin(j),.028,.091+.022*cos(j),9,6)
        b.rod('Brass',(0,0,-.289),(0,0,.289),.014)
        with b.at(rx=pi/2):b.band('Brass',0,0,0,.266,.014,23)
        b.band('GoldFoil',0,0,0,.229,.006,24)
@books('Book-Poster','Street','Two-sided pavement sign for the shop and reading room.')
def new_books(b):
    for j in range(2):
        with b.at(0,0,0,j*pi):
            for x in (-.421,.421):
                b.beam('Cedar',(x,-.324,.017),(x,-.039,1.291),.067,.069)
            with b.at(0,-.172,.753,rx=-.218):
                b.box('InkTeal',0,0,0,.794,.079,.966,.012)
                for sign in (-1,1):
                    b.box('Cedar',sign*.401,-.019,0,.059,.077,1.028,.006)
                    b.box('Cedar',0,-.019,sign*.49,.817,.076,.059,.006)
                folio_mark(b,0,-.043,0,width=.639)
                letters(b,'BOOKS',0,-.041,.312,.131,'Cream')
                letters(b,'OPEN',0,-.041,-.312,.097,'Gold')
    b.rod('Brass',(-.472,0,1.282),(.472,0,1.282),.053)
@books('Returns-Box','Furniture','Timber crate of returned books ready to be reshelved.')
def return_box(b):
    crate(b,.777,.451,.321,'Oak','Walnut',False,3)
    ledgers(b,0,0,.068,7,.288,.079,.376)
    label_plate(b,'RETURNS',0,-.232,.163,.511,.089,'Briar','Cream')

@books('Gazette-Bundle','Books','Folded bundle of this morning’s printed edition, tied for delivery.')
def gazettes(b):
    for j in range(6):
        with b.at(0,0,.017*j,.017*sin(j*3)):
            b.box('Linen' if j%2 else 'Tile',0,0,.009,.413,.271,.018,.005)
    with b.at(0,0,.102,rx=-pi/2):
        letters(b,'THE GAZETTE',0,-.001,.078,.038,'Printer')
        for i in range(3):
            for j in range(6):b.box('InkBlue',.118*(i-1),-.001,.028-.024*j,.096,.005,.006)
    for s in (-1,1):b.box('Twine',.124*s,0,.052,.014,.279,.114,.004)
@books('Proofing-Bench','Furniture','Heavy print-room bench with a paper shelf and ink-resistant top.')
def proofbench(b):
    board(b,0,0,2.206,.857,.958,'Printer','Cedar',.084,True,True)
    b.box('Walnut',0,0,.193,2.112,.791,.067,.009)
    for j in range(6):b.box('Oat' if j%2 else 'Linen',.463,.02,.246+.036*j,.651+.003*(j%2),.45-.004*(j%2),.039,.006)
    for s in (-1,1):b.box('Brass',s*1.044,0,.921,.037,.881,.101,.006)
