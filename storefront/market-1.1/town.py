"""Small public buildings and furnishings for the two new town courts."""
from harbour import *

def post_base(b,x,y,h,paint='Rail'):
    b.turn('Iron',x,y,[(0,.206),(.081,.201),(.148,.143),(.179,.117),(.333,.123),(.387,.089)],11)
    b.turn(paint,x,y,[(.363,.092),(.493,.078),(.578,.063),(h-.174,.057),(h-.069,.094),(h,.087)],11)
    for z,r in ((.383,.1),(.521,.079),(h-.058,.101)):
        b.band('Brass',x,y,z,r,.013,12,6)

def town_lantern(b,x,y,z):
    with b.at(x,y,z):
        b.turn('Iron',0,0,[(0,.036),(.067,.126),(.108,.138)],6)
        b.turn('Lamp',0,0,[(.103,.116),(.434,.172)],6)
        for u,v in ring(6):
            b.rod('Beam',(.118*u,.118*v,.097),(.177*u,.177*v,.448),.014,6)
        b.turn('Beam',0,0,[(.424,.192),(.458,.204),(.492,.177),(.591,.062)],6)
        trim(b,'Brass',.477,.192,.011,6)
        b.oval('Gold',0,0,.606,.046,.046,.055)
        
@item('Bandstand','Octagonal concert shelter with an open front, a timber dais and a removable copper roof.','Dais')
def bandstand(b):
    with b.at(az=pi/8):
        b.turn('Cobble',0,0,[(0,2.659),(.131,2.661),(.182,2.597),(.399,2.597)],8)
        b.turn('Paving',0,0,[(.39,2.633),(.416,2.667),(.471,2.667)],8)
        b.turn('Grain',0,0,[(.459,2.553),(.498,2.548)],8)
        for r in (1.739,2.12,2.44):
            trim(b,'Birch',.497,r,.019,8)
        for i,(u,v) in enumerate(ring(8)):
            x,y=u*2.436,v*2.436
            with b.section('Columns'):
                b.turn('Rail',x,y,[(.47,.153),(.674,.148),(.727,.111),(1.397,.098),
                         (1.465,.079),(2.911,.079),(3.064,.128),(3.178,.144),(3.36,.146)],10)
                for z,r in ((.678,.152),(1.382,.109),(3.124,.143)):
                    b.band('Brass',x,y,z,r,.019,10)
                b.oval('Gold',x,y,3.628,.058,.058,.091,9,5)
        with b.section('Roof'):
            b.turn('Rail',0,0,[(3.266,2.646),(3.349,2.661),(3.436,2.771)],8)
            b.turn('Patina',0,0,[(3.411,2.842),(3.483,2.887),(3.778,1.834),(4.45,.39),(4.582,.191)],8)
            for c,z,r in [('Gold',3.355,2.679),('Beam',3.464,2.859),('CopperRoof',3.767,1.867)]:
                trim(b,c,z,r,.043,8)
            for u,v in ring(8):
                b.pipe('CopperRoof',[(2.858*u,2.858*v,3.476),(1.826*u,1.826*v,3.784),
                    (.387*u,.387*v,4.455),(.177*u,.177*v,4.601)],.042)
            b.turn('Brass',0,0,[(4.529,.239),(4.59,.246),(4.718,.158),(4.83,.077),(4.944,.046)],10)
            b.oval('Gold',0,0,4.986,.088,.088,.157)
            hanging(b,0,0,3.331,.61)
    for i in range(8):
        with b.at(az=i*pi/4):
            if not i:
                b.box('Limestone',0,-2.722,.086,1.866,.611,.172,-.014)
                b.box('Paving',0,-2.596,.246,1.853,.313,.166,-.009)
            else:
                with b.section('Parapet'):
                    for h in (.623,1.306):b.box('Beam',0,-2.249,h,1.875,.094,.087,.007)
                    for k in range(7):
                        b.rod('Rail',(.219*(k-3),-2.249,.638),(.219*(k-3),-2.249,1.284),.018,6)
                        b.oval('Brass',.219*(k-3),-2.249,.967,.043,.041,.07,7,4)
            with b.section('Columns'):
                for s in (-1,1):
                    b.beam('Rail',(.937*s,-2.25,2.691),(.392*s,-2.25,3.29),.087)
                arch(b,'Brass',0,2.916,.813,.335,.038,-2.294,.087,16)

