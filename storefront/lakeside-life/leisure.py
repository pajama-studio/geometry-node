"""Afternoon at the bandstand. Personal belongings, instruments and picnic props."""
from joinery import *
PALETTE.update(Picnic='CD5949',CheckCream='F8DEAB',Butterfly='E1BB57',PicnicBlue='4D8384',MusicWalnut='5F3123',
    Varnish='A65124',Rosewood='803E24',IvoryKey='F3E9CD',Shellac='472C28',HornGold='C58530',HornLight='DFAB44',
    BellInside='945A2C',JazzBlue='2E546A',BuntingBlue='376173',Sailcloth='FAE9CA',Drumskin='F8DBA9',DeepRed='89382A')
def open_basket(b,w=.723,d=.428,h=.342):
    body(b,'Rush',[(0,w*.419,d*.427),(.031,w*.433,d*.449),(h,w*.5,d*.5),
            (h+.012,w*.482,d*.473),(.281,w*.412,d*.412)],18)
    body(b,'Woven',[(h-.074,w*.441,d*.431),(h-.031,w*.452,d*.422)],18)
    for j in range(8):
        f=j/7
        rib(b,'Larch' if j%2 else 'Maple',h*(.067+.884*f),w*(.438+.067*f),d*(.439+.059*f),.018)
    for u,v in ring(17):b.rod('Grain',(w*.431*u,d*.439*v,.016),(w*.498*u,d*.501*v,h-.008),.011,6)
    rib(b,'Cedar',h+.009,w*.497,d*.502,.021)
    with b.at(z=h,az=pi/2):
        arch(b,'ChestDoor',0,0,.234,.336,.029,-.027,.054)
    b.rod('Leather',(0,-.119,h+.298),(0,.119,h+.298),.027)
@common('Picnic-Basket','Leisure','Oval picnic hamper with a leather handgrip, two loaves and stoppered lemonade.')
def picnic(b):
    open_basket(b)
    for j in (-1,1):
        with b.at(.126*j,.037,0,ry=.194*j):
            if j<0:
                b.turn('Bottle',0,0,[(.244,.069),(.398,.068),(.434,.051),(.45,.026),(.531,.027)],12)
                b.turn('Loop',0,0,[(.522,.029),(.552,.029)],9)
            else:
                for y in (-.097,.029):
                    b.oval('Honey',0,y,.411,.072,.067,.231,13,6)
                    for k in range(3):b.oval('Ash',.002,y-.054,.41+k*.064,.052,.014,.014,9,4)
    b.oval('Apple',-.099,-.088,.378,.078,.081,.076)
    b.oval('Pear',.067,-.082,.39,.071,.07,.061)
@common('Checkered-Blanket','Textiles','Four-sided picnic blanket with a large gingham pattern and knotted fringe.')
def checked(b):
    b.box('CheckCream',0,0,.008,2.312,1.979,.016,.009)
    for i in range(14):
        for j in range(12):
            shade=('CheckCream','Honeysuckle','Picnic')[(i%2)+(j%2)]
            b.box(shade,(i-6.5)*.165,(j-5.5)*.1648,.016,.165,.1648,.007)
    for s in (-1,1):
        for i in range(24):
            x=1.142*s;y=(i-11.5)*.081
            b.rod('Ruffle',(x,y,.01),(x+.097*s,y+.018,.011),.01,6)
@common('Sun-Parasol','Leisure','Broad eight-panel parasol with a weighted base, scalloped edge and exposed struts.')
def sunshade(b):
    b.turn('ParkPine',0,0,[(0,.361),(.052,.367),(.117,.219),(.171,.091),(.292,.076)],12)
    b.turn('Maple',0,0,[(.221,.046),(2.842,.043)],10)
    for i in range(8):
        with b.at(az=i*pi/4):
            c='PicnicBlue' if i%2 else 'Cream'
            b.rod('Cedar',(0,0,2.096),(.807,-.347,2.427),.021)
            b.rod('Cedar',(0,0,2.833),(1.274,-.531,2.19),.019)
            p=[(-.53,2.194),(.53,2.194),(.272,2.628),(-.272,2.628)]
            b.loft(c,[[(x,y,z+t) for x,y,z in [(1.273,p[0][0],p[0][1]),(1.273,p[1][0],p[1][1]),(.657,p[2][0],p[2][1]),(.657,p[3][0],p[3][1])]] for t in (-.031,0)])
            b.loft(c,[[(.66,-.273,2.628+t),(.66,.273,2.628+t),(0,0,2.826+t)] for t in (-.029,0)])
            with b.at(1.273,0,2.202,pi/2):hem(b,c,0,1.065,0,0,.192)
    b.oval('Brass',0,0,2.864,.066,.065,.07)
