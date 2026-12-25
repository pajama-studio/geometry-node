"""The last turn. Two firefighters, a take-up reel and one loose keeper."""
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

PALETTE.update(PeachSkin='F1B184',CocoaSkin='AD6040',Nail1='CD896C',Nail2='F8C19A',
   Navy='20465A',Night='163847',Azure='305468',Rim='FFCF5D',Glow='F5EDAC',
   Seaboot='2D3539',Toecap='424643',Sleeve='F5DDAC',Sienna='BA6438',
   Turnup='527285',WornDenim='47677A',Line='E6AB55',Badge='B44E2C',
   Workshirt='D9B47B',Dye='182E3C',Toe='C19159',BraidDark='392319',Cable='F5BA55')
ACTORS=['Inez','Robin']
ORIGINS=[(-.43,.202,0),(.671,.034,0)]
YAWS=[.045,-.074]
SEAT=.45504
SKIN=['CocoaSkin','PeachSkin']
EARS=['CocoaEar','Ear']
CRANK=Vector((-.678,-.29,1.078))
SPOOL=Vector((-1.161,-.13,0))
GRAB=Vector((.368,-.581,.779))
FEED=Vector((.938,-.581,.779))
SEAT_POS=Vector(ORIGINS[1])+Vector((0,.047,0))
def action_frame(j):
    return pose(*ORIGINS[j],az=YAWS[j])
def crown(j):
    return pose(.023,-.064,1.505,.643,.256,-.081) if j==0 else pose(-.026,-.26,1.239,-.206,.351,-.08)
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

def helmet(b,m='Maize',num='7'):
    # Base at the lower edge of the brim. Rear extension shelters the nape.
    def brim(r,d,k,o):
        return [(x*r,y*d+.033*y*y+.028*max(0,y),k-.051*max(y,0)**2+o*x*x) for x,y in ring(32)]
    b.loft(m,[brim(.266,.29,.056,.012),brim(.278,.299,.068,.014),
         brim(.275,.294,.082,.013),brim(.221,.226,.092,.011)],True)
    edge=brim(.275,.295,.064,.013)
    b.pipe('Ink',edge+[edge[0]],.0081,7)
    form(b,m,[(.077,.219,.221,.004),(.099,.228,.224,.006),(.171,.225,.219,.008),
        (.212,.211,.202,.015),(.271,.159,.16,.022),(.303,.101,.102,.022),(.312,.035,.04,.022)],24)
    form(b,'Iron',[(.087,.221,.22,.004),(.095,.232,.228,.003),(.132,.23,.227,.004),(.138,.223,.223,.004)],24)
    hem(b,'Ivory',.108,.232,.226,.006,.003)
    for s in (-1,1):
        b.oval('Brass',.229*s,-.007,.118,.012,.024,.023,9,6)
        b.oval('Night',.219*s,-.006,.069,.017,.035,.061)
        for i in (0,1):
            with b.at(.136*s,.034 if i==0 else -.091,.196,az=-.148*s,ry=.12*s):
                b.oval(m,.058*s,0,.01,.023,.036,.057,10,6)
    b.pipe(m,[(0,-.189,.147),(0,-.178,.234),(0,-.134,.287),(0,-.072,.329),(0,.029,.345),(0,.143,.317),
              (0,.205,.268),(0,.224,.19),(0,.209,.124)],[.021,.026,.028,.028,.033,.033,.024,.017,.012],10)
    b.profile('Brass',[(-.076,.106),(-.08,.206),(-.043,.25),(0,.24),(.042,.25),(.08,.206),(.079,.109),(0,.089)],-.242,-.183)
    b.profile('Badge',[(-.065,.117),(-.068,.201),(-.04,.235),(0,.228),(.04,.235),(.068,.201),(.064,.116),(0,.101)],-.247,-.227)
    letters(b,num,0,-.25,.168,.076,'Ivory',.74,.077)
