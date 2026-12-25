"""Four whole buildings. Lot origins include roof overhangs and the front approach."""
from goods import *
from ground import mesh_tile
from math import ceil
from dataclasses import dataclass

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
    doors:float
    lamp:tuple
    icon:str
# Bounds are plot dimensions. The whole eave and door approach stay within the plot.
HOUSES={
    'Cycle-Works':House(9,6,3.63,'Brick','BottleGreen','Wash','Calcite','Garage','bond','WHEELHOUSE',3.18,(4.5,2.94,3.035),'service'),
    'Ferry-Hire':House(6,6,3.27,'PuttyPink','TimberRed','OatSash','Limestone','Chimney','lap','BIKE HIRE',1.54,(3,2.9,2.84),'hire'),
    'Colour-Lab':House(6,6,3.48,'WarmPaper','BlueTile','LightBlue','Plaster','PumpBlue','pier','COLOUR LAB',2.38,(3,2.63,2.959),'paint'),
    'Route-Club':House(6,6,3.25,'Marsh','BayGreen','Wash','Putty','Charcoal','panel','ROUTE CLUB',1.548,(3,2.99,2.695),'club'),
}
Z=.094
wall=.445
inner=.658
SIDENAMES=('Street','Right','Rear','Left')
def walls(h):
    return [(0,0,0,h.w),(h.w,0,pi/2,h.d),(h.w,h.d,pi,h.w),(0,h.d,-pi/2,h.d)]
def floor(b,h):
    with b.section('Floor and foundation'):
        b.block('Granite',.365,h.w-.365,.365,h.d-.365,0,Z-.026,.024)
        b.block('Hearth' if h.icon in ('service','hire') else 'Bed',.37,h.w-.37,.37,h.d-.37,Z-.031,Z-.012,.021)
        b.block('Panel' if h.icon=='service' else 'Hearth',.388,h.w-.388,.388,h.d-.388,Z-.017,Z-.001,.01)
        if h.icon in ('service','club'):
            n=round((h.d-1.2)/.269)
            d=(h.d-1.2)/n
            for i in range(n):
                y=.6+(i+.5)*d
                cuts=[.587,h.w*(.297,.384,.619,.473,.71)[i%5],h.w-.587]
                for j,(x0,x1) in enumerate(zip(cuts,cuts[1:])):
                    m=(['BirchPly','Alder','Cut','Cedar','PaleWood','Alder'] if h.icon=='club' else
                      ['OldOak','Alder','Cedar','Alder','DryWood','Cedar'])[(i+j*2)%6]
                    b.block(m,x0+.001,x1-.001,y-d/2+.001,y+d/2-.001,Z-.016,Z,.004)
        else:
            for j in range(11):
                x=.56+(h.w-1.12)*(j+.5)/11
                for k in range(11):
                    y=.56+(h.d-1.12)*(k+.5)/11
                    m=('SageTile' if h.icon=='hire' else 'Rain') if (j+k)%2 else ('Porcelain' if h.icon=='hire' else 'Limestone')
                    b.box(m,x,y,Z-.009,(h.w-1.12)/11-.004,(h.d-1.12)/11-.004,.018,.006)
        for i,(u,v,t,L) in enumerate(walls(h)):
            with b.at(u,v,0,t):
                b.block(h.cill,.387,L-.387,.378,.548,.019,Z-.004,.01)
def panel(b,h,i,a,d,lo,hi):
    if hi-lo<.006 or d-a<.006:return
    b.block(h.wall,a,d,wall,inner,lo,hi)
    # Inner plaster backing, skirting and kick rail end at the openings.
    b.block('Wash' if h.style!='pier' else 'Plaster',a+.001,d-.001,inner-.008,inner+.009,lo,hi)
    if lo<.15 and hi>.28:
        b.block(h.belt,a,d,.401,.671,.081,.217)
        b.block(h.cill,a,d,.377,.464,.217,.271,.004)
        b.block(h.belt,a,d,.414,.489,.268,.341,.005)
        if h.style=='bond':
            b.block('Garage',a,d,.423,.449,.337,min(.674,hi))
            b.block('Patina',a,d,.406,.448,.636,min(.692,hi))
    if h.style=='lap':
        for j in range(14):
            z=.328+j*.206
            if lo+.01<z<hi-.009:b.block('ClayTile',a+.003,d-.003,.43,.453,z-.009,z+.008)
    if h.style=='panel':
        if lo<.12 and hi>.43:
            b.block('BayGreen',a,d,.415,.448,.318,min(.822,hi))
            for j in range(max(1,int((d-a)/.17))):
                b.box('Rail',a+.068+j*.17,.411,.556,.022,.031,.457,.003)
            b.block('Rail',a,d,.405,.448,.764,.814)
    if h.style=='bond':
        # Stagger the reveals. Only the weather side is dressed in brick.
        for j in range(4,20):
            z=.032+j*.177
            lo1=max(lo,z+.004)
            hi1=min(hi,z+.168)
            if hi1-lo1<.051:continue
            for k in range(-1,26):
                left=k*.38+(j%2)*.19
                a1=max(a+.003,left+.006);d1=min(d-.003,left+.374)
                if d1-a1<.048:continue
                if (k+2*j)%7==2 or (k+3*j)%13==1 or j in (4,15,16,17):
                    b.block(('RedBrick','BrownBrick','AshBrick','Paprika','LightBrick')[(j+5*k+i)%5],a1,d1,.432,.45,lo1,hi1,.006)
    if h.style=='pier':
        b.block('Plaster',a,d,.434,.446,lo,hi)
        if lo<.12 and hi>.55:
            b.block('PaintBoard',a,d,.424,.447,.332,min(.877,hi))
            b.block('BlueTile',a,d,.416,.445,.727,.763)
    if d-a>1.12 and lo>.77 and hi>2.89:
        b.block(h.line,a,d,.404,.45,hi-.129,hi-.054)
