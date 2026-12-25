"""Four original posed adult miniatures, each built around its own foot pivot."""
from market_day import *
from hands import hand,POSES
PALETTE.update(Skin='D28C63',Lids='AF603C',Cheeks='D8785D',Skin2='AE6D4A',Skin3='854734',
               Skin4='E4A074',PeachSkin='EB9067',Toffee='713524',Chocolate='402622',Eye='241718',
               Sienna='974628',Boot='603D31',Sole='352824',Denim='365969',Cloth='344756',
               Porcelain='FFF6D8',Navy='293C4A',Petal='D77862',Oat='E8D7B7',Twine='D4A350',Sand='E7B974',
               Mussel='223344',Collar='F1E5CC',Canvas='E9C997',Ochre='D68635',Apron='1F7568',
               LakeBlue='326B85',PineGreen='164D48',PierBlue='4E8190',Band='961F29',Cord='EBD196',
               Butter='F5CD7E',Leather='A26433',Caramel='BF7B40',
               Nail1='E5A680',Nail2='C88968',Nail3='A06150',Nail4='EDB58D')

def body(b,m,levels,n=16,smooth=True):
    # z, horizontal radius, depth radius, optional centre offset in Y and X
    b.loft(m,[[(rx*a+(offset[1] if len(offset)>1 else 0),ry*k+(offset[0] if offset else 0),z)
        for a,k in ring(n)] for z,rx,ry,*offset in levels],smooth)

def rib(b,m,z,rx,ry,t,cy=0):
    pts=[(rx*cos(i*TAU/20),cy+ry*sin(i*TAU/20),z) for i in range(21)]
    b.pipe(m,pts,t,6)

def straw(b,chef=False):
    if chef:
        with b.at(.001,.013,.125,-.07,.035,-.064):
            body(b,'Collar',[(-.056,.203,.211),(-.034,.214,.216),(.014,.207,.21),(.113,.171,.177),(.12,.166,.171)])
            rib(b,'Milk',-.036,.216,.218,.009)
            body(b,'Milk',[(.082,.179,.178),(.145,.217,.208),(.226,.199,.203),(.276,.122,.121),(.282,.04,.04)])
            for i,(u,v) in enumerate(ring(11)):
                b.oval('Cream',.154*u,.147*v,.172,.075,.069,.094+.009*cos(i*2.4),9,6)
    else:
        with b.at(.01,.025,.139,.02,-.17,.045):
            body(b,'Sand',[(-.04,.185,.191),(-.013,.309,.312),(.009,.313,.316),(.018,.217,.228),
                           (.127,.183,.184),(.164,.134,.148),(.156,.049,.056)],24)
            rib(b,'Twine',-.004,.316,.315,.009)
            body(b,'Cherry',[(.016,.224,.235),(.024,.229,.24),(.061,.219,.23),(.069,.207,.213)],28)
            for j in range(3):
                rib(b,'Twine',.084+j*.017,.203-.006*j,.205-.005*j,.0048)
            for i in (-1,1):
                b.oval('Poppy',.201,i*.049,.043,.043,.068,.031)
            b.oval('Band',.231,0,.043,.028,.03,.034)