@item('Pergola','Garden passage with braces, open rafters and grape clusters.','Posts')
def pergola(b):
    for s in (-1,1):
        for t in (-1,1):
            x,y=1.564*s,1.016*t
            b.box('Calcite',x,y,.173,.306,.311,.346,-.015)
            b.box('Oiled',x,y,1.324,.161,.161,2.301,.013)
            b.beam('Grain',(x,y,1.897),(x-.563*s,y,2.469),.084)
            b.beam('Grain',(x,y,1.801),(x,y-.679*t,2.578),.081)
        b.box('Grain',0,1.016*s,2.508,3.937,.19,.161,.023)
    for k in range(-4,5):
        b.box('Grain' if k%2 else 'Cut',.402*k,0,2.638,.138,2.757,.181,.029)
    with b.section('Grape vines'):
        for j,s in enumerate((-1,1)):
            points=[(1.602*s,-.984*s,.24),(1.52*s,-1.123*s,.878),(1.678*s,-1.059*s,1.477),
                    (1.609*s,-.913*s,1.936),(1.502*s,-1.135*s,2.513),(1.23*s,-1.131*s,2.719),
                    (.723*s,-1.03*s,2.793),(.226*s,-1.006*s,2.733),(-.837*s,-.977*s,2.68)]
            b.pipe('Bark',points,[.061,.054,.049,.046,.043,.036,.029,.022,.017],8)
            for n,(a,c) in enumerate(zip(points[2:],points[3:])):
                for k in range(10):
                    root=Vector(a).lerp(Vector(c),k/10)
                    phase=k*2.42+n*.88
                    tip=root+Vector((.248*cos(phase),.31*sin(phase),.28*cos(k+n)+.087))
                    blade(b,('Thyme','Leaf','Juniper','Elm')[(k+n)%4],root,tip,.153,phase)
                    if k==2 and n>=2:
                        with b.at(*root):
                            b.rod('Bark',(0,0,.01),(.045,-.108,-.131),.012)
                            for p in range(12):
                                r=.065*(1-p/16)
                                b.oval('PlumSkin' if p%3 else 'Plum',.046+r*cos(2.4*p),-.108+r*sin(2.4*p),
                                       -.114-.021*p,.056,.053,.056,7,4)

@item('Clock-pillar','Four-sided street clock on a fluted base.','Pillar')
def street_clock(b):
    b.box('Cobble',0,0,.089,1.012,1.012,.178,-.023)
    b.box('Calcite',0,0,.271,.871,.871,.203,.056)
    b.turn('Beam',0,0,[(.311,.391),(.433,.43),(.517,.337),(.915,.302),(.959,.336),(1.131,.253),(2.243,.193),(2.478,.38),(2.586,.418)],10)
    for u,v in ring(10):
        b.rod('Rail',(.238*u,.238*v,1.046),(.199*u,.199*v,2.25),.029,7)
    for h,r in ((.963,.329),(1.11,.279),(2.248,.207),(2.478,.389)):
        trim(b,'Brass',h,r,.028,10)
    with b.section('Dials'):
        b.box('Bottle',0,0,3.126,.994,.994,1.146,.046)
        for i in range(4):
            with b.at(az=i*pi/2):
                clock(b,0,-.485,3.103,.414)
                b.box('Brass',0,-.489,2.615,.927,.043,.028)
        b.box('Beam',0,0,3.731,1.203,1.203,.116,.053)
        with b.at(az=pi/4):
            b.turn('Patina',0,0,[(3.772,.821),(3.854,.636),(4.063,.219),(4.211,.119)],4)
        b.oval('Brass',0,0,4.227,.129,.129,.147,12,6)
        b.turn('Gold',0,0,[(4.311,.066),(4.539,.018)],9)

@item('Twin-lantern','Double lantern on a branching iron post.')
def twin_lamp(b):
    post_base(b,0,0,2.831)
    for s in (-1,1):
        b.pipe('Rail',[(.0,0,2.176),(.124*s,0,2.446),(.491*s,0,2.531),(.647*s,0,2.755),(.649*s,0,2.839)],.047)
        b.rod('Brass',(.0,0,2.699),(.644*s,0,2.708),.028)
        town_lantern(b,s*.649,0,2.817)
    b.oval('Gold',0,0,2.896,.103,.103,.157)

@item('Fingerpost','Three sign blades pointing to the quay, the market hall and tea.')
def signpost(b):
    post_base(b,0,0,2.989)
    b.oval('Gold',0,0,3.044,.096,.096,.123)
    for n,(label,ang,col) in enumerate([('QUAY',.0,'Marine'),('HALL',pi,'Rail'),('TEA',pi/2,'Wine')]):
        with b.at(0,0,2.731-n*.295,az=ang):
            b.profile(col,[(.0,-.113),(.777,-.113),(.914,0),(.777,.113),(.0,.113)],-.026,.026)
            for s in (-1,1):
                with b.at(.428,0,0,az=0 if s<0 else pi):
                    letters(b,label,0,-.029,0,.127,'Cream',.681)
            for x in (.111,.742):
                b.rod('Brass',(x,-.035,0),(x,.034,0),.018,7)