def face(b,j):
    skin=SKIN[j]
    hair='BraidDark' if not j else 'RustDark'
    with b.section('Face'),b.at(matrix=crown(j)):
        form(b,skin,[(-.213,.044,.053,-.022),(-.191,.115,.113,-.021),(-.152,.158,.144,-.02),
               (-.115,.182,.169,-.012),(-.063,.201,.183,-.009),(-.018,.206,.193,-.001),
               (.061,.201,.188),(.136,.178,.168),(.178,.128,.139),(.211,.054,.061)])
        for s in (-1,1):
            b.oval(skin,s*.197,.006,-.036,.038,.041,.055,12,8)
            b.oval(EARS[j],s*.222,-.013,-.038,.012,.02,.029,10,6)
            if not j:
                b.oval('Gold',s*.214,-.021,-.075,.011,.011,.012,10,6)
            # Eye offset sets a slight oblique gaze at the free end.
            x=s*.077+(.006 if not j else -.007)
            z=-.039 if not j else -.049
            y=-.181+.003*s*(1 if not j else -1)
            b.oval('Eye',x,y,z,.0163,.014,.021,13,9)
            b.oval('Cream',x-.003,y-.011,z+.005,.0045,.004,.004,7,4)
            if j:
                for i in range(3):
                    xx=.099+.014*i
                    b.oval('Sienna',s*xx,-.167+.0093*i,-.074-.007*(i%2),.0047,.0077,.0044,7,4)
            z=(.041 if s<0 else .022) if not j else (.013 if s<0 else .032)
            b.pipe(hair,[(s*.039,-.186,z-.012),(s*.074,-.181,z+.005),
                     (s*.101,-.168,z+.009),(s*.12,-.154,z-.002)],[.005,.009 if not j else .013,.009 if not j else .012,.004],8)
        b.oval(skin,0,-.19,-.071,.037 if not j else .032,.029,.029,12,7)
        if not j:
            b.pipe('Ebony',[(-.028,-.18,-.111),(-.015,-.183,-.113),(.009,-.184,-.111),(.037,-.177,-.101)],[.0034,.006,.005,.0028],9)
            b.oval('Lip',0,-.175,-.119,.019,.0067,.008)
        else:
            b.oval('Laugh',-.012,-.178,-.111,.019,.011,.014,11,7)
            b.pipe('Lip',[(-.025,-.18,-.119),(-.014,-.183,-.124),(.003,-.182,-.118)],.0048,8)
    with b.section('Hair and headwear'),b.at(matrix=crown(j)):
        if not j:
            b.oval('Ebony',0,.093,.016,.197,.149,.171,19,11)
            for i in range(9):
                a=.155+i*.35
                b.oval('BraidDark' if i%3 else 'Ebony',.179*cos(a),.023+.169*sin(a),-.018-.047*sin(a),.044,.065,.09,11,8)
            b.oval('SealRed',.025,.215,-.069,.104,.072,.073)
            for i in range(8):
                x,y=ring(8)[i]
                b.oval('Ebony' if i%2 else 'BraidDark',.044+.067*x,.268+.039*y,-.109+.046*y,.066,.08,.082,12,8)
            with b.at(0,-.004,.001,-.024,-.07,.014):helmet(b,'Maize')
            for s in (-1,1):b.oval('Ebony',.18*s,-.067,.01,.021,.029,.058,10,7)
        else:
            b.oval('RustDark',-.006,.065,.022,.203,.163,.168,18,10)
            for i in range(7):
                a=.144+i*.464
                b.oval('Sienna' if i%2 else 'RustCurl',.17*cos(a),.03+.153*sin(a),-.019-.015*(i%3),.052,.062,.074,11,7)
            for s in (-1,1):b.oval('RustCurl',.183*s,-.061,.013,.026,.057,.067)
            for j1 in range(4):
                with b.at(-.114+j1*.064,-.144-.026*sin(j1),.078+(j1%2)*.027,ry=-.5):
                    b.oval('RustCurl' if j1%2 else 'Sienna',0,0,0,.039,.036,.071,11,7)
            # Backwards station cap with brass take-up buckle.
            with b.at(0,.006,.073,.111,-.123,.053):
                form(b,'Pimento',[(-.014,.211,.212),(.041,.223,.221),(.106,.208,.198,.012),
                     (.151,.154,.15,.017),(.183,.083,.087,.019),(.191,.03,.029,.02)],24)
                hem(b,'Garnet',.006,.216,.215,.016)
                hem(b,'Line',.009,.23,.23,.005)
                b.oval('Garnet',0,.201,.004,.184,.152,.022,16,8)
                b.oval('Pimento',0,.205,.012,.182,.153,.019,18,8)
                b.oval('Garnet',0,.021,.193,.024,.025,.016,9,5)
                b.box('Night',0,-.217,.012,.089,.02,.035,-.006)
                b.box('Brass',-.011,-.228,.014,.047,.016,.031,-.003)
                b.box('Saddle',-.011,-.236,.014,.024,.007,.016,-.003)