def window(b,h,x,w,z0,z1,i,cols=2,high=False):
    # Glass sits inside a physical opening. The sash has an interior bead as well.
    hh=z1-z0;mid=(z1+z0)*.5
    with b.section('Glazing'):
        b.box('Pane',x,.535,mid,w-.063,.009,hh-.068)
    with b.section(SIDENAMES[i]+' trim'):
        for s in (-1,1):
            xx=x+s*(w*.5-.036)
            b.box(h.line,xx,.526,mid,.109,.233,hh+.011,.005)
            b.box(h.sash,xx-s*.062,.513,mid,.056,.112,hh-.067,.006)
            b.box(h.line,x+s*(w*.5+.018),.406,mid,.103,.089,hh+.062,.009)
            b.box(h.belt if i else h.cill,xx,.667,mid,.113,.048,hh+.094,.004)
            z=mid+s*(hh*.5-.029)
            b.box(h.line,x,.522,z,w+.051,.193,.093,.006)
            b.box(h.sash,x,.504,z-.048*s,w-.105,.083,.054,.003)
            b.box(h.line,x,.424,z+.046*s,w+.193,.107,.117,.005)
            b.box(h.belt,x,.659,z,w+.139,.062,.139,.007)
        cross=z0+hh*(.682 if not high else .52)
        if hh>1.21:b.box(h.sash,x,.523,cross,w-.113,.077,.044,.003)
        for j in range(1,cols):
            xx=x+w*(j/cols-.5)
            b.box(h.sash,xx,.517,mid,.042 if not high else .037,.082,hh-.11,.004)
        b.box(h.cill,x,.404,z0-.053,w+.294,.321,.095,-.013)
        b.box(h.line,x,.67,z0-.045,w+.197,.144,.085,.005)
        if i==0 or h.style=='bond':
            b.box(h.cill,x,.389,z1+.111,w+.321,.22,.112,-.009)
            if h.style=='bond':
                for s in (-1,1):b.box('Calcite',x+s*(w/2-.07),.385,z0-.159,.159,.119,.165,-.012)
        if i==0 and h.style=='panel':
            for s in (-1,1):
                b.box('Gold',x+s*w*.37,.286,z0-.05,.094,.132,.05,.009)
def slider(b,h,x,w,z1,s):
    # Each leaf runs behind the header and outside the weather plane.
    with b.at(x+s*(w*.75+.076),.212,Z+.018):
        half=w*.5-.026
        h1=z1-Z
        b.box(h.line,0,0,.681,half,.085,1.362,.011)
        for k in (-1,1):b.box(h.line,k*(half*.5-.046),0,(1.294+h1)/2,.092,.084,h1-1.318,.004)
        b.box(h.line,0,0,h1-.094,half,.083,.156,.007)
        for z in [1.35,1.806,2.211]:b.box(h.line,0,0,z,half,.069,.051,.004)
        for k in (-1,1):b.box(h.line,k*half/6,0,1.785,.049,.077,.926,.004)
        for k in range(6):b.box('BlueTile' if k%3 else 'PumpBlue',-half*.416+k*half/6,-.046,.67,.157,.027,1.276,.005)
        b.box('Tin',0,-.055,h1-.105,half+.036,.056,.105,.008)
        with b.section('Door glass'):b.box('Pane',0,0,1.79,half-.076,.009,.892)
        b.rod('Brass',(-s*.392*half,-.055,.867),(-s*.392*half,-.055,1.166),.024,9)
        for k in (-1,1):
            b.box('Hub',half*.35*k,.018,h1+.027,.062,.069,.226,.006)
            axle(b,'Gunmetal',half*.35*k,h1+.118,-.042,.052,.064,12)
