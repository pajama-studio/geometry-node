"""Reusable street tiles, shop goods and public furniture."""
from architecture import *
PALETTE.update(Flag='CBBAA4',Paving='D1C2AF',BuffStone='B8AB9B',Path='D8C9B4',PaleStone='DFD1BF',
               Kerb='BDAD98',Bed='8B7C6E',Setts='928981',Gutter='878079',Road='817B75',
               RoadDark='665F5C',Drains='514F4E',Stripe='DAD2BD',Binding='EDDDC3',
               Foliage='87943B',Tip='B2B846',PearLeaf='58793A',Fern='6F8E3E',Grape='415D31',
               PearBark='78543D',Sandstone='D5AE83',ClayPot='BA6547',Pave='C3AD90',
               Basin='66A5A1',Chalk='2F423E',AshGrey='989D96')
ROAD='Street-3x6'
CROSS='Junction-6x6'
WALK='Sidewalk-3x3'
TURN='Kerb-turn-3x3'
SQUARE='Market-stone-3x3'
SURFACES=(ROAD,CROSS,WALK,TURN,SQUARE)

def mesh_tile(b,kind):
    wide=6 if kind==CROSS else 3
    deep=6 if kind in (CROSS,ROAD) else 3
    if kind in (CROSS,ROAD):
        with b.section('Roadway'):
            b.box('Road',wide/2,3,-.2385,wide,6,.213)
            if kind==ROAD:
                for side in (0,1):
                    y=.222 if not side else 5.778
                    for k in range(6):
                        b.box('Setts' if k%3 else 'Gutter',.25+.5*k,y,-.142,.492,.435,.032,.006)
                        b.box('Gutter' if k%3 else 'Setts',.25+.5*k,y+(.382 if not side else -.382),
                              -.141,.492,.307,.029,.009)
                    b.box('RoadDark',1.5,.46 if not side else 5.54,-.136,3,.049,.021)
            else:
                b.turn('Drains',3,3,[(-.14,.436),(-.127,.435)],24)
                b.turn('Gutter',3,3,[(-.128,.393),(-.125,.393)],24)
                b.band('Drains',3,3,-.124,.274,.007,18,4)
                for ox,oy,a in SIDES:
                    with b.at(ox,oy,0,a):
                        for i in range(9):
                            b.box('Stripe',3+(i-4)*.516,.626,-.135,.273,.64,.026,.014)
                        b.box('Drains',.356,.356,-.132,.558,.558,.025,.029)
                        for k in range(6):
                            b.box('Gutter',.168+k*.076,.356,-.124,.048,.457,.014,.003)
        return b
    c=.246 if kind in (TURN,WALK) else 0.
    a=.246 if kind==TURN else 0.
    with b.section('Paving'):
        if c:
            # The backing strip sits behind the road-facing stones.
            b.box('Bed',1.5,1.5,-.2535,3,3,.183)
            b.block('Bed',.027 if a else 0,3,.027,3,-.163,-.004)
            b.block('Kerb',0,3,.015,.242,-.167,-.019)
            if a:b.block('Kerb',.015,.242,.241,3,-.167,-.019)
        else:
            b.box('Bed',1.5,1.5,-.1745,3,3,.341)
        for j in range(5):
            v0=c+(3-c)*j/5
            v1=c+(3-c)*(j+1)/5
            n=4 if j%2==0 else 5
            cuts=[a]+[a+(3-a)*(k+(.0 if n==4 else -.5))/4 for k in range(1,n)]+[3]
            for i,(left,right) in enumerate(zip(cuts,cuts[1:])):
                m=('Flag','Paving','Flag','BuffStone','Paving','Path','Flag','Paving')[(i+3*j)%8]
                b.box(m,(left+right)*.5,(v0+v1)*.5,-.021,right-left-.006,v1-v0-.006,.042,.012)
    if c:
        with b.section('Stone kerb'):
            for i in range(4):
                b.box('Kerb',.375+.75*i,.123,-.072,.748,.246,.154,.005)
                if a:
                    d=(3-c)/4
                    b.box('Kerb',.123,c+d*(i+.5),-.072,.246,d-.002,.154,.005)
    return b