def shoe(b,j,s):
    x,y=tailoring.stirrup(j,s,j==0)
    with b.section('Footwear'),b.at(x,y,0,az=s*.147):
        outlines=[(-.083,.071),(-.068,.097),(-.036,.104),(.042,.103),(.076,.086),(.09,.05),
              (.086,-.013),(.1,-.095),(.094,-.158),(.069,-.197),(.03,-.21),(-.031,-.211),
              (-.077,-.19),(-.099,-.151),(-.105,-.097),(-.091,-.02)]
        b.loft('Coal',[[(u*f,v*f,z) for u,v in outlines] for f,z in [(.929,0),(.993,.008),(1,.033),(.982,.045)]])
        def vamp(f,z,k):
            return [(u*f,v*f if v>=0 else v*f*k,z) for u,v in outlines]
        b.loft('Seaboot' if not j else 'Boot',[vamp(f,z,k) for f,z,k in [
             (.932,.039,1),(.986,.052,1),(.98,.079,.994),(.951,.101,.97),(.914,.116,.896),
             (.873,.137,.78),(.84,.15,.634),(.807,.165,.56),(.713,.173,.51),(.642,.182,.432)]],True)
        outline=vamp(.987,.044,1)
        b.pipe('Line' if not j else 'Fleck',outline+[outline[0]],.0057,7)
        for k in range(3):
            z=.167-k*.012;y0=-.089-.021*k
            b.pipe('Toecap' if not j else 'Cord',[(-.049,y0,z-.015),(-.021,y0-.003,z),(.021,y0-.003,z),(.049,y0,z-.015)],.0052,7)
        b.oval('Bronze',.078*s,.036,.13,.013,.011,.012,9,5)
        b.box('Line' if not j else 'Saddle',0,.094,.106,.037,.017,.056,-.006)
        b.oval('Lug' if j else 'Toecap',-.012,-.175,.076,.062,.031,.028,10,6)

