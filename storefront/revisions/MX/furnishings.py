"""Freestanding shop fittings and café furniture."""
from tableware import *

def legs(b,mat,w,d,h,r=.022,out=.03):
    for i in (-1,1):
        for j in (-1,1):
            x,y=i*w*.5,j*d*.5
            b.rod(mat,(x+out*i,y+out*j,.015),(x,y,h),r,9)
            b.turn('Iron',x+out*i,y+out*j,[(0,r*1.14),(.027,r*1.11),(.036,r*.96)],8)
def panels(b,x,y,z,w,d,h,n=5,side=True):
    for j in range(n):
        m=('Grain','Birch','Cut','Birch','Pine')[j%5]
        u=((j+.5)/n-.5)
        b.box(m,x+(0 if side else u*w),y+(d*u if side else 0),z,w if side else w/n-.005,
            d/n-.005 if side else d,h,-.004)

@item('Dining-chair','Bent back made of steamed wood. Seat 0.46 m high.')
def dchair(b):
    legs(b,'Oiled',.346,.348,.415,.022,.026)
    for s in (-1,1):b.rod('Oiled',(.196*s,-.187,.198),(.196*s,.187,.198),.013)
    b.rod('Oiled',(-.193,.011,.201),(.193,.011,.201),.017)
    b.turn('Oak',0,0,[(.405,.204),(.42,.237),(.45,.237),(.46,.225)],20)
    b.turn('Rush',0,0,[(.457,.202),(.464,.194)],20)
    p=[(-.191,.146,.407),(-.204,.154,.591),(-.222,.18,.823),(-.183,.221,.88),
       (-.111,.249,.902),(0,.263,.909),(.111,.249,.902),(.183,.221,.88),(.222,.18,.823),(.204,.154,.591),(.191,.146,.407)]
    b.pipe('Oiled',p,.021,10)
    for k in range(-2,3):
        u=.055*k
        b.pipe('Grain',[(u,.172,.425),(u*1.07,.232,.78),(u*1.06,.263-.004*k*k,.905-.002*k*k)],.011)
    b.pipe('Oak',[(-.207,.165,.701),(-.108,.219,.702),(0,.227,.702),(.108,.219,.702),(.207,.165,.701)],.015,9)

@item('Bistro-table','Cast three-footed base with a marble top at 0.76 m.')
def round_table(b):
    for x,y in ring(3):
        b.turn('Iron',x*.321,y*.321,[(0,.034),(.036,.028)],8)
        b.pipe('Iron',[(x*.321,y*.321,.024),(x*.285,y*.285,.069),(x*.16,y*.16,.089),(0,0,.166)],[.024,.031,.022,.027],8)
    b.turn('Iron',0,0,[(.074,.049),(.163,.068),(.184,.07),(.231,.044),(.572,.038),(.658,.061),(.71,.184)],14)
    for h,r in ((.181,.067),(.241,.044),(.611,.053)):trim(b,'Brass',h,r,.007,13)
    b.turn('Gypsum',0,0,[(.703,.416),(.718,.441),(.752,.442),(.76,.431)],28)
    trim(b,'Brass',.733,.444,.008,28)

@item('Picnic-table','Long trestle table with seats on both sides. Top at 0.8 m.')
def communal(b):
    for s in (-1,1):
        for j in (-1,1):
            b.beam('Moss',(.749*s,.636*j,.024),(.749*s,.249*j,.747),.099,.101,.006)
            b.box('Iron',.749*s,.636*j,.028,.118,.138,.056,.007)
            b.rod('Brass',(.795*s,.467*j,.38),(.824*s,.467*j,.38),.018)
        b.box('Moss',.756*s,0,.382,.131,1.751,.121,.009)
        b.box('Moss',.749*s,0,.717,.113,.856,.092,.007)
        b.beam('Moss',(.364*s,0,.677),(.749*s,0,.377),.068,.075)
        panels(b,0,.722*s,.457,2.093,.333,.072,3)
    b.box('Oak',0,0,.703,1.577,.105,.119,.008)
    panels(b,0,0,.765,2.203,.937,.07,8)

