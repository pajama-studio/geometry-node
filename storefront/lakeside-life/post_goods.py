"""Tools for sending a letter, all the way from the writing shelf to the train."""
from postoffice import *
@postal('Postal-Van','Vehicle','Panel van with a glazed cab, steering wheel, benches, rear parcel doors and a removable roof.')
def van(b):
    # Long X axis. Driver faces local left.
    with b.section('Chassis'):
        b.box('Soot',0,0,.574,3.977,1.406,.213,.069)
        for x in (-1.381,1.343):
            b.rod('Iron',(x,-.984,.421),(x,.984,.421),.095,10)
            for s in (-1,1):
                with b.at(x,s*.839,.418,rx=pi/2):
                    b.turn('Soot',0,0,[(-.123,.336),(-.093,.415),(.094,.415),(.123,.336)],20)
                    b.turn('Bone',0,0,[(-.128,.281),(.128,.281)],18)
                    b.turn('RoyalMail',0,0,[(-.139,.219),(.139,.219)],16)
                    b.turn('Zinc',0,0,[(-.157,.102),(.157,.102)],12)
                    for i,j in ring(6):b.rod('Brass',(i*.15,j*.15,-.153),(i*.15,j*.15,.151),.021,6)
                arch(b,'Iron',x,.421,.519,.519,.071,-1.029 if s==-1 else .692,.337,16)
        for s in (-1,1):
            b.box('Iron',0,.837*s,.447,1.94,.312,.092,.037)
            for u in (-.677,.69):
                b.box('Iron',u,s*.779,.616,.087,.137,.437,.01)
                b.box('Silver',u,s*.918,.501,.065,.272,.013)
    with b.section('Body'):
        b.box('PostRed',-.14,0,.91,3.72,1.361,.612,.066)
        b.box('PostRed',-1.581,0,1.138,1.111,1.342,.741,-.109)
        b.box('Iron',-2.142,0,1.112,.113,1.134,.672,.027)
        for k in range(11):b.box('Zinc',-2.208,(k-5)*.096,1.115,.059,.042,.551,.009)
        for x in (-2.153,2.18):
            b.box('Steel',x,0,.537,.177,1.912,.167,.065)
            for y in (-.452,.452):b.box('Iron',x*.92,y,.547,.393,.114,.109,.015)
        for s in (-1,1):
            b.rod('Iron',(-1.981,.617*s,1.213),(-2.227,.617*s,1.213),.147,12)
            b.rod('Lamp',(-2.214,.617*s,1.213),(-2.253,.617*s,1.213),.116,12)
            b.box('PostRed',-.413,s*.732,1.042,1.204,.179,.77,.019)
            b.box('Brass',.046,s*.827,1.322,.167,.037,.043,.006)
            b.box('Clear',-.413,s*.74,1.85,1.131,.037,.857)
            for x in (-1.009,-.777,.15):b.box('RoyalMail',x,s*.74,1.806,.073,.103,.933,.009)
            b.rod('Iron',(-.989,s*.754,1.565),(-.928,s*1.077,1.73),.023)
            b.box('Zinc',-.93,s*1.063,1.791,.053,.18,.233,.021)
        b.box('Pane',-1.001,0,1.859,.037,1.47,.841)
        b.box('Iron',-1.028,0,1.865,.047,.041,.786)
        b.box('PostRed',1.167,0,1.593,1.977,1.606,1.766,.033)
        b.box('RoyalMail',1.149,0,1.048,2.094,1.646,.187,.019)
        b.box('LeafGold',1.163,0,1.335,2.054,1.657,.057,.014)
        for j in range(2):
            with b.at(1.168,0,0,j*pi):
                envelope_face(b,0,-.812,1.98,.727,.394,'Linen','RoyalMail',False)
                letters(b,'POST',0,-.805,1.598,.255,'Cream')
            s=(-1,1)[j]
            b.box('RoyalMail',2.152,s*.382,1.619,.102,.722,1.53,.012)
            b.box('PostRed',2.201,s*.382,1.611,.035,.652,1.446,.011)
            b.box('Iron',2.219,s*.077,1.722,.047,.044,.247,.007)
            b.rod('Bone',(2.156,s*.652,.972),(2.253,s*.652,.972),.094,10)
            b.rod('LampRed',(2.234,s*.652,.972),(2.265,s*.652,.972),.067,10)
            for z in (1.233,2.003):b.box('Brass',2.217,s*.691,z,.077,.162,.061,.007)
        b.box('Chocolate',-.118,0,1.281,.476,1.249,.161,-.043)
        b.box('Chocolate',.065,0,1.506,.104,1.249,.554,-.035)
        b.rod('Iron',(-1.197,-.343,1.26),(-.688,-.343,1.67),.037,8)
        with b.at(-.688,-.343,1.67,pi/2,rx=-.548):hand_wheel(b,0,0,0,.174,'Walnut',3,.022)
    with b.section('Roof'):
        b.box('Iron',1.173,0,2.486,2.144,1.728,.17,-.042)
        b.box('PostRed',-.427,0,2.238,1.464,1.718,.129,-.037)
        b.box('RoyalMail',-1.177,0,2.188,.313,1.732,.076,-.012)
        for j in (-1,0,1):b.box('Soot',1.173,j*.519,2.569,1.892,.047,.044,.011)
