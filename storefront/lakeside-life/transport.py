"""Four road vehicles for the nine neighbourhoods. Local travel is in the negative X direction."""
from joinery import *
PALETTE.update(BusYellow='D78C2B',CoachCream='EBD399',BusLower='A94328',Radiator='54443D',Bumper='919996',
    Gilt='AF7840',Headlamp='FCEAB3',BusSeat='346058',Roadster='685525',RoadGreen='39604B',WheelRed='B95330',
    TouringSeat='924932',AutoBlack='273033',CarBlue='306474',CarMint='6D9993',IceBlue='8CCACE',IceStripe='DB6A57',Vanilla='F9D98D')
def car_wheels(b,length,half,r,t,front,rear,color):
    z=r
    with b.section('Chassis'):
        b.box('AutoBlack',0,0,z+.187,length,2*half-.343,.203,.054)
        for x in (front,rear):
            b.rod('Iron',(x,-half-t*.933,z),(x,half+t*.933,z),.091,10)
            for s in (-1,1):
                with b.at(x,s*half,z,rx=pi/2):
                    b.turn('Soot',0,0,[(-t,r*.823),(-.804*t,r),(t*.804,r),(t,r*.823)],24)
                    b.turn('Ruffle',0,0,[(-1.022*t,r*.748),(1.022*t,r*.748)],22)
                    b.turn(color,0,0,[(-1.086*t,r*.612),(1.086*t,r*.612)],19)
                    b.turn('AutoBlack',0,0,[(-1.126*t,r*.39),(1.126*t,r*.39)],16)
                    b.turn('Bumper',0,0,[(-1.194*t,r*.251),(1.194*t,r*.251)],14)
                    for u,v in ring(7):
                        b.rod('Brass',(u*.472*r,v*.472*r,-t*1.141),(u*.472*r,v*.472*r,t*1.141),.018,6)
                arch(b,'AutoBlack',x,z,r+.104,r+.108,.054,half-t*1.592 if s>0 else -half-t*1.283,2.875*t,24)
        for x in (-length/2-.061,length/2+.061):
            b.box('Bumper',x,0,z+.197,.134,half*2+.154,.141,.038)
            for s in (-1,1):b.box('Steel',x*.967,s*.501,z+.209,.197,.116,.204,.015)
        for s in (-1,1):
            b.box('AutoBlack',(front+rear)*.5,s*half,.161+r*.616,rear-front-r*2-.021,t*2.217,.072,.012)
            for x in (front+r+.054,rear-r-.051):
                b.box('Iron',x,s*(half-.067),.287+r*.616,.084,.127,.251,.013)
def lamps(b,x,y,z,c='Headlamp',r=.139):
    for s in (-1,1):
        b.rod('AutoBlack',(x,s*y,z),(x-.116,s*y,z),r,12)
        b.rod('Gilt',(x-.059,s*y,z),(x-.147,s*y,z),r*.939,13)
        b.rod(c,(x-.131,s*y,z),(x-.157,s*y,z),r*.753,13)
def grill(b,x,z,w,h,n=12):
    b.box('Radiator',x,0,z,.086,w,h,-.022)
    b.box('AutoBlack',x-.039,0,z,.059,w*.893,h*.86,.018)
    for i in range(n):
        b.box('Bumper',x-.068,.826*w*(i+.5-n/2)/n,z,.024,.021,h*.8,.005)
def steering(b,x,y,z):
    b.rod('CastIron',(x-.354,y,z-.457),(x,y,z),.023)
    with b.at(x,y,z,pi/2,rx=-.58):hand_wheel(b,0,0,0,.178,'NightWood',3,.017)
def numberplate(b,x,z,text,back=False):
    with b.at(x,0,z,pi/2 if back else -pi/2):
        label_plate(b,text,0,0,0,.53,.135,'AutoBlack','Cream',.61)
