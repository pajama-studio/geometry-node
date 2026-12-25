"""Five furnished, freestanding 6 m trades. Each has a removable roof and four elevations."""
from vendors import *

PALETTE.update(Cornsilk='F7D593',Aster='8EA28D',Tide='5E8D9B',Fishboard='93B6B8',Dusk='4B5F73',
               Waxpaper='FFE5AD',HoneyPaint='E2A142',Pistachio='B7C298',Tannin='773C2D',
               WashedClay='DF9773',Smoke='687071',Nectarine='D78552',Oyster='DFD1AC',
               ForestDoor='276151',TeaPaint='B8CCA4',DarkBean='533931')
DOORS={'Honey-House':3.,'Fish-Exchange':3.,'Potter-Studio':1.614,'Tea-Garden':3.,'Coffee-Mill':4.425}

def front_board(b,text,x,z,w,h,background,edge='Brass'):
    for s in (-1,1):
        b.box('Iron',x+s*w*.349,.314,z,.059,.237,h*.58,.009)
    placard(b,text,x,.213,z,w,h,background,'Cream',edge,.561)

def tooth(b,z,col='Gypsum',count=10):
    for x,y,a in SIDES:
        with b.at(x,y,0,a):
            for i in range(count):
                b.box(col,.624+i*(4.752/(count-1)),.332,z,.114,.211,.231,.008)

def wing(b,side,fn):
    x,y,a=SIDES[side]
    with b.at(x,y,0,a):fn()

def flowerbox(b,x,w,z,m,shade='Berry'):
    with b.section('Window boxes'):
        b.box(m,x,.224,z-.231,w,.272,.302,.023)
        b.box('Soil',x,.224,z-.081,w-.051,.24,.041)
        b.box('Cream',x,.22,z-.108,w+.04,.295,.061,.011)
        for s in (-1,1):b.beam('Iron',(x+w*.316*s,.146,z-.371),(x+w*.316*s,.441,z-.562),.039)
        n=max(3,int(w/.254))
        for k in range(n):
            cx=x+(k-(n-1)/2)*(w-.194)/(n-1)
            for i in range(3):
                a=2.416*i+.47*k
                blade(b,'Leaf' if i else 'Myrtle',(cx,.224,z-.137),(cx+.132*cos(a),.206+.144*sin(a),z+.133+.076*cos(a*3)),.049,a)
            bloom(b,(cx,.221,z-.141),(cx-.036,.168,z+.117+.079*sin(k*4.13)),shade if k%3 else 'Daisy',.083,False)

def hung_lights(b,height):
    with b.section('Roof'):
        shop_light(b,height)

def at_level(b,code,x,y,az=0,scale=1,offset=0,layer='Furnishings'):
    seat(b,code,x,y,LEVEL+offset,az,scale,layer=layer)

def bee_medal(b,y,z):
    with b.at(3,y,z,rx=pi/2):
        b.turn('Oiled',0,0,[(-.156,.508),(-.033,.533),(.011,.504)],6)
        b.turn('HoneyPaint',0,0,[(.006,.457),(.039,.451)],6)
        trim(b,'Gold',.034,.455,.026,6)
        b.oval('Oiled',0,-.062,.069,.241,.129,.069,14,7)
        for x in (-.123,.023):
            b.oval('Gold',x,-.063,.102,.048,.127,.048,9,5)
        b.oval('DarkBean',.219,-.038,.096,.089,.087,.054)
        for s in (-1,1):
            b.oval('Cream',-.057+.095*s,.109,.081,.119,.109,.047)
            b.rod('Oiled',(.228,-.001,.083),(.26+.059*s,.093,.093),.012)
            b.oval('Oiled',.26+.059*s,.095,.093,.022,.022,.021)
        b.oval('Cream',.25,-.029,.142,.022,.022,.017)
        