def bicycle(b,frame='PostRed',front=True,cargo=False):
    for x in (-.676,.676):
        trolley_wheel(b,x,0,.373,.373,'Soot','Tin',15,.032)
        arch(b,'Zinc',x,.373,.431,.431,.029,-.044,.088,20,.34,pi-.34)
    for p,q in [((-.676,.36),(-.489,1.071)),((-.527,.855),(.275,.842)),((-.534,.759),(.073,.375)),((.068,.373),(.271,.937)),
                ((.271,.823),(.676,.373)),((.676,.373),(.077,.373))]:
        b.rod(frame,(p[0],0,p[1]),(q[0],0,q[1]),.032,9)
    b.rod('Zinc',(-.491,0,.936),(-.447,0,1.247),.024,8)
    b.pipe('Zinc',[(-.291,-.363,1.202),(-.477,-.274,1.211),(-.451,0,1.238),(-.477,.274,1.211),(-.291,.363,1.202)],.023,9)
    b.oval('Leather',.268,0,.952,.209,.115,.053,13,6)
    hand_wheel(b,.069,-.091,.372,.129,'Iron',5,.019)
    b.rod('Iron',(.069,-.157,.372),(.069,.166,.372),.026)
    for s in (-1,1):
        b.box('Soot',.087,s*.156,.373+s*.113,.101,.157,.046,.006)
        b.rod('Iron',(.067,s*.137,.371),(.086,s*.142,.374+s*.115),.018)
        b.rod('Leather',(-.393,s*.318,1.214),(-.243,s*.383,1.198),.033)
        b.rod('Zinc',(.676,0,.373),(.725,s*.186,.854),.016)
    b.rod('Soot',(.299,0,.397),(.499,.295,.012),.017)
    b.box('Iron',.499,.295,.014,.084,.065,.028,.009)
    b.box('Zinc',.723,0,.848,.586,.426,.058,.019)
    if front:
        with b.at(-.798,0,.827):
            crate(b,.428,.444,.268,'Rush','Leather',False,3)
        b.rod('Zinc',(-.736,0,.844),(-.462,0,.942),.021)
    if cargo:
        for s in (-1,1):
            b.box('RussetLeather',.728,s*.236,.67,.481,.215,.428,-.032)
            b.box('Leather',.729,s*.289,.795,.494,.143,.141,-.022)
            b.box('Brass',.729,s*.365,.742,.064,.024,.072,.014)
@postal('Dispatch-Bicycle','Vehicle','Delivery cycle with a front wicker box, two rear panniers and a kickstand.')
def bike(b):bicycle(b,cargo=True)
@postal('Letter-Cart','Vehicle','Two-wheeled lockbox for a postal round.')
def mail_cart(b):
    for y in (-.341,.341):
        trolley_wheel(b,.124,y,.268,.268,'Soot','Zinc',10,.031)
        b.rod('LetterBlue',(-.291,y*.727,.422),(-.729,y*.761,1.042),.027)
        b.rod('LetterBlue',(-.311,y*.732,.412),(-.354,y*.741,.014),.024)
    b.rod('Ink',(.124,-.399,.268),(.124,.399,.268),.037)
    b.box('LetterBlue',0,0,.573,.84,.561,.706,.047)
    b.box('PostRed',0,0,.917,.884,.608,.117,.027)
    b.rod('Leather',(-.729,-.312,1.041),(-.729,.312,1.041),.033)
    envelope_face(b,0,-.281,.679,.398,.203,'Cornice','InkBlue',False)
    b.box('Brass',0,-.302,.881,.097,.034,.126,.01)
