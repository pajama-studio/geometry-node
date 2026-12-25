"""Outdoor equipment, garden furniture and track geometry."""
from houses import *
PALETTE.update(BrickPath='B96848',Dust='B17E5B',CreamLine='FCDE9C',Seed='B47339',
             Tulip='DE5538',Sunflower='F1B738',Green='718945', FernGreen='769348',
             Sapling='537441', Willow='556E3D',SoftLeaf='8A9B43',Lime='A4AB42',
             PineShadow='3B583B',OakTree='785035',Wind='CB7C43',Ironwork='24464A',BagBlue='1C5664',
             MossWood='71663B',MintStone='AFAB8F',Sun='F8D666',Flame='CF543C',
             RustRail='A64D2B',RainSteel='516971',Box='733F24',PumpPost='B7472E',
             GrassGreen='7C8947',SpruceTip='7DA75D',Dirt='685239',Sparrow='C97233')
def roadside_sign(b):
    with b.section('Frame'):
        for ysign in (-1,1):
            with b.at(0,.011*ysign,1.131,rx=.268*ysign):
                for s in (-1,1):
                    b.box('Oak',s*.332,0,-.574,.068,.078,1.134,-.007)
                b.box('Honey',0,0,-.472,.642,.06,.841,.015)
                b.box('Panel',0,.035*ysign,-.474,.541,.025,.757,.014)
                with b.at(0,.048*ysign,-.489,az=0 if ysign<0 else pi):
                    bike_badge(b,0,-.002,.18,.688,'Cream')
                    letters(b,'OPEN',0,-.002,-.034,.109,'Gold',.786,.071,.36)
                    letters(b,'9 - 6',0,-.002,-.229,.074,'Cream',.834,.074,.463)
        for x in (-.327,.327):
            b.rod('Gunmetal',(x,-.161,.551),(x,.161,.551),.011,8)
            for y in (-.304,.304):b.box('EdgeBlack',x,y,.036,.086,.095,.072,-.005)
        b.rod('Brass',(-.389,0,1.111),(.389,0,1.111),.034,10)
    return b
def lockers(b):
    with b.section('Case'):
        b.box('Granite',0,0,.098,2.421,.638,.196,.023)
        b.box('Ironwork',0,0,.962,2.314,.581,1.716,.011)
        b.box('PumpBlue',0,0,1.775,2.438,.661,.13,.023)
        b.box('Gilt',0,-.329,1.78,2.364,.033,.042,.009)
        plate(b,0,-.29,1.586,1.481,.19,'DAY LOCKERS','Ink','Linen',.036)
    with b.section('Doors'):
        for j in range(2):
            for i in range(6):
                x=(i-2.5)*.373;z=.524+.621*j
                b.box('Verdigris' if (i+2*j)%4 else 'Lacquer',x,-.294,z,.352,.041,.594,-.007)
                for k in range(3):
                    b.box('Well',x,-.317,z+.203-.03*k,.189,.01,.012,.002)
                b.box('Sash',x,-.316,z+.028,.166,.017,.103,.007)
                letters(b,f'{i+j*6+1:02}',x,-.325,z+.03,.063,'Iron',.718,.073,.428)
                axle(b,'Brass',x+.105,z-.115,-.348,-.314,.026,12)
    return b
def bench_park(b):
    with b.section('Cast frame'):
        for x in (-.638,.638):
            for s in (-1,1):
                b.box('Ironwork',x,.214*s,.039,.125,.114,.078,-.011)
                b.beam('Ironwork',(x,.213*s,.056),(x,.129*s,.424),.078,.067,.012)
            b.box('Ironwork',x,0,.396,.093,.552,.062,-.006)
            b.pipe('Ironwork',[(x,.035,.391),(x,.16,.399),(x,.213,.477),(x,.301,.952)],.032,10)
            b.pipe('Ironwork',[(x,-.204,.411),(x,-.202,.638),(x,-.133,.681),(x,.192,.681),(x,.252,.647)],.026,10)
        b.rod('Tide',(-.649,.007,.412),(.649,.007,.412),.022,10)
    with b.section('Timber'):
        for i in range(4):
            b.box('Cedar' if i%2 else 'Cut',0,(i-2)*.12,.448,1.763,.114,.053,-.008)
        for i in range(3):
            with b.at(0,.196+.025*i,.585+.137*i,rx=-.196):
                b.box('PaleWood' if i==2 else 'Alder',0,0,0,1.755,.054,.121,-.009)
                for s in (-1,1):bolt(b,.638*s,-.026,0,-1,.014,'Brass')
    return b