def honey_roof(b,h):
    half=[(.141,h+.078),(1.072,h+1.546),(3.,h+2.341)]
    for n in (0,2):
        x,y,a=SIDES[n]
        with b.at(x,y,0,a):
            b.profile('Cornsilk',[(.348,h-.054),(5.652,h-.054),(5.652,h+.316),
                    (4.951,h+1.477),(3,h+2.272),(1.049,h+1.477),(.348,h+.316)],.361,.629)
            b.box('Oiled',3,.341,h+.169,5.339,.149,.136)
            for s in (-1,1):
                for k,lo in [(1.637,1.61),(1.091,1.826),(.555,2.005)]:
                    b.box('Rafter',3+k*s,.354,h+.076+.5*lo,.103,.129,lo,.011)
                b.beam('Rafter',(3+s*2.505,.336,h+.211),(3+s*1.648,.336,h+1.377),.103)
                b.beam('Rafter',(3+s*1.592,.336,h+.224),(3+s*.571,.336,h+1.495),.103)
                b.beam('Rafter',(3+s*.541,.336,h+1.568),(3,.336,h+2.173),.092)
            if n==0:bee_medal(b,.231,h+1.049)
            else:
                for i in range(5):b.box('Beam',3,.294,h+.641+.113*i,.916,.213,.073)
    for s in (-1,1):
        for j in range(2):
            (a,z),(c,t)=half[j:j+2]
            x0,x1=3+s*(3-a),3+s*(3-c)
            folded_roof(b,'Slate','Ridge',x0,x1,z,t,.099,5.901,.138,.429,'Oiled',False)
            for k in range(6):
                u=k/6; v=(k+1)/6
                xi,xf=x0+u*(x1-x0),x0+v*(x1-x0)
                zi,zf=z+u*(t-z),z+v*(t-z)
                b.profile(('Shingle','Slate','Slate','Shingle','Slate','Dusk')[k],
                      [(xi,zi-.015),(xf,zf-.015),(xf,zf+.019),(xi,zi+.056)],.098,5.902)
                for r in range(13):
                    y=.36+.431*r+.139*(k%2)
                    b.rod('Ridge',(xi,y,zi+.05),(xf,y,zf+.014),.008,5)
            for y in (.104,5.896):
                b.beam('Cornsilk',(x0,y,z-.029),(x1,y,t-.029),.099)
        b.rod('Ridge',(3+s*1.928,.094,h+1.554),(3+s*1.928,5.906,h+1.554),.074,11)
        b.box('Ridge',3+s*2.856,3,h+.072,.133,5.89,.179,.008)
    ridgecap(b,'Ridge',3,h+2.391,.039,5.961,.41,.167)
    for end in (.084,5.916):b.rod('Ridge',(3,end-.044,h+2.317),(3,end+.044,h+2.317),.116,10)

def extractor(b):
    legs(b,'Iron',.62,.62,.416,.037)
    b.turn('Copper',0,0,[(.234,.061),(.396,.521),(.473,.542),(1.188,.531),(1.255,.556),(1.271,.505),(1.123,.481)],18)
    for z,r in ((.457,.539),(1.166,.541),(1.253,.545)):trim(b,'Brass',z,r,.027,18)
    b.turn('Honey',0,0,[(1.118,.491),(1.15,.486)],18)
    b.box('Iron',0,0,1.294,1.219,.127,.071,.009)
    b.rod('Iron',(0,0,1.119),(0,0,1.541),.04)
    b.rod('Steel',(0,0,1.534),(.217,0,1.533),.027)
    b.rod('Oiled',(.217,0,1.527),(.217,0,1.684),.038)
    b.pipe('Brass',[(0,-.436,.498),(0,-.621,.455),(0,-.653,.352)],.036)
    seat(b,'Measuring-cup',0,-.662)

