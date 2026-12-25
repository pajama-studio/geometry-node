"""Station court. Metres in local XY, public doors face -Y."""
from props import *
from crew import *
PALETTE.update(Harvest='C8723D',Ivygreen='225850',PineGrey='78978C',Fondant='FFEBC7',RailClay='B64329',StrongBlue='315B71',Sedge='B6BA7C',
               TicketGold='E7A843',Mud='9D6148',MortarJL='E2B885',OldClay='C05232',CoalRoof='31505A',SnowCream='FFDEA9')
SHOPS={'Juniper-Halt':(9,'JUNIPER','Brick','Ivygreen','CoalRoof'),
       'Parcel-Office':(6,'PARCELS','Putty','Crimson','ClayRed'),
       'Tea-House':(6,'TEA ROOM','Sedge','StrongBlue','CopperRoof')}

def clock(b):
    for s in (-1,1):
        with b.at(0,0,0,az=pi if s==1 else 0):
            axle(b,'Brass',0,0,-.015,-.095,.415,36)
            axle(b,'Ivory',0,0,-.094,-.102,.369,36)
            for i in range(12):
                with b.at(0,-.104,0,ry=TAU*i/12):b.box('Ink',0,0,.303,.029,.011,.062)
            b.rod('Smoke',(0,-.113,0),(.198,-.113,.155),.016,9)
            b.rod('Smoke',(0,-.113,0),(-.182,-.113,.053),.023,9)
            axle(b,'Apple',0,0,-.108,-.138,.035)
    b.box('Bottle',0,0,0,.56,.051,.56,.047)
    return b

def suitcase(b):
    b.box('Saddle',0,0,.194,.609,.268,.388,-.033)
    for s in (-1,1):
        b.box('Hide',.178*s,0,.198,.046,.28,.396,-.012)
        b.box('Brass',.178*s,-.141,.259,.055,.013,.066,-.005)
        b.box('Iron',.094*s,0,.391,.042,.049,.025,-.005)
    b.pipe('OakDark',[(-.099,0,.394),(-.094,0,.452),(-.072,0,.47),(.068,0,.47),(.09,0,.454),(.094,0,.394)],.015)
    with b.at(.181,-.156,.159,ry=.29):
        b.box('Linen',0,0,0,.123,.012,.077,-.003)
        b.box('Crimson',0,-.007,0,.087,.006,.022)
        b.rod('Cord',(0,.002,.029),(0,.015,.102),.004)
    return b

def counter(b):
    b.box('PineGrey',0,0,.489,2.025,.69,.978,-.014)
    for s in (-1,1):
        b.box('Ivygreen',.508*s,-.347,.489,.956,.029,.891,-.011)
        b.box('Bottle',.508*s,-.371,.489,.756,.033,.665,-.01)
        b.box('Brass',.508*s,-.394,.493,.201,.021,.044)
    b.box('Oak',0,0,.989,2.128,.794,.091,-.012)
    b.box('Birch',0,0,1.04,2.15,.816,.033,-.012)
    return b
def tickets(b):
    b.box('OakDark',0,0,.201,1.184,.264,.402,-.012)
    for i in range(6):
        for j in range(3):
            x=(i-2.5)*.19;z=.077+j*.122
            b.box('Chamfer',x,-.135,z,.174,.06,.109,-.006)
            b.box('Brass',x,-.168,z,.064,.014,.028,-.003)
    return b
def tea(b):
    b.turn('Ivory',0,0,[(0,.071),(.01,.108),(.021,.099),(.014,.071)],18)
    b.turn('PumpBlue',0,0,[(.013,.04),(.098,.067),(.099,.06),(.085,.059)],20)
    b.turn('Tea',0,0,[(.084,.059),(.088,.059)],19)
    torus(b,'PumpBlue',.069,0,.066,.026,.006,15)
    return b
