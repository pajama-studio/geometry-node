"""Two new poses blocking one bell test, drawn at finished model scale."""
from studio import *
import tailoring
from hands import hand,hand_groups
from mathutils.bvhtree import BVHTree
from dataclasses import replace
PALETTE.update(Clear='BADADA',PeachSkin='DC9067', CocoaSkin='9D563B', Ear='C17353',CocoaEar='8C4931', 
               Cheek='D37451', WarmLid='91442F', Nail1='ECA784',Nail2='BC775B',
               Toffee='653324',Ebony='32231F',Lip='7E3222',Eye='301B19',Laugh='451D17',
               RustCurl='8C3D23',RustLight='A24A2B',RustDark='682B1F',Whisker='5E4637',
               Oxblood='842D27', Pimento='CB4435', Persimmon='DB583F',Garnet='963F32',
               Briar='365D59', LinenShirt='FFF0D3', Sprout='A4B888',Midnight='193E4C',
               Capri='22536A',Boot='703D2A',Sole='40332B',BuckleGold='D7A45C', 
               OldCopper='A66236', Dye='314E5F', Turnup='59847A',WornDenim='487589',
               Denim='2E5469',Apron='225266',Corduroy='D39141',Knit='B83E34',KnitEdge='892A25',
               Snow='F7E2B4',Chestnut='4E2E21',Fleck='C59164',
               Palm='427369',Harness='7A4330',MustardLight='EBB441',Mallow='DEC073',
               Sneaker='E5D1AC',Laces='F9E8C5',Lug='5F4436', Safety='E35B2E',
               Blued='234655',Mechanic='296469',Pad='52615E',RackRed='B63E29',Weld='644539',
               Grip='5C3A28',Nickel='AEB4A9',Shank='626F69')
LIFT=.239
WORK_SPEC=replace(Spec.preset('BELL'),stand=False)
ACTORS=['Mae','Otis']
ORIGINS=[(1.058,.692,0),(-.944,-.327,0)]
YAWS=[-.101,pi/2]
SEAT=.45504
SHIRT=['Pimento','LinenShirt']
SKIN=['PeachSkin','CocoaSkin']
EARS=['Ear','CocoaEar']
SOCKET=Vector((0,-.216,LIFT+.35))
TORQUE=Vector((cos(.38),0,sin(.38)))
HANDLE=SOCKET-TORQUE*.201
TOUCH=Vector((.939,.176,1.151+LIFT))
# The service bar captures the seatpost, leaving the drive side and wheel free.
HOLD=Fit(WORK_SPEC)
CLAMP=blend(HOLD.S,HOLD.seat,.396)
CLAMP.z+=LIFT
MAST=offset(CLAMP,y=.331);MAST.z=0
def action_frame(j):
    return pose(*ORIGINS[j],az=YAWS[j])
def crown(j):
    return pose(.023,-.049,1.454,-.170,.268,.055) if j==0 else pose(.008,-.258,1.191,-.158,.391,.017)
def coordinates(j,world):
    return action_frame(j).inverted_safe()@Vector(world)
def shift_dir(j,d):
    return action_frame(j).to_3x3().inverted()@Vector(d)
def form(b,m,levels,n=24,soft=True):
    # Rows are height, half-width, half-depth, centre y and optional x.
    b.loft(m,[[(rx*u+(data[1] if len(data)>1 else 0), ry*v+(data[0] if data else 0),z)
       for u,v in ring(n)] for z,rx,ry,*data in levels],soft)
def hem(b,m,z,w,d,t=.007,cy=0,n=24):
    line=[(w*u,cy+d*v,z) for u,v in ring(n)]
    b.pipe(m,line+[line[0]],t,7)
def pattern(b,mat,corners,t=.003):
    b.loft(mat,[[(x,y+q,z) for x,y,z in corners] for q in (-t/2,t/2)])