def wagon(b,loaded=True):
    with b.section('Chassis'):
        for s in (-1,1):
            b.box('Oak',s*.376,0,.593,.079,1.489,.116,.008)
            b.beam('Grain',(s*.363,.227,.591),(s*.346,1.294,.81),.079,.071,.013)
            b.rod('Rafter',(s*.349,1.117,.777),(s*.344,1.334,.819),.049,9)
            b.beam('Oiled',(s*.311,.508,.597),(s*.364,.569,.032),.061,.065)
            b.box('Iron',s*.364,.569,.031,.094,.109,.062,.012)
        b.rod('Iron',(-.673,-.133,.421),(.673,-.133,.421),.048,10)
        for s in (-1,1):
            b.box('Iron',s*.366,-.133,.501,.114,.156,.212,.007)
            with b.at(s*.57,-.133,.422,ry=s*pi/2):
                b.band('Oak',0,0,0,.376,.041,20,6)
                b.band('Iron',0,0,0,.406,.016,20,6)
                b.turn('Grain',0,0,[(-.082,.078),(.083,.078),(.101,.058)],12)
                b.turn('Brass',0,0,[(.096,.056),(.117,.043)],10)
                for u,v in ring(10):
                    b.rod('Grain',(0,0,0),(.38*u,.38*v,0),.019,6)
    with b.section('Cart bed'):
        for y in (-.49,.49):b.box('Oiled',0,y,.612,.857,.056,.077,.004)
        for k in range(6):
            b.box('Birch' if k%2 else 'Cut',(k-2.5)*.151,0,.679,.147,1.392,.069,.004)
        for s in (-1,1):
            for j in (-1,1):
                b.box('Oak',s*.436,j*.667,.808,.063,.067,.38,.009)
            for i in range(2):
                b.box('Grain',0,s*.682,.777+.123*i,.874,.041,.109,.006)
                b.box('Cut',s*.447,0,.777+.123*i,.031,1.349,.109,.006)
            b.box('Poppy',0,s*.677,.971,.938,.053,.041,.004)
            b.box('Poppy',s*.441,0,.971,.054,1.303,.041,.004)
    if loaded:
        with b.section('Cargo'):
            with b.at(0,.288,.71348):
                barrel(b,.234,.608,False)
                for k in range(7):
                    with b.at(.116*cos(k*TAU/7),.116*sin(k*TAU/7),.494,k*.7):
                        fruit(b,'Pear',k,.046,False)
            with b.at(0,-.326,.71348):
                box_tray(b,.674)
                stock(b,'Apple',.674,qty=.88)
    return b

def stool(b):
    for u,v in ring(4):
        b.turn('Iron',u*.18,v*.18,[(0,.03),(.032,.028)],8)
        b.rod('Grain',(u*.18,v*.18,.011),(u*.119,v*.119,.416),.024,7)
    b.band('Iron',0,0,.166,.154,.011,12)
    b.turn('Cut',0,0,[(.414,.182),(.429,.202),(.484,.202),(.493,.189)],16)
    return b

def bench(b):
    for s in (-1,1):
        for j in (-1,1):
            b.beam('Iron',(s*.683,j*.196,.052),(s*.683,j*.137,.454),.055,.057)
            b.box('Iron',s*.683,j*.196,.031,.116,.137,.062,.014)
        b.beam('Iron',(s*.683,.101,.096),(s*.683,.261,.946),.049)
        b.box('Rail',s*.683,0,.401,.069,.502,.073,.006)
        b.pipe('Iron',[(s*.769,-.173,.43),(s*.769,-.167,.617),(s*.769,-.117,.682),
              (s*.769,.132,.682),(s*.685,.175,.61)],.021,7)
    for k in range(4):
        b.box('Grain' if k in (1,2) else 'Cut',0,(k-1.5)*.127,.461,1.773,.118,.068,-.007)
    for k in range(2):
        b.box('Cut',0,.175+.034*k,.703+.164*k,1.773,.059,.142,-.007)
        for s in (-1,1):
            b.rod('Bronze',(s*.678,.141+.034*k,.703+.164*k),(s*.678,.17+.034*k,.703+.164*k),.013,7)
    return b

def stand_lamp(b):
    b.turn('Iron',0,0,[(0,.171),(.083,.17),(.117,.137),(.167,.113),(.523,.099),
               (.589,.072),(.652,.078),(.701,.048),(2.759,.042),(2.842,.078),(2.902,.067)],12)
    b.band('Brass',0,0,.655,.078,.011,12,4)
    b.turn('Bottle',0,0,[(2.813,.05),(2.917,.161),(2.956,.175)],8)
    b.turn('Lamp',0,0,[(2.946,.123),(3.289,.177)],8)
    for u,v in ring(8):
        b.rod('Iron',(.133*u,.133*v,2.937),(.186*u,.186*v,3.304),.012,5)
    b.turn('Bottle',0,0,[(3.283,.208),(3.321,.218),(3.436,.073),(3.503,.036)],8)
    b.band('Brass',0,0,3.308,.213,.014,8,4)
    b.oval('Gold',0,0,3.509,.046,.046,.076)
    return b

