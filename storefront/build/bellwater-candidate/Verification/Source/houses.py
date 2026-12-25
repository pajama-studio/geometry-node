"""Complete shells with finished reveals. All floor coordinates are in metres."""
from windows import *
@dataclass(frozen=True)
class House:
    w:int
    d:int
    h:float
    wall:str
    line:str
    sash:str
    cill:str
    belt:str
    style:str
    plaque:str
    icon:str
    bays:tuple
    lamps:tuple
HOUSES={
    'Engine-Hall':House(12,9,4.93,'Brick','BottleGreen','OatSash','Calcite','Ironwork','bond','BELLWATER','hall',(3,9),((3,4.5,4.217),(9,4.5,4.217))),
    'Lake-Bay':House(6,9,4.66,'Putty','BayGreen','Ivory','Calcite','PumpBlue','pier','LAKE UNIT','bay',(3,),((3,4.5,4.17),)),
    'Watch-Tower':House(6,6,3.76,'Brick','DeepSlate','Ivory','Limestone','Garage','bond','WATCH','tower',(),((3,3,3.085),)),
    'Mess-House':House(9,6,3.35,'Plaster','TimberRed','Sash','Calcite','BayGreen','panel','MESS','mess',(),((3,3,2.75),(6,3,2.75))),
    'Dry-Store':House(9,6,3.65,'Marsh','Ironwork','Wash','OatSash','BlueInk','lap','BOAT STORE','store',(),((2.4,3,3.046),(6.2,3,3.046))),
}
BAY_CLEAR=(3.90,3.48)
def floor(b,h):
    with b.section('Floor and foundation'):
        b.block('Granite',.404,h.w-.404,.404,h.d-.404,0,Z-.006,.016)
        b.block('Hearth' if not h.bays else 'Underlay',.41,h.w-.41,.41,h.d-.41,Z-.018,Z-.001,.009)
        if h.bays:
            for k in range(1+(h.w//6)*5):
                x0=.47+k*(h.w-.94)/(1+(h.w//6)*5)
                x1=x0+(h.w-.94)/(1+(h.w//6)*5)
                for j in range(9):
                    d=(h.d-.94)/9
                    y=.47+d*j
                    b.block('Cement' if j!=3 or k%2 else 'Stone',x0+.001,x1-.001,y+.001,y+d-.001,Z-.017,Z,.003)
            for x in h.bays:
                for s in (-1,1):
                    xx=x+1.49*s
                    b.block('Garage',xx-.09,xx+.09,.54,h.d-.54,Z-.012,Z+.0007)
                    b.block('Maize',xx-.034,xx+.034,.541,h.d-.541,Z-.011,Z+.0012)
                    for j in range(7):
                        y=1.448+j*.86
                        b.box('Ivory',x+s*1.648,y,Z,.162,.039,.003)
                for t in (1.163,h.d-1.163):
                    b.box('Steel',x,t,Z-.002,3.285,.228,.009,-.002)
                    for j in range(24):
                        b.box('Iron',x+(j-11.5)*.131,t,Z+.002,.074,.158,.003,.007)
                for s,v in [(-1,1),(1,-1)]:
                    for j in range(3):
                        with b.at(x+s*(.74+j*.053),1.75*j+.803+v*.13,Z+.0002,az=s*(.03+j*.043)):
                            b.box('Smudge',0,0,0,.012,.306-.073*j,.0015,.003)
        else:
            for j in range(20):
                v=(h.d-1.12)/20
                cuts=[.554,h.w*(.359,.568,.271,.712,.506)[j%5],h.w-.554]
                for k,(x0,x1) in enumerate(zip(cuts,cuts[1:])):
                    b.block(('Cut','BirchPly','PaleWood','Alder','Cedar','Cut')[(k+7*j)%6],x0+.0015,x1-.0015,.56+j*v+.002,.56+(j+1)*v-.002,Z-.017,Z,.004)
def slope(b,m,x0,x1,a,d,z0,z1,depth=.025):
    b.profile(m,[(x0,z0-depth),(x1,z1-depth),(x1,z1),(x0,z0)],a,d)
def approach(b,x,w,main=False):
    with b.section('Floor and foundation'):
        # The compressed stone sill leaves no step from the apron into the bay.
        def ramp(m,lo,hi,v0,v1,base,t):
            y0,y1=(.033,.402) if m=='Line' else (.03,.406)
            def level(y):return v0+(v1-v0)*(y-.03)/.376
            a=[(x+lo,y0,level(y0)),(x+hi,y0,level(y0)),(x+hi,y1,level(y1)),(x+lo,y1,level(y1))]
            b.loft(m,[[(u,v,base+(.0007 if v==y1 else 0)) for u,v,z in a],[(u,v,z+t) for u,v,z in a]])
        ramp('Granite' if main else 'Calcite',-w/2,w/2,.002,Z,0,.0001)
        b.box('Steel' if main else 'Oak',x,.488,Z-.005,w,.172,.011,.003)
        if main:
            for s in [-1,1]:
                ramp('Line',1.49*s-.035,1.49*s+.035,.002,Z,.001,.0009)
            for t in (.102,.152,.202,.252,.302):
                z=.002+(Z-.002)*((t-.03)/.376)
                b.box('Underlay',x,t,z,2.67,.008,.002)
        else:
            b.box('Tide',x,.314,.045,w-.286,.096,.01,-.002)
def slots(h,i):
    # Ordered in elevation-local X. Widths are rough openings.
    def w(x,n=1.28,b=.98,t=2.57,leaves=2):return (x,n,b,t,'window',leaves)
    def d(x,n=1.31,session='entry',t=2.506):return (x,n,Z,t,session,0)
    if h.bays:
        if not i%2:return [d(k,4.194,'bay',Z+3.48) for k in h.bays]
        if i==1:return [w(1.995,1.642,1.351,3.596,3),d(4.5,1.372,'exit',2.712),w(7.006,1.633,1.351,3.596,3)]
        return [w(x,1.555,1.637,3.596,3) for x in [1.898,4.5,7.101]]
    if h.icon=='tower':
        return [[w(1.442,1.001),d(3,1.337),w(4.558,1.001)],[w(1.833,1.422,.911,2.664),w(4.145,1.083,1.386,2.664)],
                [d(1.785,1.22,'exit'),w(4.101,1.892,2.652,3.414,3)],[w(3,2.987,1.599,2.681,5)]][i]
    if h.icon=='mess':
        return [[w(2.02,2.131,.82,2.369,3),d(4.5),w(6.98,2.131,.82,2.369,3)],
                [w(2.022,1.334),w(4.149,1.225)], [d(1.793,1.342,'exit'),w(4.617,1.888,1.176,2.434,3),w(7.123,1.625,1.176,2.434)],
                [w(1.82),w(4.16)]][i]
    return [[d(2.792,3.513,'open',2.691),w(5.815,1.302,1.123,2.57),d(7.423,1.166,'exit')],
            [w(3,2.752,1.761,2.91,4)], [w(2.26,1.789,1.706,2.65,3),w(4.805,1.656,1.706,2.65),d(7.243,1.362,'exit')],
            [w(1.936,1.332,1.696,2.88),w(4.214,1.413,1.696,2.88)]][i]
def door(b,h,i,x,w,z,kind):
    approach(b,x,w)
    side=-1 if i in (0,3) else 1
    with b.section(SIDENAMES[i]+' joinery'):
        for s in [-1,1]:
            b.box(h.line,x+s*(w*.5-.044),.545,(Z+z)*.5,.128,.25,z-Z,-.011)
            b.box(h.cill,x+s*(w/2+.021),.39,(z+Z)*.5,.141,.123,z-Z+.041,-.009)
        b.box(h.cill,x,.434,z,w+.33,.259,.154,-.012)
        b.box(h.line,x,.541,z-.063,w,.198,.109,-.009)
    if kind=='entry':
        # Main entrance is open. The actual leaf is folded towards the inside jamb.
        a=side*pi/2
        xx=x-side*(w/2-.101)
        y=.603
    else:
        a=0.;xx=x-side*(w/2-.102);y=.536
    wid=w-.201
    with anchor(b,SIDENAMES[i]+' door',(b.matrix@Vector((xx,y,Z)))[:]),b.at(xx,y,Z,a):
        o=side*wid*.5
        b.box(h.line,o,0,.506,wid,.076,.984,-.009)
        for j in range(5):
            b.box(h.sash if h.icon=='store' else h.line,o+(j-2)*.167*wid,-.044,.488,wid*.148,.033,.753,.005)
        for s in [-1,1]:
            b.box(h.line,o+s*(wid/2-.047),0,(z-Z)*.5,.097,.103,z-Z-.03,-.009)
            b.box('Brass',.102*side,-.072,.294 if s==1 else 1.911,.092,.055,.08,-.004)
        b.box(h.line,o,0,z-Z-.106,wid,.098,.16,.004)
        b.box('Pane',o,.012,(z-Z-.191+.932)*.5,wid-.147,.01,z-Z-.191-.932)
        for k in [-1,0,1]:
            b.box(h.line,o+k*wid*.221,0,(z-Z-.191+.932)*.5,.039,.077,z-Z-.191-.932)
        b.box(h.line,o,0,z-Z-.572,wid,.069,.046)
        b.box(h.cill,o,-.047,.991,wid,.108,.065,-.007)
        for s in [-1,1]:
            b.box('Bronze',side*(wid-.066),s*.061,1.061,.052,.034,.193,-.008)
            b.oval('Brass',side*(wid-.066),s*.089,1.082,.04,.042,.04)

def bay(b,h,i,x,w,z,kind):
    garage=kind=='bay'
    approach(b,x,w,garage)
    L=SIDENAMES[i]
    with b.section(L+' portal'):
        for s in (-1,1):
            xx=x+s*(w*.5-.071)
            b.box(h.line,xx,.512,(Z+z)*.5,.152,.287,z-Z+.001,-.013)
            b.box('Steel',xx,.481,(Z+z)*.5,.09,.259,z-Z,-.01)
            b.box(h.cill,xx+.146*s,.389,(Z+z)*.5+.028,.207,.164,z-Z+.139,-.009)
            b.box('Granite',xx+.178*s,.336,.352,.263,.185,.644,-.011)
            for k in range(2):
                b.box('Gold',xx+.177*s,.233,.245+.20*k,.227,.038,.056,-.008)
            for zz in (.89,1.84,2.409):
                bolt(b,xx,.371,zz,-1,.025,'Bronze')
        b.box(h.cill,x,.405,z+.124,w+.497,.312,.238,-.015)
        b.box(h.line,x,.541,z+.073,w+.051,.282,.146,-.011)
        b.box(h.belt,x,.32,z+.217,w+.61,.231,.085,-.009)
        b.box('Brass',x,.245,z+.052,w+.086,.046,.049,-.005)
    with b.section(L+' rolled door'):
        b.box('Ironwork',x,.834,z+.257,w+.14,.37,.431,-.044)
        for j in range(3):
            b.box('SealRed' if garage else 'Ochre',x,.559,z+.037+.059*j,w-.286,.104,.058,-.007)
        for s in [-1,1]:
            b.box('Gunmetal',x+s*(w/2-.096),.872,z+.232,.146,.522,.431,-.018)
        with b.at(x,.954,z+.271,pi/2):
            axle(b,'Fire' if garage else 'Birch',0,0,-w/2,w/2,.184,18)
            for j in range(11):
                with b.at(ry=j*TAU/11):
                    b.box('SealRed' if garage else 'Honey',.183,0,0,.027,w-.329,.039,-.005)
    with b.section('Porcelain signs'):
        if garage:
            unit=1+int(x//6) if i==0 else len(h.bays)-int(x//6)
            plate(b,x,.304,z+.614,3.86,.546,h.plaque if x<6 and not i else 'FIRE RESCUE' if not i else 'YARD 0'+str(unit),'Garage' if not i else 'OldOak','Ivory',.286)
            for s in [-1,1]:
                b.box('Gold',x,.159,z+.614+s*.223,3.747,.018,.027,-.004)
                b.box('Gold',x+1.83*s,.159,z+.614,.023,.016,.426,-.003)
            for d in [-1,1]:
                b.turn('Bronze',x+1.537*d,.427,[(z+.166,.07),(z+.448,.038)])
            if not i:
                for s in [-1,1]:
                    a=x+s*2.364
                    b.box('Marsh',a,.264,z-.583,.193,.368,.519,-.022)
                    head='Siren' if s==-1 else 'PearLeaf'
                    for t in (-1,1):
                        axle(b,'Ironwork',a,z-.581+t*.104,.049,.132,.083,10)
                        b.oval(head if t==s else 'Tin',a,.052,z-.581+t*.104,.068,.037,.068)
        else:
            plate(b,x,.383,z+.446,3.031,.401,h.plaque,'PumpBlue','Ivory',.164)
def corners_trim(b,h,i,L):
    for s in [-1,1]:
        pos=.534 if s<0 else L-.534
        # A return uses one chamfered square post and cap. The perpendicular
        # trims join that post without two coincident diagonal faces.
        if i in (0,2):
            b.box(h.line,pos,.534,h.h*.5,.246,.246,h.h-.05,.006)
            if h.icon in ('tower','mess'):
                # Hip corners fall below the eave line. Keep the painted cap under the skirt.
                b.box(h.line,pos,.534,h.h-.013,.326,.326,.052,-.005)
            else:b.box(h.line,pos,.534,h.h+.013,.414,.414,.045,-.006)
        if h.style in ('bond','pier'):
            n=round(h.h/.424)
            for j in range(n):
                d=h.h/n
                w=.337 if (j+i)%2 else .231
                b.box(h.cill,pos-s*.5*(w-.203),.425,(j+.502)*d,w+.018,.137,d-.024,-.006)
        else:
            b.box(h.cill,pos,.403,h.h*.5,.159,.158,h.h-.091,.007)
        b.box('Patina' if i%2 else h.line,pos,.417,h.h-.229,.32,.196,.144 if i%2 else .15,-.007)
    b.box(h.line,L/2,.533,h.h-.097,L-.783,.327,.191 if i%2 else .199,-.006)
    b.box(h.cill,L/2,.429,h.h-.221,L-.709,.225,.088 if i%2 else .094,-.006)
    if i in (1,3):
        for u in (.867,L-.864):
            b.rod('Patina',(u,.309,.342),(u,.309,h.h-.113),.053,10)
            for z in (.496,2.105,h.h-.372):
                b.box('Bronze',u,.373,z,.136,.196,.063,-.008)
            b.pipe('Patina',[(u,.309,.359),(u,.303,.269),(u,.192,.156),(u,.089,.138)],.053,10)
            with b.at(u,.27,h.h-(.239 if h.icon in ('tower','mess') else .149)):
                b.turn('CopperRoof',0,0,[(-.136,.075),(-.052,.138),(.119,.147),(.155,.167)],12)
def shell(b,h):
    floor(b,h)
    for i,(x,y,a,L) in enumerate(walls(h)):
        with b.at(x,y,0,a),b.section(SIDENAMES[i]+' wall'):
            left=.445
            for u,w,low,hi,kind,n in slots(h,i):
                right=u-w*.5
                assert right-left>.193,(h,i,u)
                pier(b,h,i,left,right,Z-.009,h.h)
                if n:
                    pier(b,h,i,right,u+w/2,Z-.009,low)
                    window(b,h,u,w,low,hi,i,n)
                elif kind in ('bay','open'):bay(b,h,i,u,w,hi,kind)
                else:door(b,h,i,u,w,hi,kind)
                pier(b,h,i,right,u+w/2,hi,h.h)
                left=u+w*.5
            pier(b,h,i,left,L-.445,Z-.009,h.h)
            corners_trim(b,h,i,L)
            if i==0:
                if h.icon in ('tower','mess'):
                    plate(b,L/2,.333,2.902,2.177,.462,h.plaque,h.belt,'Ivory',.237)
                    for s in [-1,1]:
                        b.box('Brass',L/2,.212,2.904+s*.178,2.077,.015,.027,-.004)
                if h.icon=='hall':
                    for d in [0]:
                        a=6+d*5.194
                        b.box('Limestone',a,.349,1.963,.292,.254,3.717,-.009)
                        b.box('OatSash',a,.306,3.739,.384,.232,.272,-.01)
                        b.oval('Lamp',a,.193,2.77,.097,.113,.153)
                        b.box('Ironwork',a,.188,2.937,.237,.214,.075,-.012)
                        b.box('Ironwork',a,.2,2.583,.179,.171,.073,-.013)
            if h.bays and i%2:
                for k in range(12):
                    b.box('Calcite',.793+k*.675,.385,h.h-.414,.129,.146,.238,-.012)
def rafter(b,h):
    for x,y,z in h.lamps:
        # Ceiling fixtures are supported on a through-beam.
        b.box('Rafter',x,y,h.h-.069,.156,h.d-.953,.194,-.009)
        b.rod('Gunmetal',(x,y,z),(x,y,h.h),.018,8)
        b.turn('Garage',x,y,[(z,.272),(z+.032,.276),(z+.154,.083),(z+.201,.059)],18)
        b.oval('Lamp',x,y,z-.048,.119,.119,.106,12,8)
        b.band('Gold',x,y,z+.016,.274,.01,20,6)

def gable(b,h,center,width,depth,rise,kind,idx=1):
    # Each roof has its own bargeboards and a capped seam in the common valley.
    half=width/2-.16
    z=h.h
    def top(u):return z+.061+rise*(1-u/half)
    with b.at(center,0,0):
        for i in [0,1]:
            with b.at(0,depth if i else 0,0,pi*i):
                a=width*.5-.407
                b.profile(h.wall,[(-a,z-.146),(a,z-.146),(a,top(a)),(0,top(0)),(-a,top(a))],.439,.652)
                b.box(h.cill,0,.39,z+.016,width-.609,.26,.13,-.009)
                b.box('Garage' if kind=='bay' else 'OldOak',0,.314,z-.047,width-.517,.117,.04,-.004)
                if kind=='hall':
                    # A half-round louvred vent with a keystone at the crown.
                    cz=z+.214;r=.788
                    b.profile('Ironwork',[(r*cos(j*pi/24),cz+r*sin(j*pi/24)) for j in range(25)],.331,.458)
                    hoop(b,h.cill,0,cz,[(r-.021,.411),(r-.021,.247),(r+.128,.247),(r+.128,.451)],24,0,pi,False)
                    b.box('Linen',0,.333,cz,2*r+.437,.251,.083,-.007)
                    for j in range(1,7):
                        x=sqrt(r*r-(j*.108)**2)
                        b.box('Patina',0,.33,cz+j*.108,x*2,.093,.048,-.007)
                    b.box('Gilt',0,.29,cz+r+.053,.174,.182,.211,-.009)
                    if not i:
                        axle(b,'BottleGreen',0,cz+.223,.184,.371,.337,24)
                        torus(b,'Gold',0,.181,cz+.223,.297,.017,24,6)
                        letters(b,'0'+str(idx),0,.179,cz+.213,.24,'Foam',.78,.072)
                elif kind=='bay':
                    with b.at(0,.342,z+.601):
                        axle(b,'Tide',0,0,-.04,.113,.501,27)
                        torus(b,'Brass',0,-.036,0,.459,.016,27)
                        b.rod('Cream',(-.078,-.045,.053),(.192,-.045,.053),.014)
                        b.pipe('Cream',[(.017,-.046,.347),(.017,-.046,-.172)],.021)
                        torus(b,'Cream',.017,-.046,.24,.058,.014,16)
                        b.pipe('Cream',[(-.245,-.046,-.097),(-.143,-.046,-.187),(.017,-.046,-.213),(.174,-.046,-.185),(.261,-.046,-.081)],.028)
                else:
                    for k in (-1,0,1):
                        hh=top(abs(k)*1.18)-z-.109
                        b.box(h.line,k*1.18,.4,z+hh/2+.007,.142,.128,hh,-.007)
        for s in [-1,1]:
            end=s*(half+.028)
            slope(b,'Rafter',0,end,.206,depth-.203,top(0)-.012,top(half)-.012,.191)
            for y in (.221,depth-.221):
                b.beam(h.cill,(0,y,top(0)-.063),(end,y,top(half)-.071),.211 if s<0 else .204,.181,-.013)
                b.beam(h.line,(0,y,top(0)+.034),(end,y,top(half)+.014),.081,.243,-.007)
            b.box('CopperRoof',end,depth*.5,top(half)-.091,.139,depth-.25,.17,-.013)
            for y in [1.211,depth*.5,depth-1.211]:
                b.beam('Rafter',(0,y,top(0)-.246),(s*(half-.134),y,top(half)-.223),.134,.145,-.008)
            n=round((depth-.239)/.553)
            st=(depth-.246)/n
            if kind=='hall':
                for j in range(n):
                    y0=.123+j*st
                    slope(b,('Slate','Slate','SoftSlate','StoneBlue','Slate')[(j+idx)%5],0,end,y0,y0+st,top(0)+.071,top(half)+.048,.104)
                    b.beam('Ridge',(0,y0,top(0)+.077),(end,y0,top(half)+.056),.049,.043,-.005)
                y0=depth-.123
                b.beam('Ridge',(0,y0,top(0)+.077),(end,y0,top(half)+.056),.049,.043,-.005)
            else:
                for j in range(n):
                    y0=.136+j*st
                    for k in range(8):
                        f0=half*max(0,k-.017)/8;f1=half*(k+1)/8
                        stagger=.0014*(k%2)
                        m=(('ClayRed','ClayTile','ApricotTile','ClayTile','ClayRed','Terracotta') if kind=='bay' else
                           ('Wharf','Pier','Wharf','Patina','Wharf','Pier'))[(k*7+j*5+idx+((j+2*k)%5))%6]
                        slope(b,m,s*f0,s*f1,y0+stagger,y0+st-.004-stagger,top(f0)+.038,top(f1)+.074,.108)
        for y in [1.211,depth*.5,depth-1.211]:
            b.box('Rafter',0,y,z-.091,width-.788,.141,.171,-.009)
            b.box('Rafter',0,y,z+rise/2-.133,.116,.137,rise-.091,-.009)
        axle(b,'Ridge' if kind=='hall' else 'Chimney' if kind=='bay' else 'Garage',0,top(0)+.042,.087,depth-.087,.126,16)
        for i in range(8):
            y=(depth-.224)/8*i+.112
            axle(b,'SoftSlate' if kind=='hall' else 'ClayRed' if kind=='bay' else 'Patina',0,top(0)+.042,y,y+.201,.133,14)

def hip(b,x,y,w,d,low,h,mat='Slate',ridge='Ridge',bands=8):
    # Continuous backing beneath lapped rows, including the four diagonal folds.
    span=min(w,d)-.086
    def roof(t,r=0.):return [(x+u,y+v,low+t*h) for u,v in rect(w-t*span+2*r,d-t*span+2*r)]
    b.loft('Rafter',[roof(0),roof(1)])
    for j in range(bands):
        m=(mat,'SoftSlate' if mat=='Slate' else 'CopperRoof',mat,mat)[j%4]
        t0=j/bands
        t1=(j+1)/bands
        b.loft(m,[roof(t0,.129),roof(t1,.072)])
    for (x1,y1,z1),(x2,y2,z2) in zip(roof(0,.129),roof(1,.072)):
        b.rod(ridge,(x1,y1,z1),(x2,y2,z2),.079,9)
    b.box(ridge,x,y,low+h+.026,w-span+.286,d-span+.286,.136,-.036)
    b.box(ridge,x,y,low,w+.253,d+.253,.136,-.019)

def kitchen_roof(b,h):
    w,d=h.w,h.d
    hip(b,w/2,d/2,w-.639,d-.639,h.h-.071,1.718)
    # The stack sits on a single north pitch, clear of both hip seams.
    x,y=6.116,4.092
    def apron(v):return h.h-.071+(d-v-.19)*1.718/((d-.725)/2)+.041
    with b.at(x,y,0,pi/2):
        slope(b,'CopperRoof',-.446,.469,-.428,.428,apron(y-.446),apron(y+.469),.104)
        for s in [-1,1]:
            slope(b,'Ironwork',-.397,.423,s*.304-.029,s*.304+.029,apron(y-.397)+.057,apron(y+.423)+.057,.089)
    b.box('Brick',x,y,h.h+1.607,.563,.569,1.713,-.009)
    b.box('Terracotta',x,y,h.h+2.427,.669,.687,.176,-.007)
    for k in range(3):b.box('BrownBrick',x,y,h.h+1.722+.209*k,.591,.597,.043,-.006)
    for s in [-1,1]:
        b.turn('ClayRed',x+.157*s,y,[(h.h+2.459,.114),(h.h+2.704,.121),(h.h+2.728,.148),(h.h+2.804,.141)],12)
        b.turn('Hearth',x+.157*s,y,[(h.h+2.802,.105),(h.h+2.811,.107)],12)
    for u in (2.82,6.18):
        b.box('TimberRed',u,1.168,h.h+.488,1.321,.913,.879,-.011)
        b.box('Ironwork',u,.734,h.h+.585,1.13,.193,.528,-.011)
        for j in range(5):
            b.box('Patina',u,.625,h.h+.416+j*.079,1.141,.064,.029,-.005)
        hip(b,u,1.161,1.35,1.087,h.h+.89,.438,'Patina','Garage',3)
def clock_face(b,x,y,z):
    axle(b,'DeepSlate',x,z,y,y+.238,.765,36)
    axle(b,'ClockFace',x,z,y-.016,y+.056,.684,36)
    torus(b,'Bronze',x,y,z,.711,.033,36)
    for j,(u,v) in enumerate(ring(12)):
        b.rod('Ink',(x+u*.57,y-.017,z+v*.57),(x+u*.645,y-.017,z+v*.645),.029 if j%3==0 else .018,6)
    for a,l,r in [(.52,.519,.021),(2.578,.408,.032)]:
        b.rod('Night',(x,y-.024,z),(x+l*cos(a),y-.024,z+l*sin(a)),r,7)
    axle(b,'Brass',x,z,y-.066,y,.056,9)
def service_bell(b,r=.366):
    # Bell mouth, interior and return enclosed in one turned wall.
    b.turn('Bronze',0,0,[(r*1.281,r*.18),(r*1.21,r*.458),(r*1.043,r*.592),
       (r*.427,r*.702),(r*.144,r*.881),(r*.106,r*.995),(.031*r,r),(.011*r,r*.882),
       (r*.101,r*.818),(r*.378,r*.645),(r*.966,r*.539),(r*1.123,r*.393),(r*1.15,r*.132)],24)
    b.band('Gold',0,0,.118*r,.961*r,.053*r,24,6)
    b.rod('Iron',(0,0,1.53*r),(0,0,.181*r),.08*r,10)
    b.oval('Gunmetal',0,0,.14*r,.154*r,.154*r,.154*r,12,8)
    b.box('OakDark',0,0,r*1.41,r*1.49,r*.26,.23*r,-.006)
def tower(b,h):
    # Removable roof and an open belfry on a closed, vented clock drum.
    z=h.h
    hip(b,3,3,5.41,5.41,z-.071,1.462,'Patina','Garage',5)
    z+=.533
    b.box('Brick',3,3,z+1.82,3.611,3.611,3.877,.042)
    for u,v,a in [(0,0,0),(6,0,pi/2),(6,6,pi),(0,6,-pi/2)]:
        with b.at(u,v,0,a):
            for x in (1.337,4.663):
                b.box('BrownBrick',x,1.166,z+1.846,.276,.288,3.81,-.009)
                for j in range(8):
                    b.box('RedBrick',x,1.102,z+.28+j*.456,.337,.188,.237,-.009)
            for j in range(4):
                b.box('Paprika',2.647+.397*(j%2),1.191,z+.276+j*.199,.35,.035,.126,-.005)
            b.box('Calcite',3,1.176,z+1.003,3.292,.219,.193,-.007)
            clock_face(b,3,1.017,z+2.295)
            b.box('Calcite',3,1.175,z+3.43,3.429,.238,.178,-.007)
            for x in [1.71,2.355,3,3.646,4.291]:
                b.box('Limestone',x,1.071,z+3.579,.199,.291,.417,-.013)
    a=z+3.811
    b.box('Garage',3,3,a,4.175,4.175,.211,-.047)
    b.box('PaleWood',3,3,a+.079,3.892,3.892,.12,-.012)
    for u,v,t in [(0,0,0),(6,0,pi/2),(6,6,pi),(0,6,-pi/2)]:
        with b.at(u,v,0,t):
            b.box('BottleGreen',1.292,1.292,a+1.101,.252,.252,2.004,-.01)
            b.box('Patina',1.292,1.292,a+.342,.322,.322,.443,-.018)
            b.box('Garage',3,1.293,a+1.907,3.842,.232,.298,-.01)
            for s in (-1,1):
                b.beam('BottleGreen',(3+s*1.616,1.292,a+1.261),(3+s*1.059,1.292,a+1.838),.149,.185,-.006)
            b.box('Garage',3,1.315,a+.526,3.441,.117,.102,-.011)
            for j in range(8):
                b.box('Sage',1.653+j*.384,1.323,a+.311,.047,.047,.416)
    b.box('OldOak',3,3,a+1.683,3.536,.199,.267,-.009)
    with b.at(3,3,a+.314):service_bell(b,.898)
    hip(b,3,3,3.997,3.997,a+1.96,1.844,'Patina','Garage',7)
    b.turn('Brass',3,3,[(a+3.841,.131),(a+4.053,.084),(a+4.608,.033)],12)
    b.oval('Gold',3,3,a+4.037,.136,.136,.149)
    b.profile('Fire',[(3,a+4.192),(3.698,a+4.377),(3,a+4.564)],2.959,3.039)

def building(b,key,fit=True):
    h=HOUSES[key]
    shell(b,h)
    with b.section('Roof · frame'):
        rafter(b,h)
    if h.bays:
        for i,u in enumerate(h.bays):
            with b.section('Roof · bay '+str(i+1)):
                gable(b,h,u,6,h.d,1.505 if h.icon=='hall' else 1.671,h.icon,i+1)
        if len(h.bays)==2:
            with b.section('Roof · valley'):
                b.box('Patina',6,h.d*.5,h.h,.399,h.d-.329,.156,-.017)
                for s in (-1,1):
                    b.box('Ridge',6+.12*s,h.d*.5,h.h+.071,.054,h.d-.343,.196,-.014)
    else:
        with b.section('Roof · '+h.plaque.title()):
            if h.icon=='mess':kitchen_roof(b,h)
            elif h.icon=='tower':tower(b,h)
            else:gable(b,h,h.w/2,h.w,h.d,1.36,h.icon)
    if fit and 'interior' in globals():interior(b,h)
    return b

def interior(b,h):
    def item(fun,label,x,y,az=0,z=0):
        fit_part(b,fun,'Room · '+label,x,y,Z+z,radians(az))
    if h.bays:
        # Cabinets along the partition leave a through lane in the centre of each door.
        if h.icon=='hall':
            item(rack,'Turnout gear',5.636,2.497,-90)
            item(hose_tree,'Return rack',6.375,2.634,90)
            item(workbench,'Tool bench',5.536,6.577,-90)
            item(portable_pump,'Spare pump',6.38,6.419,90)
            item(airpack,'Air bottles',6.383,7.369,90)
            item(bench_park,'Boot bench',5.611,4.472,-90)
            item(box_seat,'Field case',6.373,4.163,90)
            item(radio,'Spare radio',6.378,4.177,90,SEAT-.0005)
        else:
            item(hose_tree,'Hose bay',1.005,5.677,90)
            item(paddle,'Spare oar',1.049,3.31,90)
            item(case,'Kit',1.083,7.031,90)
        item(extinguisher,'Extinguisher',1.022,1.388,80)
        item(flare,'Cone at rear',h.w-1.015,7.47,-90)
        item(line_nozzle,'Spare branch',h.w-1.033,2.044,-90)
    elif h.icon=='mess':
        item(cookline,'Range',2.762,4.872)
        item(kettle,'Kettle',2.241,4.703,0,.9045)
        item(shelf,'Crockery',1.112,3.561,90)
        item(cafe_table,'Table',5.718,3.091)
        for j,(x,y,r) in enumerate([(5.255,2.224,178),(6.116,2.134,199),(5.331,3.952,-7),(6.361,4.067,13)]):
            item(chair,'Seat '+str(j+1),x,y,r)
        item(tea,'First mug',5.16,3.343,0,.767)
        item(tea,'Late mug',6.269,2.808,18,.767)
        item(logbook,'Log',5.313,2.832,6,.767)
        item(bench_park,'Window seat',2.042,1.232,180)
        item(extinguisher,'Fire point',1.058,4.899)
    elif h.icon=='tower':
        item(desk,'Dispatch',2.379,3.598,180)
        item(chair,'Operator chair',2.28,2.824,190)
        item(dispatch_map,'Map',1.972,5.296,0,1.166)
        item(rack,'Locker',1.077,2.065,90)
        item(radio,'Handset',1.597,3.782,180,.812)
        item(workbench,'Instrument table',4.877,2.997,-90)
        item(lantern,'Night light',4.948,2.538,-90,.891)
        item(box_seat,'Files',2.841,4.941)
    else:
        item(dolly,'Slip trolley',2.844,2.946,-90)
        item(rescue_boat,'Launch',2.844,2.946,-90,.461)
        item(workbench,'Workbench',5.227,4.863)
        item(hose_tree,'Rolled hose',7.9,3.598,-90)
        item(pack,'Dry hose',3.509,4.934)
        item(rack,'Door locker',4.97,2.141,90)
        item(board,'Float board',6.52,3.18,90)
        item(paddle,'Long paddle',7.117,3.147,90)
        item(boot_pair,'Waders',6.57,1.631)
        item(extinguisher,'Extinguisher',1.018,3.119,90)