def face(b,j):
    skin=SKIN[j]
    hair='RustCurl' if j==0 else 'Ebony'
    with b.section('Face'),b.at(matrix=crown(j)):
        form(b,skin,[(-.204,.052,.064,-.02),(-.187,.112,.111,-.024),(-.153,.155,.139,-.021),
               (-.115,.181,.166,-.013),(-.065,.204,.184,-.009),(-.018,.208,.193,-.001),
               (.062,.202,.19),(.13,.179,.17),(.184,.137,.148),(.216,.053,.066)])
        for s in (-1,1):
            b.oval(skin,s*.199,.004,-.038,.038,.04,.055,12,8)
            b.oval(EARS[j],s*.223,-.015,-.041,.012,.021,.029,10,6)
            if j==0 and s==-1:
                b.oval('Gold',s*.219,-.015,-.084,.013,.011,.012)
            x=s*.079
            if j==0 and s==1:
                b.pipe('Toffee',[(.046,-.189,-.026),(.063,-.1845,-.018),(.083,-.177,-.016),
                    (.103,-.168,-.019),(.119,-.157,-.029)],[.004,.007,.008,.007,.003],8)
            else:
                b.oval('Eye',x-.003,-.180,-.028 if not j else -.032,.0152,.0148,.020,12,7)
                b.oval('Cream',x-.006,-.192,-.021 if not j else -.026,.004,.0035,.0044,7,4)
            if j==0:
                for i in range(3):
                    xx=.095+.015*i
                    b.oval('WarmLid',s*xx,-.1715+.009*i,-.066-.006*(i%2),.0044,.0053,.0042,7,4)
            z=.051 if j==0 and s<0 else .032 if not j else .039
            b.pipe(hair,[(s*.041,-.19,z-.014),(s*.074,-.181,z+.006),
                   (s*.1,-.169,z+.008),(s*.119,-.154,z)],[.004,.009 if not j else .013,.008 if not j else .012,.004],8)
        b.oval(skin,0,-.191,-.068,.033 if not j else .042,.028,.031,12,7)
        if j==0:
            b.pipe('Laugh',[(-.046,-.17,-.105),(-.025,-.177,-.117),(.002,-.176,-.124),
                   (.023,-.175,-.117),(.044,-.171,-.098)],[.004,.008,.009,.007,.003],9)
            b.oval('Lip',.045,-.17,-.098,.005,.0051,.006,7,4)
        else:
            form(b,'Chestnut',[(-.222,.052,.061,-.048),(-.201,.112,.115,-.031),(-.153,.16,.149,-.031),
                 (-.111,.184,.175,-.01),(-.098,.173,.165,-.013)],20)
            for s in (-1,1):
                with b.at(.037*s,-.187,-.102,ry=.23*s):
                    b.oval('Ebony',0,0,0,.051,.023,.0225,12,6)
            b.pipe('Laugh',[(-.028,-.18,-.128),(-.005,-.183,-.132),(.026,-.179,-.126)],.005,7)
            # One-piece round reading frames and saddle bridge.
            with b.section('Glasses'):
                for s in (-1,1):
                    with b.at(.086*s,-.2,-.031,az=s*.301):
                        torus(b,'Gunmetal',0,0,0,.058,.0063,24,6)
                        axle(b,'Clear',0,0,-.001,.001,.056,24)
                        bolt(b,.058*s,-.003,.003,-1,.005,'Brass')
                    b.pipe('Gunmetal',[(.141*s,-.183,-.03),(.17*s,-.162,-.018),(.206*s,-.072,.011),
                              (.211*s,.003,.015),(.209*s,.026,-.022)],.0051,7)
                b.pipe('Gunmetal',[(-.035,-.216,-.016),(-.018,-.222,-.007),(0,-.224,-.005),
                                 (.018,-.222,-.007),(.035,-.216,-.016)],.0056,8)
    with b.section('Hair and headwear'),b.at(matrix=crown(j)):
        if j==0:
            b.oval('RustDark',-.032,.091,.04,.197,.159,.183,21,12)
            def scalp(t,dr=0.):
                return [((r+dr)*u,(r-.009+dr)*v+(cy if v>0 else 0)*v,
                       z+(.012*sin(3*a)+max(0,v)**2*drop+max(0,-v)*.013)*min(1,(r/.158)**2))
                     for a in [i*TAU/40 for i in range(40)] for u,v in [(cos(a),sin(a))]
                     for r,z,drop,cy in [t]]
            b.loft('RustCurl',[scalp(row) for row in [
               (.184,.046,-.104,.051),(.198,.053,-.098,.047),(.208,.084,-.079,.042),
               (.202,.116,-.047,.039),(.184,.158,-.014,.032),(.159,.192,0,.028),
               (.111,.222,0,.021),(.052,.239,0,.008),(.019,.24,0,0)]],True)
            for i in range(6):
                a=.836+i*.384
                x=.171*cos(a); y=.053+.119*sin(a)
                b.oval('RustCurl' if i%2 else 'RustDark',x,y,.003-.02*sin(a),.066,.087,.129,12,8)
            # Hair drawn back behind the working ear.
            b.pipe('RustCurl',[(.056,-.128,.14),(.076,-.159,.119),(.128,-.143,.105),(.163,-.105,.083),(.176,-.068,.066),(.172,-.042,.058)],
                      [.017,.043,.04,.031,.018,.002],14)
            b.pipe('RustLight',[(.076,-.138,.154),(.041,-.169,.13),(-.015,-.181,.112),
                     (-.083,-.163,.107),(-.136,-.136,.093),(-.17,-.093,.065),(-.176,-.082,.02),(-.169,-.083,-.04)],
                      [.014,.037,.046,.044,.039,.023,.019,.0035],14)
            b.oval('RustCurl',-.112,.21,.109,.123,.11,.103,16,10)
            for p in [(-.176,.259,.128),(-.116,.288,.089),(-.055,.271,.128)]:
                b.oval('RustLight',*p,.052,.048,.066,11,8)
            b.loft('MustardLight',[scalp(row) for row in [
                    (.187,.13,-.042,.043),(.214,.127,-.042,.044),(.212,.147,-.04,.042),(.193,.172,-.018,.036),
                    (.175,.185,-.013,.033),(.15,.18,-.013,.033)]],True)
            row=scalp((.208,.153,-.037,.039))
            b.pipe('Snow',row+[row[0]],.0043,7)
            b.oval('MustardLight',-.159,-.117,.16,.036,.039,.036)
            with b.at(-.165,-.115,.161,az=.389,ry=.15):
                b.oval('Mallow',-.064,.006,.007,.075,.038,.032)
            with b.at(-.158,-.115,.179,az=.31,ry=-1.19):
                b.oval('MustardLight',.044,0,.022,.065,.028,.033)
        else:
            b.oval('Ebony',0,.069,.012,.199,.161,.166,18,10)
            for s in (-1,1):
                b.oval('Ebony',.179*s,-.035,.031,.028,.068,.069)
            with b.at(-.007,.014,.123,-.057,-.113,.029):
                form(b,'Knit',[(-.018,.21,.214),(.047,.223,.221),(.106,.204,.193,.012),
                   (.154,.142,.146,.035),(.172,.085,.081,.052),(.178,.026,.024,.051)],24)
                form(b,'KnitEdge',[(-.041,.209,.217),(-.032,.224,.223),(.022,.226,.221),
                    (.028,.217,.211)],28)
                for i,(x,y) in enumerate(ring(48)):
                    b.rod('Knit',(.222*x,.221*y,-.031),(.224*x,.22*y,.017),.0062,7)
                hem(b,'Knit',.021,.221,.218,.009)
                hem(b,'Persimmon',-.033,.216,.218,.006)
                b.box('Snow',.085,-.204,-.007,.065,.024,.043,-.004)
                b.box('Knit',.083,-.216,-.008,.029,.004,.012,.001)
                b.oval('KnitEdge',0,.057,.182,.018,.019,.012,9,5)
