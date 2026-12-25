"""Needle and Thread. Fabric canopies, fitted dress forms and the treadle shop."""
from joinery import *
PALETTE.update(SewingRed='A14345',Briar='793348',CanvasRose='DD8775',Lace='FFEACF',TailorBlue='355969',
               Corset='BE8A57',ThreadRed='CA4529',Suit='415465',Lilac='8D79A5',Peony='D98387',Felt='456B65',
               HoneySilk='EAC16D',TailorGold='EBBB73',Tape='F7DE85',Melon='E7A478',Braid='B47746')
def fabric(b,x,w,z,shade='Briar',second='Lace',shape=9,front=.112,rear=.557,rise=.367):
    frame='Bronze'
    n=shape;width=w/n
    points=[(front+(rear-front)*i/5,z+rise*(i/5)**.59) for i in range(6)]
    for j in range(n):
        u=x+(j+.5-n/2)*width
        c=shade if j%2==0 else second
        b.loft(c,[[(a,y,h+t) for a,t in [(u-width/2,-.036),(u+width/2,-.036),(u+width/2,0),(u-width/2,0)]] for y,h in points])
        hem(b,c,u,width,front,z,.176)
    b.rod('Brass',(x-w/2-.047,front,z-.043),(x+w/2+.047,front,z-.043),.029,9)
    b.rod(frame,(x-w/2-.033,rear,z+rise-.03),(x+w/2+.033,rear,z+rise-.03),.043,9)
    for s in (-1,1):
        u=x+s*(w/2-.031)
        b.rod(frame,(u,front,z-.044),(u,rear,z-.416),.022,7)
        b.rod('Brass',(u,front,z-.04),(u,rear,z+rise-.041),.021,7)
def needle_badge(b,x,y,z):
    with b.at(x,y,z,0,0,.647):
        b.turn('Silver',0,0,[(-.721,.006),(-.414,.039),(.338,.039),(.451,.069)],10)
        for k in (-.213,.21):
            b.rod('TailorGold',(0,0,k),(0,.104,k),.021,7)
        with b.at(0,0,.519,rx=pi/2):
            b.band('Silver',0,0,0,.083,.031,14,5)
        b.pipe('ThreadRed',[(.52,.008,.728),(.34,.014,.763),(.119,.058,.636),(0,.051,.535),
                (-.011,-.082,.528),(-.231,-.082,.333),(-.414,-.049,.351),(-.513,-.022,.481),(-.472,.0,.608)],.022,8)
@tailor('Needle-and-Thread','Building','Tailoring rooms with a glazed fitting bay, scalloped awnings, spool finials and cut-stone detailing.',(9,6),
        ((2.547,3.381,2.839,143),(6.428,3.229,2.836,152)))
def dress_shop(b):
    w=9;d=6;h=4.176
    front=[win(2.227,2.494,.617,2.832,0,3),door(4.5,1.346,2.699,.216),win(6.773,2.494,.617,2.832,0,3)]
    end=[bay(3,3.191,.776,2.781,4)]
    rear=[win(2.091,1.706,1.146,2.819,.231),win(4.419,1.73,1.146,2.819,.231),door(6.936,1.512,2.69,.259,True)]
    left=[win(1.859,1.43,1.434,2.847,.184),win(4.166,1.469,1.434,2.847,.184)]
    shell(b,w,d,h,[front,end,rear,left],('CanvasRose','plain','Briar','Lace'),'wood')
    with b.section('Front'):
        for u in (.736,3.657,5.345,8.264):
            b.box('Briar',u,.49,1.984,.171,.166,3.746,.007)
            b.box('Claret',u,.422,.308,.215,.238,.377,.016)
            for z in (.538,3.197,3.848):b.box('TailorGold',u,.421,z,.236,.241,.11,.013)
        for u in (2.221,6.779):
            fabric(b,u,2.735,2.699,'SewingRed','Lace',9,.101,.543,.434)
            for j in range(3):
                v=u+.867*(j-1)
                b.box('Briar',v,.484,.341,.858,.158,.429,.009)
                b.box('SewingRed',v,.385,.341,.713,.043,.266,.015)
        sash_sign(b,'NEEDLE AND THREAD',4.5,6.576,3.591,'Briar','Lace','TailorGold',.309,.577)
        with b.at(w,0,0,pi/2):
            sash_sign(b,'FITTINGS',3,3.178,3.558,'Briar','Lace','Brass',.371,.566)
            for u in (.942,5.058):lamp_on_wall(b,u,2.611,'Briar')
        with b.at(w,d,0,pi):
            lamp_on_wall(b,5.851,2.489,'Briar')
            for u in (.995,7.97):drain(b,u,h,'Copper')
        with b.at(0,d,0,-pi/2):
            drain(b,3.006,h,'Copper')
        for x,y,a,l in sides(w,d):
            with b.at(x,y,0,a):
                for j in range(round((l-1.3)/.347)):
                    u=.719+j*.347
                    b.box('Lace',u,.417,3.943,.133,.194,.116,.008)
    top=h+.059
    with b.at(9,0,0,pi/2):
        gable(b,6,9,top,2.371,'Lace','Briar','ClayTile',False,.181)
    with b.section('Gables'):
        for x,y,a,l in sides(w,d)[1::2]:
            with b.at(x,y,0,a):
                for u in (1.933,4.067):
                    b.box('CanvasRose',u,.483,4.772,.11,.181,1.073,.011)
                b.box('Briar',3,.454,4.549,4.158,.189,.1,.009)
                with b.at(3,.321,5.186,rx=pi/2):
                    b.turn('Briar',0,0,[(-.298,.884),(.0,.87)],24)
                    b.band('TailorGold',0,0,.019,.828,.041,24,6)
                needle_badge(b,3,.253,5.186)
    with b.section('Roof'):
        for x in (.448,8.552):
            spool(b,x,3,top+2.384,.136,.342,'SewingRed')
            spire(b,x,3,top+2.701)
        f=lambda x,y:top+2.371*(min(y,d-y)-.181)/(3-.181)
        chimney(b,1.581,4.168,top+.576,.812,.659,2.016,'SewingRed','Briar')
        flashing(b,1.581,4.168,.829,.664,f,'Copper')