@common('Scenic-Omnibus','Vehicle','Five rows of passenger seats, front boarding door, luggage rail and separate roof. Travel along negative X.')
def bus(b):
    car_wheels(b,5.945,.938,.444,.131,-1.956,1.881,'BusLower')
    with b.section('Coachwork'):
        b.box('BusLower',0,0,.964,5.764,1.563,.606,.101)
        b.box('NightWood',0,0,1.258,5.783,1.86,.089,.072)
        for x in (-2.783,2.783):
            b.box('BusYellow',x,0,1.116,.234,1.936,.871,.069)
            b.box('BusYellow',x,0,2.558,.228,1.954,.384,.064)
            for y in (-.86,0,.86):
                b.box('CoachCream',x,y,2.024,.093,.099,1.078,.015)
            b.box('Pane',x,0,1.999,.029,1.751,.89)
        for s in (-1,1):
            v=.917*s
            b.box('CoachCream',0,v,2.511,5.689,.109,.236,.026)
            for i in range(6):
                x=(i-2.5)*.9
                if s==-1 and i==0:continue
                b.box('BusYellow',x,v,1.122,.917,.121,.874,.021)
                b.box('BusLower',x,v*1.064,1.274,.917,.037,.151,.006)
                b.box('Gilt',x,v*1.07,1.484,.914,.032,.049,.003)
                b.box('Clear',x,v,2.006,.908,.023,.907)
                b.box('CoachCream',x,v,2.235,.911,.081,.036,.005)
            for i in range(7):
                b.box('CoachCream',.9*(i-3),v,2.01,.069,.112,.946,.011)
            b.rod('Gilt',(-2.649,v*1.058,2.514),(2.66,v*1.058,2.514),.023)
            b.box('BusLower',0,v*1.081,1.122,2.803,.041,.358,.011)
            with b.at(0,v*1.103,1.129,pi if s>0 else 0):
                letters(b,'LAKE LINE',0,0,0,.228,'Cream')
        for x in (-2.472,-2.028):
            b.box('BusLower',x,-.951,1.434,.434,.097,1.872,.019)
            b.box('Ink',x,-.997,1.264,.311,.024,1.258,.018)
            b.box('Pane',x,-1.007,1.979,.322,.031,.639)
            b.box('BusLower',x,-.954,2.36,.449,.124,.098)
        b.box('Iron',-2.261,-.967,.465,.937,.27,.046,.011)
        b.box('Brass',-2.213,-1.013,1.38,.042,.05,.288,.01)
        grill(b,-2.889,1.113,.931,.645,11)
        lamps(b,-2.863,.697,1.236)
        lamps(b,3.003,.715,.968,'LampRed',.094)
        numberplate(b,-2.979,.787,'L 08')
        numberplate(b,2.905,.888,'08',True)
        with b.at(-2.9,0,2.616,-pi/2):label_plate(b,'LAKESIDE',0,0,0,1.578,.308,'Ink','Buttermilk')
    with b.section('Cabin'):
        for x in (-1.315,-.364,.587,1.572,2.317):
            for y in (-.529,.529):
                b.box('BusSeat',x,y,1.474,.546,.603,.167,-.022)
                b.box('BusSeat',x+.21,y,1.692,.116,.623,.507,-.024)
                b.box('Towel',x+.207,y,1.922,.131,.597,.079,-.012)
                b.box('Walnut',x,y,1.36,.267,.279,.131,.018)
        b.box('BusSeat',-2.061,.36,1.493,.417,.508,.162,.012)
        b.box('BusSeat',-1.914,.36,1.767,.114,.508,.562,.013)
        b.box('Iron',-1.993,.366,1.368,.176,.172,.213,.024)
        steering(b,-2.378,.404,1.784)
        for u in (-1.736,1.997):b.rod('Brass',(u,.074,1.256),(u,.074,2.739),.028)
    with b.section('Roof'):
        b.box('CoachCream',0,0,2.742,5.929,2.068,.226,-.047)
        b.box('CoachCream',0,0,2.863,5.824,1.965,.196,-.034)
        for x in (-.598,1.183):b.box('BusYellow',x,0,2.969,.729,.784,.087,.043)
        for s in (-1,1):
            b.box('ChestOak',1.668,s*.745,3.224,1.987,.047,.061,.009)
            b.box('ChestOak',1.669+.967*s,0,3.224,.039,1.513,.061,.009)
            for x in (.703,1.682,2.632):b.rod('Brass',(x,s*.741,2.933),(x,s*.741,3.237),.025)