def shoe(b,j,s):
    x,y=tailoring.stirrup(j,s,j==0)
    with b.section('Footwear'),b.at(x,y,0,az=s*.147):
        # A broad contact patch, heel, curved toe cap and lace bridge.
        outlines=[(-.083,.071),(-.069,.093),(-.036,.104),(.042,.101),(.073,.087),(.088,.051),
              (.086,-.013),(.099,-.091),(.094,-.152),(.073,-.19),(.03,-.206),(-.031,-.208),
              (-.077,-.194),(-.099,-.151),(-.105,-.097),(-.091,-.02)]
        m='Sole' if j else 'Sneaker'
        b.loft(m,[[(u*f,v*f,z) for u,v in outlines] for f,z in [(.929,0),(.993,.008),(1,.028),(.982,.039)]])
        def level(f,z,amount=.0):
            return [(u*f,v*f+.012*(1-f),z+amount*max(0.,(-v-.019)/.19)) for u,v in outlines]
        def vamp(f,z,k):
            return [(u*f,v*f if v>=0 else v*f*k,z) for u,v in outlines]
        b.loft('Boot' if j else 'Briar',[vamp(f,z,k) for f,z,k in [
             (.932,.033,1),(.986,.048,1),(.98,.079,.994),(.951,.099,.97),(.914,.114,.896),
             (.873,.129,.78),(.842,.145,.634),(.807,.161,.56),(.713,.17,.51),(.632,.179,.432)]],True)
        outline=level(.983,.037)
        b.pipe('Lug' if j else 'Snow',outline+[outline[0]],.0047,7)
        for k in range(3):
            z=.163-k*.013;y0=-.087-.021*k
            b.pipe('Fleck' if j else 'Laces',[(-.042,y0,z-.014),(-.021,y0-.003,z),(.021,y0-.003,z),(.042,y0,z-.014)],.0052,7)
        if j:
            b.oval('OldCopper',.079*s,.036,.131,.014,.011,.012,9,5)
        else:
            b.box('Snow',0,.094,.103,.046,.018,.064,-.006)
            b.pipe('Snow',[(.087*s,.036,.067),(.095*s,-.012,.107),(.094*s,-.053,.079)],.009,8)