def cafe(b):
    b.turn('Ivygreen',0,0,[(0,.29),(.036,.286),(.113,.069),(.573,.052),(.681,.208)],16)
    b.turn('Pine',0,0,[(.677,.423),(.731,.433),(.747,.409)],24)
    return b
def signal(b):
    b.box('Iron',0,0,.082,.388,.388,.164,-.024)
    b.turn('Iron',0,0,[(.102,.136),(.251,.116),(.284,.072),(2.775,.062),(2.806,.053)],16)
    for i in range(4):
        b.turn('Ivory',0,0,[(.413+i*.491,.074),(.659+i*.491,.072)],12)
    for s in (-1,1):
        with b.at(0,0,0,az=pi if s>0 else 0):
            b.box('Ivory',.284,-.109,2.489,.764,.098,.173,-.012)
            b.box('Poppy',.303,-.16,2.489,.522,.01,.124)
            axle(b,'Iron',0,2.489,-.127,-.218,.127,12)
            axle(b,'Mint',0,2.489,-.209,-.235,.073)
    b.oval('Gold',0,0,2.8,.079,.079,.106)
    return b

def sash(b,w,tone,wood):
    for s in (-1,1):
        b.box(wood,s*w/2,.478,1.825,.114,.314,1.644,-.007)
        b.box('Limewash',s*(w/2-.091),.517,1.835,.067,.113,1.49)
        b.box(wood,s*w*.487,.313,1.806,.053,.024,1.447)
    for z in (1.033,2.613):
        b.box(wood,0,.487,z,w+.22,.308,.131,-.01)
    b.box('Ivory',0,.417,.957,w+.309,.487,.086,-.007)
    b.box('Limewash',0,.5,1.853,w-.121,.098,.062)
    b.box('Limewash',0,.5,1.833,.054,.096,1.491)
    b.box('Pane',0,.542,1.818,w-.155,.016,1.497)
    b.box('Fondant',0,.363,2.749,w+.254,.171,.118,-.007)
    b.box('Rafter',0,.394,2.702,w+.234,.097,.061)
    b.box('Ash',0,.622,.983,w+.153,.212,.093,-.009)
def wall(b,key,length,face):
    W,name,tone,wood,tile=SHOPS[key]
    end=length-.57
    front=face in (0,2)
    openings=[(length*.5,1.618,True)] if front else []
    openings+=([(1.632,1.326,False),(length-1.632,1.326,False)] if not front or W==9 else
               [(1.337,.877,False),(length-1.337,.877,False)])
    openings.sort()
    left=.57
    def fac(a,c,z,u):
        if c-a<.001:return
        b.block(tone,a,c,.361,.574,z,u)
        b.block('Wash',a+.0002,c-.0002,.573,.589,z,u)
        if tone=='Brick':
            for k in range(15):
                p=.302+k*.204
                if p<z or p+.167>u:continue
                for i in range(-1,20):
                    x=.149+(i+.5*(k%2))*.453
                    v=min(x+.419,c-.005);w=max(a+.005,x)
                    if v-w>.085 and (k*3+i*5+face)%9 in (0,1,2):b.block(('Buff','LightBrick','BrownBrick')[(i+k)%3],w,v,.345,.363,p,p+.161,.005)
        else:
            for k in range(14):
                p=.342+k*.218
                if p>z and p+.019<u:b.block('Chamfer' if tone=='Putty' else 'PineGrey',a+.001,c-.001,.347,.364,p,p+.022)
        if z<.46:
            b.block(wood,a,c,.322,.578,.214,.518)
            b.block('Calcite',a,c,.312,.568,.487,.545,.005)
    for x,w,door in openings:
        l=x-w/2;h=x+w/2
        fac(left,l,.22,3.334)
        fac(l,h,2.614,3.334)
        if door:
            for s in (-1,1):
                b.box(wood,x+s*w/2,.469,1.441,.136,.349,2.474,-.008)
                b.box('Gold',x+s*w/2,.302,1.099,.071,.028,.652)
                b.box('PaleWood',x+s*w/2,.45,2.579,.201,.372,.218,-.01)
            b.box(wood,x,.452,2.676,w+.285,.364,.147,-.01)
            b.box('OldOak',x,.2015,.204,w+.119,.344,.072,-.006)
            b.box('Rafter',x,.29,.086,w+.083,.214,.172)
            if face==2 or (face==0 and W!=9):
                b.box('Limestone',x,.173,.06,w+.248,.341,.12,-.004)
                b.box('Granite',x,.25,.146,w+.162,.232,.06)
            for i in range(4):
                b.box('Rub',x-.372+i*.071,.132+i*.018,.2398,.185,.018,.003,.005)
        else:
            fac(l,h,.22,1.027)
            with b.at(x,0,0):sash(b,w,tone,wood)
        left=h
    fac(left,end,.22,3.334)
    b.box(wood,length/2,.456,3.23,length-.888,.269,.211,-.008)
    for i in range(round(length/.45)-2):
        if face in (0,2) and abs(.758+i*.45-length/2)<1.604:continue
        b.box(wood,.758+i*.45,.281,3.142,.091,.25,.221,-.012)
    if face==0:
        plate(b,length/2,.284,2.936,3.014 if W==9 else 2.531,.446,name,wood,'Ivory',.15)
        for side in (-1,1):
            x=length*.5+side*1.058
            b.box('Iron',x,.309,2.058,.131,.13,.427,-.009)
            b.turn('Lamp',x,.181,[(1.959,.047),(2.064,.096),(2.179,.088)],12)
            b.turn(wood,x,.181,[(2.163,.131),(2.247,.049)],12)
    if face==2:plate(b,length/2,.32,2.931,1.869,.424,'YARD',wood,'Linen',.099)