@item('Honey-House','Honey shop with a gambrel roof, comb display, extractor and a sales desk.','Apiary',(6,6))
def honey_shop(b):
    h=3.391
    sections=[
       [(1.431,1.177,.772,2.521,'window',2),(3.,1.311,LEVEL,2.624,'open'),(4.566,1.171,.772,2.521,'window',2)],
       [(1.778,1.372,.912,2.547,'window',3,.428),(4.281,1.115,1.119,2.552,'window',2,.428)],
       [(1.521,1.203,LEVEL,2.318,'back'),(3.791,1.728,1.118,2.489,'window',3)],
       [(1.491,1.132,1.183,2.419,'window',2),(3.003,1.074,1.183,2.419,'window',2),(4.483,1.088,1.183,2.419,'window',2)]]
    masonry(b,('Rafter','Cornsilk','HoneyPaint'),sections,h,'LakeStone',0)
    with b.section('Front'):
        front_board(b,'HONEY',3,2.959,2.666,.468,'Bark')
        for x in (1.423,4.568):shade(b,x,1.479,2.753,'Maize',.294)
        for x in (2.211,3.793):lamp_box(b,x,2.228)
        wing(b,1,lambda:flowerbox(b,1.778,1.351,.912,'Rail','Pollen'))
        tooth(b,h-.184,'Rafter',11)
    with b.section('Roof'):honey_roof(b,h)
    hung_lights(b,h)
    for x in (1.51,4.457):
        at_level(b,'Side-cabinet',x,1.091,scale=.904)
        for i in range(6):
            if x>4 and i==3:continue
            at_level(b,'Honey-pot',x+(i-2.5)*.174,.962,.114*cos(i),1.184,.84976,'Window stock')
        at_level(b,'Honeycomb',x,1.229,.03,1.21,.84976,'Window stock')
    with b.section('Extractor'):
        with b.at(1.763,4.087,LEVEL,az=.387):extractor(b)
    at_level(b,'Writing-desk',4.833,3.029,-pi/2,.969)
    at_level(b,'Dining-chair',3.96,3.103,-pi/2)
    at_level(b,'Shop-till',1.192,2.667,pi/2,.817,.94)
    at_level(b,'Side-cabinet',1.192,2.667,pi/2)
    at_level(b,'Ladder-back-shelf',3.012,5.026)
    for i in range(3):
        for j in range(3):
            at_level(b,'Jam-jar' if j==1 else 'Honey-pot',2.716+i*.29,4.959+j*.041,.052,1.121,.25998+.42*j,'Stores')

def fish_relief(b,y,z):
    with b.at(3,y,z):
        b.oval('NavyHull',0,.046,0,.874,.091,.324,18,8)
        b.oval('Ice',-.128,-.022,.004,.551,.066,.176,13,6)
        b.oval('Tide',-.136,-.051,.075,.539,.053,.097,13,6)
        b.profile('Tide',[(.247,-.071),(.622,-.187),(.545,-.016),(.624,.171),(.234,.046)],-.089,-.031)
        b.oval('Ink',-.506,-.088,.047,.038,.019,.04)
        b.oval('Cream',-.515,-.101,.062,.012,.011,.011)
        b.pipe('Marine',[(-.153,-.076,.086),(-.074,-.101,-.028),(.074,-.078,-.053)],.018)

