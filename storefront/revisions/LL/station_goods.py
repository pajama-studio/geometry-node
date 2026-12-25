"""Railway parcel service and platform equipment."""
from railway import *
@rail('Luggage-Scale','Equipment','Raised weighing platform with a dial at eye level.')
def weighing(b):
    b.box('Iron',0,0,.088,.952,.882,.176,-.031)
    b.box('PineGreen',0,0,.168,.972,.916,.081,-.013)
    for j in range(6):b.box('Cedar',0,-.327+j*.119,.229,.844,.115,.051,.006)
    b.box('PineGreen',0,.372,.839,.146,.14,1.43,.011)
    round_dial(b,0,.294,1.548,.297,'Linen','Iron',.881)
    b.box('Brass',0,.282,1.238,.237,.216,.058,.012)
@rail('Point-Levers','Railway','Mechanical relay frame with four colour-coded handles for the signal box.')
def levers(b):
    b.box('Iron',0,0,.141,1.213,.545,.282,.022)
    for i in range(4):
        x=(i-1.5)*.27
        b.box('Zinc',x,0,.27,.229,.457,.076,.014)
        b.box('Soot',x,0,.301,.097,.416,.027,.014)
        with b.at(x,0,.261,rx=.357-.656*(i%3==1)):
            c=('Crimson','Brass','PostRed','DeepFir')[i]
            b.rod(c,(0,0,0),(0,0,.824),.038,9)
            b.turn('Iron',0,0,[(.781,.045),(.971,.043),(.999,.058),(1.019,.057)],10)
            b.box('Whitewash',0,0,.528,.114,.093,.122,.013)
            letters(b,str(i+1),0,-.046,.53,.073,'Ink')
@rail('Platform-Clock','Street','A pair of faces on a freestanding station clock, visible from both tracks.')
def st_clock(b):
    pole(b,2.492,'DeepFir',.092)
    for i in range(2):
        with b.at(az=i*pi):clock(b,0,-.023,2.753,.374)
    spire(b,0,0,3.12)
@rail('Booking-Phone','Equipment','Bell telephone on a timber stand with a curved receiver and braided cord.')
def phone(b):
    b.box('Walnut',0,0,.456,.46,.372,.912,-.024)
    b.box('PineGreen',0,0,.948,.609,.536,.095,-.016)
    b.box('Polish',0,.109,1.278,.484,.178,.592,-.021)
    for s in (-1,1):
        b.rod('Iron',(s*.124,.087,1.438),(s*.124,-.018,1.438),.083,10)
        b.oval('Iron',s*.194,-.096,1.271,.063,.067,.103)
        b.box('Brass',s*.142,.016,1.223,.037,.281,.058,.01)
    b.rod('Iron',(-.193,-.095,1.321),(.193,-.095,1.321),.029,9)
    b.pipe('Soot',[(.212,-.118,1.214),(.281,-.177,1.073),(.313,-.186,.762),(.282,-.124,.696),(.218,-.096,.746)],.011,7)
    b.turn('Iron',0,-.115,[(.987,.113),(1.078,.098)],14)
    for u,v in ring(9):b.turn('Bone',u*.071,-.115+v*.071,[(1.066,.013),(1.089,.013)],7)
@rail('Signal-Lantern','Equipment','Oil lantern with an arch handle and a red filter.')
def rail_light(b):
    b.turn('DeepFir',0,0,[(0,.107),(.069,.114),(.091,.083)],12)
    b.turn('LampRed',0,0,[(.079,.073),(.133,.1),(.251,.08)],12)
    b.turn('Iron',0,0,[(.234,.137),(.276,.119),(.323,.053),(.343,.054)],12)
    for i,j in ring(4):b.rod('Brass',(i*.089,j*.089,.05),(i*.109,j*.109,.262),.009)
    arch(b,'Iron',0,.26,.158,.214,.016,-.008,.016,12)
    b.rod('Iron',(-.155,0,.262),(.155,0,.262),.014)