def entrance(b,h,x,w,z1,i,main=True):
    low=Z
    with b.section(SIDENAMES[i]+' doorway'):
        for s in (-1,1):
            xx=x+s*(w/2+.021)
            b.box(h.line,xx,.527,(low+z1)/2,.15,.294,z1-low+.04,.01)
            b.box(h.cill,xx,.365,(low+z1)/2,.155,.103,z1-low+.016,.012)
            b.box(h.belt,xx,.657,(low+z1)/2,.113,.074,z1-low+.096,.004)
            if main:
                b.box(h.belt,xx,.366,.253,.198,.167,.373,.01)
                b.box(h.belt,xx,.395,z1-.06,.219,.183,.242,.015)
        b.box(h.line,x,.525,z1+.003,w+.221,.286,.179,.011)
        b.box(h.cill,x,.37,z1+.123,w+.332,.163,.098,-.01)
        b.box(h.belt,x,.67,z1,w+.221,.069,.188,.009)
        b.box('Limestone',x,.498,Z-.024,w-.063,.378,.051,.006)
        b.box('Brass',x,.456,Z-.002,w-.08,.087,.009,.003)
        for k in range(5):
            scratch(b,(x+.059*k-.141,.454-.005*(k%3)),Z+.0026,(-.14+.18*k),.068,.003,'Oiled')
        if main:
            xy=[(x-w/2+.027,.014,.007),(x+w/2-.027,.014,.007),
                (x+w/2-.027,.382,Z),(x-w/2+.027,.382,Z)]
            b.loft(h.cill,[[(a,d,0) for a,d,z in xy],xy])
            for k in range(4):
                y=.06+.078*k
                b.box('Granite',x,y,.007+(y-.014)*(Z-.007)/.368,w-.146,.013,.006,.002)
        else:b.box('Granite',x,.243,.035,w+.195,.33,.07,.028)
        if main and h.style=='pier':
            b.box('Iron',x,.21,z1+.216,4.876,.052,.069,.008)
            for xx in (x-2.342,x+2.342,x):
                b.box('Hub',xx,.322,z1+.216,.063,.261,.093,.007)
            for s in (-1,1):slider(b,h,x,w,z1,s)
        elif main and h.style=='bond':
            # Raised roller shutter and end guides. The opening stays completely clear.
            b.rod('Garage',(x-w/2-.07,.76,z1+.057),(x+w/2+.07,.76,z1+.057),.199,20)
            for j in range(4):b.box('Verdigris',x,.614,z1-.017-j*.047,w-.101,.077,.043,.006)
            for s in (-1,1):b.box('Iron',x+s*(w/2-.051),.627,(low+z1)*.5,.045,.083,z1-low,.005)
        else:
            # The street leaves are opened inwards, the back entry is fitted shut.
            for s in ((-1,1) if main else (1,)):
                leaf=w*.5-.073 if main else w-.107
                with b.at(x+s*(w/2-.061),.632 if main else .536,low+.005,az=-s*(pi/2+.059) if main else 0):
                    u=-s*leaf*.5
                    ht=z1-Z-.093
                    b.box(h.line,u,0,.409,leaf,.092,.822,.003)
                    b.box(h.belt,u,-.049,.427,leaf-.146,.023,.597,.009)
                    b.box(h.belt,u,.047,.427,leaf-.146,.023,.597,.009)
                    for v in (-1,1):b.box(h.line,u+(leaf/2-.046)*v,0,ht*.5,.096,.105,ht,.007)
                    b.box(h.line,u,0,.834,leaf,.1,.097,.004)
                    b.box(h.line,u,0,ht-.063,leaf,.108,.125,.007)
                    top=ht-.117
                    for xx in (u,):
                        b.box(h.sash,xx,.001,(.817+top)*.5,.043,.067,top-.817,.003)
                    b.box(h.sash,u,0,1.592,leaf-.142,.071,.042,.002)
                    with b.section('Door glass'):
                        b.box('Pane',u,0,(.857+top)*.5,leaf-.125,.009,top-.837)
                    for xx in (-.067,.067):
                        axle(b,'Brass',-s*(leaf-.056),.966,0,xx,.019,10)
                        b.oval('Brass',-s*(leaf-.056),xx,.966,.035,.029,.031)
                    for zz in (.297,1.688):b.turn('Bronze',0,0,[(zz,.031),(zz+.124,.03)],10)
def bays(h,i,L):
    p=[]
    if i==0:
        p=[(L/2,h.doors,0,2.791 if h.icon=='service' else 2.464,0)]
        if h.style=='pier':return p
        x=1.566 if h.icon=='service' else 1.436
        w=1.913 if h.icon=='service' else 1.296
        return p+[(u,w,.85 if h.style=='panel' else .742,2.586 if h.icon=='service' else 2.416,4 if L==9 else 3) for u in [x,L-x]]
    if i==2:
        door=1.354 if h.icon!='paint' else L-1.354
        p=[(door,1.06,0,2.279,0)]
        locs=[4.682,6.942] if L==9 else [1.692 if h.icon=='paint' else 4.301]
        return p+[(xx,1.49 if L==9 else 1.188,1.132,2.476,3) for xx in locs]
    if h.icon=='service':
        return [(1.798,1.656,1.127,2.509,3),(4.107,1.732,.926,2.511,3)] if i==1 else [(3,3.631,1.89,2.854,6)]
    if h.icon=='hire':return [(1.794,1.317,.963,2.429,2),(4.23,1.286,.963,2.429,2)] if i==3 else [(2.971,2.364,1.336,2.558,4)]
    if h.icon=='paint':return [(3,3.766,1.537 if i==1 else 1.902,2.892,6)]
    return [(1.77,1.658,.899,2.499,3),(4.184,1.649,.899,2.499,3)]