def fish_roof(b,h):
    # Louvered clerestory box, standing-seam side roofs and two fully cut end cheeks.
    for side in (0,2):
        x,y,a=SIDES[side]
        with b.at(x,y,0,a):
            b.profile('Fishboard',[(.362,h-.035),(5.638,h-.035),(5.638,h+.176),(4.194,h+.763),
                       (4.194,h+1.459),(3,h+1.964),(1.806,h+1.459),(1.806,h+.763),(.362,h+.176)],.371,.62)
            b.box('NavyHull',3,.363,h+.093,5.418,.142,.171)
            b.box('Cream',3,.321,h+.814,2.438,.13,.143)
            for s in (-1,1):
                b.box('Sash',3+1.158*s,.354,h+.756,.124,.123,1.463)
                b.beam('Sash',(3+2.526*s,.339,h+.166),(3+1.195*s,.339,h+.694),.086)
                b.beam('Sash',(3+1.174*s,.336,h+1.417),(3,.336,h+1.908),.092)
            if not side:fish_relief(b,.247,h+1.296)
            else:
                for j in range(5):b.box('Marine',3,.361,h+.956+.11*j,1.614,.122,.071)
            for s in (-1,1):
                b.box('Marine',3+s*.866,.369,h+.459,.056,.121,.675)
            with b.section('Roof'):
                b.box('NavyHull',3,.334,h+.473,1.857,.121,.531)
                for j in range(4):b.box('MilkBlue',3,.267,h+.292+j*.118,1.732,.038,.057)
    for s in (-1,1):
        x=3+1.138*s
        b.box('Pane',x,3,h+1.051,.023,5.192,.753)
        for j in range(10):
            b.box('Sash',x,.438+j*.569,h+1.086,.096,.066,.806)
        for t in (.781,1.149,1.406):b.box('NavyHull',x,3,h+t,.124,5.447,.092)
        folded_roof(b,'Tide','Marine',3+2.858*s,3+1.161*s,h+.124,h+.834,.091,5.909,.108,.423,'NavyHull')
        folded_roof(b,'Tide','Marine',3+1.374*s,3,h+1.501,h+2.104,.081,5.919,.129,.419,'NavyHull')
        b.box('NavyHull',3+2.846*s,3,h+.091,.143,5.809,.174,.015)
        b.box('Sash',3+1.342*s,3,h+1.459,.113,5.867,.111,.008)
    ridgecap(b,'Marine',3,h+2.108,.049,5.951,.438,.121)

@item('Fish-Exchange','Fishmonger with a glazed clerestory, ice tables, wash sink and delivery stock.','Exchange',(6,6))
def fish_shop(b):
    h=3.281
    sections=[
       [(3.,1.991,LEVEL,2.412,'barn')],
       [(1.459,1.134,.965,2.553,'window',2),(3.009,1.198,.965,2.553,'window',2),(4.549,1.085,.965,2.553,'window',2)],
       [(1.489,1.133,LEVEL,2.29,'back'),(3.764,1.868,.929,2.477,'window',3,.42)],
       [(1.703,1.532,.941,2.481,'window',3),(4.123,1.506,.941,2.481,'window',3)]]
    masonry(b,('Marine','Sash','Fishboard'),sections,h,'LakeStone',1)
    with b.section('Front'):
        front_board(b,'FISH EXCHANGE',3,2.907,4.034,.45,'NavyHull')
        for x in (.79,5.21):lamp_box(b,x,2.065)
        for i in (1,2,3):
            x,y,a=SIDES[i]
            with b.at(x,y,0,a):
                for j in range(3):b.box('Tide',3,.408,.464+.173*j,4.801,.045,.041) if i!=2 else None
                for xx,w,z0,z1,kind,*_ in sections[i]:
                    if kind!='window':continue
                    b.box('Marine',xx,.334,z0-.149,w+.136,.161,.083)
                    if i==1:shade(b,xx,w+.324,z1+.216,'Marine',.258)
    with b.section('Roof'):fish_roof(b,h)
    hung_lights(b,h)
    for x,y,ang in [(1.433,2.277,pi/2),(4.587,2.237,-pi/2)]:
        at_level(b,'Fish-on-ice',x,y,ang,.956)
    at_level(b,'Washstand',1.662,4.882)
    at_level(b,'Rack-of-oars',3.043,5.026,0,.941)
    at_level(b,'Fish-trug',4.793,3.939,-.316,1,-.00002)
    at_level(b,'Fishing-basket',4.016,4.121)
    with b.section('Cold store'):
        for k in range(2):
            with b.at(1.063+k*.63,3.781,LEVEL,az=.11*k):
                barrel(b,.285,.757,True)