def braces(b):
    # Cut the crossed leather braces to the actual curved back. The end of
    # each strap shares the shoulder anchor with the front of its buckle.
    vs,fs,*_=b.layers['Trousers']
    back=BVHTree.FromPolygons(vs,fs)
    def surface(x,z):
        p=back.ray_cast((x,.292,z),(0,-1,0),.6)[0]
        assert p is not None,(x,z)
        return p.y
    for s in (-1,1):
        pts=[(-.123,.690),(-.109,.708),(-.075,.747),(-.018,.79),
             (.018,.818),(.086,.864),(.116,.894),(.135,.927),(.14,.956),(.145,.977)]
        rings=[]
        for n,(a,z) in enumerate(pts):
            u,k=pts[max(n-1,0)]
            v,h=pts[min(len(pts)-1,n+1)]
            tx,tz=Vector((h-k,-s*(v-u))).normalized()
            row=[]
            for dx,thick in rect(.034,.017,.003):
                xx=s*a+tx*dx;zz=z+tz*dx
                yy=surface(xx,zz)+.004+thick
                if .79<=zz<=.82 and s==1:yy+=.005
                row.append((xx,yy,zz))
            rings.append(row)
        b.loft('Harness',rings,True)
        with b.at(s*.141,surface(s*.141,.954)+.012,.954,az=-.45*s,rx=.36):
            b.box('Brass',0,0,0,.052,.016,.028,-.003)
            b.box('Harness',0,.01,0,.037,.008,.012,-.002)
        pin=-s*.113
        b.oval('Brass',pin,surface(pin,.702)+.013,.702,.0075,.006,.0075,9,5)
    center=surface(0,.804)
    b.oval('Saddle',0,center+.014,.804,.031,.016,.032,12,7)
    b.oval('Brass',0,center+.029,.804,.0075,.006,.008,9,5)