@common('Festival-Kite','Leisure','A diamond kite with a bowed cane cross and a loose ribbon tail, displayed upright.')
def kite(b):
    # A hand-held kite for a lawn display. The small reel supplies a third support.
    b.turn('Maple',0,0,[(0,.121),(.042,.117),(.047,.076),(.158,.073),(.162,.117),(.212,.116)],11)
    b.turn('Linen',0,0,[(.041,.093),(.161,.095)],12)
    b.rod('ChestOak',(0,0,.163),(0,0,1.597),.016)
    b.rod('Brass',(0,-.096,1.119),(0,.031,1.119),.032)
    b.pipe('ChestOak',[(-.59,0,1.075),(0,-.071,1.12),(.59,0,1.075)],.017,7)
    for s in (-1,1):
        for h,c in ((1.593,'Picnic'),(.235,'Butterfly')):
            a='Picnic' if c=='Butterfly' else 'Butterfly'
            b.loft(c if s>0 else a,[[(0,-.016+t,h),(s*.582,-.021+t,1.077),(0,-.078+t,1.116)] for t in (-.011,.004)])
    tail=[(.0,0,.247),(.123,.081,.097),(.351,.076,.021),(.557,.123,.014),(.891,-.044,.016),(1.21,-.041,.019)]
    b.pipe('Loop',tail,.009)
    for x,y,z in tail[2:]:
        for s in (-1,1):
            b.slab('BuntingBlue',[(x-.024,y),(x-.047,y+.081*s),(x+.041,y+.074*s),(x+.019,y)],z-.009,z+.01)
@common('Pond-Yacht','Leisure','Small red pond yacht with cloth sails and a pennant, resting at the painted waterline.')
def yacht(b):
    b.loft('DeepRed',[[(x,-w*.7,0),(x,w*.7,0),(x,w,h),(x,-w,h)] for x,w,h in
       [(-.479,.009,.144),(-.249,.132,.099),(.038,.149,.086),(.356,.133,.111),(.458,.112,.137)]])
    b.slab('Maple',[(-.469,0),(-.257,-.131),(.363,-.128),(.459,-.111),(.459,.111),(.364,.127),(-.264,.131)],.054,.103)
    b.rod('Cedar',(-.084,0,.057),(-.084,0,.814),.014,8)
    b.rod('Walnut',(-.113,0,.197),(.428,0,.197),.013)
    b.profile('Sailcloth',[(-.079,.183),(.358,.209),(-.077,.762)],-.009,.006)
    b.profile('Ruffle',[(-.442,.158),(-.089,.234),(-.09,.728)],-.007,.009)
    b.profile('Picnic',[(-.084,.741),(-.084,.811),(.162,.781)],-.012,.009)
    b.rod('Loop',(-.081,0,.744),(-.449,0,.134),.006)
    for x in (-.239,.209):b.oval('Brass',x,-.135,.061,.031,.013,.029)
def sound_feet(b,w=.527,d=.329,z=.199):
    for s in (-1,1):
        b.box('Shellac',w*s,0,.037,.104,d*2,.074,.021)
        b.box('Rosewood',w*s,0,z*.552,.086,.103,z+.052,.003)