@item('Parasol','Scalloped canvas parasol on a cast base. Canopy is a separate layer.')
def parasol(b):
    b.turn('Iron',0,0,[(0,.27),(.044,.266),(.079,.221),(.086,.114),(.159,.074),(.37,.05)],14)
    b.rod('Grain',(0,0,.284),(0,0,2.563),.028,12)
    trim(b,'Brass',1.234,.034,.007,10)
    with b.section(b.layer+' shade'):
        for j in range(12):
            with b.at(az=TAU*j/12):
                c=('Terracotta','Linen')[j%2]
                sectors=[]
                for r,z in stations_between([(.016,2.519),(.733,2.346),(1.204,2.073)],4):
                    sectors.append([(r*cos(a),r*sin(a),z+h-.022*(r/1.204)*(1-(a*12/pi)**2)) for h,points in
                                      ((0,range(-2,3)),(-.015,range(2,-3,-1))) for i in points for a in [i*pi/24]])
                b.skin(c,sectors)
                b.loft(c,[[(r*cos(a),r*sin(a),z) for r,z in
                           [(1.194,2.073),(1.207,2.073),(1.207,1.976-.066*cos(a*6)),(1.194,1.976-.066*cos(a*6))]]
                          for a in [i*pi/48 for i in range(-4,5)]])
                u,v=cos(pi/12),sin(pi/12)
                b.pipe('Grain',[(0,0,2.49),(.73*u,.73*v,2.324),(1.2*u,1.2*v,2.056)],.012,6)
                b.rod('Grain',(0,0,1.977),(.692*u,.692*v,2.328),.009,6)
        b.turn('Brass',0,0,[(2.485,.063),(2.544,.054),(2.603,.018)],10)

@item('Bar-stool','High counter stool with a brass foot rail.')
def barstool(b):
    legs(b,'Kelp',.22,.22,.729,.023,.068)
    trim(b,'Brass',.298,.215,.012,16)
    b.turn('Kelp',0,0,[(.664,.156),(.7,.188),(.73,.201)],16)
    b.turn('Oiled',0,0,[(.711,.198),(.731,.222),(.773,.224),(.784,.21)],20)

@item('Rocking-chair','Slatted chair with two continuous curved rockers.')
def rocker(b):
    for s in (-1,1):
        with b.at(.248*s,0,0,az=pi/2):
            b.profile('Oiled',[(x,.192*x*x+z) for z,seq in [(0,range(-5,7)),(.052,range(6,-6,-1))]
                               for i in seq for x in [i*.089]],-.028,.028)
            for j in (-1,1):
                b.beam('Grain',(.234*j,0,.05),(.168*j,0,.459),.052,.049,.006)
            b.beam('Grain',(-.139,0,.443),(-.157,0,.673),.043)
            b.beam('Grain',(.159,0,.425),(.339,0,1.141),.051)
            b.box('Oak',.027,0,.671,.501,.069,.043,-.007)
            b.box('Oak',0,0,.428,.462,.051,.064,.005)
    panels(b,0,0,.458,.526,.492,.039,6)
    for i in range(-3,4):
        b.beam('Cut',(i*.064,.162,.469),(i*.064,.334,1.108),.049,.039,.005)
    b.box('Oak',0,.337,1.105,.557,.071,.116,-.012)

def drawer(b,x,y,z,w,h,mat='Grain'):
    b.box(mat,x,y,z,w,.039,h,-.006)
    for s in (-1,1):b.rod('Brass',(x+s*w*.13,y-.014,z),(x+s*w*.13,y-.067,z),.011)
    b.rod('Brass',(x-w*.146,y-.066,z),(x+w*.146,y-.066,z),.012)

@item('Writing-desk','Bookkeeper’s desk with pigeonholes and two brass pulls.')
def writing_desk(b):
    legs(b,'Oak',1.212,.53,.742,.039,.007)
    b.box('Oak',0,0,.671,1.242,.532,.127,.004)
    for s in (-1,1):
        drawer(b,.284*s,-.282,.671,.533,.115)
        b.box('Oak',.654*s,.216,.933,.061,.256,.384,.004)
    b.box('Oiled',0,0,.759,1.427,.711,.072,-.008)
    b.box('Bottle',0,-.042,.796,.754,.414,.004,.007)
    b.box('Oak',0,.337,.951,1.333,.041,.332)
    b.box('Grain',0,.222,1.107,1.423,.293,.061,.007)
    b.box('Grain',0,.222,.951,1.336,.233,.029)
    for i in range(-2,3):b.box('Cut',i*.211,.216,.949,.02,.22,.313)