def torso(b,j):
    if not j:
        with b.section('Turnout coat'):
            form(b,'Navy',[(.691,.221,.15),(.704,.242,.161),(.756,.243,.161),(.842,.223,.156),
                  (.972,.206,.143,-.008),(1.07,.213,.148,-.011),(1.152,.218,.146,-.014),
                  (1.232,.199,.126,-.02),(1.269,.128,.108,-.018)])
            hem(b,'Night',.701,.239,.159,.011)
            for z,w,d,cy in [(.754,.245,.162,0),(1.105,.218,.149,-.012)]:
                form(b,'Line',[(z-.029,w-.004,d-.004,cy),(z-.027,w+.006,d+.004,cy),
                 (z+.027,w+.005,d+.004,cy),(z+.029,w-.006,d-.004,cy)])
                hem(b,'Glow',z,w+.004,d+.003,.012,cy)
            b.pipe('Night',[(-.012,-.159,.704),(-.009,-.156,.844),(-.01,-.153,.97),
                  (-.011,-.16,1.075),(-.011,-.16,1.157),(-.008,-.149,1.235)],.017,9)
            for k in range(4):
                b.box('BuckleGold',0,-.17 if k!=1 else -.163,.834+k*.11,.079,.019,.021,-.003)
                b.box('Steel',.021,-.179 if k!=1 else -.172,.834+k*.11,.021,.011,.026,-.003)
            for s in (-1,1):
                with b.at(.129*s,-.135,.873,.443*s):
                    b.box('Azure',0,0,0,.112,.038,.122,-.011)
                    b.box('Night',0,-.018,.041,.117,.018,.047,-.006)
                    b.oval('Brass',0,-.028,.036,.009,.008,.009)
            with b.at(-.124,-.128,1.153,-.3):
                b.box('Iron',0,0,0,.086,.05,.134,-.009)
                b.rod('Iron',(-.023,0,.062),(-.023,0,.151),.007)
                b.box('Badger',.017,-.027,.028,.031,.009,.014)
                for i in range(3):b.box('Steel',0,-.026,-.011-i*.011,.061,.005,.004)
            b.turn(SKIN[j],0,-.024,[(1.214,.072),(1.362,.093)],16)
            form(b,'Night',[(1.194,.135,.123,-.024),(1.238,.163,.129,-.022),(1.283,.124,.113,-.02)])
            hem(b,'Corn',1.254,.151,.127,.008,-.022)
            b.box('Night',0,.128,1.05,.273,.036,.081,-.011)
            with b.at(0,.149,1.05,pi):letters(b,'FIRE',0,.002,0,.048,'Glow',.812,.079,.412)
    else:
        with b.section('Braces and waist'):
            b.pipe(SKIN[j],[(0,-.16,.993),(0,-.204,1.091),(0,-.236,1.164)],.087,16)
            with b.at(0,-.188,1.037,rx=.352):
                form(b,'Sleeve',[(-.067,.145,.113),(-.019,.154,.135),(.028,.133,.123),(.061,.103,.102)])
                hem(b,'Garnet',.042,.122,.116,.013)
            for s in (-1,1):
                points=[(.126*s,.079,.697),(.107*s,.056,.788),(.128*s,.003,.923),(.139*s,-.066,1.023),
                          (.144*s,-.14,1.058),(.14*s,-.232,1.05),(.116*s,-.306,1.011),(.107*s,-.31,.941),(.11*s,-.286,.866),(.115*s,-.242,.802),(.119*s,-.206,.749),(.121*s,-.163,.702)]
                b.pipe('Garnet',points,.0221,10)
                with b.at(.109*s,-.302,.867,az=.21*s,rx=.421):
                    b.box('Gold',0,0,0,.061,.033,.053,-.007)
                    b.box('Persimmon',0,-.018,0,.035,.011,.031,-.005)
            b.box('Harness',-.202,-.054,.690,.035,.121,.138,-.012)
            b.box('Saddle',-.219,-.054,.723,.02,.13,.065,-.009)
            b.oval('Gold',-.232,-.054,.71,.009,.01,.01)
            b.box('Brass',0,-.191,.706,.119,.017,.042,-.004)
def hold(j,s,e,pt,y,normal):
    Y=Vector(y).normalized()
    Z=(Vector(normal)-Y*Y.dot(Vector(normal))).normalized()
    w=pt-(Y*.091+Z*.031)*(.955 if not j else 1.027)
    return Vector(e),coordinates(j,w),shift_dir(j,Y),shift_dir(j,Z),'curl'
def gesture(j,s):
    if not j and s==-1:
        return hold(j,s,(-.37,-.178,1.075),CRANK,(0,-1,-.055),(0,0,-1))
    if not j:
        return (Vector((.36,-.176,1.035)),Vector((.511,-.351,1.242)),
           Vector((.329,-.29,.93)),Vector((.81,-.661,-.36)),'signal')
    if s<0:
        return hold(j,s,(-.328,-.278,.766),GRAB,(0,-1,-.093),(0,0,-1))
    return hold(j,s,(.34,-.295,.704),FEED,(0,-1,.273),(0,0,1))
def actor(b,j):
    with b.section('Trousers'):tailoring.trousers(b,'Night' if j==0 else 'Navy',j,not j)
    for s in [-1,1]:shoe(b,j,s)
    torso(b,j)
    face(b,j)
    for s in [-1,1]:
        a=(s*.196,-.016,1.174) if not j else (s*.209,-.168,.956)
        g=gesture(j,s)
        e,w,axis,normal,grip=g
        with b.section('Sleeves'):
            tailoring.sleeve(b,a,e,w,'Navy' if not j else 'Sleeve','Line' if not j else 'Workshirt',
                    'Glow' if not j else 'Ivory',small=j==1,braid=True)
        hand(b,j,s,SKIN[j],g)
    return b