@common('Cello-on-Stand','Music','Full-size cello with shaped bouts, bridge, four strings and a bow resting on the stand.')
def cello(b):
    sound_feet(b,.218,.311,.247)
    b.box('Shellac',0,.006,.18,.532,.063,.087,.007)
    b.rod('Iron',(0,0,.021),(0,0,.423),.021)
    b.rod('Shellac',(0,.17,.054),(0,.189,1.159),.032)
    b.rod('Shellac',(0,0,.802),(0,.201,.822),.041)
    b.pipe('Shellac',[(0,.164,.057),(.042,.208,.188),(.216,0,.217)],.027)
    curve=[(0,.332),(.174,.359),(.243,.46),(.229,.576),(.163,.659),(.119,.691),(.122,.744),(.161,.826),(.202,.851),
           (.168,.97),(.126,1.011),(.061,1.064),(0,1.067)]
    shape=curve+[(-x,z) for x,z in curve[-2:0:-1]]
    b.profile('Rosewood',shape,-.089,.071)
    b.profile('Varnish',[(x*1.013,z) for x,z in shape],-.105,-.076)
    b.box('Shellac',0,-.107,1.051,.074,.067,.738,.009)
    b.box('Shellac',0,-.087,1.461,.091,.083,.161,.011)
    b.oval('Rosewood',0,-.094,1.571,.058,.061,.068)
    for s in (-1,1):
        b.pipe('Shellac',[(s*.084,-.104,.731),(s*.104,-.104,.694),(s*.079,-.104,.581),(s*.093,-.104,.568)],.008,6)
        for j in range(2):b.rod('ChestOak',(0,-.089,1.423+.074*j),(s*.086,-.089,1.423+.074*j),.016)
        b.rod('Shellac',(s*.208,-.052,.234),(s*.143,-.054,.423),.023)
    b.box('Maple',0,-.139,.618,.136,.089,.045,.007)
    b.profile('Shellac',[(-.024,.353),(-.061,.52),(.061,.52),(.024,.353)],-.159,-.067)
    for j in range(4):
        x=(j-1.5)*.017
        b.pipe('Towel',[(x,-.146,.439),(x,-.182,.62),(x,-.131,1.432)],.0024,5)
    b.rod('Walnut',(.212,-.09,.145),(.323,-.096,.989),.013)
    b.rod('Cream',(.209,-.103,.221),(.313,-.103,.98),.005)
    b.rod('Shellac',(.2,-.034,.217),(.232,-.132,.217),.022)
def horn_bell(b,z,r,opening='HornLight'):
    b.turn(opening,0,0,[(z,.042),(z+r*.494,r*.303),(z+r*1.243,r*.576),(z+r*1.721,r*.983),
        (z+r*1.785,r),(z+r*1.784,r*.924),(z+r*1.246,r*.512),(z+r*.471,r*.166)],18,True)
    b.band('Gold',0,0,z+r*1.753,r*.965,.017)
@common('Gramophone','Music','Tabletop wind-up gramophone with a flared brass bell, crank and shellac disc.')
def gramophone(b):
    b.box('MusicWalnut',0,0,.146,.661,.617,.288,.029)
    b.box('Varnish',0,0,.071,.71,.647,.061,.012)
    b.box('Varnish',0,0,.277,.693,.657,.066,.012)
    b.turn('Brass',0,-.049,[(.302,.243),(.344,.244)],21)
    b.turn('Ink',0,-.049,[(.338,.226),(.36,.227)],23)
    b.turn('BandRed',0,-.049,[(.359,.081),(.368,.081)],15)
    b.turn('Brass',0,-.049,[(.343,.014),(.39,.011)],9)
    b.pipe('Brass',[(.223,.227,.301),(.223,.224,.411),(.223,.167,.489),(.136,-.038,.463),(.136,-.054,.357)],.021)
    b.pipe('Brass',[(-.211,.241,.249),(-.206,.233,.578),(-.132,.241,.681),(-.018,.127,.717)],.053)
    with b.at(-.053,.165,.703,az=.39,rx=1.007):horn_bell(b,0,.372)
    b.pipe('Brass',[(.322,0,.161),(.403,0,.161),(.407,-.165,.114),(.495,-.167,.114)],.015)
    b.rod('Walnut',(.473,-.164,.114),(.571,-.164,.114),.024)
    label_plate(b,'ARIA',0,-.316,.176,.273,.096,'Brass','MusicWalnut')