def kiln(b):
    # Open firing mouth in a domed kiln with a flue directed into the stack.
    b.turn('Hearth',0,0,[(0,.83),(.171,.846),(.263,.786),(.337,.758)],19)
    b.turn('Terracotta',0,0,[(.3,.774),(.483,.763),(1.093,.735),(1.394,.657),(1.625,.51),
                         (1.781,.306),(1.897,.224)],22)
    for z,r in ((.383,.762),(1.143,.722),(1.457,.617)):trim(b,'Oiled',z,r,.037,22)
    b.turn('Smoke',0,0,[(1.794,.267),(1.913,.264),(2.023,.192),(3.34,.192)],12)
    for z in (2.115,3.167):trim(b,'Iron',z,.202,.022,12)
    b.profile('Hearth',[(-.424,.278),(.424,.278),(.424,.79)]+[(.424*cos(k*pi/16),.79+.426*sin(k*pi/16)) for k in range(1,17)],-.848,-.494)
    arch(b,'Brick',0,.794,.528,.527,.141,-.925,.44,21)
    for i in range(10):
        with b.at(0,0,.794,ry=(i-4.5)*.311):
            b.box('Nectarine' if i%3 else 'ClayBody',0,-.884,.457,.129,.154,.148,.005)
    for s in (-1,1):
        for k in range(3):b.box('ClayTile',s*.459,-.748,.387+k*.167,.139,.401,.164,.006)
    b.box('Limestone',0,-.748,.298,1.123,.631,.106,.018)
    for x,code in ((-.189,'Bud-vase'),(.112,'Lidded-crock')):
        seat(b,code,x,-.917,.351,.021,.774)

def pottery_roof(b,h):
    b.block('Rafter',.337,5.663,.337,5.663,h-.091,h+.123)
    b.block('Nectarine',.331,5.669,.331,5.669,h+.109,h+.179)
    for j in range(16):
        b.box('WashedClay' if j%3 else 'ClayRim',3,.506+j*.332,h+.182,5.068,.324,.028,.004)
    for x,y,a in SIDES:
        with b.at(x,y,0,a):
            b.slab('WashedClay',[(.322,.322),(5.678,.322),(5.413,.587),(.587,.587)],h+.063,h+.417)
            b.slab('Gypsum',[(.273,.273),(5.727,.273),(5.397,.603),(.603,.603)],h+.39,h+.473)
            for k in range(15):
                cx=.76+k*.32
                b.box('ClayTile' if k%4 else 'Terracotta',cx,.399,h+.477,.312,.371,.064,-.008)
            b.box('Terracotta',.401,.401,h+.483,.385,.385,.079,-.008)
    with b.at(4.356,4.157,h-.095):
        b.turn('Rafter',0,0,[(0,.69),(.514,.67),(.864,.526),(2.19,.487)],16)
        for j in range(8):
            z=.452+j*.222
            rr=.694-.023*j
            b.turn('RedBrick' if j%3 else 'Brick',0,0,[(z,rr),(z+.204,rr-.022)],16)
        b.turn('Gypsum',0,0,[(2.163,.562),(2.317,.551),(2.402,.455)],16)
        b.turn('Clay',0,0,[(2.362,.423),(2.734,.373),(2.748,.434),(2.897,.431),(2.904,.331),(2.634,.314)],16)
        b.turn('Hearth',0,0,[(2.657,.327),(2.719,.343)],16)