@postal('Pigeon-Loft','Structure','Timber carrier loft on posts with perches and a hipped copper cap.',(3,3))
def pigeon_loft(b):
    for x in (.73,2.27):
        for y in (.847,2.153):
            b.box('Larch',x,y,1.326,.152,.157,2.652,.017)
            b.box('Portland',x,y,.232,.334,.319,.464,.021)
        b.beam('Polish',(x,.876,.517),(x,2.109,1.979),.101,.104)
    b.box('Walnut',1.5,1.5,1.901,2.029,1.78,.134,.015)
    b.box('Whitewash',1.5,1.5,2.547,1.974,1.711,1.239,.02)
    for x,y,a,l in sides(3,3):
        with b.at(x,y,0,a):
            for i in range(3):
                for j in range(2):
                    u=.931+i*.569;z=2.249+j*.552
                    b.box('LetterBlue',u,.541,z,.311,.248,.263,.012)
                    b.box('Soot',u,.407,z,.234,.058,.218,.011)
                    b.box('Clinker',u,.433,z-.149,.467,.474,.074,.008)
                    b.box('PostRed' if j else 'LetterBlue',u,.454,z+.151,.397,.233,.072,.009)
    with b.section('Roof'):pyramid(b,1.5,1.5,3.148,2.569,2.553,1.13,'LetterBlue','Seal',.123)
@postal('Parcel-Pigeon','Animals','A blue-bar pigeon with a dispatch band, iridescent bib and dark wing tips.')
def pigeon(b):
    for x in (-.051,.051):
        b.rod('Peony',(x,0,.02),(x,-.023,.164),.016,7)
        for sign in (-1,1):b.rod('Peony',(x,.023,.017),(x+.035*sign,-.069,.012),.009,6)
    b.band('PostRed',.051,-.009,.064,.018,.008,9)
    b.oval('DoveGrey',0,0,.182,.128,.197,.116,14,8)
    for sign in (-1,1):
        with b.at(sign*.089,.044,.181,rx=-.298):
            b.oval('PewterBlue',0,0,0,.058,.177,.082)
            for i in (0,1):b.oval('InkBlue',.035*sign,.057+i*.054,.001,.025,.015,.069,8,5)
        b.beam('Night',(.039*sign,.082,.184),(.053*sign,.317,.144),.081,.033)
    b.oval('Aqueduct',0,-.093,.254,.102,.093,.111)
    b.oval('PostCap',0,-.135,.331,.079,.083,.081,12,7)
    b.pipe('Brass',[(0,-.187,.331),(0,-.269,.323)],[.034,.005],9)
    for x in (-.059,.059):b.oval('Gold',x,-.175,.354,.017,.012,.016,8,5)
    for x in (-.064,.064):b.oval('Ink',x,-.181,.356,.01,.009,.009,7,4)

@postal('Post-Counter','Furniture','Long service island with parcel slot and a brass-lined writing surface.')
def post_counter(b):
    locker(b,3.213,.698,1.019,'LetterBlue','InkBlue',5,1)
    b.box('Polish',0,-.06,1.044,3.362,.862,.109,-.013)
    b.box('Brass',0,-.491,1.017,3.253,.017,.024,.004)
    for x in (-1.503,-.43,.43,1.503):
        b.turn('Walnut',x,.249,[(1.094,.053),(1.134,.056),(1.226,.031),(2.246,.032),(2.323,.057)],9)
    for x in (-.979,.979):b.box('Pane',x,.248,1.719,1.117,.033,1.232)
    for j in range(11):
        b.rod('Brass',((j-5)*.079,.249,1.334),((j-5)*.079,.249,2.289),.011,7)
    b.box('Walnut',0,.244,2.309,3.179,.199,.112,.011)
    b.box('Brass',0,.25,1.337,.867,.043,.042,.009)
    placard(b,'LETTERS',-.926,.193,2.302,1.384,.343,'PostRed','Bone','Brass')
    placard(b,'PARCELS',.926,.193,2.302,1.384,.343,'PostRed','Bone','Brass')