def lamp_post(b):
    with b.section('Column'):
        b.turn('Ironwork',0,0,[(0,.197),(.049,.211),(.105,.169),(.186,.137),(.454,.109),
          (.473,.133),(.536,.129),(.578,.078),(2.799,.058),(2.837,.083),(2.918,.051)],12)
        b.turn('Gilt',0,0,[(.466,.126),(.488,.134)],14)
        for j in range(2):b.band('Bronze',0,0,2.517+.131*j,.065,.011,14,5)
        b.pipe('Ironwork',[(0,0,2.798)]+bez((0,0,2.91),(0,0,3.312),(0,-.582,3.3),(0,-.582,2.931),11),.043,12)
        b.pipe('Ironwork',[(0,-.032,2.602),(0,-.231,2.701),(0,-.334,2.87),(0,-.277,3.189)],.016,8)
        with b.at(0,-.191,2.971,az=pi/2):torus(b,'Bronze',0,0,0,.158,.015,21,6)
    with b.section('Lantern'):
        b.turn('Garage',0,-.582,[(2.765,.311),(2.795,.316),(2.902,.12),(2.985,.079)],20)
        b.oval('Lamp',0,-.582,2.746,.147,.147,.146,16,8)
        b.band('Gold',0,-.582,2.786,.313,.011,20,6)
        b.turn('Brass',0,-.582,[(2.606,.034),(2.632,.077)],12)
    return b
def bollard(b):
    b.turn('Ironwork',0,0,[(0,.156),(.023,.168),(.066,.129),(.11,.081),(.712,.073),
           (.768,.096),(.801,.099),(.84,.079),(.878,.028)],13)
    b.turn('Cream',0,0,[(.576,.079),(.687,.077)],14)
    b.band('Brass',0,0,.747,.084,.011,14)
    return b
def wayfinding(b):
    b.turn('Ironwork',0,0,[(0,.169),(.057,.164),(.159,.087),(.295,.06),(2.369,.047)],14)
    b.turn('Gilt',0,0,[(2.321,.058),(2.43,.061),(2.491,.013)],14)
    for s,z,label,m,ang in [(-1,2.203,'LAKE','Tide',0),(1,1.911,'HIRE','Seal',0),(-1,1.616,'CLUB','PumpBlue',pi/2)]:
        with b.at(z=z,az=ang):
            b.profile(m,[(.047*s,-.113),(.869*s,-.113),(.987*s,0),(.869*s,.113),(.047*s,.113)],-.059,.019)
            for f in (-1,1):
                with b.at(x=.457*s,y=-.06 if f<0 else .021,az=0 if f<0 else pi):
                    letters(b,label,0,0,0,.122,'Cream',.839,.074,.484)
            b.rod('Iron',(.001,0,0),(.131*s,0,0),.052,10)
    return b
def refill(b):
    with b.section('Drinking fountain'):
        b.turn('Granite',0,0,[(0,.373),(.083,.379),(.131,.318),(.23,.231)],14)
        b.turn('Rail',0,0,[(.184,.221),(.256,.201),(.707,.131),(.798,.257),(.827,.286)],14)
        b.turn('BayGreen',0,0,[(.813,.289),(.884,.344),(.963,.338),(.963,.313),(.917,.294),(.844,.246)],19)
        b.turn('LakeBlue',0,0,[(.83,.251),(.887,.294)],19)
        b.pipe('Brass',[(0,.221,.798),(0,.228,1.155),(0,.209,1.208),(0,.139,1.235),(0,.023,1.237),(0,.013,1.176)],.029,12)
        b.turn('Bronze',0,.016,[(1.151,.039),(1.195,.038)],10)
        b.rod('Brass',(-.106,.221,1.129),(.106,.221,1.129),.016,9)
        b.band('Gilt',0,0,.939,.341,.012,19,6)
    return b