def winder(b):
    # The reel and portable line touch on the underside of the centre wrap.
    with b.at(az=-pi/2):
        with b.section('Tripod'):
            for s in [-1,1]:
                y=.286*s
                b.box('Petrol',0,y,.046,.761,.083,.087,-.012)
                for t in [-1,1]:
                    x=.316*t
                    b.box('Rubber',x,y,.019,.124,.107,.038,-.01)
                    b.beam('Petrol',(x,y,.088),(0,y,.902),.058,.064,-.006)
                    bolt(b,x,y+.040*s,.06,s,.013,'Brass')
                    b.box('Brass',.224*t,y,.272,.067,.073,.045,-.005)
                b.box('Steel',0,y,.40,.388,.052,.031,-.006)
                axle(b,'Petrol',0,.904,y-.038,y+.038,.082,16)
                bolt(b,0,y+s*.037,.904,s,.044,'Gold')
            axle(b,'Petrol',-.293,.07,-.28,.28,.029)
            axle(b,'Gunmetal',-.202,.376,-.29,.29,.022)
            axle(b,'Gunmetal',0,.904,-.356,.396,.034,16)
            b.pipe('Petrol',[(-.267,-.281,.172),(-.468,-.281,1.073),(-.477,-.229,1.137),
                         (-.477,.229,1.137),(-.468,.281,1.073),(-.267,.281,.172)],.019)
            axle(b,'Hide',-.477,1.137,-.219,.219,.024,12)
            b.box('Petrol',0,-.326,.441,.39,.038,.143,-.013)
            letters(b,'BW 07',0,-.346,.439,.072,'Ivory')
        with anchor(b,'Take-up reel',(0,0,.904)):
            axle(b,'Braid',0,.904,-.226,.226,.277,32)
            for j in range(9):
                torus(b,'Hose' if j not in [0,2,6] else 'String',0,.047*(j-4),.904,.292,.023,36,8)
            for s in (-1,1):
                y=.227*s
                axle(b,'Poppy',0,.904,y-.014,y+.014,.349,36)
                torus(b,'Ivory',0,y+.012*s,.904,.312,.011,36)
                for i in range(7):
                    with b.at(0,y+.015*s,.904,ry=i*TAU/7):
                        b.box('SealRed',.206,0,0,.116,.014,.021,-.006)
                        axle(b,'Brass',.267,0,-.011,.011,.013,9)
        with anchor(b,'Crank',(0,0,.904)):
            axle(b,'Gold',0,.904,.344,.384,.052,9)
            b.beam('Brass',(0,.37,.904),(.16,.37,1.078),.04,.032,-.008)
            axle(b,'Steel',.16,1.078,.34,.405,.024,12)
            axle(b,'Hide',.16,1.078,.394,.592,.0135,32)
            axle(b,'Brass',.16,1.078,.586,.61,.018,12)
    return b
def box_seat(b):
    with b.section('Gear chest'):
        for s in (-1,1):
            for a in (-1,1):
                b.box('Rubber',a*.309,s*.166,.032,.114,.082,.064,-.009)
        cast(b,'Petrol',0,0,.196,.755,.456,.295,.053,.011)
        cast(b,'Night',0,0,.336,.764,.463,.033,.043,.008)
        cast(b,'Petrol',0,0,.377,.769,.464,.065,.045,.011)
        cast(b,'Oiled',0,0,.423,.773,.472,.042,.048,.008)
        b.box('Bark',0,0,SEAT-.009,.756,.456,.018,-.005)
        for s in (-1,1):
            b.box('Brass',.281*s,-.235,.327,.055,.018,.117,-.004)
            b.box('Iron',.281*s,-.243,.307,.032,.016,.052,-.004)
            with b.at(s*.377,0,.237,az=s*pi/2):
                b.box('Iron',0,0,0,.205,.021,.087,-.005)
                b.pipe('Brass',[(-.066,0,0),(-.061,-.023,-.047),(.061,-.023,-.047),(.066,0,0)],.009,7)
            b.box('Brass',s*.227,.232,.353,.081,.014,.066,-.004)
        with b.at(0,.23,.192,az=pi):
            letters(b,'FIELD KIT',0,0,0,.068,'Ivory',gap=.47)
    return b