@postal('Sorting-Cases','Furniture','Twenty cubbyholes sorted by route, some empty at the end of a shift.')
def pigeonholes(b):
    rows=shelves(b,2.319,.482,1.978,4,'Polish','Clinker',5)
    for i,h in enumerate(rows):
        for j in range(5):
            x=(j-2)*.451
            if (j+2*i)%5 not in (1,3):
                with b.at(x,-.015,h):stack_letters(b,0,0,0,.317,.322,.078+.026*((i+j)%4),3+(i+j)%3)
            label_plate(b,str(i*5+j+1),x,-.264,h-.032,.142,.057,'Brass','Walnut')
@postal('Parcel-Weigher','Equipment','Freestanding spring balance with a broad parcel deck.')
def balance(b):
    b.box('Iron',0,0,.088,.723,.69,.176,-.029)
    b.turn('LetterBlue',0,0,[(.15,.29),(.198,.28),(.32,.175),(.793,.173),(.885,.223),(.925,.221)],12)
    round_dial(b,0,-.152,.578,.246,'Linen','RoyalMail',-.52)
    b.box('Steel',0,0,.954,.862,.723,.091,-.017)
@postal('Letter-Scale','Desk','A small counter balance with paired brass pans.')
def pans(b):
    b.box('Polish',0,0,.037,.513,.222,.074,-.014)
    b.turn('Brass',0,0,[(.067,.061),(.128,.027),(.292,.02),(.321,.031)],10)
    b.beam('Brass',(-.193,0,.276),(.193,0,.229),.024,.031)
    for s in (-1,1):
        x=s*.193;z=.252-.023*s
        b.turn('Brass',x,0,[(z-.034,.021),(z+.021,.016),(z+.033,.095),(z+.048,.106)],12)
    b.box('Iron',0,0,.309,.022,.017,.171)
@postal('Correspondence-Desk','Furniture','Sloping desk with two drawers, stop rail and an upper pen shelf.')
def pos_desk(b):
    board(b,0,0,1.473,.768,.84,'Walnut','Oak',.084,True)
    panel(b,'Polish',0,1.419,-.361,.219,.883,1.026,.058)
    b.box('Brass',0,-.353,.901,1.424,.049,.054,.01)
    b.box('Cedar',0,.291,.924,1.455,.188,.218,.016)
    for x in (-.704,0,.704):b.box('Cedar',x,.291,1.122,.044,.194,.219,.009)
    b.box('Maple',0,.284,1.219,1.482,.209,.036,.007)
@postal('Sorting-Table','Furniture','A double-width trestle table with a rail below for mail sacks.')
def p_table(b):board(b,0,0,2.142,.959,.881,'Clinker','PostCap',.091,True,True)
@postal('Clerks-Stool','Furniture','High spindle stool with brass foot ring and a small curved seat.')
def stool_p(b):
    for u,v in ring(4):b.beam('Walnut',(.272*u,.272*v,.011),(.145*u,.145*v,.677),.059,.063)
    b.band('Brass',0,0,.221,.239,.018,16)
    b.turn('Polish',0,0,[(.629,.196),(.658,.24),(.711,.238),(.718,.193)],16)
@postal('Private-Boxes','Furniture','Lockable bank of collection boxes with divided plinth and number plates.')
def private_box(b):
    locker(b,2.012,.531,1.996,'LetterBlue','InkBlue',6,5)
    for j in range(5):
        for i in range(6):
            x=(i-2.5)*.306;z=.149+(.5+j)*.3526+.053
            b.box('Ink',x,-.297,z,.204,.031,.032,.002)
            label_plate(b,str(11+i+j*6),x,-.301,z-.113,.162,.078,'Brass','Ink')
@postal('Mailbag-Frame','Furniture','Freestanding iron frame with two open sorting sacks.')
def bags(b):
    for x in (-.716,0,.716):
        b.box('Iron',x,0,.032,.092,.624,.064,.009)
        b.rod('Iron',(x,0,.049),(x,0,1.191),.031,8)
    b.rod('Iron',(-.743,0,1.191),(.742,0,1.191),.031)
    for x in (-.356,.356):
        with b.at(x,-.03,0):
            body(b,'Oat',[(.097,.211,.163),(.211,.271,.171),(.767,.252,.154,.044),(.976,.287,.186)],13)
            b.oval('Shadow',0,0,.966,.25,.161,.041,12,5)
            rib(b,'LetterBlue',.979,.286,.177,.029)
            for s in (-1,1):b.pipe('Leather',[(s*.233,-.085,.883),(s*.28,.026,1.201),(s*.254,.121,.889)],.023,7)
            label_plate(b,'MAIL',0,-.124,.663,.297,.125,'LetterBlue','Linen')