@item('Potter-Studio','Ceramics workshop with a wheel, kiln, sink and removable parapet roof.','Studio',(6,6))
def pots_shop(b):
    h=3.382
    sections=[
      [(1.614,1.191,LEVEL,2.553,'open'),(3.295,1.201,.697,2.524,'window',2,.515),(4.777,.919,.697,2.524,'window',2,.476)],
      [(1.363,1.18,1.168,2.464,'window',2),(2.943,1.131,1.168,2.464,'window',2)],
      [(1.627,1.155,1.382,2.502,'window',2),(3.911,1.152,LEVEL,2.387,'back')],
      [(1.526,1.139,.969,2.457,'window',2),(4.023,1.67,.969,2.457,'window',3)]]
    masonry(b,('ForestDoor','Waxpaper','WashedClay'),sections,h,'Oyster',2)
    with b.section('Tiles'):
        front_board(b,'POTTERY',3.057,2.985,2.855,.482,'ForestDoor')
        shade(b,1.614,1.584,2.593,'Terracotta',.319)
        for x,y,ang in SIDES:
            with b.at(x,y,0,ang):
                for j in range(16):
                    xj=.573+j*.324
                    b.box('Glaze',xj,.395,2.989,.314,.05,.307,.013)
                    b.profile('Cream',[(xj-.122,2.989),(xj,2.863),(xj+.122,2.989),(xj,3.115)],.358,.376)
                    b.oval('HoneyPaint',xj,.36,2.989,.067,.019,.061,7,4)
        lamp_box(b,2.471,2.049)
    with b.section('Roof'):pottery_roof(b,h)
    hung_lights(b,h)
    with b.section('Kiln'):
        with b.at(4.356,4.157,LEVEL,az=-.442):kiln(b)
    at_level(b,'Potters-wheel',2.957,2.773,.219)
    at_level(b,'Pottery-shelf',3.983,1.005,pi,.995)
    at_level(b,'Washstand',1.041,4.366,pi/2)
    at_level(b,'Step-ladder',3.043,4.427,-.227,.921)
    at_level(b,'Bar-stool',1.12,2.717)
    at_level(b,'Amphora',4.933,2.13,.67,1.37)
    at_level(b,'Bud-vase',4.531,2.103,-.073,1.71)

def square_roof(b,levels,rib,material):
    # A stepped copper roof. Shared mitres at every fold and a full underside.
    b.loft(material,[[(3+x*r,3+y*r,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]] for r,z in levels])
    for x,y,a in SIDES:
        with b.at(x,y,0,a):
            b.pipe(rib,[(3-r,3-r,z+.009) for r,z in levels[1:]],.044)
            for i in range(1,10):
                b.pipe(rib,[(3+r*(i/5-1),3-r,z+.005) for r,z in levels[1:]],.014,6)
            r0,z0=levels[0]
            b.box('Beam',3,3-r0,z0+.049,2*r0+.032,.077,.146,.007)
            b.box('Gold',3,3-r0-.03,z0+.028,2*r0+.038,.034,.036,.005)

def tea_roof(b,h):
    square_roof(b,[(2.882,h-.069),(2.89,h+.083),(2.014,h+.222),(1.35,h+.576),(1.018,h+.904)],'CopperRoof','Verdigris')
    b.box('Beam',3,3,h+.895,2.188,2.188,.142,.076)
    for x,y,a in SIDES:
        with b.at(x,y,0,a):
            b.box('Pistachio',3,2.036,h+1.173,2.076,.132,.497)
            for i in range(7):
                b.box('Rail',3+.284*(i-3),1.979,h+1.177,.041,.123,.536)
            for j in range(3):b.box('Jade',3,1.973,h+1.03+.149*j,1.817,.063,.051)
    square_roof(b,[(1.491,h+1.397),(1.496,h+1.494),(.848,h+1.675),(.352,h+2.007),(.127,h+2.318)],'Rail','Patina')
    b.turn('Brass',3,3,[(h+2.278,.177),(h+2.367,.202),(h+2.429,.081),(h+2.728,.027)],10)
    b.oval('Gold',3,3,h+2.521,.119,.119,.133)

def tea_table(b,x,y,angle=0):
    with b.at(x,y,0,az=angle):
        at_level(b,'Bistro-table',0,0)
        at_level(b,'Tea-service',0,0,.052,.876,.76,'Tea settings')
        for s in (-1,1):
            at_level(b,'Dining-chair',0,s*.629,pi if s<0 else 0)