def face(b,j):
    skin=['Skin','Skin2','Skin3','Skin4'][j]
    hair=['Sienna','Chocolate','Chocolate','Toffee'][j]
    body(b,skin,[(-.203,.057,.062,-.024),(-.18,.126,.119,-.033),(-.116,.184,.16,-.017),
                 (-.038,.209,.189,-.004),(.04,.204,.19),(.124,.18,.17),(.189,.131,.139),(.21,.054,.061)],20)
    b.oval(skin,0,-.189,-.069,.034,.028,.029)
    for s in (-1,1):
        b.oval(skin,.199*s,.006,-.036,.041,.038,.058)
        b.oval('Lids',.222*s,-.012,-.038,.015,.021,.031)
        x=.079*s
        b.oval('Eye',x,-.1805,-.023,.0155,.014,.022,10,6)
        b.oval('Cream',x-.004,-.1937,-.014,.0045,.0032,.005,6,4)
        b.pipe(hair,[(s*.047,-.186,.035),(s*.08,-.178,.046+(j==1)*.006),
                     (s*.105,-.164,.043),(s*.119,-.154,.034)],[.006,.009,.008,.004],7)
        if j in (0,3):
            for k in range(3):
                a=.092+.016*k
                b.oval('Lids',s*a,-.168+.010*k,-.071+.006*cos(k*2),.0047,.005,.005,6,4)
        if j==2:
            b.oval('Gold',.221*s,-.006,-.096,.017,.016,.02,8,5)
    b.pipe('Toffee' if j!=2 else 'Chocolate',[(-.041,-.167,-.113),(-.022,-.170,-.126),
           (0,-.172,-.128),(.023,-.17,-.122),(.041,-.167,-.109)],[.004,.006,.007,.006,.004],6)
    if j in (1,3):
        b.oval(hair,0,.073,-.011,.195,.146,.173,18,10)
    else:
        b.oval(hair,0,.072,.03,.223,.164,.202,17,10)
    if j==0:
        for s in (-1,1):
            b.pipe(hair,[(.065*s,-.128,.156),(.153*s,-.119,.086),(.19*s,-.077,.009),
                         (.187*s,-.042,-.091),(.199*s,-.056,-.132)],[.067,.064,.039,.022,.011],9)
            for k in range(4):
                b.oval('Sienna' if k%3 else 'Toffee',s*(.198-.022*k),.044+.044*k,-.052-.019*k,.047+.01*k,.062,.119,10,6)
        b.oval('Toffee',.024,.201,-.101,.129,.098,.124)
        b.pipe('Sienna',[(-.169,-.064,.068),(-.139,-.151,.088),(-.059,-.168,.129),(.093,-.111,.149)],
               [.019,.04,.047,.083],9)
        straw(b)
    elif j==1:
        for s in (-1,1):
            b.oval(hair,.174*s,-.021,.006,.035,.058,.076,9,6)
            b.pipe(hair,[(0,-.195,-.082),(s*.032,-.198,-.086),(s*.064,-.18,-.098),
                         (s*.086,-.17,-.091)],[.015,.021,.014,.005],8)
        straw(b,True)
    elif j==2:
        for i,(u,v) in enumerate(ring(16)):
            b.oval(hair,.179*u,.161*v+.026,.155+.027*sin(i*1.76),.077,.076,.085,10,6)
        b.oval(hair,0,.155,.243,.16,.139,.15,13,8)
        for s in (-1,1):
            b.oval(hair,.194*s,-.012,.045,.045,.063,.09,9,6)
        with b.at(0,0,0,0,-.27):
            body(b,'Ochre',[(.036,.218,.217),(.087,.233,.232),(.119,.224,.236)])
            b.oval('Maize',.026,-.233,.1,.044,.032,.038)
            for s in (-1,1):
                b.oval('Maize',.026+.043*s,-.237,.127,.049,.029,.032)
    else:
        for s in (-1,1):
            b.oval(hair,.174*s,-.028,.014,.034,.059,.073,9,6)
        with b.at(0,0,.089,.05,.058,-.05):
            b.oval('Navy',0,-.122,-.01,.213,.167,.026,15,6)
            body(b,'Denim',[(-.036,.221,.221),(.011,.231,.23),(.052,.225,.23,-.019),
                             (.123,.169,.166),(.161,.064,.066)],18)
            rib(b,'Navy',-.016,.226,.224,.012)
            b.oval('Brass',0,0,.157,.024,.025,.014)

def trousers(b,j):
    m=['Denim','Cloth','Bottle','OakDark'][j]
    for s in (-1,1):
        step=[.074,-.098,.052,.152][j]*s
        x=s*(.131 if j!=3 else .121)
        with b.at(x,step,0,s*.105):
            b.oval('Sole',0,-.044,.035,.107,.168,.035,12,6)
            b.oval('Boot' if j!=1 else 'Navy',0,-.046,.082,.109,.164,.074,12,7)
            b.oval('Boot' if j!=1 else 'Navy',0,.008,.122,.092,.105,.106)
            for k in range(3):
                b.pipe('Leather' if j!=1 else 'Denim',[(-.042,-.079-.019*k,.157-.008*k),
                    (0,-.084-.019*k,.169-.008*k),(.042,-.079-.019*k,.157-.008*k)],.005,5)
            body(b,m,[(.16,.086,.094),(.191,.098,.099),(.222,.085,.094),
                      (.345,.089,.096,-step*.33),(.422,.088,.104,-step*.51-.028),
                      (.551,.107,.11,-step*.68-.012,-.014*s),(.719,.111,.126,-step,-.032*s),
                      (.792,.085,.086,-step,-.042*s) if j==1 else (.86,.101,.119,-step,-.035*s)],12)
            body(b,'PierBlue' if j==0 else m,[(.153,.094,.099),(.164,.102,.109),(.206,.102,.108),(.218,.091,.10)],12)
    if j==2:
        body(b,'LakeBlue',[(.36,.293,.229),(.412,.299,.231),(.835,.201,.16),(.952,.181,.14)],20)
        rib(b,'Delft',.39,.296,.232,.013)