@postal('Telegraph-Sounder','Equipment','Twin brass coils under a hinged sounding lever on an oak board.')
def telegraph(b):
    b.box('Oak',0,0,.028,.476,.243,.056,-.009)
    for x in (-.067,.071):
        b.turn('Copper',x,0,[(.054,.061),(.167,.059),(.191,.043)],11)
        for j in range(4):b.band('Brass',x,0,.071+j*.026,.061,.006,12,4)
    for x in (-.194,.194):b.box('Iron',x,0,.133,.025,.048,.182,.005)
    b.beam('Brass',(-.205,0,.211),(.206,0,.223),.028,.031)
    b.rod('Iron',(-.193,-.056,.217),(-.193,.055,.217),.021)
@postal('Morse-Key','Equipment','Telegraph key with bakelite knob and adjustable posts.')
def morse(b):
    b.box('Polish',0,0,.021,.182,.341,.042,-.008)
    for x in (-.064,.064):b.turn('Brass',x,.115,[(.041,.021),(.093,.021)],7)
    b.box('Iron',0,.028,.073,.119,.068,.067,.006)
    b.beam('Brass',(0,-.166,.135),(0,.154,.071),.032,.029)
    b.turn('Ink',0,-.143,[(.109,.031),(.16,.046),(.178,.041)],10)
@postal('Service-Bell','Desk','Counter bell with a domed striker on a dark plinth.')
def service_bell(b):
    b.turn('Walnut',0,0,[(0,.116),(.028,.116),(.046,.102)],11)
    b.rod('Steel',(0,0,.025),(0,0,.193),.016)
    b.turn('Brass',0,0,[(.052,.094),(.083,.093),(.132,.067),(.147,.027)],14)
    b.oval('Iron',0,0,.193,.03,.031,.014)
@postal('Pen-and-Inkwell','Desk','Blue ink and a dip pen in a brass-topped inkwell.')
def inkwell(b):
    b.turn('InkBlue',0,0,[(0,.067),(.026,.071),(.083,.069),(.107,.042),(.132,.042)],8)
    b.band('Brass',0,0,.12,.047,.009)
    b.pipe('Cedar',[(0,0,.11),(.02,.011,.19),(.136,.049,.408)],[.011,.014,.007],8)
    b.rod('Brass',(.102,.035,.336),(.109,.039,.358),.014)
@postal('Stamp-Folio','Desk','Open stamp album with two contrasting perforated sheets.')
def stamps(b):
    b.box('PostCap',0,0,.014,.381,.28,.028,-.007)
    for s in (-1,1):
        b.box('Cream',s*.091,0,.044,.169,.271,.037,.004)
        for i in range(3):
            for j in range(4):
                x=s*.092+.051*(i-1);y=.061*(j-1.5)
                b.box('PostRed' if s==1 else 'AirMail',x,y,.063,.044,.052,.004,.004)
                b.oval('Cornice',x,y,.065,.011,.016,.002,7,4)
@postal('Parcel-Tags','Desk','Stack of clipped-corner parcel labels with a loop of cord.')
def labels_post(b):
    for j in range(4):
        with b.at(0,0,j*.005,.136*j):
            b.slab('Dune',[(-.117,-.049),(.072,-.049),(.116,-.024),(.116,.024),(.072,.049),(-.117,.049)],0,.005)
    b.band('Twine',.103,.043,.023,.042,.007,13,5)
    for j in range(2):b.box('Walnut',-.024,-.009+j*.016,.02,.125,.006,.004)
@postal('Bound-Letters','Desk','Outgoing letters tied crosswise with mailing string.')
def bundle(b):
    stack_letters(b,0,0,0,.311,.196,.133,6)
    b.box('Twine',0,0,.132,.314,.016,.011)
    b.box('Twine',0,0,.131,.016,.214,.011)
    for s in (-1,1):
        b.box('Twine',0,s*.098,.066,.016,.016,.131)
        b.box('Twine',s*.149,0,.066,.018,.016,.132)
@postal('Sealed-Letter','Desk','Single stamped envelope with a wax seal.')
def single_letter(b):
    with b.at(rx=-pi/2):envelope_face(b,0,0,0,.244,.143,'Linen','Clinker')
    b.turn('PostRed',0,0,[(.016,.019),(.031,.02)],9)