@item('Tea-Garden','Tea room with a two-tier roof, wide glass panels and three set tables.','Tea room',(6,6))
def tea_shop(b):
    h=3.31
    sections=[
        [(1.373,1.22,.633,2.426,'window',3),(3.,1.394,LEVEL,2.518,'open'),(4.627,1.22,.633,2.426,'window',3)],
        [(1.808,1.799,.669,2.423,'window',3),(4.17,1.762,.669,2.423,'window',3)],
        [(1.648,1.337,1.193,2.483,'window',2,.466),(3.772,1.126,LEVEL,2.377,'back')],
        [(1.71,1.583,.717,2.542,'window',3,.402),(4.176,1.673,.717,2.542,'window',3,.402)]]
    masonry(b,('ForestDoor','TeaPaint','Gypsum'),sections,h,'Pistachio',0)
    with b.section('Shop front'):
        front_board(b,'TEA GARDEN',3,2.866,2.91,.472,'ForestDoor')
        for x,y,a in SIDES:
            with b.at(x,y,0,a):
                for k in range(12):
                    t=.634+k*.433
                    b.box('Rail',t,.339,3.113,.094,.19,.312,.007)
                    b.box('Gold',t,.231,3.037,.097,.041,.059)
                for xx in (1.222,4.778):
                    b.box('Enamel',xx,.374,2.892,1.319,.102,.075)
                    for j in range(5):
                        dx=xx+.272*(j-2)
                        b.oval('Gold',dx,.324,2.897,.062,.046,.062,8,4)
        for x in (1.373,4.627):
            shade(b,x,1.451,2.672,'Jade',.271)
            flowerbox(b,x,1.276,.633,'Rail','Rose')
        for x in (2.151,3.849):
            b.box('Rafter',x,.269,2.606,.083,.334,.081,.007)
            b.rod('Brass',(x,.153,2.621),(x,.153,2.328),.016)
            b.oval('Rose',x,.158,2.261,.149,.126,.212,12,7)
            for z in (2.054,2.449):b.turn('Oiled',x,.158,[(z-.021,.088),(z+.024,.088)],12)
            b.rod('Gold',(x,.158,2.061),(x,.158,1.924),.019)
    with b.section('Roof'):tea_roof(b,h)
    hung_lights(b,h)
    tea_table(b,1.467,1.826)
    tea_table(b,4.365,1.813)
    tea_table(b,1.454,3.948)
    at_level(b,'Side-cabinet',4.13,4.911)
    at_level(b,'Tea-service',3.963,4.879,.025,.941,.94,'Tea settings')
    at_level(b,'Bedside-lamp',4.645,4.922,0,.857,.94,'Tea settings')
    at_level(b,'Service-trolley',4.898,3.393,-pi/2,.944)
    at_level(b,'Upright-clock',3.202,4.875,0,.811)

def coffee_roof(b,h):
    # Northlight pair. Real vertical glazing along both tall edges.
    for j in range(2):
        a=.198+2.802*j
        c=a+2.802
        z0,z1=h+.139,h+1.628
        folded_roof(b,'Dusk','Charcoal',a,c,z0,z1,.128,5.872,.133,.387,'DarkBean')
        if j==0:b.box('Iron',a,3,h+.073,.121,5.777,.167,.009)
        b.box('Charcoal',c,3,z1-.006,.159,5.842,.123,.009)
        b.box('Pane',c-.069,3,h+.821,.027,5.204,1.404)
        for k in range(10):
            b.box('Rail',c-.071,.447+k*.567,h+.814,.09,.074,1.478,.006)
        for z in (.139,.831,1.532):b.box('Beam',c-.067,3,h+z,.104,5.391,.076)
        for y in (.433,5.567):
            b.profile('Oyster',[(a+.039,h-.067),(c-.028,h-.067),(c-.028,z1-.091),(a+.039,z0-.089)],y-.099,y+.099)
            b.box('Bark',(a+c)/2,y,h+.064,c-a-.074,.257,.138)
            b.box('Bark',c-.142,y,h+.799,.129,.261,1.463,.008)
            b.beam('Bark',(a+.091,y,h+.127),(c-.072,y,h+1.538),.144,.242)
            for k in (1,2,3):
                x=c-.21*k-.212
                b.box('DarkBean',x,y,h+.477,.144,.249,.539,.033)
                for i in range(3):b.box('Driftwood',x,y,h+.314+i*.142,.138,.281,.041)
    b.box('Beam',5.544,3,h+.084,.492,5.393,.083)
    b.box('Beam',.358,3,h+.084,.454,5.391,.087)
    with b.at(1.48,4.312,h):
        b.turn('Smoke',0,0,[(-.225,.181),(.918,.188),(1.285,.149),(2.193,.151)],14)
        for t in (1.003,1.844,2.134):trim(b,'Iron',t,.168,.025,14)
        b.turn('Copper',0,0,[(2.141,.21),(2.392,.21),(2.439,.243),(2.541,.248),(2.597,.316),(2.769,.041)],12)
        for u,v in ring(6):b.rod('Iron',(.241*u,.241*v,2.38),(.249*u,.249*v,2.588),.013)