@common('Touring-Car','Vehicle','Open two-seat touring car with leather seats, split windscreen and a folded hood.')
def roadster(b):
    car_wheels(b,4.043,.804,.382,.113,-1.331,1.35,'WheelRed')
    with b.section('Coachwork'):
        b.box('RoadGreen',-.084,0,.729,3.816,1.339,.477,-.073)
        b.box('RoadGreen',-1.299,0,1.136,1.402,1.237,.518,-.083)
        b.box('RoadGreen',1.419,0,1.099,.997,1.361,.531,-.096)
        b.box('RoadGreen',-.577,0,1.192,.232,1.405,.583,-.036)
        grill(b,-1.994,1.062,.986,.729)
        lamps(b,-1.914,.639,1.154)
        lamps(b,2.039,.523,.981,'LampRed',.081)
        numberplate(b,-2.109,.698,'PM 2')
        for s in (-1,1):
            y=s*.703
            b.box('RoadGreen',.239,y,.982,1.541,.127,.547,-.021)
            b.box('Roadster',.152,y*1.091,1.028,1.06,.041,.397,.037)
            b.box('RoadGreen',.152,y*1.119,1.028,.979,.021,.342,.038)
            b.box('Gilt',.468,y*1.147,1.126,.142,.029,.043,.008)
            b.box('TouringSeat',.358,.32*s,1.066,.63,.604,.203,-.041)
            with b.at(.712,.321*s,1.267,ry=.139):
                b.box('TouringSeat',0,0,0,.208,.606,.652,-.041)
                for j in range(4):b.oval('Brass',-.098,(j-1.5)*.117,.071,.013,.029,.031)
            for j in range(8):
                b.box('AutoBlack',-1.464+j*.079,s*.619,1.233,.029,.046,.168,.009)
            b.rod('Brass',(-1.909,s*.343,1.394),(-.639,s*.343,1.394),.017)
        with b.at(-.506,0,1.442,ry=.212):
            b.box('Pane',0,0,.262,.027,1.438,.626)
            for v in (-.701,0,.701):b.box('Brass',0,v,.241,.036,.037,.732,.006)
            b.box('Brass',0,0,.566,.041,1.459,.046,.004)
        steering(b,-.149,-.288,1.444)
        for j in range(4):
            b.box('NightWood' if j%2 else 'Leather',1.201+j*.069,0,1.387+.041*j,.415,.1*j+1.403,.086,-.017)
        for y in (-.486,.486):b.pipe('Walnut',[(1.004,y,1.309),(1.112,y,1.494),(1.483,y,1.581),(1.593,y,1.21)],.034)
@common('Orchard-Lorry','Vehicle','Flatbed produce lorry with a glazed cab, drop sides and empty load space.')
def freight(b):
    car_wheels(b,5.238,.918,.41,.127,-1.748,1.626,'CarBlue')
    with b.section('Coachwork'):
        b.box('CarBlue',-1.681,0,.961,1.731,1.61,.794,.057)
        b.box('CarBlue',-1.226,0,1.381,1.449,1.638,.419,.037)
        b.box('CarMint',-.577,0,1.682,.116,1.733,1.305,.027)
        grill(b,-2.564,1.069,1.03,.547)
        lamps(b,-2.479,.639,1.137)
        numberplate(b,-2.662,.742,'PM 5')
        b.box('Pane',-1.879,0,1.852,.041,1.695,1.013,.014)
        b.box('CarBlue',-1.879,0,1.385,.121,1.739,.202,.006)
        for s in (-1,1):
            b.box('Clear',-1.246,s*.836,1.926,1.334,.028,.797)
            for x in (-1.906,-1.609,-.544):b.box('CarBlue',x,.821*s,1.912,.087,.088,.843,.009)
            b.box('CarBlue',-1.239,.83*s,1.108,1.343,.101,.942,.024)
            b.box('Brass',-.843,s*.898,1.402,.179,.044,.052,.011)
            b.rod('Iron',(-1.871,s*.808,1.628),(-1.743,s*1.095,1.914),.026)
            b.box('Bumper',-1.752,s*1.097,1.957,.056,.178,.226,.027)
        b.box('TouringSeat',-.893,0,1.594,.613,1.477,.146,.024)
        b.box('TouringSeat',-.692,0,1.738,.178,1.416,.426,.024)
        steering(b,-1.528,-.381,1.775)
    with b.section('Roof'):
        b.box('CarMint',-1.218,0,2.337,1.692,1.966,.14,-.028)
        b.box('CarBlue',-1.262,0,2.404,1.461,1.893,.143,-.03)
    with b.section('Load bed'):
        b.box('ChestOak',1.066,0,.833,3.058,1.66,.363,.021)
        for i in range(8):b.box('Larch',1.043,(i-3.5)*.226,1.048,3.008,.222,.074,.009)
        for s in (-1,1):
            for j in range(3):
                b.box('Cedar',1.064,s*.863,1.209+.175*j,3.057,.054,.156,.008)
                b.box('Cedar',1.061+1.471*s,0,1.209+.175*j,.064,1.674,.156,.007)
            for x in (-.389,.611,1.599,2.511):
                b.box('CarBlue',x,.926*s,1.299,.107,.083,.756,.006)
                b.rod('Brass',(x,.911*s,1.471),(x,.986*s,1.471),.032,7)
        lamps(b,2.707,.634,.898,'LampRed',.098)