@rail('Crossing-Gate','Railway','Striped 3 m crossing barrier with a hand crank and counterweight.',(3,3))
def gate(b):
    for x in (.704,2.752):
        b.box('Linen',x,1.484,.532,.151,.147,1.064,.019)
        b.box('Iron',x,1.484,.251,.236,.228,.502,.019)
        b.box('Crimson',x,1.484,.806,.154,.153,.161,.019)
    b.box('Steel',.704,1.501,1.098,.317,.239,.282,.024)
    b.box('Linen',1.5,1.603,1.133,2.891,.134,.149,.008)
    for j in range(6):b.box('PostRed',.401+j*.441,1.603,1.133,.222,.147,.158,.009)
    b.box('Iron',.272,1.607,1.112,.391,.288,.314,.021)
    hand_wheel(b,.702,1.346,1.138,.195,'Zinc',6,.026)
    b.rod('Brass',(.702,1.287,1.138),(.702,1.499,1.138),.049)
    b.rod('Crimson',(2.068,1.51,1.159),(2.068,1.687,1.159),.209,14)
    b.box('Whitewash',2.068,1.501,1.156,.323,.025,.072,.004)
@rail('Baggage-Cage','Luggage','Steel parcel cage with an open end, castors and a boarded base.')
def luggage_cage(b):
    for x in (-.546,.546):
        for y in (-.32,.32):
            trolley_wheel(b,x,y,.105,.105,'Iron','Steel',4,.024)
            b.box('Iron',x,y,.176,.064,.065,.174,.013)
            b.box('Beam',x,y,.977,.041,.042,1.468,.005)
        for k in range(5):b.rod('Iron',(x,.111*(k-2),.232),(x,.111*(k-2),1.693),.012,6)
        b.box('Beam',x,0,1.688,.064,.687,.056,.004)
    for i in range(10):b.rod('Iron',((i-4.5)*.097,.323,.238),((i-4.5)*.097,.323,1.705),.012,7)
    b.box('Beam',0,.32,1.688,1.102,.056,.056,.006)
    b.box('Cedar',0,0,.259,1.183,.769,.084,.019)
@rail('Water-Column','Railway','Tall water crane with a quarter-circle swan neck and flexible hose.')
def st_water(b):
    b.turn('Iron',0,0,[(0,.302),(.091,.296),(.152,.213),(.67,.207),(.722,.155),(3.02,.157),(3.11,.204),(3.212,.197)],12)
    b.pipe('DeepFir',[(0,0,3.112),(0,0,3.367),(.144,0,3.565),(.302,0,3.653),(1.281,0,3.653),(1.419,0,3.54),(1.421,0,3.38)],.127,11)
    b.pipe('Soot',[(1.42,0,3.416),(1.439,.024,3.183),(1.56,.052,2.609)],.108,9)
    hand_wheel(b,0,-.257,1.282,.264,'Crimson',7,.034)
    b.rod('Iron',(0,.025,1.282),(0,-.31,1.282),.053)
    for z in (.632,2.982,3.2):b.band('Brass',0,0,z,.167 if z==2.982 else .198,.021,12)
@rail('Umbrella-Pot','Furniture','Glazed stand with three rolled umbrellas and curved wooden handles.')
def umbrella(b):
    b.turn('Peacock',0,0,[(0,.174),(.048,.187),(.119,.143),(.491,.181),(.536,.193)],14)
    b.band('Gold',0,0,.506,.194,.018,14)
    b.turn('Shadow',0,0,[(.532,.151),(.544,.152)],14)
    for i,(u,v) in enumerate(ring(3)):
        with b.at(.093*u,.093*v,.516,i*TAU/3,ry=.169):
            b.turn(('Claret','Maize','GardenBlue')[i],0,0,[(-.047,.042),(.072,.049),(.356,.084),(.414,.087)],9)
            b.band('Twine',0,0,.281,.076,.014,10)
            b.rod('Oak',(0,0,.372),(0,0,.583),.019)
            arch(b,'Oak',.06,.572,.081,.088,.033,-.015,.036,11)
@rail('Queue-Cord','Furniture','A weighted pair of stanchions joined with a hanging braided cord.')
def queue(b):
    for x in (-.746,.746):
        with b.at(x,0,0):pole(b,1.034,'Brass',.052)
    b.pipe('Claret',[(.746*i/5,0,.709+.243*(i/5)**2) for i in range(-5,6)],.028,8)

