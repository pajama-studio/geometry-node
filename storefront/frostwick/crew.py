"""Winter toy makers. Shared facial and tailoring topology from the lakeside series."""
from toys import *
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
   Seaboot='2D3539',Toecap='424643',Sleeve='A3BEB3',Sienna='BA6438',
   Turnup='527285',WornDenim='47677A',Line='E6AB55',Badge='B44E2C',
   Workshirt='D9B47B',Dye='182E3C',Toe='C19159',BraidDark='392319',Cable='F5BA55')
SKIN=['CocoaSkin','PeachSkin']
EARS=['CocoaEar','Ear']
PALETTE.update(Heather='257566', SilverCurl='C8773F', SmokeCurl='8F4628',ApronJL='743C36',Biscuit='E2B267', PlumJL='893949')
def crown(j):
    return pose(-.019,-.056,1.514,.204,.215,-.083) if j==0 else pose(-.01,-.257,1.235,-.132,.49,.045)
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
    hair='BraidDark' if not j else 'SmokeCurl'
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
            with b.at(0,-.004,.001,-.024,-.07,.014):cap(b)
            for s in (-1,1):b.oval('Ebony',.18*s,-.067,.01,.021,.029,.058,10,7)
        else:
            b.oval('SmokeCurl',-.006,.065,.022,.203,.163,.168,18,10)
            for i in range(7):
                a=.144+i*.464
                b.oval('SmokeCurl' if i%2 else 'SilverCurl',.17*cos(a),.03+.153*sin(a),-.019-.015*(i%3),.052,.062,.074,11,7)
            for s in (-1,1):b.oval('SilverCurl',.183*s,-.061,.013,.026,.057,.067)
            for j1 in range(4):
                with b.at(-.114+j1*.064,-.144-.026*sin(j1),.078+(j1%2)*.027,ry=-.5):
                    b.oval('SilverCurl' if j1%2 else 'Sienna',0,0,0,.039,.036,.071,11,7)

            with b.at(0,.026,.1,az=.11,rx=-.087):
                form(b,'Dusk',[(-.046,.196,.19),(.016,.229,.224),(.092,.238,.213),(.163,.196,.16,.023),(.229,.124,.11,.079),(.259,.036,.039,.118)])
                form(b,'Redcoat',[(-.017,.226,.218),(.009,.243,.237),(.058,.239,.236),(.082,.229,.21)])
                hem(b,'Milk',.02,.244,.236,.011)
                b.oval('Shell',0,.124,.25,.078,.073,.066,13)
            for s in (-1,1):
                torus(b,'Bronze',.078*s,-.211,-.055,.056,.004,24)
                b.rod('Bronze',(.134*s,-.211,-.055),(.207*s,-.016,-.033),.004)
            b.rod('Bronze',(-.025,-.211,-.052),(.025,-.211,-.052),.004)
            for s in (-1,1):
                with b.at(s*.04,-.182,-.104,ry=.28*s):
                    b.oval('SilverCurl',0,0,0,.054,.018,.018,13)
