"""Clockwater station and its short lakeside branch line."""
from joinery import *

@rail('Clockwater-Station','Building','Brick terminus with a four-faced clock tower, arched through hall and glazed ticket windows.',(12,6),((3.24,3,2.653,137),(6,3,2.862,153),(8.79,3,2.653,137)))
def station(b):
    w,d,h=12.,6.,4.056
    window=lambda x:win(x,1.468,.937,2.51,.513,2)
    front=[window(1.965),window(3.943),gap(6,1.72,2.661,.606),window(8.057),window(10.035)]
    back=[win(2.238,1.964,.992,2.639,.359,3),door(4.274,1.203,2.566,.355,True),
          gap(6,1.695,2.752,.482),win(8.241,1.577,.909,2.533,.419),door(10.076,1.351,2.556,.417,True)]
    sides1=[win(1.918,1.419,1.055,2.657,.338),win(4.082,1.419,1.055,2.657,.338)]
    shell(b,w,d,h,[front,sides1,back,[win(3,2.89,1.289,2.548,.603,4)]],('Mortar','brick','DeepFir','BathStone'),'terra')
    with b.section('Front'):
        for i in range(2):
            with b.at(w if i else 0,d if i else 0,0,i*pi):
                for x in (4.961,7.039):
                    b.box('BathStone',x,F-.063,1.985,.175,.167,3.71,.004)
                    b.box('Portland',x,F-.108,.382,.263,.261,.534,.015)
                    b.box('Cornice',x,F-.121,3.474,.238,.274,.201,.009)
                    lamp_on_wall(b,x,2.351,'DeepFir')
                for x in (.964,11.036):drain(b,x,h-.025,'CopperRoof')
                for x in (3.,9.):
                    glass_marquee(b,x,3.6,3.196,.109,.574,(x-1.448,x+1.448),'DeepFir')
                sash_sign(b,'CLOCKWATER' if not i else 'PLATFORM 1',6,3.172,3.622,'DeepFir','Linen','LeafGold',.324,.48)
        for i in range(2):
            with b.at(w if not i else 0,d if i else 0,0,-pi/2 if i else pi/2):
                sash_sign(b,'RAILWAY',3.,2.3,3.466,'DeepFir','Linen','LeafGold',.362)
    cap(b,w,d,h+.062,5.467,'CopperRoof','Beam',.152,2.907)
    with b.section('Roof'):
        # The tower starts behind the front cornice. Its lower shell seats into the main roof.
        skin=lambda x,y:5.467-1.349*max(abs(y-3)/2.848,max(0.,abs(x-6)-3.093)/2.755)
        x,y=6.,1.869
        flashing(b,x,y,2.218,2.227,skin,'Beam')
        b.box('BathStone',x,y,4.914,2.218,2.227,1.71,.027)
        b.box('DeepFir',x,y,5.733,2.427,2.442,.174,.018)
        b.box('Cornice',x,y,5.865,2.376,2.383,.104,.021)
        b.box('KilnBrick',x,y,6.634,2.128,2.128,1.485,.017)
        for u in (-1,1):
            for v in (-1,1):
                b.box('Cornice',x+.998*u,y+.998*v,6.581,.207,.207,1.497,.008)
        for k in range(4):
            with b.at(x,y,0,k*pi/2):
                for q in range(7):
                    b.box('Portland',0,-1.115,4.413+.169*q,1.756,.039,.012,.003)
                clock(b,0,-1.091,6.619,.559)
                b.box('DeepFir',0,-1.091,7.337,2.252,.187,.115,.006)
                for u in (-.845,-.515,.515,.845):
                    b.box('LeafGold',u,-1.11,7.239,.148,.114,.157,.005)
        pyramid(b,x,y,7.416,2.62,2.62,1.569,'CopperRoof','Patina',.236,1)
        for x1 in (2.11,9.96):
            flashing(b,x1,3.26,.644,.623,skin,'Beam')
            b.box('Brick',x1,3.26,5.276,.644,.623,1.313,.01)
            for q in range(4):
                b.box('RedBrick',x1,3.26,5.503+.117*q,.666,.625,.084,.003)
            b.box('BathStone',x1,3.26,5.979,.775,.711,.13,.01)
            for dx in (-.151,.151):
                b.turn('ClayTile',x1+dx,3.266,[(6.012,.137),(6.212,.104),(6.275,.129),(6.324,.127),
                    (6.324,.082),(6.041,.077)],12)
                b.turn('Hearth',x1+dx,3.266,[(6.037,.081),(6.132,.081)],11)