@item('Step-ladder','Folding ladder with five rungs and a narrow work platform.')
def step_ladder(b):
    for s in (-1,1):
        for j in (-1,1):
            b.beam('Grain' if j==-1 else 'Oak',(.298*s,.537*j,.046),(.241*s,0,1.638),.068,.083,.004)
            b.box('Iron',s*.296,.534*j,.039,.089,.108,.078,.004)
        b.rod('Bronze',(.279*s,-.281,.871),(.279*s,.281,.871),.015)
        b.rod('Brass',(.209*s,0,1.598),(.287*s,0,1.598),.029,10)
    for j in range(5):
        b.box('Cut',0,-.537+.088*(j+1),.277*(j+1),.606-.018*j,.144,.042,.005)
    b.box('Oak',0,0,1.637,.634,.394,.057,-.007)

@item('Ladder-back-shelf','Tapered shelf with work surfaces at 0.26, 0.68, 1.10 and 1.52 m.')
def shelf(b):
    for s in (-1,1):
        b.box('Marine',s*.524,.218,.89,.062,.072,1.78,.007)
        b.beam('Marine',(s*.524,-.23,.024),(s*.524,.064,1.774),.061,.067,.005)
        b.box('Iron',s*.524,-.23,.022,.071,.081,.044,.004)
    for j in range(4):
        b.box('Birch',0,.036*j,.232+.42*j,1.137,.506-.072*j,.056,-.007)
        b.box('Grain',0,.221,.281+.42*j,1.084,.027,.09,.004)
    b.box('Marine',0,.149,1.765,1.132,.25,.046,.005)
    for s in (-1,1):
        b.beam('Iron',(-.524*s,.246,.23),(.524*s,.246,1.523),.023,.026)

@item('Pie-safe','Four open shelves behind a glazed door. Remove the front for stocking.')
def safe(b):
    for s in (-1,1):
        b.box('Silt',s*.443,0,.823,.067,.514,1.646,.006)
        b.box('Oiled',s*.431,0,.076,.126,.559,.152,.009)
    for i in range(4):
        b.box('Pine',0,0,.17+i*.359,.896,.488,.046,.006)
    b.box('Oak',0,.239,.903,.861,.042,1.432)
    b.box('Grain',0,0,1.654,1.01,.564,.074,-.009)
    with b.section('Glazed door'):
        for s in (-1,1):
            b.box('Kelp',s*.395,-.25,.874,.063,.054,1.475,.006)
            b.box('Kelp',0,-.25,.874+.705*s,.782,.054,.073,.005)
        b.box('Clear',0,-.249,.874,.745,.012,1.343)
        b.box('Kelp',0,-.272,.874,.043,.029,1.343)
        b.oval('Brass',-.395,-.295,.873,.03,.033,.03)


@item('Washstand','Enamel basin with twin taps, a drain and a lower rack.')
def sink(b):
    legs(b,'Iron',.978,.546,.818,.033,.005)
    panels(b,0,0,.194,1.047,.579,.041,4)
    for s in (-1,1):b.box('Iron',s*.488,0,.166,.046,.584,.038,.004)
    for s in (-1,1):
        b.box('Marine',0,.27*s,.814,1.091,.063,.094,.012)
        b.box('Marine',.511*s,0,.814,.073,.536,.094,.007)
        b.box('Porcelain',.504*s,0,.814,.087,.542,.129,-.016)
        b.box('Porcelain',0,.252*s,.814,1.039,.078,.129,-.014)
    b.box('Cloud',0,0,.746,1.036,.553,.066,-.015)
    b.turn('Steel',0,0,[(.775,.052),(.782,.046)],18)
    b.pipe('Steel',[(0,0,.736),(0,0,.521),(0,.084,.451),(0,.29,.451)],.032,9)
    for s in (-1,1):
        b.turn('Brass',.176*s,.255,[(.871,.029),(.974,.034),(.997,.022)],10)
        b.rod('Brass',(.176*s,.191,.982),(.176*s,.31,.982),.014)
        b.oval('Poppy' if s==1 else 'Delft',.176*s,.252,.999,.015,.015,.01)
    b.pipe('Brass',[(0,.25,.855),(0,.25,1.129),(0,.207,1.19),(0,.063,1.19),(0,.006,1.146),(0,.006,1.076)],.022,10)

@item('Stacking-bins','Six compartment display with inclined bins and blank label clips.')
def bins(b):
    for s in (-1,1):
        for j in (-1,1):
            b.box('Oak',s*.609,j*.241,.679,.065,.064,1.358,.005)
            b.box('Iron',s*.609,j*.241,.049,.074,.073,.098,.006)
    for i in range(3):
        h=.203+.458*i
        b.box('Grain',0,0,h,1.251,.551,.061,.003)
        for s in (-1,1):
            with b.at(s*.299,0,h+.109,rx=.278):
                box_tray(b,.578,.528,.216)
                b.box('Ink',0,-.274,.122,.146,.026,.096,.007)
                b.box('Brass',0,-.288,.163,.073,.018,.025,.003)
    b.box('Kelp',0,.245,1.356,1.267,.095,.088,.003)

