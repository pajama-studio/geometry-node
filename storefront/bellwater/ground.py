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
                    b.box('RoadDark',1.5,.46 if not side else 5.54,-.136,2.994,.049,.021)
            else:
                b.turn('Drains',3,3,[(-.14,.436),(-.127,.435)],24)
                b.turn('Gutter',3,3,[(-.128,.393),(-.125,.393)],24)
                b.band('Drains',3,3,-.124,.274,.007,18,4)
                for ox,oy,a in SIDES:
                    with b.at(ox,oy,0,a):
                        for i in range(9):
                            b.box('Stripe',3+(i-4)*.471,.626,-.135,.273,.64,.026,.014)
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
            b.block('Bed',.027 if a else 0,3,.027,3,-.162,-.004)
            # Set the buried kerb supports back from the exposed cut at
            # each driveway, leaving a single end face on the visible stone.
            b.block('Kerb',.009,2.991,.015,.242,-.166,-.019)
            if a:b.block('Kerb',.015,.242,.241,2.991,-.165,-.018)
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



CUT='Bay-ramp-3x3'
LAWN='Lawn-3x3'
PAD='Apron-3x3'
SURFACES=(*SURFACES,CUT,LAWN,PAD)
def footed_bed(b,top):
    # A shallow internal shoulder mates the wearing course to the foundation.
    # The visible side faces meet edge-to-edge, with no second layer on the cut.
    rows=[]
    for z,t in [(-.345,0.),(top,0.),(top+.007,.0025)]:
        rows.append([(x,y,z) for x,y in ((t,t),(3-t,t),(3-t,3-t),(t,3-t))])
    b.loft('Bed',rows)
def grade(b):
    # A matched pair makes a 6 m driveway. Each is symmetric left to right.
    with b.section('Grade'):
        footed_bed(b,-.154)
        def ramp(m,x0,x1,y0,y1,z0,z1):
            row=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)]
            b.loft(m,[[(x,y,-.154) for x,y,z in row],row])
        ramp('Cement',0,3,0,2.07,-.132,0)
        ramp('Cement',0,3,2.07,3,0,0)
        for i in range(6):
            v=.149+.295*i
            z=-.132+v*.132/2.07
            with b.at(1.5,v,z,rx=atan(.132/2.07)):
                b.box('Granite',0,0,-.004,2.912,.02,.009)
        b.box('Underlay',1.5,2.485,-.01,2.998,.157,.021)
        for j in range(22):
            b.box('Steel',.067+j*.1364,2.485,-.006,.07,.131,.015)
    return b
def apron(b):
    with b.section('Yard concrete'):
        footed_bed(b,-.024)
        b.box('Cement',1.5,1.5,-.022,2.988,2.988,.044)
        for s in (-1,1):
            b.box('Granite',1.5+s*1.497,1.5,-.012,.006,3,.024)
            b.box('Granite',1.5,1.5+s*1.497,-.012,2.988,.006,.024)
    return b

def lawn(b):
    with b.section('Turf'):
        # One closed block, with the turf course coloured separately.
        rows=[[(0,0,z),(3,0,z),(3,3,z),(0,3,z)] for z in (-.345,-.074,0)]
        b.loft('Bed',rows)
        _,_,ids,_,slots=b.layers[b.layer]
        colour=slots.setdefault('GrassGreen',len(slots))
        for i in (-6,-5,-4,-3,-1):ids[i]=colour
        for i in range(7):
            x=.093+.483*i
            for y in (.046,2.954):
                if i==6:x=2.943
                for k in [-1,1]:
                    b.rod('Grass', (x,y,-.012),(x+.022*k,y,.028+.017*cos(i)),[.017,.002],5)
    return b