def line_out(b):
    def path(*arcs,n=12):
        pts=[Vector(arcs[0][0])]
        for a in arcs:
            pts+=bez(*a,n)[1:]
        return pts
    with b.section('Hose'):
        a=Vector((-1.161,-.13,.612))
        # Set the outer end down on the paving first. A slack return enters
        # the left palm from its little-finger side.
        p=[a,(-1.161,-.378,.612),(-1.143,-.659,.418),(-1.107,-.719,.23)]
        q=[p[-1],(-1.075,-.796,.031),(-.991,-.873,.023),(-.711,-.851,.023)]
        k=[q[-1],(-.302,-.772,.023),(-.176,-.598,.023),(.235,-.76,.023)]
        t=[k[-1],(.459,-.853,.023),(.791,-1.003,.023),(1.058,-.819,.023)]
        x=[t[-1],(1.34,-.623,.023),(1.169,-.369,.023),(1.191,-.377,.276)]
        y=[x[-1],(1.214,-.382,.625),(1.246,-.568,.779),(1.094,-.581,.779)]
        pts=path(p,q,k,t,x,y,n=16)
        b.pipe('Hose',pts,.023,16)
        for j in (11,12,78):
            b.rod('Braid',pts[j],pts[j+1],.0243,10)
        b.rod('Hose',(1.097,-.581,.779),(1.049,-.581,.779),[.023,.014],14)
        b.rod('Hose',(.851,-.581,.779),(.727,-.581,.779),[.014,.023],14)
        b.rod('Hose',(.734,-.581,.779),(.561,-.581,.779),.023,16)
    with b.section('Keeper'):
        # Loose leather strap on the return, the buckle caught near the boot.
        b.pipe('Saddle',[(.735,-.58,.778),(.733,-.612,.746),(.742,-.669,.665),(.776,-.697,.484),(.879,-.699,.266),
                      (.942,-.688,.087),(.969,-.685,.047)],.012,8)
        with b.at(.968,-.685,.04618,az=-.222,ry=-.31):
            b.pipe('Brass',[(-.037,0,.032),(.037,0,.032),(.037,0,-.032),(-.037,0,-.032),(-.037,0,.032)],.005,7)
            b.rod('Brass',(0,0,.029),(.008,0,-.029),.004,6)
    with b.section('Feed grip'):
        b.rod('Hose',(.84,-.581,.779),(1.055,-.581,.779),.01452,32)
    with b.section('Branch grip'):
        b.rod('Ink',(.275,-.581,.779),(.488,-.581,.779),.01452,32)
    with b.section('Coupling'):
        with b.at(0,-.581,.779,ry=pi/2):
            b.turn('Brass',0,0,[(.478,.019),(.49,.034),(.502,.034),(.513,.053),(.572,.053),(.585,.033),(.615,.03)],18)
            b.turn('Iron',0,0,[(.519,.055),(.538,.055)],18)
            for v in (-1,1):b.box('Brass',0,v*.054,.548,.022,.028,.043,-.005)
            b.turn('Braid',0,0,[(.717,.024),(.755,.024)],12)
            b.turn('Brass',0,0,[(.109,.023),(.118,.029),(.145,.029),(.181,.031),(.263,.046),(.28,.037),(.289,.019)],18)
            b.turn('Ink',0,0,[(.104,.016),(.113,.016)],14)
            for z in (.134,.198,.228,.252):
                b.band('Bronze',0,0,z,.029+max(0.,z-.17)*.168,.004,14,5)
    return b
def scene_spec():
    return [(ACTORS[0],lambda b:actor(b,0),ORIGINS[0],YAWS[0]),
            (ACTORS[1],lambda b:actor(b,1),ORIGINS[1],YAWS[1]),
            ('Winder',winder,SPOOL,0),('Line-out',line_out,(0,0,0),0),('Field-chest',box_seat,SEAT_POS,YAWS[1])]