def torso(b,j):
    skin=['Skin','Skin2','Skin3','Skin4'][j]
    cloth=['Oat','Milk','Petal','Ochre'][j]
    apron=['Apron','Navy','Canvas','Denim'][j]
    body(b,cloth,[(.724,.189,.128),(.761,.217,.153),(.93,.2,.147),(1.094,.219,.16),
          (1.199,.231,.141),(1.254,.19,.117),(1.271,.121,.1)])
    b.turn(skin,0,0,[(1.233,.082),(1.372,.084)],14,True)
    body(b,'Collar',[(1.219,.152,.128),(1.261,.146,.123),(1.302,.105,.113)],16)
    if j in (0,1):
        rib(b,'Poppy' if not j else 'Lake',1.248,.139,.116,.028)
        with b.at(.061 if not j else -.023,-.143,1.237):
            scarf='Poppy' if not j else 'Lake'
            b.oval(scarf,0,0,0,.041,.033,.042)
            b.pipe(scarf,[(0,0,0),(.023,-.029,-.047),(.058,-.041,-.089)],[.018,.027,.005],7)
            b.pipe(scarf,[(0,0,0),(-.013,-.029,-.043),(-.022,-.051,-.105)],[.019,.03,.005],7)
    if j==1:
        for k in range(4):
            for s in (-1,1):
                b.oval('Cloth',s*.066,[-.149,-.146,-.154,-.147][k],.881+.078*k,.012,.011,.013,8,4)
        rigid=[(.701,.22,.16),(.707,.228,.17),(.726,.23,.173),(.734,.234,.176),(.747,.234,.176),(.751,.23,.173),(.776,.23,.174),(.82,.227,.166)]
        body(b,'Navy',rigid,24)
        b.pipe('Delft',[(-.066,-.155,.814),(-.112,-.17,.698),(-.103,-.166,.584)],[.019,.031,.023],6)
        b.oval('LakeBlue',-.066,-.156,.78,.035,.027,.025)
    else:
        body(b,apron,[(.795,.229,.171),(.89,.219,.169),(.907,.209,.159)])
        z0=.46 if j==2 else .529
        def bib(z,rx,ry,width):
            return [(rx*sin(width*(i/5-1)),.001-ry*cos(width*(i/5-1)),z) for i in range(11)]
        rows=[bib(z,rx,ry,wi) for z,rx,ry,wi in [(z0,.307 if j==2 else .272 if j==3 else .25,.234 if j==2 else .219 if j==3 else .197,1.25),
                (.711,.243,.182,1.33),(.895,.231,.169,1.37),(.916,.226,.163,.74),
                (1.10,.223,.174,.69),(1.17,.225,.164,.67)]]
        # Follow the tapered bib with short rows through the waist.
        rows[3:3]=[bib(.895+.021*t,.231-.005*t,.169-.006*t,1.37-.63*t)
                   for t in (1/7,2/7,3/7,4/7,5/7,6/7)]
        # Sew the front and lining into a closed sheet.
        outline=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0] for r in rows[-2:0:-1]]
        depth=.006
        outer=[v for row in rows for v in row]
        n=len(outer)
        f=[(a,a+1,a+12,a+11) for a in range(11*(len(rows)-1)) if a%11!=10]
        f.extend([tuple(k+n for k in quad[::-1]) for quad in f[:]])
        ids=[outer.index(p) for p in outline]
        for a,d in zip(ids,ids[1:]+[ids[0]]):
            f.append((a,d,d+n,a+n))
        b.geometry(apron,outer+[(x,y+depth,z) for x,y,z in outer],f,True)
        b.pipe('String' if j==2 else 'PineGreen' if j==0 else 'Cloth',rows[0],.006,6)
        for s in (-1,1):
            b.pipe(apron,[(s*.113,-.135,1.134),(s*.152,-.089,1.244),(s*.163,.011,1.267),
                     (s*.148,.084,1.229),(s*.109,.133,1.167),(s*.037,.166,1.089),
                     (-s*.019,.164,1.027),(-s*.077,.15,.949),(-s*.13,.126,.873)],.022,8)
            b.oval('Gold',s*.115,-.158,1.144,.013,.01,.013,8,5)
        # The curved pocket follows the apron and the pencil rests behind its top seam.
        def band(z,w,centre,edge,thick):
            return [(w*x,centre+(edge-centre)*x*x,z) for x in (-1,-.667,-.333,0,.333,.667,1)]+[
                    (w*x,centre+(edge-centre)*x*x+thick,z) for x in (1,.667,.333,0,-.333,-.667,-1)]
        b.loft(apron,[band(.654,.079,-.197,-.182,.017),band(.668,.101,-.20,-.176,.018),
                      band(.756,.100,-.199,-.168,.023),band(.812,.098,-.198,-.162,.019)],True)
        b.loft('Loop' if j==2 else 'Jade' if j==0 else 'Delft',[
            band(.797,.098,-.20,-.166,.008),band(.811,.098,-.2,-.166,.008)],True)
        b.rod('Maize',(.044,-.178,.794),(.059,-.177,.933),.009,6)
        b.rod('Berry',(.059,-.177,.933),(.061,-.177,.951),.009,6)