def cap(b):
    form(b,'Redcoat',[(.046,.187,.188),(.085,.235,.228),(.159,.225,.219,.008),(.23,.179,.161,.012,-.027),(.306,.06,.08,.036,-.102),(.32,.04,.035,.055,-.135)])
    form(b,'Shell',[(.034,.222,.214),(.05,.236,.233),(.114,.241,.234),(.135,.226,.226)])
    for i in range(26):
        with b.at(az=i*TAU/26):
            b.rod('Milk',(0,-.23,.056),(0,-.233,.113),.01,7)
    b.oval('Holly',-.132,.054,.33,.081,.082,.077,16)
    star(b,.001,-.24,.081,.063,'Gold')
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
        with b.section('Painter coat'):
            form(b,'Heather',[(.691,.221,.15),(.704,.242,.161),(.756,.243,.161),(.842,.223,.156),
                  (.972,.206,.143,-.008),(1.07,.213,.148,-.011),(1.152,.218,.146,-.014),
                  (1.232,.199,.126,-.02),(1.269,.128,.108,-.018)])
            hem(b,'Night',.701,.239,.159,.011)

            for s in [-1,1]:
                for k in range(5):
                    z=.794+.09*k
                    b.oval('Brass',s*.076,-.145-(.01 if k in (0,4) else 0),z,.016,.012,.016)
                b.pipe('Heather',[(0,-.158,1.065),(.097*s,-.151,1.172),(.095*s,-.106,1.256)],.028)
            b.turn(SKIN[j],0,-.024,[(1.219,.084),(1.384,.095)],16)
            form(b,'Poppy',[(1.187,.136,.151,-.017),(1.226,.176,.164,-.025),(1.282,.171,.161,-.022),(1.324,.122,.102,-.012)])
            b.pipe('Redcoat',[(.138,-.046,1.256),(.135,-.147,1.151),(.081,-.17,1.021),(.139,-.191,.952)],.041)
            for i in range(4):
                x=.128+.014*(i-1)
                b.rod('Gold',(x,-.19,.974),(x+.017,-.19,.894+i*.003),.005)
            b.box('Biscuit',0,-.145,.831,.215,.037,.168,-.016)
            for i in range(3):
                b.oval(['Redcoat','Holly','Gold'][i],.062*(i-1),-.165,.829+.018*i,.016,.009,.018,9)
    else:
        with b.section('Braces and waist'):
            b.pipe(SKIN[j],[(0,-.16,.993),(0,-.204,1.091),(0,-.236,1.164)],.087,16)
            with b.at(0,-.188,1.037,rx=.352):
                form(b,'Sleeve',[(-.067,.145,.113),(-.019,.154,.135),(.028,.133,.123),(.061,.103,.102)])
                hem(b,'Bottle',.042,.122,.116,.013)
            for s in (-1,1):
                points=[(.126*s,.079,.697),(.107*s,.056,.788),(.128*s,.003,.923),(.139*s,-.066,1.023),
                          (.144*s,-.14,1.058),(.14*s,-.232,1.05),(.116*s,-.306,1.011),(.107*s,-.31,.941),(.11*s,-.286,.866),(.115*s,-.242,.802),(.119*s,-.206,.749),(.121*s,-.163,.702)]
                b.pipe('Bottle',points,.0221,10)
                with b.at(.109*s,-.302,.867,az=.21*s,rx=.421):
                    b.box('Gold',0,0,0,.061,.033,.053,-.007)
                    b.box('Briar',0,-.018,0,.035,.011,.031,-.005)
            b.box('Harness',-.202,-.054,.690,.035,.121,.138,-.012)
            b.box('Saddle',-.219,-.054,.723,.02,.13,.065,-.009)
            b.oval('Gold',-.232,-.054,.71,.009,.01,.01)
            b.box('Brass',0,-.191,.706,.119,.017,.042,-.004)

GRIPS=[(-.391,-.499,.946),(-.27,-.579,.846),(.264,-.579,.846)]
def gesture(j,s):
    if not j and s>0:
        return (Vector((.378,-.185,1.026)),Vector((.399,-.444,1.175)),
                Vector((.01,-.782,.62)),Vector((-.11,-.62,-.79)),'signal')
    e=Vector((-.345,-.169,.955) if not j else (.335*s,-.279,.755))
    grip=Vector(GRIPS[0 if not j else 1 if s==-1 else 2])
    y=Vector((0,-1,-.119 if not j else .162)).normalized()
    z=Vector((0,-y.z,y.y))
    w=grip-(y*.091+z*.031)*(.955 if not j else 1.027)
    return e,w,y,z,'curl'
def actor(b,j):
    with b.section('Trousers'):tailoring.trousers(b,'Midnight' if not j else 'ApronJL',j,not j)
    for s in [-1,1]:shoe(b,j,s)
    torso(b,j)
    face(b,j)
    for s in [-1,1]:
        a=(s*.196,-.016,1.174) if not j else (s*.209,-.168,.956)
        g=gesture(j,s)
        e,w,axis,normal,grip=g
        with b.section('Sleeves'):
            tailoring.sleeve(b,a,e,w,'Heather' if not j else 'Sleeve','Gold' if not j else 'Workshirt',
                    'Linen' if not j else 'Ivory',small=j==1,braid=True)
        hand(b,j,s,SKIN[j],g)
    if not j:
        with b.at(*GRIPS[0]),b.section('Wet paint'):
            b.rod('Saddle',(-.181,0,0),(.181,0,0),.0135,22)
            for s in (-1,1):
                b.pipe('Brass',[(.162*s,0,0),(.174*s,0,-.042),(.173*s,0,-.192),(.119*s,0,-.222)],.009,10)
            with b.at(0,0,-.411):paintcan(b)
    else:
        with b.section('Toy inspection'):
            b.rod('Ash',(-.35,-.579,.846),(.35,-.579,.846),.01452,20)
            with b.at(0,-.579,.846,rx=.08):
                b.box('Birch',0,0,-.025,.402,.21,.037,-.009)
                with b.at(.013,0,-.008,matrix=Matrix.Translation((.01,0,-.008))@Matrix.Diagonal((.753,.753,.753,1))):blocktoy(b)
                for x in (-.155,.155):b.box('Gold',x,0,-.031,.024,.215,.036,-.004)
    return b
def stool(b):
    with b.section('Workshop stool'):
        b.box('Cedar',0,.047,.426,.528,.421,.05808,-.011)
        for s in (-1,1):
            b.box('Bottle',s*.183,.047,.218,.053,.326,.417,.012)
            b.box('Iron',s*.183,.047,.016,.079,.335,.032)
        b.box('Cut',0,.047,.189,.362,.049,.072)
    return b