@common('Concert-Drum','Music','Large striped concert drum on a rocking support with a felt-headed mallet.')
def drum(b):
    sound_feet(b,.411,.441,.776)
    b.box('Rosewood',0,0,.174,.882,.081,.054)
    with b.at(0,0,.876,rx=pi/2):
        b.turn('DeepRed',0,0,[(-.298,.507),(.298,.507)],24)
        for s in (-1,1):
            b.rod('Drumskin',(0,0,.274*s),(0,0,.323*s),.493,24)
            b.band('Rosewood',0,0,.316*s,.499,.036,24)
            b.band('HornGold',0,0,.248*s,.497,.022,24)
        for x,y in ring(12):b.rod('Gold',(.51*x,.51*y,-.299),(.51*x,.51*y,.299),.012)
    letters(b,'LAKE',0,-.324,.967,.181,'DeepRed')
    b.rod('Maple',(.383,-.194,.045),(.538,-.354,.652),.026)
    b.oval('Towel',.533,-.348,.661,.076,.079,.081)
@common('Celtic-Harp','Music','Floor harp with a bowed neck, twenty-one visible strings and brass tuning pegs.')
def harp_g(b):
    b.box('MusicWalnut',0,0,.081,.866,.433,.162,.066)
    b.beam('Varnish',(-.31,0,.081),(.369,0,1.277),.161,.29,.027)
    b.turn('Rosewood',-.33,0,[(.121,.074),(.246,.094),(.47,.057),(1.519,.054),(1.687,.076),(1.824,.089)],11)
    b.pipe('HornGold',[(-.33,0,1.751),(-.189,0,1.734),(.011,0,1.436),(.216,0,1.361),(.341,0,1.471),(.401,0,1.351),(.337,0,1.198)],.062,9)
    for j in range(21):
        t=j/20;x=-.26+.576*t
        z1=.151+1.76*(x+.272)
        z2=1.749 if t<.106 else 1.749-.34*min(1.,(t-.106)/.42)-.043*sin((t-.492)*5.836)
        b.rod('Towel' if j%4 else 'DeepRed',(x,-.012,z1),(x,-.012,z2),.004,5)
        b.rod('Shellac',(x,.018,z2),(x,-.086,z2),.012,7)
    b.oval('HornGold',-.328,0,1.829,.073,.074,.092)

@common('Reed-Organ','Music','Portable reed organ with two foot bellows, ebony stops and pierced backboard.')
def reed_organ(b):
    sound_feet(b,.609,.388,.889)
    b.box('Rosewood',0,.116,.695,1.206,.413,.432,.019)
    b.box('MusicWalnut',0,-.214,.809,1.381,.437,.124,.011)
    b.box('Varnish',0,.176,1.061,1.336,.31,.646,.022)
    b.box('MusicWalnut',0,.012,1.194,1.219,.077,.43,.039)
    b.box('Shellac',0,.143,1.417,1.396,.429,.114,.016)
    for j in range(10):
        x=(j-4.5)*.114
        b.rod('Brass',(x,-.041,1.069),(x,.046,1.069),.025,8)
        b.oval('IvoryKey',x,-.066,1.074,.036,.036,.033)
        b.box('ChestDoor',x,-.041,1.292,.039,.046,.196,.014)
    for i in range(35):
        x=(i-17)*.0334
        b.box('IvoryKey',x,-.236,.883,.0324,.32,.057,.005)
        if i%7 not in (2,6):b.box('Shellac',x+.016,-.164,.922,.021,.193,.046,.003)
    for s in (-1,1):
        x=s*.236
        with b.at(x,-.092,.194,rx=.408):
            b.box('MusicWalnut',0,0,-.039,.42,.608,.098,.016)
            b.box('JazzBlue',0,0,.014,.34,.499,.029,.012)
            for i in range(5):b.box('Gilt',0,(i-2)*.091,.029,.309,.025,.008)
        b.beam('Walnut',(x,.186,.261),(x,.239,.796),.082)
        b.box('Varnish',s*.638,-.19,.922,.086,.487,.114,.013)
        b.rod('HornGold',(s*.587,.203,1.461),(s*.587,.203,1.558),.037)
        b.oval('HornLight',s*.587,.203,1.566,.054,.054,.057)