def roof(b,h,mat,main):
    W=h
    rise=1.398 if main else 1.156
    for s in (-1,1):
        a=-s*atan(rise/2.941)
        width=hypot(rise,2.941)
        with b.at(W/2,3+1.47*s,3.457+rise/2,rx=a):
            b.box('Rafter',0,0,-.081,W-.067,width+.043,.165,-.011)
            b.box(mat,0,0,.037,W-.048,width+.05,.093,-.008)
            for j in range(1,W*2):
                b.box('Ridge' if mat=='CoalRoof' else 'RidgeRed' if mat=='ClayRed' else 'BayGreen',.5*j-W/2,0,.091,.038,width+.037,.033,-.006)
            for j in range(1,6):
                b.box(mat,0,s*(-.5+j/6)*width,.082,W-.09,.023,.014)
            for x in (-1,1):
                b.box('Fondant',x*(W/2-.081),0,-.014,.132,width-.018,.201,-.008)
        b.box('Rafter',W/2,3+s*2.866,3.359,W-.181,.116,.214,-.008)
    b.rod(mat,(.071,3,3.49+rise),(W-.071,3,3.49+rise),.124,14)
    for side in (-1,1):
        with b.at(.48 if side<0 else W-.48,3,0,az=pi/2):
            b.profile('Putty',[(-2.666,3.272),(2.666,3.272),(0,3.429+rise)],-.104,.104)
            for x in (-1,1):b.beam('Cedar',(0,0,3.381+rise),(x*2.57,0,3.319),.201,.231)
            b.box('Cedar',0,0,3.346+rise/2,.146,.248,rise)
    if main:
        with b.at(W/2,3,3.457+rise):
            b.box('Ivygreen',0,0,.423,1.308,1.308,1.636,.045)
            for s in (-1,1):
                for t in (-1,1):b.box('Limewash',.614*s,.614*t,.459,.123,.123,1.637,-.012)
            for i in range(4):
                with b.at(0,0,0,az=pi*i/2):
                    with b.at(0,-.662,.654):clock(b)
            b.box('Oak',0,0,1.269,1.643,1.643,.132,-.017)
            b.loft('CopperRoof',[[(x,y,z) for x,y in rect(w,w,.021)] for z,w in [(1.305,1.714),(2.148,.442),(2.224,.391)]])
            b.turn('Gold',0,0,[(2.19,.094),(2.49,.032)],14)
            b.oval('Brass',0,0,2.55,.096,.096,.113)