def body(b,h):
    floor(b,h)
    for i,(u,v,t,L) in enumerate(walls(h)):
        with b.section(SIDENAMES[i]+' wall'),b.at(u,v,0,t):
            openings=sorted(bays(h,i,L))
            start=wall if i%2==0 else inner
            end=L-start
            for x,w,z0,z1,cols in openings:
                a,d=x-.5*w,x+.5*w
                assert a>=start-.0001 and d<=end+.0001,(i,x,a,start,d,end)
                panel(b,h,i,start,a,Z-.014,h.h)
                if cols:
                    panel(b,h,i,a,d,Z-.014,z0)
                    window(b,h,x,w,z0,z1,i,cols,z1-z0<1.18)
                else:entrance(b,h,x,w,z1,i,i==0)
                panel(b,h,i,a,d,z1,h.h)
                start=d
            panel(b,h,i,start,end,Z-.014,h.h)
            b.box(h.line,L*.5,.464,h.h-.07,L-.731,.214,.137,.009)
            b.box(h.line,L*.5,.514,h.h+.004,L-(.69 if i%2==0 else 1.346),.328,.013,.009)
            b.box(h.cill,L*.5,.401,h.h-.184,L-.757,.137,.093,.006)
            if h.icon in ('paint','service','club'):
                for x in [L-.553,.553]:
                    b.box(h.line if h.style=='panel' else h.cill,x,.431,(h.h-.022)/2,.246,.166,h.h-.096,.009)
                    b.box(h.belt,x,.405,.302,.286,.216,.492,.012)
                    b.box(h.line,x,.404,h.h-.303,.269,.201,.208,-.013)
                    if h.style=='pier':
                        for k in range(9):b.box('BlueTile',x,.341,.721+.277*k,.264,.039,.052,.005)
            if h.style=='lap':
                for x in (.534,L-.534):b.box('Wash',x,.45,h.h*.493,.226,.163,h.h-.125,.006)
            # Rain heads terminate on both rear side corners. Their hoops reach the masonry.
            if i in (1,3):
                x=L-.897 if i==1 else .921
                head=h.h-({'hire':.146,'paint':.07,'club':.062,'service':.05}[h.icon])
                b.pipe('PumpBlue',[(x,.229,.142),(x,.348,.292),(x,.348,h.h-.445),(x,.309,head-.095),(x,.249,head-.048)],
                           .047,12)
                b.turn('Tin',x,.249,[(head-.106,.061),(head-.038,.087),(head+.016,.092)],14)
                for z in [.38,h.h*.51,h.h-.486]:
                    b.band('Hub',x,.348,z,.048,.011,12)
                    b.rod('Iron',(x,.347,z),(x,.47,z),.015,8)
    return b


def deck_sheet(b,m,a,d,z0,z1,y0,y1,t=.09):
    b.profile(m,[(a,z0-t),(d,z1-t),(d,z1),(a,z0)],y0,y1)