@postal('Mail-Register','Desk','Parcel ledger with route columns, ruled lines and a ribbon marker.')
def register(b):
    b.box('PostCap',0,0,.022,.492,.343,.044,-.004)
    for sign in (-1,1):
        b.box('Oat',sign*.118,0,.064,.225,.317,.051,.006)
        for j in range(8):b.box('AirMail',sign*.119,(j-3.5)*.034,.09,.211,.004,.002)
        b.box('PostRed',sign*.064,0,.091,.005,.304,.004)
    b.box('PostRed',0,-.068,.086,.016,.284,.011)
@postal('Twine-Parcel','Mail','Rectangular shipment tied with string and a hand-addressed label.')
def postal_parcel(b):paper_package(b,.568,.337,.296,'Canvas')
@postal('Buff-Mailer','Mail','Oversized padded mailer, with a gummed flap and two stamps.')
def mailer(b):
    b.box('Clinker',0,0,.049,.489,.357,.098,-.021)
    b.box('Dune',0,0,.067,.491,.366,.073,-.011)
    b.box('Oat',-.044,-.03,.106,.23,.116,.011,.009)
    for u in (.109,.172):b.box('PostRed',u,.107,.103,.056,.073,.009,.004)
    for j in range(3):b.box('Ink',-.055,-.014-.022*j,.112,.142,.006,.003)
@postal('Chart-Tube','Mail','Rolled chart in a fibre tube with lacquered end plugs and a paper band.')
def tube_post(b):
    b.rod('Dune',(-.391,0,.094),(.391,0,.094),.086,12)
    for s in (-1,1):b.rod('RoyalMail',(.361*s,0,.094),(.409*s,0,.094),.095,12)
    b.rod('Cream',(-.091,0,.094),(.094,0,.094),.09,12)

@postal('Dispatch-Notice','Street','Dual-sided dispatch board with an arrow to the train and last collection time.')
def dispatch_sign(b):
    pole(b,2.083,'Iron',.062)
    for j in range(2):
        with b.at(az=pi*j):
            placard(b,'LAST POST',0,-.072,1.726,1.578,.361,'LetterBlue','Cream','Brass')
            placard(b,'17.30',0,-.072,1.343,.969,.332,'RoyalMail','Cream','Brass')
            with b.at(0,-.078,.987,0,0,pi*j):
                b.profile('LetterBlue',[(-.492,-.064),(.188,-.064),(.188,-.124),(.493,0),(.188,.124),(.188,.064),(-.492,.064)],-.029,.029)
@postal('Stamp-Rack','Desk','Rotating four-position stamp stand with shaped handles.')
def st_grip(b):
    b.turn('Iron',0,0,[(0,.162),(.034,.156),(.049,.021),(.311,.017),(.33,.026)],12)
    b.turn('Brass',0,0,[(.187,.151),(.213,.149)],12)
    for x,y in ring(4):
        b.box('Walnut',x*.114,y*.114,.118,.079,.071,.045,.006)
        b.turn('Cedar',x*.114,y*.114,[(.128,.024),(.235,.017),(.274,.031),(.304,.025)],9)
@postal('Letter-Case','Mail','Fluted wooden correspondence box with lift handle and a brass latch.')
def letter_case(b):
    b.box('Polish',0,0,.154,.515,.301,.308,-.018)
    b.box('Cedar',0,0,.283,.538,.318,.093,-.014)
    for j in range(5):b.box('Oak',.1*(j-2),-.156,.121,.037,.018,.18,.006)
    b.box('Brass',0,-.159,.24,.109,.022,.075)
    handles(b,.224,.327,.066)
@postal('Mail-Sack','Mail','Drawstring destination sack with a stitched route patch.')
def canvas_mail(b):
    body(b,'Canvas',[(0,.225,.18),(.053,.279,.202),(.336,.316,.219,.038),(.617,.246,.156),
        (.733,.096,.093,.009,.064),(.796,.149,.121,.031,.076),(.896,.177,.127,.045,.109)],15)
    for j in range(3):b.band('Twine',.063,.008,.716+j*.017,.111,.014,14,5)
    label_plate(b,'EAST',0,-.174,.376,.362,.142,'LetterBlue','Cream')