def building(b,key):
    W,name,tone,wood,tile=SHOPS[key]
    main=W==9
    with b.section('Floor and piers'):
        b.box('Granite',W/2,3,.075,W-.709,5.292,.15)
        for i in range(20):
            b.box('Birch' if i%2 else 'PaleWood',W/2,.505+i*.263,.195,W-.709,.261,.09)
        for x in [.47,W-.47]:
            for y in [.47,5.53]:
                b.box(wood,x,y,1.746,.239,.239,3.172,.007)
                b.box('Calcite',x,y,.373,.299,.299,.467,.009)
                b.box('Calcite',x,y,3.172,.289,.289,.268,.007)
    for i,(x,y,w) in enumerate([(0,0,W),(W,0,6),(W,6,W),(0,6,6)]):
        with b.section(['Entrance','East wall','Yard side','West wall'][i]),b.at(x,y,0,i*pi/2):
            wall(b,key,w,i)
    with b.section('Roof'):roof(b,W,tile,main)
    with b.section('Room'):
        with b.at(1.937,3,.24,az=pi/2):
            counter(b)
            if main:
                with b.at(.299,.201,1.0565):tickets(b)
            elif key=='Tea-House':
                for i in range(4):
                    with b.at(-.732+.49*i,0,1.0565):tea(b)
            else:
                for i in range(3):
                    with b.at(-.656+.653*i,0,1.0565):crate(b,.49,.311,.209+i*.089)
        if main:
            for j in range(2):
                with b.at(6.484,2+1.94*j,.24,az=-pi/2):bench_park(b)
            with b.at(7.6,3,.24):suitcase(b)
            with b.at(1.332,3.32,.24):stool(b)
        elif key=='Tea-House':
            for i in range(2):
                with b.at(4.307,2+1.988*i,.24):
                    cafe(b)
                    with b.at(0,0,.747):tea(b)
                    with b.at(.623,0,0):stool(b)
        else:
            for j in range(4):
                with b.at(4.687,1.2+j*1.04,.24):
                    for k in range(j%3+1):
                        with b.at(0,0,.4*k):crate(b,.778,.74,.4,'Biscuit')
    return b


def platform(b):
    b.box('BuffStone',1.5,1,.092,3,2,.184)
    for j in range(12):
        b.box('Pine' if j%3 else 'Ash',.125+j*.25,1,.209,.247,1.995,.062,-.004)
        b.box('Limewash',.125+j*.25,.087,.242,.237,.106,.006)
        for y in (.197,1.884):b.turn('Steel',.125+j*.25,y,[(.236,.01),(.241,.01)],8)
    b.box('Rafter',1.5,.021,.081,2.996,.051,.123)
    for i in range(12):
        b.box('Cedar',.126+i*.25,.017,.098,.242,.055,.187,-.004)
    return b
def step(b):
    b.box('Stone',.178,1,.06,.356,1.994,.12,-.006)
    b.box('Cedar',.531,1,.12,.352,1.994,.24,-.006)
    return b
def crosswalk(b):
    for side in (-1,1):
        b.box('Oak',0,.616*side,.11,2.91,.208,.072,-.004)
        b.box('Oak',0,.887*side,.075,2.908,.34,.15,-.004)
        b.box('Oak',0,.59*side,.126,2.91,.255,.032)
    b.box('Cedar',0,0,.11,2.916,.572,.072,-.005)
    b.box('Cedar',0,0,.128,2.91,.695,.033)
    for x in (-1.12,1.12):b.box('Cedar',x,0,.038,.097,.29,.076)
    for x in [-1.25,-.75,-.25,.25,.75,1.25]:
        b.box('Pine',x,0,.145,.077,.542,.005)
    return b