def cone(b):
    b.box('Rubber',0,0,.021,.31,.308,.042,.029)
    b.turn('Flame',0,0,[(.025,.129),(.042,.136),(.412,.035),(.432,.034),(.432,.018),(.41,.015)],12)
    b.turn('Cream',0,0,[(.217,.092),(.309,.067)],12)
    return b
def dock(b):
    with b.section('Rack'):
        b.box('Ironwork',0,.473,.027,2.756,.121,.054,-.008)
        for x in (-.916,0,.916):
            for s in (-1,1):
                u=x+.089*s
                b.box('Gunmetal',u,.304,.026,.066,.481,.052,.007)
                b.pipe('Alloy',[(u,.131,.041),(u,.229,.368),(u,.347,.511),(u,.416,.529),
                        (u,.468,.481),(u,.47,.042)],.019,9)
                bolt(b,u,.064,.03,-1,.009)
            b.box('Tide',x,.477,.165,.212,.054,.258,.012)
            bike_badge(b,x,.448,.169,.281,'Lemon')
    return b
def shelter(b):
    with b.section('Arches'):
        for x in (.164,2.836):
            for y in (.24,2.76):
                b.box('Granite',x,y,.106,.257,.257,.212,.023)
                b.box('Rail',x,y,1.247,.14,.14,2.233,-.012)
                b.box('Gilt',x,y,.32,.149,.149,.073,.011)
                b.box('Tide',x,y,2.254,.198,.198,.266,.013)
                b.beam('Rail',(x,y,1.837),(x,y+.576*(1 if y<1 else -1),2.349),.084,.065,.013)
            b.box('BayGreen',x,1.5,2.296,.155,2.892,.146,.011)
        for y in [.24,2.76]:
            b.box('Rail',1.5,y,2.276,2.821,.14,.161,.015)
    with b.section('Roof · vaulted canopy'):
        arc=[(.05+2.9*i/18,2.334+.537*sin(i*pi/18)) for i in range(19)]
        for i in range(6):
            x=.016+.4945*i
            with b.at(x+.495,0,0,az=pi/2):
                b.profile('Patina' if i%2 else 'CopperRoof',arc+[(u,v+.06) for u,v in reversed(arc)],0,.495)
        for j in range(7):
            x=.029+j*.49
            b.pipe('Verdigris',[(x,u,v+.064) for u,v in arc],.027,9)
        for j in range(2):
            x=.164+2.672*j
            b.pipe('Rail',[(x,u,v-.02) for u,v in arc],.042,10)
            for y,z in arc[3:18:3]:b.rod('Rail',(x,y,2.361),(x,y,z),.024,8)
        for y in [.05,2.95]:b.box('Panel',1.5,y,2.349,2.992,.094,.127,.01)
        plate(b,1.5,.085,2.254,1.514,.246,'CYCLES','Well','Lemon',.109)
    return b
def trail_gate(b):
    with b.section('Line posts'):
        for x in (-1.341,1.341):
            b.box('Gunmetal',x,0,.05,.263,.461,.1,.026)
            b.box('Tide',x,0,1.36,.121,.119,2.631,.014)
            for j in range(4):b.box('Wash',x,0,.41+.227*j,.126,.123,.092,.006)
            b.oval('Gold',x,0,2.706,.086,.085,.095,10,6)
        b.box('Ink',0,0,2.449,2.726,.124,.286,.019)
        for s in (-1,1):
            with b.at(y=.065*s,az=pi if s>0 else 0):
                letters(b,'TEST LOOP',0,0,2.433,.157,'Cream',.786,.078,.342)
                for i in range(5):
                    for j in range(2):
                        b.box('Station' if (i+j)%2==0 else 'Linen',.791+.108*i,-.003,2.389+.114*j,.107,.018,.113)
                        b.box('Station' if (i+j)%2==0 else 'Linen',-.791-.108*i,-.003,2.389+.114*j,.107,.018,.113)
    return b