@postal('Dispatch-Pouch','Mail','Leather shoulder bag with a rounded flap and a long strap.')
def pouch(b):
    b.box('Leather',0,0,.201,.557,.234,.38,-.042)
    b.box('RussetLeather',0,-.046,.324,.559,.194,.212,-.038)
    for x in (-.171,.171):
        b.box('Chocolate',x,-.147,.219,.066,.025,.227,.006)
        b.box('Brass',x,-.162,.234,.081,.026,.062,.009)
    b.pipe('Chocolate',[(-.248,0,.281),(-.286,.028,.435),(-.126,.081,.727),(.131,.102,.778),(.261,.04,.424),(.257,0,.274)],.026,8)
@postal('Outgoing-Bin','Mail','Angled timber letter bin with five outgoing envelopes.')
def outgoing(b):
    crate(b,.526,.311,.204,'PostCap','Walnut',False,2)
    for j in range(5):
        with b.at(.029*sin(j),.037*(j-2),.173,.012*j,rx=.057*(j-2)):
            envelope_face(b,0,0,0,.327,.229,'Linen' if j%2 else 'Oat','Walnut')
@postal('Letter-Trays','Desk','Three open letter trays with brass corner rods.')
def trays(b):
    for x in (-.176,.176):
        for y in (-.112,.112):b.rod('Brass',(x,y,0),(x,y,.351),.013,7)
    for j in range(3):
        z=.027+j*.131
        b.box('Polish',0,0,z,.403,.294,.034,.012)
        b.box('Oak',0,.124,z+.039,.391,.031,.078,.007)
        for x in (-.184,.184):b.box('Oak',x,0,z+.034,.031,.266,.071,.006)
@postal('Route-Map','Furniture','Freestanding schematic of the local mail run with colour-coded routes.')
def post_map(b):
    for u in (-.741,.741):
        b.box('Walnut',u,0,1.138,.071,.127,2.276,.011)
        b.box('Walnut',u,0,.046,.12,.544,.092,.011)
    frame_board(b,0,-.034,1.537,1.667,1.351,'Cedar','Linen')
    for k in range(4):
        b.box('Portland',0,-.077,1.161+.238*k,1.516,.015,.026)
        b.box('Portland',-.562+.379*k,-.078,1.498,.026,.017,1.091)
    for mat,pts in [('PostRed',[(-.562,1.161),(-.562,1.875),(.197,1.875),(.197,1.637),(.578,1.637)]),
                    ('InkBlue',[(-.709,1.397),(-.184,1.397),(-.184,1.162),(.579,1.162),(.579,1.88)])]:
        b.pipe(mat,[(u,-.087,z) for u,z in pts],.018,7)
        for u,z in pts:b.oval(mat,u,-.095,z,.039,.023,.039,9,4)
    letters(b,'ROUTES',0,-.078,2.034,.103,'Walnut')
@postal('Drop-Box','Street','Low rectangular post box on a folding iron stand.')
def drop_box(b):
    for s in (-1,1):
        u=.233*s
        b.beam('PostCap',(u,-.215,.024),(u,.19,.832),.066,.072)
        b.beam('PostCap',(u,.215,.024),(u,-.19,.832),.066,.072)
        b.box('PostCap',u,0,.031,.097,.542,.062,.006)
    b.box('PostRed',0,0,1.012,.666,.473,.741,-.034)
    b.box('RoyalMail',0,0,1.39,.719,.569,.133,-.023)
    b.box('Soot',0,-.244,1.229,.461,.049,.079,.014)
    envelope_face(b,0,-.236,1.011,.326,.198,'Linen','PostRed',False)
    b.box('Brass',0,-.249,.776,.117,.036,.076)
@postal('Porters-Dolly','Vehicle','Two-wheel sack truck with a loading toe and high oak handles.')
def dolly(b):
    b.box('Iron',0,-.164,.024,.723,.623,.048,.013)
    for x in (-.27,.27):
        b.box('Walnut',x,.065,.743,.074,.08,1.458,.012)
        b.rod('Leather',(x,.058,1.425),(x,.377,1.527),.034,7)
        with b.at(x*1.25,.215,.163,pi/2):trolley_wheel(b,0,0,0,.163,'Soot','Steel',7,.027)
        b.beam('Iron',(x,.077,.316),(x,.222,.163),.063,.079)
    b.rod('Iron',(-.378,.215,.163),(.378,.215,.163),.032,8)
    for i in range(4):b.box('Cedar',0,.041,.247+.31*i,.619,.064,.143,.007)