@common('Fiddle-Case','Music','Open instrument case with fitted crimson lining, a fiddle, a bow and brass latches.')
def fiddle_case(b):
    b.box('Shellac',0,0,.091,.929,.441,.182,-.032)
    b.box('DeepRed',0,0,.159,.877,.411,.064,-.012)
    with b.at(0,.217,.159,rx=-.273):
        b.box('Leather',0,0,.219,.932,.093,.452,-.018)
        b.box('DeepRed',0,-.044,.218,.874,.034,.387,.031)
        b.rod('ChestDoor',(-.368,-.089,.239),(.359,-.089,.272),.014)
        b.rod('IvoryKey',(-.344,-.089,.216),(.361,-.089,.259),.0044,6)
        for x in (-.247,.246):b.box('Leather',x,-.081,.248,.024,.061,.136,.004)
    for x in (-.329,.329):
        b.box('Brass',x,-.227,.141,.051,.023,.071,.007)
        b.box('Brass',x,.206,.184,.092,.094,.081,.004)
    for x,r in ((.104,.121),(.277,.143)):
        b.turn('Varnish',x,0,[(.181,r),(.238,r),(.252,.862*r)],14)
        b.band('Ash',x,0,.236,r*.976,.006,14)
    b.box('Shellac',-.092,0,.244,.571,.042,.047,.008)
    b.oval('Rosewood',-.391,0,.239,.031,.05,.042)
    for i in range(4):
        y=(i-1.5)*.009
        b.rod('Gilt',(-.384,y,.261),(.374,y,.284),.0027,6)
        b.rod('Ink',(-.37+.032*i,-.052,.246),(-.37+.032*i,.049,.246),.011)
    b.box('Maple',.282,0,.264,.017,.123,.054,.004)
    with b.at(0,-.212,.096,rx=pi/2):
        handles(b,.249,0,.079,'Walnut')
@common('Tubular-Bells','Music','Thirteen graded brass chimes suspended from an iron frame with a foot damper.')
def chimes(b):
    for s in (-1,1):
        x=.773*s
        b.box('ParkPine',x,0,.059,.214,.781,.118,.038)
        b.turn('JazzBlue',x,0,[(.078,.091),(.21,.067),(.276,.047),(1.937,.046),(2.144,.081)],10)
        b.oval('Harp',x,0,2.176,.068,.068,.076)
    b.box('JazzBlue',0,0,2.032,1.549,.14,.144,.011)
    b.box('JazzBlue',0,0,.099,1.519,.107,.079,.013)
    b.box('Walnut',0,0,.263,.197,.523,.066,.021)
    b.rod('Steel',(0,0,.062),(0,0,.279),.033)
    for j in range(13):
        x=(j-6)*.108
        z=.425+1.004*(j/12)**.803
        b.rod('Loop',(x,0,1.838),(x,0,1.986),.008,6)
        b.turn('Brass' if j%3 else 'HornLight',x,0,[(z,.041),(z+.032,.046),(1.924,.048),(1.937,.037)],11)
        b.band('HornGold',x,0,z+.073,.041,.008,11,5)
@common('Concert-Cornet','Music','Brass cornet on a padded display cradle with curled tubing and three valves.')
def cornet(b):
    b.box('MusicWalnut',0,0,.027,.606,.271,.054,.034)
    b.box('DeepRed',0,0,.052,.572,.242,.023,.028)
    for x in (-.17,.134):
        b.turn('Brass',x,0,[(.052,.039),(.12,.019),(.166,.021)],8)
        arch(b,'Leather',x,.191,.044,.046,.021,-.049,.101,12,pi,2*pi)
    b.pipe('Brass',[(-.283,.023,.302),(.123,.024,.31),(.168,.023,.289),(.191,.031,.234),(.174,.039,.192),
                (.147,.031,.173),(-.181,0,.178),(-.213,-.011,.191),(-.237,-.041,.239),(-.224,-.046,.286),(-.177,-.049,.294),
                (.139,-.044,.29)],.021,11)
    for i in range(3):
        x=(i-1)*.063
        b.turn('HornGold',x,0,[(.139,.022),(.17,.027),(.321,.026),(.333,.012),(.376,.009),(.383,.024),(.396,.022)],10)
        b.oval('Cream',x,0,.397,.02,.02,.007,8,5)
    with b.at(.108,-.044,.292,ry=pi/2):horn_bell(b,0,.12)
    b.rod('Tin',(-.268,.021,.302),(-.316,.021,.302),.009)
    b.rod('Tin',(-.307,.021,.302),(-.339,.021,.302),.021,9)