@floor_tile
@rail('Station-track-3x3','Ground','Sleeping ties and two rails run along local X. The rail heads are 0.166 m above paving.',(3,3))
def track(b):
    b.box('Bed',1.5,1.5,-.231,3.,3.,.228)
    b.box('Silt',1.5,1.5,-.073,2.998,2.998,.091)
    for j in range(5):
        x=.3+.6*j
        b.box('Walnut' if j%2 else 'Polish',x,1.5,.012,.225,2.599,.099,.009)
        for y in (.794,2.206):
            b.box('Iron',x,y,.069,.181,.23,.037,.012)
            for q in (-1,1):
                b.turn('Zinc',x,y+q*.096,[(.074,.026),(.095,.024)],6)
        for k in range(8):
            y=.127+k*.383
            b.box(('Silt','Mortar','Dust')[(j*9+k)%3],x+.19+.011*sin(j+k),y,-.026,.082+.025*sin(j),.127,.035,.016)
    for y in (.794,2.206):
        b.box('Iron',1.5,y,.087,3,.136,.034)
        b.box('Pitch',1.5,y,.117,2.997,.053,.093)
        b.box('Tin',1.5,y,.147,3,.087,.038,.002)

@rail('Rail-stop','Railway','Buffer beam for the end of a track. Set its root at rail height.')
def train_stop(b):
    for y in (-.706,.706):
        b.box('Iron',0,y,.068,1.087,.152,.136,.009)
        b.beam('Iron',(-.469,y,.123),(.391,y,.835),.112,.124,.006)
        b.box('Iron',.392,y,.457,.131,.171,.831,.005)
    b.box('Crimson',.402,0,.855,.181,2.306,.198,.009)
    for y in (-.706,.706):
        b.box('Bone',.503,y,.861,.031,.294,.159,.005)
        b.rod('Soot',(.5,y,.846),(.71,y,.846),.066)
        b.rod('CastIron',(.661,y,.846),(.722,y,.846),.125,14)