def water(b):
    with b.section('Basin'):
        b.turn('LakeStone',0,0,[(0,.849),(.074,.851),(.098,.807),(.416,.779),(.484,.839),
            (.546,.841),(.551,.728),(.396,.68)],16)
        b.turn('Basin',0,0,[(.391,.697),(.448,.697)],16)
        for i,(u,v) in enumerate(ring(16)):
            with b.at(.785*u,.785*v,.265,i*TAU/16):
                b.box('Limestone' if i%3 else 'Calcite',0,0,0,.052,.283,.331,.011)
    with b.section('Cast pump'):
        b.turn('Bottle',0,.395,[(.41,.209),(.554,.178),(.623,.146),(1.354,.11),(1.417,.139),
                      (1.503,.112),(1.659,.091),(1.735,.025)],12)
        b.oval('Gold',0,.395,1.742,.039,.039,.067)
        b.band('Brass',0,.395,1.391,.135,.013,12)
        b.pipe('Copper',[(0,.394,1.138),(0,.206,1.168),(0,-.121,1.142),(0,-.218,1.073),
                 (0,-.232,.981)],[.097,.071,.053,.047,.061],10)
        b.pipe('Iron',[(0,.399,1.568),(0,.629,1.757),(0,.748,1.731),(0,.922,1.173)],.029,8)
        b.oval('Grain',0,.923,1.161,.051,.054,.113)
    return b

def board(b):
    with b.at(0,-.079,.544,rx=-.172):
        b.box('Oak',0,0,0,.785,.069,.947,-.007)
        b.box('Chalk',0,-.042,0,.691,.025,.836,.015)
        for z,w,h in [(.231,'APPLES',.12),(-.033,'2',.203),(-.284,'TODAY',.104)]:
            letters(b,w,0,-.0559,z,h,'Linen' if z!=-.033 else 'Maize',.682)
        for s in (-1,1):
            b.box('Grain',s*.354,-.008,-.031,.063,.073,1.029,.006)
            b.box('Sand',s*.193,-.057,-.046,.142,.011,.007)
    for s in (-1,1):
        b.beam('Grain',(s*.34,.013,.979),(s*.34,.203,.02),.066,.066,.005)
        b.rod('Brass',(s*.344,.155,.346),(s*.344,-.142,.346),.012,6)
        for y in (-.169,.201):
            b.box('Bronze',s*.35,y,.021,.079,.083,.042,.005)
    b.rod('Brass',(-.421,0,.993),(.421,0,.993),.027,8)
    return b

def canopy(b,center,r,sz,seed):
    with b.at(*center,az=sin(seed)*.38,rx=.11*cos(seed),ry=.17*sin(seed*1.3)):
        b.oval('PearLeaf',0,0,-.023,r*.9,r*.88,sz*.917,8,5,False)
        for i in range(12):
            v=(i+.41)/12
            z=(v*1.94-.95)
            a=2.39996*i+seed*.37
            x,y=r*sqrt(1-z*z)*cos(a),r*sqrt(1-z*z)*sin(a)
            m=('Foliage','PearLeaf','Fern','Foliage','Tip','Fern','Foliage')[(i+seed)%7]
            b.oval(m,x*.83,y*.83,z*sz*.843,r*.414,r*.406,sz*.348,7,5,True)
            for j in range(12):
                t=j*2.387+seed*.91
                u,d=cos(t),sin(t)
                offset=.148+.035*cos(t*.72)
                tip=(x*1.144+offset*u,y*1.149+offset*d,sz*z*1.112+.139*sin(t*.47))
                base=(x*.846+.047*d,y*.844-.046*u,sz*z*.856-.011)
                mat=('Tip','Foliage','PearLeaf','Fern','Olive','Thyme')[(j+seed+i)%6]
                if j%3==0:
                    blade(b,mat,base,tip,.081,t)
                else:
                    b.rod(mat,base,tip,.024,5)
                    with b.at(*tip,az=t,ry=.43*sin(t*.6)):
                        b.oval(mat,0,0,0,.126,.071,.094,5,3,True)
            if i in (2,4,6,8):
                b.rod('PearBark',(x*.83,y*.83,z*sz*.843),(x*1.239+.024,y*1.245,sz*z*.92-.048),.013,5)
                with b.at(x*1.239,y*1.245,sz*z*.92-.153,a,ry=.28):
                    fruit(b,'Pear',i,.066,False)