def roaster(b):
    legs(b,'Iron',.834,.629,.482,.073)
    b.box('Iron',0,0,.483,1.177,1.116,.176,.077)
    with b.at(0,0,1.063,rx=pi/2):
        b.turn('Copper',0,0,[(-.532,.431),(-.49,.531),(.462,.531),(.519,.47)],19,True)
        trim(b,'Brass',.513,.458,.038,19)
        b.turn('DarkBean',0,0,[(.493,.349),(.559,.332),(.587,.233)],17)
        b.turn('Iron',0,0,[(.571,.224),(.618,.203)],16)
        trim(b,'Gold',.604,.182,.022,16)
        for u,v in ring(9):b.rod('Brass',(.395*u,.395*v,.487),(.395*u,.395*v,.553),.028,7)
    b.turn('Pewter',0,0,[(1.536,.177),(1.671,.183),(2.047,.444),(2.112,.453),(2.121,.404),(1.733,.162)],16)
    b.turn('DarkBean',0,0,[(1.741,.194),(1.877,.291)],16)
    b.turn('Iron',0,-.717,[(.286,.132),(.522,.137),(.579,.456),(.761,.46),(.762,.428),(.636,.415)],17)
    b.turn('Mocha',0,-.718,[(.633,.418),(.696,.423)],17)
    b.rod('Steel',(-.444,-.717,.757),(.444,-.717,.757),.02)
    b.pipe('Smoke',[(0,.329,1.331),(0,.581,1.604),(0,.573,2.416),(0,.027,2.719),(0,0,3.774)],.148,12)

@item('Coffee-Mill','Coffee shop and roastery with twin northlights, an espresso bar, pastry case and sacks.','Mill',(6,6))
def coffee_shop(b):
    h=3.751
    sections=[
        [(2.109,2.367,.656,2.703,'window',4,.5),(4.425,1.219,LEVEL,2.689,'open')],
        [(1.38,.97,.86,2.829,'window',2,.423),(2.962,1.107,.86,2.829,'window',2,.423),(4.571,1.022,.86,2.829,'window',2,.423)],
        [(1.341,1.143,LEVEL,2.49,'back'),(3.146,1.334,1.095,2.694,'window',2,.431)],
        [(1.737,1.402,1.113,2.729,'window',2),(4.278,1.51,1.113,2.729,'window',2)]]
    masonry(b,('Beam','Oyster','RedBrick'),sections,h,'Calcite',3)
    with b.section('Front'):
        front_board(b,'COFFEE MILL',3,3.159,4.263,.581,'DarkBean','Gold')
        shade(b,2.104,2.773,2.839,'Tannin',.329)
        lamp_box(b,3.576,2.394)
        for i in (1,3):
            x,y,a=SIDES[i]
            with b.at(x,y,0,a):
                for k in range(8):
                    b.box('Gypsum',.774+k*.629,.325,h-.246,.276,.181,.127,.009)
    with b.section('Roof'):coffee_roof(b,h)
    hung_lights(b,h)
    with b.section('Coffee roaster'):
        with b.at(1.48,4.312,LEVEL):roaster(b)
    at_level(b,'Pastry-case',2.061,1.153)
    at_level(b,'Coffee-bar',3.356,3.323)
    at_level(b,'Bar-stool',3.093,2.495)
    at_level(b,'Bar-stool',3.799,2.503)
    at_level(b,'Washstand',3.037,4.922)
    for i in range(3):
        at_level(b,'Coffee-sack',.951+.486*i,2.512,.127*i,.991,-.000015)