def service_roof(b,h):
    z=h.h
    with b.section('Roof · north lights'):
        with b.at(h.w,0,0,pi/2):
            for i,(a,d,q) in enumerate([(.387,2.881,1.288),(2.919,5.51,1.401)]):
                # The two saw teeth discharge to independent continuous gutters.
                low=z+.063
                high=z+q
                x0=.232;x1=h.w-.232
                for y in (.45,h.w-.646):
                    b.profile('Brick',[(a,z-.043),(d,z-.043),(d,high-.051),(a,low-.032)],y,y+.195)
                deck_sheet(b,'CopperRoof',a-.042,d+.046,low-.023,high+.021,x0,x1,.114)
                for i2 in range(17):
                    y=.324+(x1-.4)*i2/16
                    b.beam('Patina',(a-.037,y,low-.008),(d+.044,y,high+.041),.037,.044,.004)
                    if i2%4==0:
                        b.beam('Rail',(a,y,low-.099),(d,y,high-.109),.095,.143,.005)
                for y in [.39,h.w-.39]:
                    b.beam('Patina',(a-.045,y,low-.048),(d+.063,y,high+.007),.117,.151,.004)
                b.box('Ridge',d+.023,h.w*.5,high-.011,.124,h.w-.363,.137,.009)
                b.box('Patina',d+.016,h.w*.5,high+.062,.168,h.w-.338,.048,.009)
                b.box('Ridge',a,h.w*.5,low-.022,.146,h.w-.432,.148,.009)
                b.box('BayGreen',d-.044,h.w*.5,z+.078,.144,h.w-.89,.168,.006)
                b.box('BayGreen',d-.044,h.w*.5,high-.119,.13,h.w-.86,.158,.011)
                b.box('Pane',d-.035,h.w*.5,(z+high)*.5,.014,h.w-1.06,high-z-.178)
                for j in range(13):
                    y=.555+j*(h.w-1.11)/12
                    b.box('Sash',d-.053,y,(high+z)*.5,.097,.073,q-.207,.006)
                b.box('Patina',d+.009,h.w*.5,(z+high)*.5,.077,h.w-.928,.058,.004)
            b.box('Ridge',2.894,h.w/2,z,.347,h.w-.365,.103,.015)
            b.box('CopperRoof',5.532,h.w/2,z+.046,.352,h.w-.435,.131,.015)
        for x in (.368,h.w-.368):
            b.box('CopperRoof',x,h.d/2,z-.017,.32,h.d-.587,.122,.009)
            b.box('Patina',x,h.d/2,z+.048,.348,h.d-.57,.055,.009)
        for y in (.598,2.852,5.384):
            b.box('BayGreen',h.w/2,y,z-.112,h.w-1.03,.138,.236,.006)
            for s in (-1,1):
                b.beam('BayGreen',(h.w/2+s*(h.w/2-.597),y,z-.799),(h.w/2+s*(h.w/2-1.419),y,z-.166),.114,.108,.004)
    with b.section('Street sign'):
        b.box('Bronze',4.5,.458,3.86,8.155,.267,.831,.032)
        b.box('BottleGreen',4.5,.351,3.677,8.236,.189,1.048,.022)
        b.box('Well',4.5,.243,3.669,7.965,.052,.857,.018)
        for s in (-1,1):
            b.box('Gold',4.5,.202,3.671+s*.396,7.952,.04,.031,.005)
            b.box('Patina',4.5,.336,3.683+s*.533,8.362,.316,.085,.017)
            b.box('Gilt',4.5+3.973*s,.203,3.67,.038,.041,.789,.003)
            bike_badge(b,4.5+3.066*s,.204,3.686,1.559,'Gilt',True)
        letters(b,'WHEELHOUSE',4.5,.194,3.663,.508,'Sash',.724,.079,.33)
        b.box('BayGreen',4.5,.258,4.283,3.141,.184,.239,.027)
        b.box('Gilt',4.5,.267,4.402,3.245,.193,.046,.009)
        letters(b,'CYCLE WORKS',4.5,.163,4.286,.132,'Gilt',.876,.083,.437)
        for x in (1.516,4.5,7.484):
            # Compact shaded luminaires stay inside the plot.
            b.rod('Iron',(x,.242,3.149),(x,.125,3.057),.019,10)
            b.turn('Iron',x,.134,[(3.019,.106),(3.049,.077),(3.09,.033)],16)
            b.oval('Lamp',x,.134,3.016,.068,.068,.041,12,6)
        for x in (1.565,7.435):
            plate(b,x,.302,.494,1.766,.256,'REPAIRS' if x<3 else 'PARTS','Rail','Sash',.279)
    with b.section('Street hardware'):
        for j in (0,1):
            x=2.764 if not j else 6.235
            b.box('Tide',x,.324,1.38,.132,.122,1.384,.007)
            for k in range(3):b.box('Gold',x,.259,.86+.087*k,.128,.021,.043,.005)
        b.box('Silver',6.296,.248,1.304,.184,.106,.22,.015)
        for k in [0,1]:axle(b,'PaintLeaf' if k else 'Fire',6.317,1.256+.093*k,.179,.21,.025,10)
def pitched(b,h):
    z=h.h
    ridge=z+1.637
    def curve(x):return z-.077+(ridge-z+.077)*(1-abs(3-x)/2.823)
    with b.section('Roof · clay tiles'):
        for y in (wall,6-inner):
            b.profile('TimberRed',[(.429,z-.065),(5.571,z-.065),(3,ridge-.039)],y,y+.215)
        for i in range(2):
            a=.177 if not i else 5.823
            low=curve(a)
            deck_sheet(b,'RidgeRed',a,3.,low,ridge,.143,5.852,.125)
            for j in range(10):
                u=a+(3-a)*(j+.007)/10;v=a+(3-a)*(j+1.024)/10
                if j==9:v=3
                for k in range(12):
                    y=.153+k*.474
                    deck_sheet(b,('ClayRed','ApricotTile','ClayTile','ClayRed','ClayTile')[(k+3*j+i)%5],
                            u,v,curve(u)+.064,curve(v)+.02,y,y+.47,.061)
            for y in [.209,5.791]:
                b.beam('OatSash',(a,y,low-.051),(3,y,ridge-.042),.189,.192,.012)
            b.box('Patina',a,3,low-.096,.147,5.799,.146,.016)
            for k in range(10):
                y=.467+.565*k
                b.beam('Rafter',(a,y,low-.136),(3,y,ridge-.136),.09,.084,.01)
        b.rod('RidgeRed',(3,.103,ridge+.021),(3,5.897,ridge+.021),.11,12)
        for k in range(12):
            b.rod('ClayRed',(3,.107+k*.48,ridge+.025),(3,.107+k*.48+.475,ridge+.025),.124,14)
        for y in (.38,5.61):
            b.box('Rafter',3,y,z+.041,5.263,.156,.158,.009)
            for x in (1.831,3,4.169):
                zz=curve(x)
                b.box('OatSash',x,y,(z+zz)*.5,.112,.187,zz-z-.124,.007)
        for y in [1.019,3,4.982]:
            b.box('Rafter',3,y,z+.023,5.048,.132,.171,.006)
            b.box('Rafter',3,y,z+.827,.127,.141,1.434,.006)
        axle(b,'Well',3,z+.669,.253,.364,.448,32)
        torus(b,'Gilt',3,.263,z+.669,.432,.031,32,7)
        bike_badge(b,3,.242,z+.672,1.094,'Sash')
    with b.section('Street sign'):
        b.box('Well',3,.396,2.969,3.869,.201,.461,.018)
        for s in (-1,1):
            b.box('Gold',3,.294,2.967+.197*s,3.766,.039,.031,.004)
        letters(b,'BIKE HIRE',3,.283,2.962,.25,'Wash',.779,.083,.346)
        for x in [1.431,4.569]:
            for s in [-1,1]:
                b.rod('Tin',(x+.737*s,.41,2.15),(x+.737*s,.079,2.382),.017,8)
                b.rod('Tin',(x+.737*s,.409,2.619),(x+.737*s,.079,2.38),.017,8)
                b.oval('Brass',x+.737*s,.073,2.377,.027,.029,.027,8,6)
            b.rod('Well',(x-.791,.079,2.382),(x+.791,.079,2.382),.018)
            for j in range(9):
                x0=x-.791+j*1.582/9
                m='SnowWhite' if j%2 else 'Tide'
                with b.at(x0,.083,2.385,pi/2):
                    deck_sheet(b,m,0,.337,.015,.246,-1.582/9,.0,.029)
                a=x0+.08789
                b.profile(m,[(x0,2.396),(x0+.1757,2.396)]+[(a+.08785*cos(i*pi/8),2.323-.066*sin(i*pi/8)) for i in range(9)],.057,.088)