@rail('Lake-Railcar','Vehicle','Two-cab electric motorcar with passenger seats, working-height wheels and a removable clerestory roof.')
def railcar(b):
    with b.section('Wheelsets'):
        for sign in (-1,1):
            with b.at(2.308*sign,0,0):
                b.box('Iron',0,0,.501,2.016,1.385,.232,.065)
                for x in (-.632,.632):
                    b.rod('Iron',(x,-1.001,.287),(x,1.001,.287),.103,12)
                    for u in (-1,1):
                        with b.at(x,u*.706,.287,rx=-u*pi/2):
                            b.turn('Iron',0,0,[(-.064,.271),(-.055,.287),(.063,.287),(.077,.229)],24)
                            b.turn('Charcoal',0,0,[(.069,.193),(.096,.193)],18)
                            b.band('Steam',0,0,.069,.242,.012,24,4)
                            b.turn('Tarnish',0,0,[(.091,.084),(.128,.066)],10)
                for u in (-1,1):
                    b.box('Pitch',0,u*.922,.423,1.892,.136,.206,.035)
                    for x in (-.636,.636):
                        b.box('Zinc',x,u*.99,.332,.205,.161,.227,.033)
                    for x in (-.245,0,.245):
                        for j in range(3):b.band('Iron',x,u*.923,.526+.04*j,.082,.027,9,4)
        b.box('Pitch',0,0,.641,7.456,2.133,.177,.061)
        b.box('WoodCar',0,0,.769,7.385,2.234,.139,.063)
        for side in (-1,1):
            for x in (-3.13,3.13):
                b.box('Soot',x,side*1.036,.443,.984,.413,.091,.019)
                for p in (-.328,.328):b.box('Iron',x+p,side*.992,.54,.059,.101,.214)
    with b.section('Cabin'):
        for sign in (-1,1):
            with b.at(az=0 if sign<0 else pi):
                b.box('Crimson',0,-1.061,1.175,5.372,.103,.795,.013)
                b.box('Cream',0,-1.086,1.557,5.386,.104,.158,.009)
                b.box('Claret',0,-1.092,.853,5.38,.11,.182,.006)
                b.box('Brass',0,-1.149,.946,5.375,.013,.026)
                for x in (-2.442,-1.679,1.679,2.442):
                    b.box('Claret',x,-1.116,1.181,.402,.038,.315,.026)
                    b.box('Crimson',x,-1.139,1.181,.351,.024,.272,.013)
                label_plate(b,'LAKESHORE',0,-1.121,1.216,2.148,.387,'Claret','Linen')
                for x in (-3.136,3.136):
                    b.box('Crimson',x,-1.011,1.082,.894,.082,.578,.006)
                    b.box('Cream',x,-1.014,1.382,.884,.108,.069,.005)
                    for v in (-1,1):
                        b.box('Cream',x+v*.42,-1.041,1.858,.064,.111,2.147)
                    b.box('Cream',x,-1.053,2.768,.914,.117,.259)
                    b.box('RedClay',x,-1.101,1.866,.048,.072,1.841)
                    b.box('Cream',x,-1.095,1.653,.855,.048,.051)
                    b.rod('Brass',(x-.076,-1.132,1.307),(x-.076,-1.132,1.636),.024)
                    b.box('Pane',x,-1.004,2.024,.804,.042,1.249)
                for i in range(7):
                    b.box('Cream',.885*(i-3),-1.066,2.151,.087,.133,1.194,.004)
                for i in range(6):
                    x=(i-2.5)*.885
                    b.box('Pane',x,-1.061,2.156,.865,.04,1.114)
                    b.box('Cream',x,-1.066,2.487,.886,.083,.058)
                b.box('Cream',0,-1.065,2.805,7.223,.128,.238,.016)
                b.box('Crimson',0,-1.113,2.919,7.371,.121,.098,.007)
                with b.at(3.613,0,0,pi/2):
                    b.box('Crimson',0,0,1.156,2.204,.134,.804,.023)
                    b.box('Cream',0,0,1.574,2.256,.136,.132,.007)
                    b.box('Claret',0,-.026,.837,2.263,.173,.133,.012)
                    b.box('Cream',0,0,2.814,2.236,.162,.278,.018)
                    for x in (-1.041,-.382,.382,1.041):
                        b.box('Cream',x,.021,2.182,.076,.174,1.231,.008)
                    b.box('Pane',0,0,2.142,2.119,.042,1.089)
                    label_plate(b,'01  PIER',0,-.089,2.799,1.338,.268)
                    b.rod('Iron',(0,-.054,1.253),(0,-.263,1.253),.161,17)
                    b.rod('Lamp',(0,-.261,1.253),(0,-.288,1.253),.122,17)
                    for x in (-.764,.764):
                        b.rod('CastIron',(x,0,.662),(x,-.339,.662),.069,8)
                        b.rod('Pitch',(x,-.305,.662),(x,-.388,.662),.143,14)
                        b.rod('LampRed',(x,-.052,1.247),(x,-.095,1.247),.067)
    with b.section('Seats'):
        for y in (-.791,.791):
            b.box('Walnut',0,y,1.064,4.947,.428,.452,.017)
            b.box('PineGreen',0,y,1.31,5.082,.484,.11,-.022)
            for j in range(6):
                b.box('DeepFir',(j-2.5)*.825,1.2*y,1.613,.801,.114,.512,-.031)
        for s in (-1,1):
            b.box('Beam',s*3.341,0,1.182,.421,.818,.689,.19)
            b.turn('Brass',s*3.342,0,[(1.498,.139),(1.564,.146)],12)
    with b.section('Roof'):
        b.box('Cream',0,0,2.999,7.573,2.363,.122,-.033)
        b.box('Zinc',0,0,3.082,7.499,2.238,.147,-.029)
        b.box('CloudBlue',0,0,3.174,5.731,1.436,.245,.162)
        b.box('Pitch',0,0,3.287,5.897,1.627,.119,-.018)
        for i in range(11):
            b.box('CoalBlack',(i-5)*.475,0,3.169,.123,1.517,.176)
        for x in (-2.059,2.059):
            b.rod('Iron',(x,-.558,3.34),(x,.558,3.34),.073,10)
            for s in (-1,1):
                b.rod('Iron',(x,s*.389,3.341),(x*.345,s*.337,3.683),.035,8)
        b.rod('Iron',(-.716,0,3.683),(.716,0,3.683),.05,7)
        for x in (-.71,.71):
            b.rod('Iron',(x,-.479,3.683),(x,.479,3.683),.04,8)
        brass_bell(b,3.269,0,3.143,.163,False)
