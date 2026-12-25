"""The compatible 3 m streets shared by all eight sets."""
from core import *
SIDES=[(0,0,0),(6,0,pi/2),(6,6,pi),(0,6,3*pi/2)]
ROAD='Street-3x6'
CROSS='Junction-6x6'
WALK='Sidewalk-3x3'
TURN='Kerb-turn-3x3'
SQUARE='Plaza-paving-3x3'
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
                    b.box('RoadDark',1.5,.46 if not side else 5.54,-.136,2.996,.049,.021)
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
            b.block( 'Kerb',.002,2.998,.015,.242,-.167,-.019)
            if a:b.block('Kerb',.015,.242,.241,2.998,-.167,-.019)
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