def spool(b,x,y,z,r=.05,h=.142,c='Briar'):
    b.turn('Maple',x,y,[(z,r),(z+.106*h,r),(z+.133*h,.576*r),(z+.866*h,.576*r),(z+.901*h,r),(z+h,r)],12)
    b.turn(c,x,y,[(z+.096*h,r*.86),(z+.914*h,r*.863)],12)
    for j in range(4):b.band(c,x,y,z+(.167+j*.186)*h,.862*r,.04*r,13,4)
    b.turn('Walnut',x,y,[(z+.969*h,r*.26),(z+1.007*h,r*.27)],9)
@tailor('Treadle-Machine','Equipment','Belt-driven sewing machine with a cast frame, flywheel, thread, needle bar and foot treadle.')
def sewing(b):
    for u in (-.426,.426):
        for v in (-1,1):
            b.beam('Iron',(u,v*.259,.037),(u,v*.186,.716),.037,.053)
            b.box('Iron',u,v*.263,.032,.092,.161,.064,.022)
            b.beam('CastIron',(u,.017,.603),(u,v*.254,.159),.051,.025)
        b.box('Iron',u,0,.146,.067,.542,.061,.008)
        b.box('Iron',u,0,.737,.065,.569,.06,.007)
        b.box('CastIron',u,0,.444,.056,.427,.047,.007)
        with b.at(u,0,.454,pi/2):hand_wheel(b,0,0,0,.144,'CastIron',5,.014)
    b.rod('Iron',(-.495,0,.144),(.501,0,.144),.021)
    with b.at(0,0,.165,rx=.142):
        b.box('Soot',0,0,0,.571,.312,.038,.013)
        for j in range(11):b.box('Iron',(j-5)*.051,0,.023,.032,.29,.016,.006)
    with b.at(.357,.021,.438,pi/2):
        hand_wheel(b,0,0,0,.252,'Iron',9,.023)
        b.rod('Brass',(0,-.098,0),(0,.066,0),.027,7)
    b.box('Cedar',0,0,.809,1.153,.656,.096,-.019)
    b.box('Walnut',0,-.179,.738,.668,.276,.088,-.008)
    b.oval('Brass',0,-.327,.737,.033,.023,.028,8,5)
    b.box('Iron',0,0,.868,.658,.371,.033,.058)
    b.box('Brass',-.199,-.021,.886,.153,.174,.011,.012)
    b.profile('Iron',[(-.266,1.021),(-.173,1.021),(-.142,1.158),(.061,1.151),(.114,1.099),
         (.149,.927),(.056,.9),(.046,.873),(.324,.873),(.291,.947),(.263,1.119),(.27,1.227),(.216,1.264),(-.231,1.251),(-.287,1.204)],-.082,.082)
    b.rod('Brass',(-.21,-.016,.902),(-.21,-.016,1.313),.014,8)
    b.rod('Silver',(-.21,-.016,.882),(-.21,-.016,.926),.005,5)
    b.box('Brass',-.211,-.083,1.138,.071,.021,.17,.014)
    b.rod('Brass',(-.116,-.084,1.196),(.226,-.084,1.194),.007,6)
    b.rod('Brass',(.147,0,1.195),(.402,0,1.195),.023)
    with b.at(.357,0,1.195,pi/2):hand_wheel(b,0,0,0,.109,'Iron',5,.016)
    for s in (-1,1):b.rod('Leather',(.357,.021+s*.257,.438),(.357,s*.113,1.195),.009)
    spool(b,.149,0,1.254,.037,.09,'ThreadRed')
    b.pipe('ThreadRed',[(.153,-.024,1.329),(-.179,-.027,1.31),(-.224,-.041,1.221),(-.211,-.029,1.063)],.0035,5)
@tailor('Dress-Form','Equipment','A linen dress form with pinned seams, turned finial and three-footed base.')
def dress_form(b):
    b.turn('Mahogany',0,0,[(.071,.087),(.122,.097),(.213,.042),(.773,.034),(.849,.067)],10)
    for i in range(3):
        with b.at(0,0,0,i*TAU/3):
            b.pipe('Mahogany',[(0,0,.15),(.123,0,.124),(.231,0,.061),(.294,0,.036)],[.051,.041,.033,.026],8)
            b.oval('Brass',.292,0,.032,.035,.029,.032,8,6)
    rows=[(.758,.217,.135),(.812,.24,.167),(.911,.229,.148),(1.084,.174,.112),(1.154,.177,.119),
         (1.265,.217,.163,-.025),(1.318,.231,.162,-.024),(1.413,.24,.115),(1.457,.184,.101),(1.512,.09,.081),(1.576,.082,.081)]
    body(b,'Canvas',rows,20)
    for sign in (-1,1):
        for f in (.446,.964):
            b.pipe('Braid',[(r[1]*f*sign,(r[3] if len(r)>3 else 0)-r[2]*sqrt(1-f*f),r[0]) for r in rows],.0065,5)
    b.turn('Mahogany',0,0,[(1.563,.098),(1.594,.104),(1.621,.061),(1.639,.047)],12)
    b.oval('Brass',0,0,1.657,.046,.047,.043)
    rib(b,'Briar',1.087,.178,.116,.016)