def rack(b):
    for s in (-1,1):
        b.box('Rail',s*.496,0,.363,.069,.52,.726,-.007)
        b.box('Chrome',s*.497,0,.087,.072,.527,.066,-.01)
    b.box('Delft',0,0,.753,1.244,.621,.064,-.008)
    b.box('Cedar',0,0,.805,1.21,.595,.04,-.008)
    b.box('Oak',0,.224,.45,1,.042,.098)
    return b
def kit(b):
    b.turn('Black',0,0,[(0,.169),(.017,.17),(.35,.167),(.437,.104),(.52,.112)],18)
    b.turn('Brass',0,0,[(.504,.122),(.54,.134),(.56,.1)],18)
    b.turn('Signal',0,0,[(.067,.171),(.321,.171)],18)
    b.pipe('Iron',[(-.118,0,.504),(-.173,0,.679),(-.12,0,.73),(.12,0,.73),(.172,0,.68),(.114,0,.51)],.017)
    return b



def border(b):
    with b.section('Planter'):
        b.box('Brick',0,0,.145,2.916,.733,.29,-.015)
        b.box('Limestone',0,0,.291,2.955,.767,.082,-.018)
        b.box('Soil',0,0,.333,2.788,.612,.031,.037)
        for i in range(9):
            x=-1.267+i*.317
            y=.065*(-1)**i
            z=.489+.057*(i%3)
            b.oval(['Willow','Foliage','Sapling'][i%3],x,y,.409,.191,.214,.167,10,6,False)
            for j in range(2):
                xx=x+.079*(-1)**j
                yy=y-.177+.334*j
                b.rod('Sprig',(xx,y,.339),(xx,yy,z),.015,6)
                b.oval(['Tulip','Sunflower','Limewash'][(i+2*j)%3],xx,yy,z,.073,.063,.077,9,6)
    return b
def postbox(b):
    b.turn('Iron',0,0,[(0,.295),(.081,.295),(.109,.261),(.297,.24)],24)
    b.turn('Crimson',0,0,[(.28,.255),(.328,.252),(1.289,.252),(1.318,.297),(1.372,.307),(1.401,.243),(1.437,.067)],32)
    b.turn('Brass',0,0,[(1.316,.3),(1.332,.305)],32)
    b.box('Caboose',0,-.253,1.124,.397,.233,.198,-.024)
    b.box('Ink',0,-.37,1.125,.32,.015,.07,.014)
    b.box('Brass',0,-.252,.748,.226,.042,.241,-.011)
    b.box('Linen',0,-.278,.748,.193,.023,.204,-.006)
    letters(b,'POST',0,-.291,.798,.049,'Crimson')
    for i in range(3):b.box('Bottle',0,-.291,.729-.026*i,.147-.026*i,.006,.008)
    return b
def canopy(b):
    for s in (-1,1):
        for t in (-1,1):
            x=1.362*s;y=.55*t
            b.box('BuffStone',x,y,.104,.186,.186,.208,-.017)
            b.box('Ivygreen',x,y,1.355,.1,.097,2.612,-.012)
            b.beam('Ivygreen',(x,y,2.045),(x-.434*s,y,2.605),.069,.068)
        b.box('Oak',0,.55*s,2.579,2.87,.108,.146,-.007)
        b.box('Oak',1.356*s,0,2.579,.108,1.19,.156,-.007)
    b.box('PineGrey',0,.569,1.225,2.75,.074,1.258,-.014)
    b.box('Ivygreen',0,.568,1.912,2.77,.106,.156,-.013)
    plate(b,0,.511,1.555,1.309,.416,'QUAY','Ivygreen','Milk',.06)
    for i in range(14):
        x=(i-6.5)*.21
        shade='Caboose' if i%2 else 'Limewash'
        b.box(shade,x,0,2.709,.21,1.53,.125,-.01)
        b.box(shade,x,-.73,2.603,.21,.065,.196,-.011)
    return b