def paint_roof(b,h):
    z=h.h
    with b.section('Roof · monitor'):
        for j in range(2):
            a=.214 if not j else 5.786;d=2.083 if not j else 3.917
            wl=z+.037;rh=z+.65
            deck_sheet(b,'SoftSlate',a,d,wl,rh,.251,5.749,.111)
            for i in range(16):
                y=.281+i*.362
                b.beam('Tin',(a,y,wl+.012),(d,y,rh+.012),.043,.039,.005)
            b.box('DeepSlate',a,3,wl-.057,.127,5.625,.162,.009)
            for y in (.44,5.37):
                p=.448 if not j else 5.552
                b.profile('Plaster',[(p,z-.046),(d,z-.046),(d,rh-.056),(p,wl+.028)],y,y+.196)
            b.box('BlueTile',d,3,z+.716,.114,5.378,.202,.008)
            b.box('PaintBoard',d,3,z+1.26,.108,5.366,.172,.014)
            b.box('Pane',d,3,z+1.043,.011,5.14,.534)
            for i in range(9):
                b.box('BlueTile',d,.455+i*.636,z+1.004,.122,.104,.565,.004)
            y=.541 if not j else 5.459
            b.box('BlueTile',3,y,z+.523,1.93,.218,1.108,.006)
            b.box('DeepSlate',3,y,z+1.169,1.936,.227,.31,.006)
            for k in range(4):b.box('Tin',3,y-.122+.244*j,z+.354+k*.123,1.45,.058,.063,.01)
            d1=d-.147 if not j else d+.147
            deck_sheet(b,'Ridge',d1,3,z+1.354,z+1.556,.285,5.712,.117)
            for i in range(11):
                y=.308+i*.537
                b.beam('SoftSlate',(d1,y,z+1.372),(3,y,z+1.569),.051,.042,.005)
            for y in (.44,5.37):b.profile('DeepSlate',[(d1,z+1.24),(3,z+1.24),(3,z+1.534),(d1,z+1.314)],y,y+.195)
        b.box('Tin',3,3,z+1.532,.117,5.504,.11,.011)
        for y in (.535,3,5.465):b.box('PumpBlue',3,y,z-.093,5.188,.158,.198,.005)
        # Attached vent cap and flashing above the low side of the roof.
        x=4.82;y=4.271
        b.turn('Gunmetal',x,y,[(z+.126,.27),(z+.529,.235)],16)
        b.turn('Tin',x,y,[(z+.478,.203),(z+1.06,.203)],16)
        for j in range(3):b.turn('BlueTile',x,y,[(z+.797+j*.111,.291),(z+.889+j*.111,.204)],16)
        b.turn('Gunmetal',x,y,[(z+1.087,.315),(z+1.157,.314),(z+1.225,.155)],16)
    with b.section('Street sign'):
        b.box('BlueTile',3,.386,3.026,3.894,.176,.471,.015)
        letters(b,'COLOUR LAB',3,.287,3.041,.246,'Cream',.718,.082,.314)
        for j in range(5):
            for x in [.987,5.013]:
                b.box(['PaintBlue','PaintLeaf','PaintGold','ClayRed','Poppy'][j],x+(j-2)*.092,.387,3.024,.084,.181,.408,.01)


def dial(b,x,y,z,r=.446):
    axle(b,'Well',x,z,y-.021,y+.129,r,40)
    axle(b,'ClockFace',x,z,y-.049,y,r*.911,40)
    torus(b,'Gold',x,y-.044,z,r*.928,.029,40,7)
    for k in range(12):
        a=k*TAU/12
        b.rod('Hearth',radial(x,y-.051,z,r*.637,a),radial(x,y-.051,z,r*.821,a),.014 if k%3 else .021,7)
    b.rod('Charcoal',(x,y-.062,z),radial(x,y-.061,z,r*.671,radians(27)),.015,8)
    b.rod('Charcoal',(x,y-.063,z),radial(x,y-.064,z,r*.543,radians(145)),.019,8)
    axle(b,'Well',x,z,y-.084,y-.045,.042,12)
