"""3 m street interface with matching drive direction and curb datum."""
from studio import *
SIDES=((0,0,0),(6,0,pi/2),(6,6,pi),(0,6,3*pi/2))
PALETTE.update(Flag='C8B79F',Paving='D8C5AA',BuffStone='C2B397',Path='E3CBAF',PaleStone='DFD1BF',
               Kerb='BDAD98',Bed='8B7C6E',Setts='928981',Gutter='878079',Road='817B75',
               RoadDark='665F5C',Drains='514F4E',Stripe='DAD2BD',Binding='EDDDC3',
               Foliage='87943B',Tip='B2B846',PearLeaf='58793A',Fern='6F8E3E',Grape='415D31',
               PearBark='78543D',Sandstone='D5AE83',ClayPot='BA6547',Pave='C3AD90',
               Basin='66A5A1',Chalk='2F423E',AshGrey='989D96')
ROAD='Road-3x6'
CROSS='Junction-6x6'
WALK='Walk-3x3'
TURN='Corner-3x3'
SQUARE='Court-3x3'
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


CUT='Kerb-ramp-3x3'
LAWN='Lawn-3x3'
SURFACES=(*SURFACES,CUT,LAWN)
def grade(b):
    # Each half of the pavement has its own normal. Street-facing edge is at road datum.
    def ramp(mat,x0,x1,a,d,p,q,depth):
        xy=[(x0,a,p),(x1,a,p),(x1,d,q),(x0,d,q)]
        b.loft(mat,[[(x,y,depth) for x,y,z in xy],xy])
    with b.section('Grade'):
        ramp('Bed',0,3,0,1.464,-.132,0,-.345)
        b.box('Bed',1.5,2.232,-.1725,3,1.536,.345)
        ramp('Tide',.34,2.66,0,1.464,-.124,.008,-.141)
        b.box('Tide',1.5,2.232,.004,2.32,1.536,.008)
        for s in (-1,1):
            x=1.5+s*1.097
            ramp('Cream',x-.0265,x+.0265,.001,1.464,-.122,.00995,-.142)
            b.box('Cream',x,2.232,.008,.053,1.536,.0039)
            x=1.5+s*1.33
            ramp('Paving',x-.17,x+.17,.0,1.464,-.131,.001,-.141)
            b.box('Paving',x,2.232,0,.34,1.536,.002)
            b.box('Brass',1.5+s*.671,1.887,.009,1.281,.033,.004)
        for i in range(4):
            y=.375+.75*i
            t0=y-.1875;t1=y+.1875
            if i<2:ramp('CreamLine',1.483,1.517,t0,t1,-.122+t0*.132/1.464,-.122+t1*.132/1.464,-.168)
            else:b.box('CreamLine',1.5,y,.008,.034,.375,.0038)
    return b
def lawn(b):
    with b.section('Turf'):
        b.box('Bed',1.5,1.5,-.2025,3,3,.285)
        b.box('GrassGreen',1.5,1.5,-.037,3,3,.074)
        for i in range(7):
            x=.093+.483*i
            for y in (.046,2.954):
                if i==6:x=2.943
                for k in [-1,1]:
                    b.rod('Grass', (x,y,-.012),(x+.022*k,y,.028+.017*cos(i)),[.017,.002],5)
    return b