PALETTE.update(WoodCar='945737',CoalBlack='313D45')

@rail('Platform-Canopy','Structure','Freestanding 3 m glazed awning. Join copies along X to cover an outdoor platform.',(3,3))
def canopy(b):
    for x in (.118,2.882):
        b.box('Portland',x,1.5,.151,.208,.374,.302,.021)
        b.turn('DeepFir',x,1.5,[(.266,.103),(.517,.102),(.58,.069),(2.263,.071),(2.316,.095),(2.488,.097)],9)
        b.band('Brass',x,1.5,.531,.092,.017,10)
        for s in (-1,1):
            b.beam('DeepFir',(x,1.5,1.853),(x,1.5+s*.999,2.695),.061,.078)
            b.beam('Beam',(x,1.5,2.452),(x,1.5+s*1.398,2.781),.064,.101)
        b.rod('DeepFir',(x,.131,2.79),(x,2.869,2.79),.021,8)
    for y in (.121,2.879):b.box('Beam',1.5,y,2.786,3.,.103,.112)
    b.box('Beam',1.5,1.5,2.48,3.,.17,.133)
    for i in range(7):
        x=.014+i*(2.972/6)
        for s in (-1,1):
            b.beam('Patina',(x,1.5,2.461),(x,1.5+s*1.38,2.812),.027,.048)
            if i<6:panel(b,'Pane',x+.248,.495,1.5,1.5+s*1.38,2.48,2.828,.039)
    with b.section('Lights'):hanging(b,1.5,1.5,2.496,.325)

@rail('Ticket-Office','Furniture','Freestanding ticket booth with a central service grille and a staff entrance at the back.')
def ticket_office(b):
    for x in (-1.393,1.393):
        b.box('DeepFir',x,0,.486,.093,1.399,.972,.014)
        b.box('Clinker',x,0,1.004,.148,1.483,.071,.009)
        b.box('Pane',x,0,1.664,.045,1.316,1.299)
        for y in (-.644,0,.644):
            b.box('DeepFir',x,y,1.655,.078,.066,1.356,.006)
        b.box('DeepFir',x,0,2.238,.099,1.399,.104,.011)
    b.box('DeepFir',0,-.65,.487,2.846,.123,.974,.008)
    for i in range(4):
        x=(i-1.5)*.674
        b.box('Beam',x,-.717,.474,.606,.059,.766,-.011)
        b.box('DeepFir',x,-.75,.474,.522,.041,.672,.012)
    b.box('Polish',0,-.647,.975,3.004,.491,.121,-.012)
    b.box('Brass',0,-.876,.944,2.991,.054,.023,.002)
    for x in (-1.344,-.429,.429,1.344):
        b.box('DeepFir',x,-.626,1.672,.068,.089,1.344,.008)
    for x in (-.883,.883):
        b.box('Pane',x,-.637,1.684,.91,.035,1.31)
        b.box('DeepFir',x,-.64,1.884,.899,.065,.061)
    b.box('DeepFir',0,-.656,2.252,2.85,.096,.135,.007)
    for x in even(-.377,.377,9):
        b.rod('Brass',(x,-.659,1.211),(x,-.659,2.223),.011,7)
    b.box('Brass',0,-.657,1.213,.863,.048,.038,.003)
    b.box('DeepFir',0,0,2.354,2.975,1.537,.117,.018)
    placard(b,'TICKETS',0,-.759,2.314,1.676,.297,'DeepFir','PaperCream','Brass')