@item('Drinking-fountain','Wide drinking bowl with an iron tap and a smaller dog trough.','Fountain')
def drinking_basin(b):
    b.turn('Calcite',0,0,[(0,.531),(.108,.522),(.159,.368),(.384,.301),(.449,.379),(.516,.288),(.741,.226),(.817,.34)],16)
    trim(b,'Cobble',.45,.362,.022,16)
    b.turn('LakeStone',0,0,[(.768,.287),(.92,.515),(.972,.54),(1.017,.451),(1.001,.419),(.914,.355),(.846,.117)],19)
    b.turn('Backwater',0,0,[(.889,.286),(.956,.397)],19)
    b.turn('Beam',0,.284,[(.885,.117),(1.11,.078),(1.284,.102),(1.369,.031)],12)
    b.pipe('Brass',[(0,.268,1.198),(0,.144,1.236),(0,-.018,1.211),(0,-.066,1.153)],.035)
    b.rod('Wake',(0,-.066,.945),(0,-.066,1.153),.009)
    b.band('Wake',0,-.068,.955,.123,.009,19)
    b.turn('Limestone',0,-.576,[(0,.219),(.121,.293),(.186,.298),(.201,.227),(.091,.19)],13)
    b.turn('Backwater',0,-.576,[(.124,.216),(.164,.231)],13)

@item('Letter-box','Vermilion pillar box with a recessed slot, a brass latch and a collection notice.')
def letterbox(b):
    b.turn('Iron',0,0,[(0,.297),(.117,.297),(.157,.263),(.295,.262),(.327,.232)],16)
    b.turn('Cherry',0,0,[(.301,.253),(1.281,.254),(1.306,.289),(1.366,.313),(1.415,.206),(1.457,.072)],16)
    for z,r in ((.337,.239),(1.021,.253),(1.374,.279)):
        trim(b,'CorkRed',z,r,.018,16)
    b.box('Oxblood',0,-.244,1.167,.404,.117,.161,.018)
    b.box('Iron',0,-.308,1.167,.318,.016,.039)
    b.box('Cherry',0,-.307,1.227,.437,.086,.039,.007)
    b.box('Oxblood',0,-.216,.679,.286,.084,.548,.022)
    b.box('Cherry',0,-.253,.679,.247,.027,.498,.011)
    b.box('Cream',0,-.268,.721,.172,.016,.176)
    for k in range(4):b.box('Ink',0,-.276,.672+.029*k,.103+.008*k,.004,.009)
    b.oval('Brass',.074,-.273,.521,.023,.029,.022)

@item('Bike-rack','A bolted stand with five rounded wheel hoops.')
def rack(b):
    for s in (-1,1):
        b.box('Steel',0,.227*s,.038,2.431,.078,.076,.011)
        for x in (-1.09,1.09):
            b.box('Iron',x,.227*s,.017,.138,.194,.033,.007)
            for y in (-.065,.065):
                b.turn('Brass',x,.227*s+y,[(.029,.016),(.049,.016)],7)
    for j in range(-2,3):
        for s in (-1,1):
            x=.512*j+.055*s
            b.pipe('Pewter',[(x,-.225,.045),(x,-.225,.219),(x,-.169,.363),(x,-.082,.448),
                (x,.093,.452),(x,.171,.383),(x,.225,.238),(x,.225,.047)],.024,8)
        b.rod('Steel',(.512*j-.077,.183,.343),(.512*j+.077,.183,.343),.017)

@item('Flower-cart','A florist’s handcart with angled buckets and six small bouquets.','Chassis')
def flower_cart(b):
    b.rod('Iron',(.152,-.543,.334),(.152,.543,.334),.022,8)
    for s in (-1,1):
        cycle_wheel(b,.152,.476*s,.334,.033,12,'Oiled')
        b.beam('Grain',(-.552,.322*s,.406),(-1.072,.314*s,.683),.059)
        b.beam('Oiled',(-.438,.294*s,.417),(-.481,.29*s,.021),.057)
        b.box('Iron',-.481,.29*s,.022,.069,.076,.044)
    b.box('Grain',0,0,.388,1.29,.816,.112,-.012)
    b.box('Rail',0,0,.514,1.219,.776,.172,.029)
    b.box('Jade',0,.171,.652,1.192,.396,.141,.018)
    with b.section('Cut flowers'):
        for k in range(6):
            with b.at((k%3-1)*.391,-.176 if k<3 else .171,.599 if k<3 else .72,rx=.118 if k<3 else -.12):
                flower_pail(b,'Pewter' if k%3 else 'Delft',.145,.309)
                with b.at(0,0,.224):
                    bouquet(b,7,k%3,False,.427,.124)