@item('Side-cabinet','Paneled sideboard with three drawers and a 0.94 m top.')
def cabinet(b):
    for s in (-1,1):
        for j in (-1,1):
            b.turn('Oak',s*.641,j*.204,[(0,.042),(.056,.068),(.104,.048),(.16,.05)],10)
    b.box('Kelp',0,0,.506,1.451,.539,.745,.021)
    b.box('Grain',0,0,.896,1.532,.614,.088,-.01)
    b.box('Oak',0,0,.157,1.481,.561,.088,.007)
    for i in range(-1,2):
        drawer(b,.463*i,-.281,.762,.43,.143,'Rail')
        b.box('Beam',.463*i,-.28,.428,.431,.039,.423,-.007)
        b.box('Rail',.463*i,-.304,.428,.359,.023,.349,-.007)
        b.oval('Brass',i*.463+.127,-.327,.496,.022,.021,.022)

@item('Service-trolley','Rolling tea trolley with tray beds at 0.22 and 0.82 m.')
def trolley(b):
    for s in (-1,1):
        for j in (-1,1):
            x,y=.424*s,.241*j
            with b.at(x,y,.067,rx=pi/2):
                b.turn('Iron',0,0,[(-.021,.067),(.021,.067)],14)
                b.rod('Brass',(0,0,-.03),(0,0,.03),.029,10)
            b.rod('Brass',(x,y,.066),(x,y,.879),.018,7)
            b.oval('Gold',x,y,.879,.023,.023,.026)
    for h in (.22,.82):
        b.box('Oak',0,0,h-.023,.894,.524,.046,.016)
        for s in (-1,1):
            b.box('Grain',0,.248*s,h+.016,.865,.019,.034,.005)
            b.box('Grain',s*.43,0,h+.016,.019,.489,.034,.005)
    b.pipe('Brass',[(.424,-.24,.809),(.561,-.239,.939),(.561,.239,.939),(.424,.24,.809)],.019,8)
    b.rod('Oiled',(.561,-.148,.939),(.561,.148,.939),.027,9)

@item('Open-book','Open sales ledger with a ribbon bookmark.')
def book(b):
    for s in (-1,1):
        with b.at(.117*s,0,.014,ry=-.069*s):
            b.box('Wine',0,0,0,.235,.309,.012,.005)
            b.box('Linen',0,0,.021,.223,.287,.034,.003)
            b.box('Cloud',0,0,.04,.217,.281,.006)
            for j in range(11):
                w=.154 if j not in (3,7) else .11
                b.box('LakeBlue',0,.111-.022*j,.043,w,.0016,.001)
                b.box('Cherry',.049,0,.0432,.001,.251,.0011)
    b.box('Wine',0,0,.008,.026,.312,.016)
    b.box('Poppy',.009,-.033,.044,.013,.362,.004,.001)
    b.box('Poppy',.009,-.067,.026,.009,.035,.039)

@item('Upright-clock','Clock case with a brass pendulum behind transparent glazing.')
def upright_clock(b):
    b.box('OakDark',0,0,.071,.622,.47,.142,-.011)
    b.box('Oak',0,.036,.99,.494,.34,1.748,.024)
    b.box('Ink',0,-.144,.959,.347,.023,1.197,.013)
    b.rod('Brass',(0,-.17,1.541),(.054,-.17,.531),.012)
    with b.at(.054,-.172,.53,rx=pi/2):
        b.turn('Gold',0,0,[(-.018,.107),(.018,.107)],20)
    for s in (-1,1):
        b.box('Grain',s*.21,-.17,.974,.084,.103,1.585,.012)
        b.box('OakDark',0,-.159,.965+s*.626,.479,.125,.116,.006)
    b.box('Pane',0,-.212,.968,.354,.014,1.204)
    b.box('Oiled',0,0,1.951,.656,.449,.69,.014)
    clock(b,0,-.219,1.984,.259)
    for h,w in ((1.61,.735),(2.288,.701),(2.345,.749)):b.box('Grain',0,0,h,w,.51,.069,.014)
    arch(b,'Oak',0,2.351,.326,.183,.063,-.237,.474,16)
    b.oval('Brass',0,0,2.553,.056,.056,.076)