LANE=3.232
def stripe_arc(b,m,r1,r2,z0,z1,a=pi/2,d=pi,n=40):
    # Choose an exact Z-up profile, avoiding the single-precision tilt of a 90-degree Euler.
    with b.at(matrix=Matrix(((1,0,0,6),(0,0,1,4.5),(0,-1,0,0),(0,0,0,1)))):
        hoop(b,m,0,0,[(r1,-z0),(r2,-z0),(r2,-z1),(r1,-z1)],n,a,d,False)
def curve(b):
    with b.section('Surfacing'):
        stripe_arc(b,'Track',2.256,4.208,0,.008)
    with b.section('Striping'):
        for u in [2.312,4.145]:stripe_arc(b,'Linen',u-.021,u+.021,.006,.0098)
        for k in range(14):
            stripe_arc(b,'CreamLine',LANE-.017,LANE+.017,.006,.0099,pi/2+(k+.248)*pi/14,pi/28,3)
    return b
def lane(b):
    for j in (-1,1):
        y=4.5+j*LANE
        with b.section('Surfacing'):
            b.box('Track',1.5,y,.004,3,1.952,.008)
        with b.section('Striping'):
            for v in (2.312,4.145):b.box('Linen',1.5,4.5+j*v,.008,3,.042,.0036)
            for i in range(4):b.box('CreamLine',.375+.75*i,y,.008,.375,.034,.0038)
    return b
def street_lane(b):
    with b.section('Surfacing'):
        b.box('Tide',1.5,1.5,.004,3,2.32,.008)
    with b.section('Striping'):
        for j in (-1,1):
            b.box('Cream',1.5,1.5+j*1.097,.008,3,.053,.0039)
        for i in range(4):b.box('CreamLine',.375+.75*i,1.5,.008,.375,.034,.0038)
    return b
def marking(b):
    with b.section('Direction'):
        # A raised stencil that can sit on either type of riding strip.
        with b.at(matrix=pose(-.131,0,.00126,pi/2,-pi/2)@Matrix.Diagonal((1,.078,1,1))):bike_badge(b,0,0,0,1.413,'Cream')
        b.slab('Cream',[(.227,.219),(.229,.34),(.596,.014),(.239,-.34),(.232,-.222),(.451,.013)],0,.0023)
    return b
def starting_line(b):
    for i in range(2):
        for j in range(14):b.box('Linen' if (j+i)%2 else 'Charcoal',.119*i,.119*(j-6.5),.0015,.119,.119,.003)
    return b

def blade(b,mat,a,d,r,wobble=.0):
    a,d=Vector(a),Vector(d)
    v=(d-a).normalized()
    norm=(v.cross(Vector((0,0,1))) if abs(v.z)<.97 else v.orthogonal()).normalized()
    up=norm.cross(v).normalized()
    cs=[(.0,.066,.0),(.31,.89,.037),(.56,1.,.058),(.76,.72,.043),(1.,.063,.0)]
    b.loft(mat,[[a.lerp(d,f)+norm*(u*r*w)+up*(wobble*f*f+hk+r*w*.184*v0)
                for u,v0 in [(1,0),(0,1),(-1,0),(0,-.49)]] for f,w,hk in cs],True)