@item('Notice-wall','Covered public noticeboard with an illustrated market plan and small pinned cards.')
def bulletin(b):
    for s in (-1,1):
        b.box('LakeStone',.94*s,0,.187,.261,.341,.374,-.014)
        b.box('Oiled',.94*s,0,1.161,.138,.144,2.071,.018)
    b.box('Grain',0,0,1.463,1.937,.129,1.169,.029)
    for s in (-1,1):
        b.box('Rail',0,.075*s,1.464,1.77,.055,1.043,.02)
        with b.at(0,.105*s,1.461,az=0 if s<0 else pi):
            b.box('Parchment',-.361,0,0,.786,.022,.817)
            letters(b,'MARKET',-.363,-.013,.297,.118,'Rail')
            for j in (-1,0,1):
                for k in range(3):
                    b.box('Poppy' if (k==1 and not j) else 'Mint',-.36+j*.201,-.012,.096-k*.171,.152,.009,.126,.009)
            for i,(x,z,a) in enumerate([(.221,.174,.072),(.577,.078,-.108),(.218,-.272,-.057),(.625,-.28,.041)]):
                with b.at(x,0,z,ry=a):
                    b.box(('Linen','Fondant','Peach','Ice')[i],0,0,0,.277,.023,.424 if i<2 else .219)
                    b.oval('CorkRed',-.004,-.012,.167 if i<2 else .075,.017,.013,.017,7,5)
                    for k in range(3):b.box('Bark',0,-.012,-.049+.041*k,.157-k*.016,.006,.013)
    for i in (-1,1):panel(b,'CopperRoof',0,2.342,min(0,.303*i),max(0,.303*i),2.086 if i<0 else 2.253,2.253 if i<0 else 2.086,.079)
    b.rod('Rail',(-1.197,0,2.263),(1.197,0,2.263),.047)

@item('Basket-bin','A round slatted wastebasket with a dark liner.')
def bin_basket(b):
    b.turn('Iron',0,0,[(0,.187),(.064,.237),(.613,.279),(.621,.253),(.316,.207)],18)
    for i,(u,v) in enumerate(ring(18)):
        with b.at(az=i*TAU/18):
            b.beam('Grain' if i%3 else 'Driftwood',(.236,0,.031),(.285,0,.671),.077,.051,.004)
    for z,r in [(.111,.256),(.562,.294),(.645,.296)]:trim(b,'Rail',z,r,.024,18)

def picket(b,gate=False):
    width=1.5 if gate else 3.
    for s in (-1,1):
        x=s*(width-.125)/2
        b.box('Rail',x,0,.556,.112,.123,1.112,.009)
        b.box('Mint',x,0,1.063,.123,.146,.071,.009)
        with b.at(x,0,1.095,az=pi/4):b.turn('Brass',0,0,[(0,.078),(.073,.021)],4)
    for h in (.272,.789):b.box('Mint',0,0,h,width-.121,.066,.092,.003)
    n=8 if gate else 16
    for j in range(n):
        x=(j-(n-1)/2)*(width-.236)/n
        h=1.067-.173*cos(x*2.181) if not gate else .876+.158*cos(x*3.04)
        b.profile('Cream',[(x-.053,.077),(x+.053,.077),(x+.053,h-.081),(x,h),(x-.053,h-.081)],-.066,-.024)
    if gate:
        b.beam('Rail',(-.614,.049,.264),(.62,.049,.799),.075)
        for z in (.267,.786):b.box('Iron',-.581,-.07,z,.239,.036,.074,.009)
        b.rod('Steel',(.611,-.069,.762),(.736,-.079,.762),.028)

@item('Picket-fence','Straight 3 m painted run, centred on the ground line.')
def fence(b):picket(b)
@item('Picket-gate','Closed 1.5 m garden gate with a rear diagonal brace. Static.')
def gate(b):picket(b,True)

@item('Lantern-arch','An open market entrance with two cast columns and a suspended enamel sign.')
def lane_arch(b):
    for s in (-1,1):
        post_base(b,1.627*s,0,3.164)
        town_lantern(b,1.627*s,0,3.098)
    arch(b,'Rail',0,2.994,1.686,.83,.106,-.078,.156,27)
    arch(b,'Brass',0,2.995,1.627,.594,.044,-.03,.06,24)
    b.box('Beam',0,0,2.948,3.283,.151,.097)
    for s in (-1,1):
        b.rod('Brass',(.788*s,0,3.468),(.788*s,0,2.859),.024)
        with b.at(az=0 if s<0 else pi):
            placard(b,'MARKET',0,-.05,2.794,1.982,.416,'Bottle','Linen','Brass',.579)
        b.beam('Rail',(1.627*s,0,2.495),(1.117*s,0,2.947),.061)
    for x in (-1.219,-.421,0,.421,1.219):
        z=3.0+.733*sqrt(1-(x/1.601)**2)
        b.rod('Gold',(x,0,z-.18),(x,0,z+.051),.022,7)
        b.oval('Brass',x,0,z-.079,.051,.051,.072,8,5)