def torso(b,j):
    with b.section('Jacket' if j==0 else 'Coveralls'):
        if j==0:
            form(b,'Pimento',[(.716,.187,.134),(.728,.222,.15),(.74,.235,.157),
                  (.842,.221,.157),(.98,.202,.143,-.008),(1.07,.211,.147,-.011),
                  (1.16,.217,.145,-.014),(1.231,.192,.122,-.02),(1.262,.123,.108,-.018)])
            hem(b,'Garnet',.737,.23,.158,.012)
            hem(b,'Persimmon',.758,.233,.158,.006)
            b.pipe('Garnet',[(-.002,-.158,.729),(-.004,-.157,.847),(-.007,-.154,.973),
                        (-.007,-.159,1.076),(-.014,-.159,1.152),(-.018,-.145,1.227)],.012,9)
            for k in range(5):
                b.oval('Gold',-.011,-.168 if k in (0,1,3,4) else -.163,.79+k*.079,.012,.0075,.012,10,6)
            for s in (-1,1):
                b.pipe('Garnet',[(s*.159,-.107,.82),(s*.137,-.124,.867),(s*.117,-.131,.916)],.009,8)
                b.oval('Gold',s*.12,-.132,.908,.0065,.0081,.0064,8,4)
            b.turn(SKIN[j],0,-.022,[(1.225,.077),(1.365,.082)],16)
            with b.at(0,-.024,1.237,az=.139,rx=.086):
                form(b,'LinenShirt',[(-.029,.132,.12),(-.003,.149,.132),(.033,.142,.126),(.067,.115,.113)])
                hem(b,'Mallow',.016,.148,.133,.007)
                hem(b,'MustardLight',.032,.144,.13,.004)
                b.oval('Snow',-.07,-.117,.023,.031,.031,.027)
                b.pipe('Snow',[(-.067,-.119,.024),(-.101,-.128,-.021),(-.156,-.114,-.043)], [.017,.025,.007],8)
                b.pipe('Snow',[(-.064,-.124,.021),(-.064,-.15,-.037),(-.089,-.148,-.113)], [.013,.025,.008],8)
        else:
            # Seated workwear follows the tilt of the rib cage.
            # The bib is the top of the trouser shell. Keep the work straps
            # and pocket separate so the fabric itself has no buried joins.
            braces(b)
            b.pipe(SKIN[j],[(0,-.16,.995),(0,-.207,1.079),(0,-.238,1.129)],.092,15)
            with b.at(0,-.186,1.032,rx=.378):
                form(b,'LinenShirt',[(-.067,.145,.113),(-.019,.164,.146),(.028,.139,.13),(.052,.103,.104)])
                for s in (-1,1):
                    b.pipe('Harness',[(s*.145,.112,-.118),(s*.145,.097,-.066),(s*.152,.062,.002),(s*.147,-.017,.012),
                         (s*.132,-.111,-.016),(s*.112,-.153,-.099),(s*.102,-.17,-.205)],.022,9)
                    b.box('Brass',s*.103,-.169,-.154,.05,.018,.037,-.005)
                    b.box('Saddle',s*.103,-.178,-.154,.031,.007,.023,.003)
            with b.at(0,-.207,.794,az=.06,rx=.36):
                b.box('Dye',0,-.064,0,.211,.041,.123,-.012)
                b.box('WornDenim',0,-.081,.036,.217,.021,.033,-.006)
                for k in (-1,1):b.oval('Rivet',k*.076,-.092,.036,.007,.007,.007,7,4)
                b.rod('Corn',(.038,-.069,.047),(.044,-.074,.121),.0081,6)
                b.rod('Birch',(.043,-.074,.117),(.047,-.074,.143),[.0082,.002],6)
                b.rod('Ink',(.047,-.074,.139),(.048,-.074,.145),.0026,6)
            b.box('OldCopper',-.2,-.068,.7,.028,.12,.115,-.01)
            b.box('Saddle',-.213,-.069,.722,.016,.113,.043,-.005)
            b.oval('Brass',-.223,-.07,.72,.008,.008,.008)
def palm_axes(axis,normal,s):
    Y=Vector(axis).normalized()
    Z=(Vector(normal)-Y*Y.dot(Vector(normal))).normalized()
    X=Y.cross(Z)*(-s)
    return X,Y,Z