def basket(b,r=.193,h=.233,handle=True):
    b.turn('Birch',0,0,[(.0,r*.76),(.014,r*.804),(h-.016,r),(h,r),(h,r-.016),(.032,r*.737)],16)
    for k in range(6):
        b.band('Twine' if k%3 else 'Ash',0,0,.021+(h-.048)*k/5,r*(.817+.035*k),.009,16,5)
    for a,d in ring(16):
        b.rod('Cut',(r*.8*a,r*.8*d,.018),(a*r,d*r,h-.003),.009,5)
    b.band('Grain',0,0,h,r,.014,16,6)
    if handle:
        with b.at(az=.62):
            b.pipe('Grain',[(r*cos(i*pi/14),0,h-.008+.243*min(1.,1.128*sin(i*pi/14))) for i in range(15)],.0134,9)

import tailoring
def arm(b,j,side,elbow,palm,*_):
    cloth=['Oat','Milk','Petal','Ochre'][j]
    skin=['Skin','Skin2','Skin3','Skin4'][j]
    a=Vector((side*.18,.005,1.186))
    e,p=Vector(elbow),Vector(palm)
    u=(p-e).normalized()
    tailoring.sleeve(b,a,e,p,cloth,'Collar' if j!=2 else 'Rose')
    hand(b,j,side,skin)

def figurine(b,j):
    with b.section('Work clothes'):
        trousers(b,j)
        torso(b,j)
    with b.section('Portrait'):
        with b.at(0,-.017,[1.467,1.498,1.444,1.462][j],[.208,-.18,.22,.25][j],[.131,.148,.049,.075][j],[.052,-.06,.024,-.057][j]):
            face(b,j)
    with b.section('Sleeves'):
        for s,pose_spec in zip((-1,1),POSES[j]):
            arm(b,j,s,*pose_spec)
    with b.section('Carried goods'):
        if j==0:
            with b.at(.217,-.575,1.0972,.49,-.113,.032):
                fruit(b,'Apple',0,.0654)
            with b.at(-.253,-.283,.8336):
                # A narrow roll along the grip opens out into a hanging cloth.
                levels=[(-.247,.071,.015),(-.196,.074,.019),(-.124,.041,.018),(-.069,.021,.019),
                        (-.039,.018,.017),(.048,.018,.017),(.077,.023,.02),(.096,.012,.011)]
                def hanging(z,x,y):
                    a=max(-.064,z)
                    return (x,y*.921-.390*a,z-.079*a+.390*y)
                b.loft('Oat',[[hanging(z,a*w,d*r) for a,d in ring(12)] for z,w,r in levels],True)
                for s in (-1,1):
                    for dx in (-.527,.461):
                        b.pipe('LakeBlue',[hanging(z,dx*w,s*r*.833) for z,w,r in levels],
                            [.004,.004,.003,.002,.002,.002,.002,.002],6)
                for k in (-.226,.129,.686):
                    b.pipe('Linen',[hanging(z,k*w,-r*.815) for z,w,r in levels[:4]],[.009,.008,.006,.003],6)
        if j==1:
            with b.at(.451,-.111,.3,az=-pi/2-.62):
                basket(b,.174)
                for k in range(3):
                    with b.at((k-1)*.058,.014,.0305,.6+k,rx=-.17,ry=.28*(k-1)):
                        root_crop(b,k,1.125)
        if j==2:
            with b.at(.122,-.386,.846,0,0,-.534):
                for i,(u,v) in enumerate(ring(9)):
                    b.rod('Chive',(.012*u,.012*v,0),(.011*u,.011*v,.184),.0043,5)
                with b.at(0,0,.154):
                    bouquet(b,11,1,True,.371,.14,.068)
                b.turn('Canvas',0,0,[(.027,.017),(.155,.019),(.264,.117),(.269,.11),(.161,.014),(.028,.014)],12)
                b.band('Berry',0,0,.081,.019,.003,12)
        if j==3:
            with b.at(0,-.386,.903):
                box_tray(b,.532,.331,.189)
                b.box('Oak',0,0,.073,.457,.247,.101,.009)
                for i in range(4):
                    for k in range(2):
                        with b.at((i-1.5)*.108,(k-.5)*.113,.123,i*3+k):
                            fruit(b,'Pear',i*3+k,.052)
    return b