def tree(b):
    with b.section('Stone and soil'):
        b.turn('Ironwork',0,0,[(0,.584),(.072,.584),(.084,.523)],20)
        b.turn('Soil',0,0,[(.073,.464),(.103,.446)],18)
        for k,(u,v) in enumerate(ring(14)):
            with b.at(.498*u,.498*v,.093,az=k*TAU/14):
                b.box('Limestone' if k%3 else 'Granite',0,0,.012,.166,.214,.143,-.011)
        for i in range(16):
            with b.at(az=i*TAU/16):
                b.oval('Moss' if i%3 else 'Willow',.273+.037*cos(i*3),0,.1,.083,.074,.047,7,4)
    with b.section('Trunk'):
        b.pipe('OakTree',[(0,0,.07),(.021,-.016,.197),(-.04,.009,.449),(-.036,-.008,.954),
            (.077,.021,2.203),(.088,-.023,2.591),(.013,.023,3.037),(-.12,.068,3.731),(-.07,.153,4.193)],
            [.223,.183,.143,.111,.096,.084,.071,.052,.026],11)
        for i in range(6):
            a=i*TAU/6+.27
            b.rod('OakTree',(.011,-.014,.319),(.273*cos(a),.283*sin(a),.104),[.089,.037],8)
    for k in range(12):
        a=.417+k*2.399
        d=1.038-.005*k-(.267 if k>=7 else 0)-(.715 if k==11 else 0)
        z=2.945+k*.134+.112*cos(k*2.76)
        station=[(.077,.021,2.203),(.088,-.023,2.591),(.013,.023,3.037),(-.12,.068,3.731),(-.07,.153,4.193)]
        p=Vector(station[0])
        for v0,v1 in zip(station,station[1:]):
            if v0[2]<=z-.757<v1[2]:
                p=blend(v0,v1,(z-.757-v0[2])/(v1[2]-v0[2]))
        v=Vector((cos(a),sin(a),0));t=Vector((-sin(a),cos(a),0))
        cp=p+v*d+Vector((0,0,.757))
        with b.section('Trunk'):
            b.pipe('OakTree',[p,p+v*(d*.43)+Vector((0,0,.226)),cp-v*.15-Vector((0,0,.131)),cp],[.056,.048,.033,.019],8)
        for j in range(3):
            u=cp+(j-1)*t*.32+v*(.093 if j==2 else -.083)+Vector((0,0,.247 if j==1 else -.032))
            with b.section('Trunk'):
                b.rod('OakTree',cp-v*.08-Vector((0,0,.108)),u,.027,7)
            with b.section('Foliage'):
                m=('Willow','SoftLeaf','PineShadow','Willow','Green','Sapling')[(k+j*3)%6]
                b.oval(m,*u,.394+.037*cos(a),.321+.029*j,.347-.044*cos(a),9,6,False)
                for l in range(7):
                    t0=l*2.399+j*.628+a
                    v2=Vector((cos(t0),sin(t0),.351+.592*cos(3*t0)))
                    start=u+v2*.143
                    stop=u+v2*(.495+.049*sin(t0+l))
                    b.rod('Wind' if l==0 else m,start,stop,.011,5)
                    shade=('Lime','Green','Sapling','SoftLeaf','FernGreen','Olive')[(j+k*4+l*3)%6]
                    blade(b,shade,u+v2*.209,stop+Vector((.027,.036,-.01)),.087,-.043)
    return b

def tub(b):
    with b.section('Oak tub'):
        b.turn('Hearth',0,0,[(0,.209),(.071,.219),(.393,.266),(.419,.251),(.399,.219),(.091,.192)],16)
        for i,(u,v) in enumerate(ring(14)):
            with b.at(.237*u,.237*v,.219,az=i*TAU/14,ry=.145):
                b.box('Alder' if i%3 else 'Cut',0,0,0,.039,.106,.395,.008)
        for z,r in ((.105,.244),(.361,.28)):b.band('Ironwork',0,0,z,r,.016,16,6)
        b.turn('Soil',0,0,[(.277,.235),(.389,.244)],14)
    for k in range(15):
        a=k*2.399
        m=Vector((cos(a),sin(a),.0))
        z=.638+.165*sin(k*1.287)+(.138 if k<5 else 0)
        p=m*(.084 if k<5 else .146)+Vector((0,0,.346))
        q=m*(.149 if k<5 else .294)+Vector((0,0,z))
        with b.section('Flower bed'):
            b.rod('StemGreen',p,q,.009,6)
            for i in (-1,1):
                u=Vector((cos(a+.743*i),sin(a+.743*i),.477))
                blade(b,'Willow' if k%2 else 'SoftLeaf',p.lerp(q,.41),p.lerp(q,.41)+u*.184,.048,-.07)
            with b.at(*q,az=a,ry=.652):
                if k%4:
                    for i,(u,v) in enumerate(ring(6)):
                        b.oval('Tulip' if k%3 else 'Cream',u*.038,v*.038,.0,.033,.032,.019,7,4)
                    b.oval('Sunflower',0,0,.006,.033,.033,.031,8,4)
                else:b.oval('Sunflower',0,0,.02,.038,.038,.056,10,5)
    return b