def gesture(j,s):
    if j==0 and s==-1:
        # Only the index pad meets the little red striker.
        e=Vector((-.335,-.179,1.225))
        y=Vector((.082,-.965,.25)).normalized()
        n=Vector((.0,0,-1))
        x,y,z=palm_axes(y,n,s)
        w=TOUCH-x*.048-y*.149-z*.047+Vector((-.00078,-.00764,-.01222))
        return e,coordinates(j,w),shift_dir(j,y),shift_dir(j,z),'press'
    if j==0:
        f=crown(j)
        e=Vector((.409,-.027,1.109))
        w=f@Vector((.26604,.027,-.116))
        y=f.to_3x3()@Vector((-.184,-.284,.942))
        n=f.to_3x3()@Vector((-1,-.075,-.071))
        return e,w,y,n,'ear'
    if s==1:
        e=coordinates(j,(-.469,-.006,.906))
        # Thumb hangs over the drive side while four fingers follow the rolled guard.
        w=coordinates(j,(-.229,-.006,.9444))
        y=shift_dir(j,(.929,.052,.364))
        n=shift_dir(j,(.365,.0,-.928))
        return e,w,y,n,'rest'
    e=coordinates(j,(-.479,-.471,.806))
    y=Vector((sin(.38)*.82,.572,-cos(.38)*.82)).normalized()
    z=TORQUE.cross(y).normalized()
    w=HANDLE-y*.091*1.027-z*.031*1.027
    return e,coordinates(j,w),shift_dir(j,y),shift_dir(j,z),'ratchet'
def actor(b,j):
    with b.section('Trousers'):tailoring.trousers(b,'Briar' if j==0 else 'Denim',j,not j)
    for s in [-1,1]:shoe(b,j,s)
    torso(b,j)
    face(b,j)
    for s in [-1,1]:
        a=((.173,-.014,1.111) if s==1 else (s*.205,-.017,1.176)) if j==0 else (s*.211,-.171,.949)
        g=gesture(j,s)
        e,w,axis,normal,grip=g
        b.hints[grip]=[tuple(v) for v in g[:4]]
        with b.section('Sleeves'):
            tailoring.sleeve(b,a,e,w,SHIRT[j],'Garnet' if j==0 else 'WornDenim','Mallow' if j==0 else 'Midnight',
                        marine='Capri' if j else None,small=True,braid=True)
        hand(b,j,s,SKIN[j],g)
    return b

def socket_wrench(b):
    # Origin at nut centre, not the middle of the grip.
    with b.section('Socket'):
        # Annular mouth accepts the external hex. Positive Y points into the axle.
        hoop(b,'Nickel',0,0,[(.0149,.006),(.021,.006),(.022,-.017),(.021,-.024),(.0149,-.024)],12)
        side_turn(b,'Chrome',0,0,[(-.092,.015),(-.083,.0135),(-.043,.015),(-.029,.022),(-.019,.022)],14)
        axle(b,'Gunmetal',0,0,-.119,-.084,.0345,20)
        axle(b,'Bearing',0,0,-.122,-.114,.027,16)
        bolt(b,0,-.122,0,-1,.011)
    with b.section('Handle'),b.at(0,-.101,0,ry=-.38):
        b.rod('Chrome',(-.252,0,0),(-.023,0,0),[.0098,.013],12)
        b.rod('Grip',(-.279,0,0),(-.128,0,0),.014,14)
        for u in (-.281,-.132):
            b.rod('Brass',(u,0,0),(u+.007,0,0),.015,12)
        b.rod('Station',(-.269,0,0),(-.263,0,0),.0144,12)
    return b
def roller_seat(b):
    with b.section('Tripod'):
        for i,(u,v) in enumerate(ring(4)):
            b.rod('Blued',(.199*u,.199*v,.025),(.13*u,.13*v,.412),.023,10)
            b.turn('Rubber',.199*u,.199*v,[(0,.038),(.028,.036),(.04,.028)],12)
        b.band('Alloy',0,0,.181,.171,.012,24,7)
        b.turn('Blued',0,0,[(SEAT-.072,.19),(SEAT-.053,.201),(SEAT-.048,.201)],22)
    with b.section('Seat'):
        b.turn('Edge',0,0,[(SEAT-.053,.194),(SEAT-.048,.209),(SEAT-.021,.217),(SEAT-.013,.21)],28,True)
        b.turn('Hide',0,0,[(SEAT-.02,.212),(SEAT-.006,.209),(SEAT,.19)],28)
        b.band('Twill',0,0,SEAT-.013,.212,.0047,28,6)
    return b