def pear_tree(b):
    with b.section('Tree pit'):
        b.turn('LakeStone',0,0,[(0,.477),(.093,.477),(.164,.443),(.164,.369),(.1,.364)],12)
        b.turn('Soil',0,0,[(.097,.371),(.135,.367)],12)
        b.band('Calcite',0,0,.148,.419,.029,12)
    with b.section('Boughs'):
        b.pipe('PearBark',[(0,0,.116),(-.049,.032,.477),(-.056,0,1.168),
                    (.079,-.042,2.135),(-.038,.111,3.117)],[.19,.119,.092,.084,.038],11)
        for u,v in ring(5):
            b.pipe('PearBark',[(.307*u,.307*v,.119),(.116*u,.137*v,.233),(0,0,.413)],[.035,.066,.08],7)
    sites=[(-.558,-.253,2.331,.508,.638),(.542,-.418,2.482,.553,.684),(-.587,.388,2.845,.541,.641),
           (.456,.429,2.941,.584,.771),(.012,-.312,3.123,.57,.717),(-.133,.136,3.707,.592,.578)]
    for i,(x,y,z,r,h) in enumerate(sites):
        z+=.719-.043*i
        with b.section('Boughs'):
            b.pipe('PearBark',[(.015,0,1.611+.179*i),(.43*x,.49*y,z-.741),(x,y,z-.116)],[.073,.051,.023],8)
        with b.section('Summer fruit'):
            canopy(b,(x,y,z),r,h,i)
    return b

def display(b,kind='Apple'):
    with b.section('Crate'):
        box_tray(b,.588)
    if kind:
        with b.section('Stock'):
            stock(b,kind,.588,qty=.913)
    return b

def posy(b):
    with b.section('Tied stems'):
        bouquet(b,10,2,True,.427,.16)
        b.band('Loop',0,0,.062,.014,.008,10)
    return b

def mixed_plant(b):
    with b.section('Bucket'):
        flower_pail(b,'Pewter')
    with b.section('Flowers'):
        with b.at(0,0,.215):bouquet(b,10,0,True)
    return b

def retail(b,mode='Bread'):
    with b.section('Counter'):
        sideboard(b,0,0,1.969,.738,.857,'Bottle' if mode=='Milk' else 'Oak','Cut')
    with b.section('Display'):
        with b.at(0,0,.857):
            if mode=='Bread':
                for j in (-1,1):
                    with b.at(j*.483,0,.0):
                        box_tray(b,.852,.638,.142)
                        for k in range(3 if j==-1 else 2):
                            with b.at(.231*(k-1),0,.02198,1.49+.141*k):
                                loaf(b,1.091)
            else:
                for i in range(3):
                    with b.at(.474+.126*i,.103,.0):
                        bottle(b,'Milk')
                for i in range(2):
                    with b.at(.501+.135*i,-.078,.0):
                        bottle(b,'Milk')
                with b.at(-.19,0,0):
                    cheese(b,.204,.146,True)
                with b.at(.227,0,0):
                    cheese(b,.177,.136,False,'Cherry')
                with b.at(-.658,.01,0):
                    can(b,.801)
    return b

def pennants(b):
    half=2.827
    with b.section('Poles'):
        for x in (-half,half):
            b.turn('Iron',x,0,[(0,.163),(.078,.162),(.152,.119),(.253,.068),(.427,.061)],9)
            b.rod('Grain',(x,0,.381),(x,0,3.535),.041,8)
            b.band('Bottle',x,0,3.451,.042,.014,9)
            b.oval('Brass',x,0,3.568,.058,.058,.079)
    with b.section('Cloth'):
        z=lambda x:3.034+.418*(x/half)**2
        b.pipe('Loop',[(x,0,z(x)) for x in [half*(i/12-1) for i in range(25)]],.013,6)
        for i in range(11):
            x=(i-5)*.483
            t=.321+.051*cos(i*2.18)
            c=('Poppy','Maize','Cream','Petrol','Poppy','Linen','Delft','Maize','Linen','Poppy','Petrol')[i]
            b.loft(c,[[(x-.168,y,z(x-.168)),(x+.168,y,z(x+.168)),(x+.031,y+.071*sin(i*1.63),z(x)-t)]
                      for y in (-.005,.005)])
    return b