@rail('Ticket-Dispenser','Equipment','Countertop ticket roll with tear rail, turned crank and brass casing.')
def dispenser(b):
    b.box('Polish',0,0,.024,.311,.301,.048,-.007)
    for u in (-.114,.114):
        b.profile('DeepFir',[(u-.025,.029),(u+.026,.029),(u+.026,.211),(u,.23),(u-.025,.21)],-.069,.105)
    b.rod('Oat',(-.103,.023,.169),(.106,.023,.169),.107,16)
    b.rod('Brass',(-.154,.023,.169),(.166,.023,.169),.031,10)
    b.box('Brass',.161,.022,.123,.021,.027,.101)
    b.rod('Walnut',(.145,.022,.084),(.209,.022,.084),.021,8)
    panel(b,'Linen',0,.149,-.158,-.069,.063,.161,.009)
    b.box('Iron',0,-.149,.068,.271,.026,.039,.007)
@rail('Date-Stamp','Desk','A hand stamp, brass date band and square stamping foot.')
def stamper(b):
    b.box('Ink',0,0,.014,.122,.086,.028,-.005)
    b.box('Cedar',0,0,.049,.131,.094,.047,.007)
    b.turn('Walnut',0,0,[(.068,.044),(.088,.034),(.143,.019),(.189,.049),(.224,.037),(.231,.012)],11)
    b.band('Brass',0,0,.11,.027,.007,11)
@rail('Return-Tickets','Desk','Stack of return tickets with a coloured stub and punched corner.')
def tk(b):stack_letters(b,0,0,0,.197,.116,.049,5)
@rail('Conductors-Cap','Luggage','Railway cap with brass piping, a peaked visor and enamel badge.')
def uniform_cap(b):
    from townspeople import cap_hat
    cap_hat(b,0,'Pilot','LeafGold','PostRed')
@rail('Round-Hatbox','Luggage','Travel hat box wrapped in a vertical belt and a leather strap.')
def hatbox(b):
    b.turn('Briar',0,0,[(0,.219),(.027,.226),(.266,.224),(.277,.244),(.32,.244)],20)
    for z in (.036,.263,.311):b.band('TailorGold',0,0,z,.229 if z<.311 else .244,.012,20)
    b.box('Leather',0,-.219,.147,.063,.021,.251,.009)
    b.box('Brass',0,-.232,.18,.081,.024,.071,-.007)
    handles(b,.263,.319,.073)
@rail('Travel-Flask','Luggage','A vacuum flask with a ribbed brass stopper and enamel case.')
def flask(b):
    b.turn('GardenBlue',0,0,[(0,.064),(.021,.069),(.276,.068),(.309,.052)],14)
    b.turn('Brass',0,0,[(.301,.069),(.384,.068),(.395,.05)],14)
    for z in (.02,.281,.334,.354):b.band('Iron',0,0,z,.069,.005,14)
@rail('Morning-Paper','Desk','Folded broadsheet with headlines, columns and a small illustration.')
def newspaper(b):
    b.box('Linen',0,0,.021,.391,.291,.042,-.009)
    b.rod('Oat',(-.177,.139,.021),(.182,.139,.021),.022,8)
    with b.at(0,.003,.042,rx=-pi/2):
        letters(b,'THE LAKE',0,0,.079,.047,'Ink')
        for i in range(3):
            for j in range(6):
                if i==1 and j>1:continue
                b.box('InkBlue',.119*(i-1),-.001,.031-j*.026,.097 if j%3 else .082,.005,.007)
        b.box('Dust',0,0,-.071,.096,.007,.092)
        b.oval('Daisy',.012,-.005,-.056,.021,.005,.019)
@rail('Travel-Satchel','Luggage','Canvas carryall with a pair of front pockets and a loop handle.')
def satchel(b):
    body(b,'Wool',[(0,.227,.134),(.021,.253,.149),(.202,.276,.151),(.28,.24,.137),(.314,.189,.096)],16)
    for s in (-1,1):
        b.box('Leather',s*.096,-.129,.116,.17,.093,.146,-.014)
        b.box('Clinker',s*.096,-.151,.18,.171,.079,.051,-.011)
        b.box('Brass',s*.096,-.19,.154,.04,.014,.041)
    handles(b,.22,.306,.095)