@rail('Waiting-Bench','Furniture','Slatted waiting-room bench for three passengers.')
def waiting_bench(b):bench_seat(b,2.119,'Clinker','DeepFir')
@rail('Departure-Board','Street','Two-sided freestanding board with route numbers and departure times.')
def departures(b):
    for x in (-.888,.888):
        b.box('Iron',x,0,.067,.186,.649,.134,.023)
        b.turn('DeepFir',x,0,[(.102,.074),(.299,.072),(.432,.039),(2.276,.052),(2.372,.071)])
        b.oval('Brass',x,0,2.368,.074,.074,.074)
    b.box('Beam',0,0,1.556,1.782,.16,1.46,.022)
    for a in (0,pi):
        with b.at(az=a):
            label_plate(b,'DEPARTURES',0,-.086,2.103,1.663,.25,'DeepFir','Linen')
            for i,(town,hour) in enumerate([('PIER','07.16'),('MILL','08.14'),('HILL','09.44'),('LAKE','12.05'),('PLAZA','13.12')]):
                z=1.812-.199*i
                label_plate(b,town,-.349,-.085,z,.868,.184,'Chalk','Gypsum',.526)
                label_plate(b,hour,.429,-.086,z,.664,.184,'Chalk','Gold',.526)
                b.rod('Brass',(-.738,-.081,z),(-.738,-.11,z),.024,7)

@rail('Signal-Hut','Building','Timber signal cabin with a clear operating window, rear entry and a zinc roof.',(3,3),((1.51,1.5,1.913,51),))
def cabin(b):
    openings=[[win(1.5,1.252,.97,2.171,0,3)],[win(1.5,1.197,1.043,2.175)],[door(1.5,1.098,2.359)],[win(1.5,1.23,1.1,2.175)]]
    shell(b,3,3,2.763,openings,('Crimson','board','Cream','Gypsum'),'wood',False)
    with b.at(3,0,0,pi/2):gable(b,3,3,2.834,.733,'Claret','PineGreen','CopperRoof',True)
    sash_sign(b,'SIGNAL',1.5,1.455,2.432,'Claret','Cream','Gold',.384,.267)
    with b.section('Console'):
        b.box('InkBlue',1.5,.987,.523,1.377,.421,.792,.021)
        b.box('Pitch',1.5,.984,.921,1.41,.462,.094,.014)
        for j in range(6):
            x=1.012+.195*j
            y=1.013+(.104 if j%2 else -.104)
            b.rod('Brass',(x,1,.939),(x,y,1.282),.017,7)
            b.oval('Crimson' if j%2 else 'Cream',x,y,1.282,.04,.041,.044)

@rail('Platform-Name','Street','Enamel station board on a pair of cast columns.')
def board_name(b):
    for x in (-1.064,1.064):
        b.box('Portland',x,0,.097,.237,.327,.194,.011)
        b.turn('DeepFir',x,0,[(.18,.084),(.429,.083),(.455,.047),(1.787,.059),(1.905,.08)],9)
        b.oval('Gold',x,0,1.909,.073,.073,.073)
    for a in (0,pi):
        with b.at(az=a):placard(b,'CLOCKWATER',0,-.044,1.607,2.288,.452,'DeepFir','Bone','Brass')