def lift(b):
    z=CLAMP.z
    with b.section('Tube base'):
        for s in (-1,1):
            b.rod('Blued',(.26*s,-.121,.039),(.276*s,.141,.039),.034,10)
            for i in (-1,1):
                x=.26*s if i==-1 else .276*s
                y=-.121 if i<0 else .141
                b.turn('Rubber',x,y,[(0,.044),(.047,.044),(.053,.037)],12)
        b.rod('Blued',(-.267,0,.058),(.267,0,.058),.032,12)
        b.turn('Hub',0,0,[(.039,.061),(.119,.061),(.153,.048)],14)
        b.turn('Mechanic',0,0,[(.128,.043),(.749,.043)],16)
        b.turn('Gunmetal',0,0,[(.713,.052),(.764,.052)],12)
        b.turn('Silver',0,0,[(.736,.031),(z,.031)],14)
        b.turn('Safety',0,0,[(.667,.044),(.698,.044)],16)
        b.turn('Snow',0,0,[(.64,.044),(.657,.044)],16)
        b.rod('Gunmetal',(-.039,0,.738),(-.127,.028,.75),.013,8)
        b.oval('Rubber',-.123,.026,.75,.033,.024,.024,9,6)
    with b.section('Jaw'):
        axle(b,'Blued',0,z,-.305,.057,.029,14)
        axle(b,'Alloy',0,z,-.223,-.203,.033,12)
        axle(b,'Gunmetal',0,z,-.299,-.277,.041,12)
        axle(b,'Hub',0,z,.049,.084,.035,10)
        b.rod('Gunmetal',(-.11,.073,z),(.079,.073,z),.009)
        for s in (-1,1):
            b.oval('Safety',.1*s,.073,z,.022,.017,.017,10,6)
        with b.at(0,-.331,z,ry=atan2(HOLD.seat.x-HOLD.S.x,HOLD.seat.z-HOLD.S.z)):
            # Split protected jaws surround the post without eating into the saddle or collar.
            for s in (-1,1):
                b.box('Gunmetal',.036*s,.003,0,.026,.086,.046,-.005)
                b.box('Pad',.021*s,0,0,.009,.037,.04,-.002)
                b.box('Safety',.042*s,-.026,0,.021,.016,.046,-.003)
                b.box('Gunmetal',.021*s,.036,0,.042,.017,.041,-.003)
                bolt(b,.038*s,-.037,0,-1,.007)
    return b

def demo_bike(b):
    src,c=compose(WORK_SPEC)
    # Small service history. Scuffs follow the painted rail and the planted end of the right grip.
    p,q=blend(c.B,c.S,.137),blend(c.foot,c.neck,.379)
    path=bez(p,offset(p,.173,0,.029),offset(q,-.294,0,-.256),q,12)
    with src.section('Chassis'):
        for j,f,delta in [(4,.32,.00),(4,.61,-.004),(5,.17,.001),(6,.39,.004)]:
            a,d=path[j],path[j+1]
            t=offset(blend(a,d,f),y=-.0235,z=delta)
            src.rod('Bronze',t,offset(t,.012 if j==4 else .007,0,.004),[.0027,.0014],6)
        for frac,rad in [(.758,.005),(.807,.009),(.881,.004)]:
            p=offset(blend(c.B,c.S,frac),y=-.024)
            src.oval('OldCopper',*p,rad,.0019,.003,8,5)
    b.layers=src.layers
    b.hints=src.hints
    return b
# The ratchet origin is the middle of the hexagon on the outer face of the right axle.
WRENCH=(0,-.115,LIFT+.35)
def scene_spec():
    return [
       ('Service-Bell',demo_bike,(0,0,LIFT),0),('Post-stand',lift,MAST,0),
       ('Shop-stool',roller_seat,ORIGINS[1],0),('Socket-ratchet',socket_wrench,WRENCH,0),
       ('Mae',lambda b:actor(b,0),ORIGINS[0],YAWS[0]),('Otis',lambda b:actor(b,1),ORIGINS[1],YAWS[1]),
    ]