@item('Cast-stove','Pot-bellied café heater with a copper flue and door latch.')
def stove(b):
    legs(b,'Iron',.356,.307,.249,.036,.078)
    b.turn('Iron',0,0,[(.172,.273),(.213,.292),(.31,.253),(.419,.263),(.557,.324),
            (.708,.331),(.826,.273),(.99,.241),(1.026,.316),(1.072,.319)],20)
    b.box('SteelGrey',0,-.304,.607,.359,.103,.371,-.019)
    b.box('Ink',0,-.363,.611,.289,.023,.288,.022)
    b.box('Ember',0,-.378,.613,.241,.009,.211,.031)
    for j in range(-2,3):b.box('Iron',.054*j,-.387,.609,.017,.021,.267)
    b.rod('Brass',(.15,-.32,.62),(.233,-.402,.62),.022)
    b.rod('Oiled',(.224,-.398,.62),(.341,-.407,.62),.034)
    b.pipe('Copper',[(0,.163,1.056),(0,.163,1.451),(0,.208,1.576),(0,.352,1.631)],.084,13)
    for z,r in ((.222,.286),(.906,.261),(1.019,.308)):
        trim(b,'Brass',z,r,.013)

@item('Bedside-lamp','Pleated lampshade and a ceramic base with pull cord.')
def lamp_table(b):
    b.turn('Celadon',0,0,[(0,.094),(.016,.098),(.041,.062),(.112,.101),(.165,.073),(.201,.039)],16,True)
    b.turn('Brass',0,0,[(.18,.023),(.307,.021)],10)
    b.oval('Lamp',0,0,.343,.051,.051,.067)
    lobed(b,'HoneyCake',[(.248,.159),(.46,.098),(.461,.09),(.251,.15)],18,.031,False)
    for h,r in ((.251,.158),(.463,.097)):trim(b,'Rattan',h,r,.006,24)
    for a,d in ring(3):b.rod('Brass',(0,0,.309),(.14*a,.14*d,.263),.005)
    b.rod('Loop',(0,0,.278),(.096,0,.186),.003)
    b.oval('Gold',.096,0,.18,.009,.009,.014)

@item('Tea-service','Tray, pot, two cups and a milk jug arranged for two guests.')
def tea_tray(b):
    b.box('Oak',0,0,.018,.741,.49,.036,.051)
    b.box('Ash',0,0,.037,.69,.438,.008,.042)
    for s in (-1,1):
        b.box('Grain',0,s*.23,.039,.673,.024,.034,.006)
        b.pipe('Brass',[(.355*s,-.124,.019),(.386*s,-.116,.091),(.386*s,.116,.091),(.355*s,.124,.019)],.009,7)
    put_item(b,'Teapot',-.071,.065,.041,-.021)
    put_item(b,'Milk-jug',.201,.073,.041,-.14)
    for s in (-1,1):
        put_item(b,'Tea-cup',s*.144,-.125,.041,.16*s)
        b.turn('Tea',s*.144,-.125,[(.085,.042),(.107,.046)],16)

@item('Shop-till','Countertop cash register with raised keys and receipt roll.')
def register_till(b):
    b.box('Oiled',0,0,.054,.441,.398,.108,-.012)
    drawer(b,0,-.186,.056,.401,.081,'Grain')
    b.box('Kelp',0,.051,.154,.411,.268,.109,-.007)
    b.box('Kelp',0,.099,.228,.397,.173,.183,-.02)
    b.box('Rail',0,.096,.325,.426,.188,.056,-.012)
    b.box('Brass',0,.086,.396,.322,.061,.123,-.01)
    b.box('Ink',0,.05,.398,.284,.018,.089)
    letters(b,'3.50',0,.039,.403,.057,'Linen')
    with b.at(0,-.076,.177,rx=.497):
        b.box('Rail',0,0,0,.409,.247,.061,-.006)
        for i in range(8):
            for j in range(3):
                x,y=(i-3.5)*.046,(j-1)*.065
                b.rod('Brass',(x,y,.02),(x,y,.058),.007,7)
                b.turn('Linen' if i<6 else 'Poppy',x,y,[(.048,.017),(.061,.017)],10)
    b.rod('Brass',(.189,.082,.234),(.259,.082,.234),.017)
    b.rod('Brass',(.254,.086,.234),(.254,-.021,.126),.011)
    b.rod('OakDark',(.247,-.021,.126),(.333,-.021,.126),.023)
    b.rod('Linen',(-.161,.19,.32),(-.045,.19,.32),.046,14)
    b.box('Cloud',-.105,.145,.366,.103,.117,.007)