@rail('Platform-Signal','Railway','Historic signal head on a striped mast with a small access ladder.')
def signal(b):
    b.box('CastIron',0,0,.15,.482,.468,.301,.058)
    for i in range(6):
        b.turn('Cream' if i%2 else 'Crimson',0,0,[(.261+.465*i,.079),(.737+.465*i,.079)],12)
    b.box('CoalBlack',0,0,3.048,.432,.252,.959,.06)
    for z,c in [(2.821,'GlassGreen'),(3.274,'LampRed')]:
        b.rod('Brass',(0,-.111,z),(0,-.206,z),.146,18)
        b.oval(c,0,-.203,z,.122,.059,.122,16,9)
        arch(b,'Iron',0,z,.187,.181,.024,-.379,.282)
    for x in (-.16,.16):
        b.rod('Iron',(x,.226,.184),(x,.155,2.941),.015,7)
        b.rod('Iron',(x,.155,2.88),(x,0,2.88),.021)
    for i in range(11):
        b.rod('Zinc',(-.162,.22-i*.006, .399+i*.225),(.162,.22-i*.006,.399+i*.225),.012)

@rail('Station-Trolley','Vehicle','Hand-drawn luggage cart with deck boards, side rails and a long handle.')
def trolley(b):
    for i in range(6):
        b.box(('Cedar','Clinker','Oak')[i%3],0,(i-2.5)*.129,.54,1.624,.124,.073,.006)
    for x in (-.551,.55):
        b.box('DeepFir',x,0,.437,.113,.839,.165,.004)
        b.rod('CastIron',(x,-.522,.251),(x,.522,.251),.049)
        for y in (-.427,.427):
            hand_wheel(b,x,y,.262,.226,'CastIron',9,.036)
            b.rod('Brass',(x,y,.26),(x,y*1.16,.26),.088)
    for sign in (-1,1):
        for x in (-.76,.76):b.box('PineGreen',x,sign*.35,.763,.06,.064,.493,.009)
        b.box('Cedar',0,sign*.35,.925,1.562,.055,.113,.004)
        b.rod('DeepFir',(.765,sign*.35,.578),(1.038,sign*.306,1.268),.027)
    b.rod('Polish',(1.038,-.343,1.268),(1.038,.343,1.268),.037,11)
@rail('Tag-Suitcase','Luggage','Oxblood travel case with a hotel sticker and leather handle.')
def case(b):small_case(b,.65,.245,.427,'Claret','RussetLeather',.096)
@rail('Steamer-Trunk','Luggage','Large trunk with oak battens, strap hinges and a pair of handles.')
def trunk(b):
    b.box('DeepFir',0,0,.307,1.062,.553,.614,-.046)
    for x in (-.466,-.271,.271,.466):
        b.box('Cedar',x,0,.303,.058,.578,.635,-.014)
    for s in (-1,1):
        b.box('Oak',0,0,.294+.243*s,1.091,.579,.063,.013)
        b.box('Brass',s*.531,0,.26,.054,.211,.127,.017)
        b.rod('Leather',(s*.562,-.124,.253),(s*.562,.124,.253),.029)
        b.box('Brass',s*.27,-.294,.419,.089,.039,.142,.008)
    b.box('Brass',0,-.284,.44,.147,.042,.098,-.01)
    b.box('Ink',0,-.309,.464,.016,.011,.037)
@rail('Platform-Rack','Furniture','Open two-storey rack with a shelf for hats and a rail below.')
def railway_rack(b):
    for x in (-.789,.789):
        for y in (-.239,.239):
            b.turn('DeepFir',x,y,[(0,.067),(.08,.067),(.131,.033),(1.986,.038),(2.053,.05)],10)
            b.oval('Brass',x,y,2.052,.054,.054,.056)
        for z in (.256,1.796):b.box('PineGreen',x,0,z,.077,.536,.109,.009)
    for z in (.289,1.821):
        for i in range(5):b.box('Oak',0,(i-2)*.109,z,1.652,.099,.067,-.006)
    b.rod('Brass',(-.789,.232,1.56),(.789,.232,1.56),.022,10)
    for x in even(-.593,.593,6):b.pipe('Brass',[(x,.236,1.583),(x,.127,1.426),(x,.061,1.463),(x,.055,1.526)],.015,7)