@rail('Field-Glasses','Luggage','Pair of folding brass field glasses with teal lenses.')
def optics(b):
    for x in (-.071,.071):
        with b.at(x,.029,.068,rx=pi/2):
            b.turn('Soot',0,0,[(-.133,.038),(-.094,.036),(-.059,.051),(.108,.07),(.167,.069)],12)
            b.band('Brass',0,0,.159,.069,.008,12)
            b.turn('Lens',0,0,[(.161,.059),(.177,.059)],13)
    b.rod('Brass',(-.072,0,.067),(.072,0,.067),.029,8)
@rail('Relay-Cabinet','Railway','Vented signal equipment cabinet with a service panel on a stone base.')
def st_cabinet(b):
    b.box('Stone',0,0,.115,.916,.603,.23,-.013)
    b.box('Seal',0,0,.812,.809,.494,1.174,.02)
    b.box('Zinc',0,0,1.418,.93,.567,.114,.017)
    b.box('Zinc',0,-.246,.813,.744,.046,1.046,.009)
    for j in range(6):b.box('Pitch',0,-.289,1.206-j*.071,.616,.061,.043,.006)
    b.rod('Brass',(.229,-.305,.554),(.229,-.306,.78),.03)
    for z in (.556,.77):b.box('Brass',.229,-.286,z,.042,.081,.036)
    b.box('Linen',-.124,-.263,.674,.222,.031,.164)
    letters(b,'04',-.123,-.282,.672,.088,'Pitch')
@rail('Ticket-Drawers','Furniture','Freestanding oak ticket files with thirty labeled drawers and shallow writing ledge.')
def st_card(b):
    locker(b,1.164,.42,.907,'Polish','Walnut',2,1)
    b.box('Cedar',0,-.06,.932,1.277,.552,.083,-.006)
    with b.at(0,.055,.942):locker(b,1.157,.304,.976,'Cedar','Walnut',5,6)
    for j in range(6):
        for i in range(5):b.box('Brass',.1962*(i-2),-.125,1.172+j*.1238,.089,.011,.027)
@rail('Rail-Crossing','Street','Crossbuck with a warning board and a reflective post.')
def crossbuck(b):
    b.box('Portland',0,0,.188,.327,.366,.376,.018)
    for i in range(5):b.box('Crimson' if i%2 else 'Bone',0,0,.353+.419*i,.096+.003*(i%2),.101+.003*(i%2),.427,.009)
    for i in (1,-1):
        with b.at(0,-.051+.039*i,2.034,0,0,i*.523):
            b.box('Linen',0,0,0,1.492,.082,.167,.017)
            for s in (-1,1):b.box('PostRed',.611*s,0,0,.235,.091,.17,.005)
    label_plate(b,'STOP',0,-.058,1.329,.652,.278,'Crimson','Linen')
@rail('Pump-Trolley','Vehicle','A hand-powered trolley on four flanged wheels. Centre it over track at Z 0.166 m.')
def pump_cart(b):
    for x in (-.65,.65):
        b.box('MillWood',x,0,.404,.134,1.206,.202,.013)
        b.rod('Pitch',(x,-.847,.268),(x,.847,.268),.067)
        for y in (-.706,.706):
            hand_wheel(b,x,y,.268,.224,'Iron',9,.044)
            b.rod('Brass',(x,y*.916,.268),(x,y*1.139,.268),.093,9)
    for y in (-.494,.494):b.box('MillWood',0,y,.461,1.892,.113,.101,.006)
    for j in range(8):b.box('Oak' if j%2 else 'Cedar',(j-3.5)*.242,0,.571,.236,1.629,.148,.016)
    for y in (-.119,.119):
        for s in (-1,1):b.beam('Crimson',(.529*s,y,.604),(0,y,1.394),.11,.099)
    b.rod('Pitch',(0,-.257,1.37),(0,.257,1.37),.072)
    b.beam('Crimson',(-.739,0,1.136),(.739,0,1.604),.097,.106)
    for s in (-1,1):b.rod('Walnut',(s*.738,-.429,1.37+s*.234),(s*.738,.429,1.37+s*.234),.054,9)