def cargo_trailer(b):
    with b.section('Floor'):
        for s in (-1,1):
            b.box('Well',s*.241,0,.239,.031,.614,.041,.005)
            b.box('Iron',0,s*.251,.219,.819,.029,.032,.006)
        b.rod('Iron',(.035,-.449,.2185),(.035,.449,.2185),.017,10)
        # Retractable foot holds the drawbar on the packaging floor.
        b.turn('Ironwork',.351,.25,[(0,.033),(.051,.025),(.228,.019)],12)
    with b.section('Trailer wheels'):
        for s in (-1,1):
            with b.at(.035,.382*s,0):
                r=.2185
                torus(b,'Tread',0,0,r,.1915,.027,32,8)
                torus(b,'Rivet',0,.024*s,r,.1915,.004,32,5)
                torus(b,'Alloy',0,0,r,.167,.012,32,6)
                axle(b,'Steel',0,r,-.048,.048,.028)
                bolt(b,0,.047*s,r,s,.013)
                for k in range(14):
                    a=k*TAU/14
                    b.rod('Alloy',(0,.024*(-1)**k,r),radial(0,0,r,.167,a),.0039,6)
    with b.section('Crate'):
        with b.at(-.384,0,.259):deckbox(b,.768,.555,.323)
    with b.section('Drawbar'):
        b.pipe('Well',[(.254,.249,.226),(.514,.274,.219),(.758,.301,.223),(.953,.28,.35),(1.043,.112,.35),(1.043,.086,.35)],.016,9)
        axle(b,'Hub',1.043,.35,.081,.144,.025)
        bolt(b,1.043,.145,.35,1,.017)
    return b


def planter(b):
    with b.section('Brick bed'):
        b.box('Terracotta',0,0,.141,2.783,.742,.282,.053)
        b.box('Limestone',0,0,.043,2.881,.814,.086,.061)
        b.box('Granite',0,0,.138,2.811,.764,.022,.042)
        b.box('Limestone',0,0,.302,2.872,.818,.089,.044)
        b.box('Soil',0,0,.335,2.711,.688,.052,.046)
        for s in (-1,1):
            for k in range(9):
                b.box('AshBrick' if k%3 else 'Brick',.303*(k-4),.373*s,.194,.296,.021,.113,.003)
    with b.section('Shrubs'):
        for j in range(2):
            for i in range(8):
                x=(i-3.5)*.333+.036*(j-.5)
                y=.278*(j-.5)
                z=.446+.057*cos(3.17*(i+j))
                b.oval(('LeafDark','Willow','Sapling','FernGreen')[(i*3+j*2)%4],x,y,z,.22,.201,.252,9,6)
                for k in range(3):
                    a=i*3.407+k*2.101+j
                    p=Vector((x,y,z+.103))
                    q=p+Vector((.129*cos(a),.13*sin(a),.163+.059*cos(i+j)))
                    blade(b,'SoftLeaf' if k%2 else 'Lime',p,q,.066,-.056)
                    if (i+2*k+j)%4==3:
                        b.rod('Willow',p,q,.011,6)
                        b.oval('Flower' if j else 'Sunflower',*q,.056,.052,.068,9,5)
    return b