@common('Ice-Cream-Trike','Vehicle','Three-wheel gelato cart with serving lids, an ice bell and a striped umbrella.')
def gelato(b):
    for x,y in ((-.611,-.516),(-.611,.516),(.943,0)):
        trolley_wheel(b,x,y,.361,.361,'Soot','Tin',13,.034)
    b.rod('Steel',(-.611,-.567,.361),(-.611,.567,.361),.047)
    for p,q in [((-.634,.363),(.935,.361)),((.921,.358),(.573,.914)),((.561,.898),(.453,.346)),
                ((.516,.664),(.101,.989)),((.148,1.178),(.196,.374))]:
        b.rod('IceStripe',(p[0],0,p[1]),(q[0],0,q[1]),.034,9)
    b.rod('Steel',(.147,-.439,1.177),(.147,.439,1.177),.023)
    b.oval('Leather',.606,0,.938,.184,.105,.049)
    hand_wheel(b,.428,-.069,.385,.128,'Iron',6,.019)
    b.rod('Steel',(.428,-.234,.387),(.428,.234,.387),.023)
    for s in (-1,1):
        b.rod('Soot',(.147,s*.259,1.177),(.147,s*.481,1.177),.039)
        b.box('AutoBlack',.428,s*.201,.381,.121,.134,.041,.006)
    b.box('CarBlue',-.612,0,.451,1.41,.912,.124,.012)
    b.box('IceBlue',-.612,0,.819,1.374,.837,.721,-.045)
    b.box('Towel',-.612,0,1.171,1.389,.939,.081,.023)
    for u in (-.986,-.497):
        b.turn('Tin',u,0,[(1.193,.211),(1.251,.209),(1.26,.134)],14)
        b.oval('Brass',u,0,1.272,.043,.079,.029)
    for s in (-1,1):
        with b.at(-.587,s*.412,.983,pi if s>0 else 0):
            label_plate(b,'GELATO',0,-.012,0,1.146,.282,'IceStripe','Towel')
    brass_bell(b,.151,.214,1.167,.083,False)
    b.turn('ChestOak',-.253,.29,[(1.205,.031),(2.637,.031)],9)
    with b.at(-.253,.29,2.355):
        for j in range(12):
            with b.at(az=j*pi/6):
                pts=[(-.24,-.898,0),(.24,-.898,0),(.142,-.542,.184),(-.142,-.542,.184)]
                c='Towel' if j%2 else 'IceStripe'
                b.loft(c,[[(x,y,z+t) for x,y,z in pts] for t in (-.029,.006)])
                b.loft(c,[[(x,y,z+t) for x,y,z in [pts[2],pts[3],(0,0,.361)]] for t in (-.031,.005)])
                b.box(c,0,-.899,-.067,.482,.031,.149+.004*(j%2),.005)
        b.oval('Harp',0,0,.35,.091,.094,.073)