def club_roof(b,h):
    z=h.h
    with b.section('Roof · clock tower'):
        def sq(mat,levels,cy=3,cx=3,c=.036):
            b.loft(mat,[[(cx+x,cy+y,z+a) for x,y in rect(w,w,c)] for a,w in levels])
        sq('Ridge',[(-.108,5.552),(.013,5.605),(.073,5.557)])
        sq('CopperRoof',[(.04,5.698),(.169,5.501),(1.174,1.726)])
        for i in range(4):
            with b.at(3,3,0,az=i*pi/2):
                for x in (-.766,-.512,-.256,0,.256,.512,.766):
                    b.beam('Patina',(x*2.765,-2.765,z+.176),(x*.85,-.85,z+1.197),.052,.035,.005)
                b.beam('Patina',(-2.81,-2.81,z+.104),(-.83,-.83,z+1.2),.096,.081,.014)
                for k in range(5):
                    a=(k+.48)/5
                    b.box('Patina',0,-(2.751-1.888*a),z+.172+1.005*a,5.502-3.776*a,.05,.036,.004)
        sq('Patina',[(1.092,1.837),(1.246,1.903),(1.28,1.757)])
        sq('Well',[(1.216,1.517),(2.471,1.515)])
        sq('Verdigris',[(1.271,1.72),(1.391,1.702)])
        sq('Patina',[(2.438,1.743),(2.511,1.861)])
        sq('CopperRoof',[(2.481,1.966),(2.571,1.942),(2.842,1.19),(3.211,.444),(3.382,.267)])
        for i in range(4):
            with b.at(3,3,0,az=pi/2*i):
                for s in (-1,1):
                    b.box('Calcite',s*.651,-.751,z+1.93,.11,.119,1.113,.014)
                    b.box('Gilt',s*.659,-.78,z+2.402,.142,.122,.095,.01)
                dial(b,0,-.773,z+1.922,.481)
                b.pipe('Patina',[(-.954,-.954,z+2.546),(-.598,-.598,z+2.84),(-.224,-.224,z+3.224),(-.127,-.127,z+3.362)],.031,8)
        b.turn('Brass',3,3,[(z+3.321,.127),(z+3.534,.085),(z+3.864,.029)],12)
        b.oval('Gold',3,3,z+3.647,.119,.119,.122,12,6)
        b.profile('Gold',[(3,z+3.776),(3,z+4.071),(3.641,z+3.982)],2.968,3.032)
        for y in (1.671,3,4.329):
            b.box('Rafter',3,y,z-.136,4.97,.173,.189,.007)
    with b.section('Street sign'):
        b.box('Honey',3,.404,2.78,3.115,.224,.451,.013)
        b.box('Well',3,.283,2.78,3.041,.046,.39,.007)
        letters(b,'ROUTE CLUB',3,.245,2.781,.211,'Cream',.767,.079,.336)
        for x in (1.096,4.904):
            b.box('Well',x,.408,2.793,.617,.191,.309,.021)
            b.rod('Vanilla',(x-.204,.304,2.79),(x+.208,.304,2.79),.017,8)
            for s in (-1,1):b.rod('Vanilla',(x+.08,.304,2.88-.09*(1+s)),(x+.208,.304,2.79),.017,8)
def building(b,key,fit=True):
    h=HOUSES[key]
    body(b,h)
    dict(service=service_roof,hire=pitched,paint=paint_roof,club=club_roof)[h.icon](b,h)
    if fit:interior(b,h)
    return b
def works(b):return building(b,'Cycle-Works')
def hire(b):return building(b,'Ferry-Hire')
def lab(b):return building(b,'Colour-Lab')
def club(b):return building(b,'Route-Club')


def add_fit(b,part,label,x,y,z=0,az=0):
    """Bake a furnished layer. Keep the same asset editable in the independent part library."""
    loc=pose(x,y,z+Z,az)
    src=part(Builder())
    with b.at(matrix=loc),b.section('Room · '+label):
        for layer,(vs,fs,ids,sm,slots) in src.layers.items():
            pts,faces,colors,normals,materials=b.layers.setdefault(b.layer,([],[],[],[],{}))
            idx=len(pts)
            pts.extend(b.matrix@v for v in vs)
            faces.extend([tuple(i+idx for i in f) for f in fs])
            mapping={i:materials.setdefault(name,len(materials)) for name,i in slots.items()}
            colors.extend(mapping[i] for i in ids);normals.extend(sm)
    b.hints.setdefault('furniture',[]).append((label,part.__name__,(x,y,z+Z),az))
def place_bench(b,x,y,yaw,title='Workbench',true=True):
    a=pose(x,y,0,yaw)
    def putpart(fn,label,u,v,z=BENCH,ang=0):
        p=a@Vector((u,v,z))
        add_fit(b,fn,label,*p,az=yaw+ang)
    putpart(bench,title,0,0,0)
    putpart(pegboard,'Tools',0,.368)
    if true:
        putpart(stand_truer,'Wheel jig',.643,-.035)
        putpart(spare,'Wheel jig',.643,-.035,.914+.111)
        putpart(vice,'Bench vice',-.869,-.144)
        putpart(pliers,'Tools',-.558,-.213,BENCH,.163)
        putpart(repair_tin,'Patches',-.126,-.034)
        putpart(folded_tube,'Patches',.301,.029,.166973)
    else:
        for j,ink in enumerate(('Fire','PaintBlue','PaintGold','Tide')):
            putpart(lambda source,col=ink:paintpot(source,col),'Paint tins',-.818+.299*j,-.019)
        putpart(helmet,'Drying helmet',.741,-.039)
def bell_lamps(b,h):
    # Lighting meshes do not require an environment texture.
    z=h.h
    with b.section('Roof · pendants'):
        for x in ((2.232,6.748) if h.w==9 else (1.844,4.156)):
            y=2.852 if h.icon=='service' else 3.
            if h.icon=='paint': y=3.
            zz=z-(.58 if h.icon=='service' else .521)
            b.turn('Ink',x,y,[(zz,.03),(z+.031,.015)],9)
            b.turn('Brass',x,y,[(z-.2,.049),(z-.176,.092),(z-.162,.093)],12)
            b.turn('Garage' if h.icon=='service' else 'Hearth',x,y,[(zz-.018,.228),(zz+.009,.23),(zz+.102,.088),(zz+.125,.043)],18)
            b.oval('Filament',x,y,zz-.031,.115,.115,.067,14,7)
            b.band('Gilt',x,y,zz-.006,.227,.011,18,5)
def interior(b,h):
    bell_lamps(b,h)
    if h.icon=='service':
        place_bench(b,1.215,3.481,pi/2)
        add_fit(b,pump,'Floor pump',1.803,2.188,0,.079)
        add_fit(b,roller_seat,'Shop stool',2.178,3.513)
        add_fit(b,wheel_bin,'Tyre stock',3.571,4.771)
        add_fit(b,cabinet,'Parts bins',5.986,4.896)
        add_fit(b,folded_tube,'Tube',6.351,4.877,1.4985)
        add_fit(b,oil,'Lubricant',5.779,4.892,1.4985)
        add_fit(b,oil,'Lubricant',5.561,4.884,1.4985)
        add_fit(b,paint_cart,'Tool cart',7.747,2.986,0,-pi/2)
        add_fit(b,lambda dst:compose(Spec.preset('FOLD'))[0],'Display cycle',6.391,1.416,0,.046)
        add_fit(b,frame_rack,'Spare frame',5.916,3.128,0,-pi/2)
    if h.icon=='hire':
        add_fit(b,counter,'Counter',2.044,3.323)
        add_fit(b,desk_bell,'Counter bell',2.828,3.131,1.0315)
        add_fit(b,routes,'Ledger',2.152,3.406,1.0315,.198)
        add_fit(b,pamphlet,'Maps',1.343,3.24,1.0315)
        add_fit(b,key_board,'Key rack',3.233,5.2901,1.061)
        add_fit(b,roller_seat,'Cash desk stool',1.945,4.201)
        add_fit(b,helmet_tree,'Loan helmets',4.724,1.663,0,-.407)
        add_fit(b,lambda dst:compose(replace(Spec.preset('BELL'),load='NONE',paint='TIDE'))[0],
                'Hire cycle',4.753,2.794,0,pi/2)
        add_fit(b,pump,'Inflation',1.344,1.411,0,.461)
    if h.icon=='paint':
        place_bench(b,4.719,3.133,-pi/2,true=False)
        add_fit(b,frame_rack,'Drying rack',1.335,2.228,0,pi/2)
        add_fit(b,paint_cart,'Paint cart',2.259,3.632,0,.383)
        add_fit(b,sampleboard,'Swatches',2.761,5.2887,1.718)
        add_fit(b,cabinet,'Supply bins',2.838,4.917)
        add_fit(b,roller_seat,'Stool',3.608,3.003)
    if h.icon=='club':
        add_fit(b,mapboard,'Route chart',3.231,5.2836,1.029)
        add_fit(b,cabinet,'Member boxes',1.183,3.507,0,pi/2)
        add_fit(b,cat,'Keeper',1.205,3.411,1.4985,.941)
        add_fit(b,round_table,'Table',4.163,2.75)
        add_fit(b,mug,'Tea',4.336,2.563,.7503,.049)
        add_fit(b,mug,'Tea',4.001,2.972,.7503,3.106)
        add_fit(b,routes,'Notes',4.044,2.642,.7503,-.52)
        add_fit(b,club_chair,'Chairs',4.15,3.496,0,.231)
        add_fit(b,club_chair,'Chairs',4.06,1.937,0,2.972)
        add_fit(b,round_table,'Map table',1.522,1.608)
        add_fit(b,pamphlet,'Route cards',1.51,1.68,.7503,.161)
        add_fit(b,club_chair,'Chair',1.51,2.351,0,-.337)
    return b

