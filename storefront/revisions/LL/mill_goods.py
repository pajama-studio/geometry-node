"""From sacks of grain to the cooling rack. The equipment is stationary."""
from millhouse import *
PALETTE.update(Loaf='BD6229',BreadPale='DE9447',BreadScored='EFBA72',BreadRim='914322',Baguette='CC7335',
    WheatSeed='EFBE67',BakerBrown='805034',CeramicBlue='3E7481',HearthRed='A4533A',Ember='E8853E')
@mill('Leat-Bridge','Structure','A 3 m plank footbridge, oriented across the channel along local X.',(3,3))
def leat_bridge(b):
    for y in (.544,2.456):
        b.box('MillWood',1.5,y,.068,2.939,.166,.136,.009)
        for x in (.191,1.5,2.809):
            b.box('Weathered',x,y,.657,.159,.162,1.293,.015)
            b.box('Copper',x,y,1.277,.205,.218,.091,.022)
        for z in (.467,1.117):b.box('Cedar',1.5,y,z,2.817,.122,.101,.012)
        for sign in (-1,1):
            b.beam('Oak',(1.5,y,.47),(1.5+1.296*sign,y,1.122),.067,.112)
    for j in range(12):
        b.box('Cedar' if j%3 else 'Weathered',.125+.25*j,1.5,.172,.246,2.109,.078,.009)
        for y in (.547,2.453):b.turn('Iron',.125+.25*j,y,[(.201,.018),(.214,.018)],7)
def grindstone(b,x,y,z,r=.64,h=.206):
    with b.at(x,y,z):
        b.turn('DeepStone',0,0,[(0,r*.951),(.013,r),(.85*h,r),(h,r*.941),(h,r*.152),(.014,r*.143)],23)
        b.band('Iron',0,0,h*.621,r-.004,.018,24,4)
        for i in range(13):
            with b.at(az=TAU*i/13):
                b.beam('WeirStone',(r*.182,0,h),(.853*r,.232*r,h),.016,.015)
@mill('Millstone','Equipment','A banded millstone with a central eye and radiating furrows.')
def millstone(b):grindstone(b,0,0,0)
@mill('Grist-Mill','Machinery','Paired millstones, geared drive shaft, hopper and flour chute on a timber trestle.')
def grinder(b):
    board(b,0,0,1.942,1.617,.753,'Weathered','MillWood',.114,False,True)
    grindstone(b,.0,0,.752,.637,.193)
    grindstone(b,.0,0,.952,.637,.186)
    for s in (-1,1):
        b.box('MillWood',s*.796,.07,1.412,.114,.136,1.424,.008)
        b.beam('Weathered',(s*.799,.078,1.239),(s*.418,.061,1.872),.079,.099)
    b.box('Cedar',0,.066,1.915,1.735,.173,.154,.011)
    b.turn('Walnut',0,0,[(.09,.096),(.218,.098),(.238,.143),(.391,.127),(.429,.107),(1.424,.112)],12)
    b.turn('Cedar',0,0,[(.319,.481),(.451,.479)],18)
    for i in range(18):
        with b.at(az=TAU*i/18):b.box('Oak',.46,0,.381,.213,.059,.119,.006)
    b.loft('Clinker',[[(u,v,z) for u,v in rect(w,d)] for w,d,z in [(.196,.198,1.223),(.414,.419,1.518),(1.159,1.14,2.223),(1.036,1.017,2.224),(.12,.113,1.297)]])
    b.box('Chaff',0,0,2.086,.932,.922,.061,.022)
    panel(b,'Maple',0,.391,-1.077,-.458,.653,1.011,.071)
    for x in (-.209,.209):b.beam('Walnut',(x,-1.079,.676),(x,-.486,1.036),.049,.101)
@mill('Sack-Hoist','Machinery','A cantilevered pulley hoist and tackle with a hanging loop.')
def sack_hoist(b):
    for x in (-.609,.609):
        b.box('Stone',x,0,.148,.359,.791,.296,.027)
        b.box('MillWood',x,0,1.758,.182,.187,3.169,.009)
        b.beam('Cedar',(x,0,2.611),(x*.24,0,3.139),.108,.158)
    b.box('MillWood',0,0,3.177,1.661,.306,.213,.011)
    b.box('Cedar',0,-.249,3.337,.152,1.229,.157,.022)
    hand_wheel(b,0,-.701,3.124,.189,'Walnut',6,.039)
    hand_wheel(b,0,-.704,1.462,.126,'Cedar',6,.031)
    for sign in (-1,1):
        b.rod('Twine',(.21*sign,-.701,3.12),(.148*sign,-.701,1.456),.021,8)
        b.rod('Iron',(0,-.676,1.461),(0,-.694,1.136),.033,8)
    with b.at(0,-.694,1.035,rx=pi/2):b.band('Iron',0,0,0,.112,.024,13)
@mill('Flour-Bin','Furniture','Raised grain storage chest with a hinged lid propped open, ready for the scoop.')
def grain_bin(b):
    for x in (-.624,.624):
        for y in (-.333,.333):b.box('MillWood',x,y,.432,.111,.11,.863,.009)
    with b.at(0,0,.289):crate(b,1.44,.841,.659,'Cedar','Walnut',False,3)
    b.box('Chaff',0,0,.737,1.384,.762,.201,.038)
    with b.at(0,.386,.908,rx=-1.061):
        b.box('Oak',0,-.391,.021,1.422,.801,.077,.013)
        for x in (-.59,.59):b.box('Walnut',x,-.404,-.039,.068,.701,.077)
    for x in (-.67,.67):b.beam('Brass',(x,-.286,.786),(x,.097,1.431),.025,.036)
@mill('Bolting-Screen','Equipment','Sloping flour screen on trestle legs, with an angled collection tray.')
def bolt_frame(b):
    for s in (-1,1):
        for t in (-1,1):
            top=1.192+.174*t
            b.box('MillWood',s*.591,t*.384,top*.5,.093,.091,top,.006)
        b.box('Weathered',s*.591,0,.253,.138,1.111,.169,.009)
    panel(b,'Birch',0,1.164,-.787,.406,.499,.786,.079)
    with b.at(0,0,1.188,rx=.436):
        for i in range(23):b.box('Linen',(i-11)*.054,0,0,.014,1.106,.017)
        for i in range(19):b.box('Oat',0,(i-9)*.057,.009,1.234,.013,.013)
        for s in (-1,1):
            b.box('Cedar',s*.622,0,.023,.091,1.173,.212,.006)
            b.box('Cedar',0,s*.539,.016,1.269,.093,.228,.006)
@mill('Bread-Oven','Equipment','Barrel-vaulted brick bake oven with glowing embers and a wood store.')
def oven(b):
    for x in (-.877,.877):
        b.box('Mortar',x,0,.469,.331,1.667,.938,.022)
        for j in range(4):b.box('Portland',x,-.818,.112+.229*j,.342,.051,.219,.008)
    b.box('Stone',0,0,.886,2.283,1.858,.173,.022)
    b.box('Walnut',0,0,.019,1.519,1.606,.038,.011)
    for j in range(8):
        b.rod('Bark',(-.558+.158*j,-.732,.118),(-.554+.158*j,.617,.118),.102,8)
        b.rod('Clinker',(-.558+.158*j,-.757,.118),(-.558+.158*j,-.722,.118),.079,8)
    b.profile('Hearth',[(-.823,.943),(.823,.943)]+[(.823*cos(i*pi/18),1.448+.662*sin(i*pi/18)) for i in range(19)],.517,.696)
    b.box('Soot',0,.421,1.287,1.303,.291,.618,.024)
    for x in (-.873,.873):b.box('HearthRed',x,-.041,1.23,.391,1.565,.558,.011)
    arch(b,'HearthRed',0,1.466,1.069,.899,.322,-.731, .028+1.436,20)
    for i in range(13):
        arch(b,('RedClay','Brick','Russet')[i%3],0,1.466,1.078,.906,.314,-.886,.201,2,pi*i/13+.007,pi*(i+1)/13-.007)
    for x in (-.862,.862):
        for k in range(3):b.box('Russet' if k%2 else 'RedClay',x,-.815,1.054+.162*k,.391,.159,.156,.008)
    b.box('Steel',0,-.753,.97,1.518,.473,.106,.016)
    b.box('Cellar',0,.037,2.187,.726,.708,.644,.027)
    b.box('HearthRed',0,.037,2.597,.659,.614,.684,.027)
    b.box('Portland',0,.037,2.899,.741,.693,.138,.026)
    for i in range(6):
        b.oval('Ember',.18*(i-2.5),-.372,.991,.134,.152,.069,8,5)
        if i%2:
            b.pipe('Lamp',[(.18*(i-2.5),-.392,1.029),(.18*(i-2.5)-.06,-.399,1.203),(.18*(i-2.5)+.044,-.423,1.371)],[.089,.053,.006],8)
def loaf(b,l=.221,r=.123,height=.126,finish='Loaf',cuts=3):
    body(b,finish,[(0,.835*l,.83*r),(.17*height,.996*l,r),(.648*height,.941*l,.927*r),(.902*height,.759*l,.792*r),(height,.497*l,.537*r)],15)
    for i in range(cuts):
        x=(i-(cuts-1)*.5)*l*1.164/cuts
        with b.at(x,0,height*.972,.362):b.oval('BreadScored',0,0,0,l*.108,r*.591,height*.092,9,5)
@mill('Tin-Loaf','Bread','Long scored loaf with a golden crust.')
def tinloaf(b):loaf(b)
@mill('Cottage-Loaf','Bread','Round cottage loaf with a second smaller crown.')
def cottage_loaf(b):
    loaf(b,.179,.183,.132,'BreadRim',0)
    with b.at(z=.115):loaf(b,.124,.114,.093,'BreadPale',2)
@mill('Braided-Bread','Bread','Three golden strands braided over a long oval base.')
def plaitloaf(b):
    b.oval('Loaf',0,0,.061,.284,.138,.061)
    for i in range(3):
        b.pipe(('BreadPale','Baguette','BreadPale')[i],[((j-11)*.023,.071*sin(j*.483+TAU*i/3),.102+.043*cos(j*.483+TAU*i/3)) for j in range(23)],.056,9)
@mill('Baguette-Basket','Bread','Wicker basket filled with tall scored baguettes.')
def baguettes(b):
    b.turn('Basket',0,0,[(0,.188),(.062,.191),(.347,.244),(.389,.235)],15)
    for j in range(7):b.band('Rush',0,0,.061+.05*j,.195+.0084*j,.019,15,5)
    for i,(u,v) in enumerate(ring(6)):
        with b.at(u*.167,v*.173,.431,TAU*i/6,0,.229+.081*cos(i)):
            b.oval('Baguette' if i%2 else 'BreadPale',0,0,.091,.066,.066,.363+.041*sin(i),10,9)
            for k in range(3):
                with b.at(.055-.004*k,0,.156+.071*k,rx=.38):b.oval('Chaff',0,0,0,.012,.044,.018,7,5)
@mill('Bread-Counter','Furniture','Glazed bakery island with a marble cutting board and a removable lid.')
def bread_counter(b):
    locker(b,2.486,.822,.879,'MillWood','Cedar',4)
    b.box('Stone',0,0,.904,2.622,.867,.112,.027)
    with b.section('Glass'):
        for s in (-1,1):
            x=1.217*s
            b.box('Pane',x,0,1.226,.024,.774,.558)
            b.box('Walnut',x,-.377,1.218,.059,.064,.564,.009)
            b.box('Walnut',x,.377,1.218,.059,.064,.564,.009)
            b.box('Brass',0,s*.378,1.494,2.521,.063,.066,.006)
        b.box('Clear',0,-.377,1.236,2.411,.033,.549)
        b.box('Pane',0,0,1.491,2.469,.789,.031)
    for j in range(4):
        for k in range(2):
            with b.at((j-1.5)*.558,(k-.5)*.361,.959,j*.067):
                if (k,j) in ((0,0),(1,2)):continue
                if j%2:cottage_loaf(b)
                else:loaf(b)
@mill('Cooling-Rack','Furniture','A tall rack with six cooling trays, some loaded and others awaiting the next batch.')
def rack_bread(b):
    tiers=shelves(b,1.284,.612,2.024,6,'Walnut','Cedar',1,False)
    for j in (0,1,3,5):
        for s in (-1,1):
            with b.at(.281*s,-.02,tiers[j]-.001,s*.153):loaf(b,.243,.136,.151,'Loaf' if j<2 else 'BreadPale',4)
@mill('Kneading-Table','Furniture','Broad, low dough bench with two pull-out drawers.')
def knead_bench(b):board(b,0,0,2.265,.962,.843,'Birch','Walnut',.103,True,True)

@mill('Sack-of-Flour','Grain','White flour in an open, turned-down canvas sack.')
def sack_flour(b):
    body(b,'Oat',[(0,.228,.19),(.042,.277,.214),(.368,.291,.237),(.588,.241,.201),(.647,.259,.212)],14)
    rib(b,'Dune',.608,.254,.209,.029)
    b.oval('Flour',0,0,.636,.224,.196,.088,11,6)
    label_plate(b,'FLOUR',0,-.226,.318,.347,.151,'MillWood','Linen')
@mill('Wheat-Sack','Grain','A tied grain sack with a stencilled wheat mark.')
def bag_wheat(b):
    body(b,'Loop',[(0,.302,.166),(.066,.324,.186),(.339,.306,.216,.014),(.661,.277,.167),
        (.829,.097,.088,.018,-.061),(.941,.146,.127,.042,-.104)],13)
    for j in range(3):b.band('Twine',-.061,.014,.806+.02*j,.109,.017,13)
    b.box('MillWood',0,-.192,.412,.254,.043,.292,.012)
    wheatsheaf(b,0,-.221,.412,0,.351)
@mill('Oat-Measure','Grain','Cylindrical dry measure with a rim scale, grains and a curved handle.')
def measure_cup(b):
    b.turn('Cedar',0,0,[(0,.131),(.036,.154),(.29,.159)],12)
    for z in (.03,.244):b.band('Zinc',0,0,z,.156,.014,13)
    b.oval('Chaff',0,0,.288,.146,.148,.051)
    for i,(x,y) in enumerate(ring(8)):b.oval('WheatSeed',x*.085,y*.082,.327,.022,.014,.011,7,5)
    b.pipe('Iron',[(.141,0,.246),(.226,0,.233),(.224,0,.065),(.138,0,.053)],.019)
@mill('Flour-Scoop','Tools','Hollow timber scoop for the grain chest.')
def scoop(b):
    b.loft('Maple',[[(x,u*r,v*h) for u,v in [(-1,1),(-.55,.09),(0,0),(.55,.09),(1,1),(.83,1),(.447,.232),(0,.19),(-.447,.232),(-.83,1)]] for x,r,h in stations_between([(-.273,.094,.044),(-.146,.114,.138),(.018,.098,.131),(.077,.048,.118)],5)])
    b.rod('Oak',(.054,0,.053),(.314,0,.061),.036)
    b.box('Birch',.061,0,.058,.033,.139,.119,.014)
@mill('Grain-Cart','Vehicle','Large spoked wheels, drop sides and a draft pole on a timber grain wagon.')
def grain_wagon(b):
    for x in (-.796,.796):
        b.rod('Iron',(x,-.867,.479),(x,.867,.479),.069)
        b.box('Walnut',x,0,.588,.167,1.281,.196,.008)
        for s in (-1,1):
            trolley_wheel(b,x,s*.712,.479,.479,'Iron','Weathered',11,.044)
            b.rod('Brass',(x,s*.694,.479),(x,s*.872,.479),.078)
    with b.at(z=.671):crate(b,2.348,1.216,.721,'Weathered','MillWood',False,3)
    for s in (-1,1):b.beam('Walnut',(-.656,.362*s,.598),(-2.147,0,.301),.079,.094)
    b.rod('MillWood',(-1.87,0,.368),(-2.703,0,.226),.059)
    with b.at(-2.744,0,.219,rx=pi/2):b.band('Iron',0,0,0,.093,.023,11)
@mill('Wheat-Sheaf','Grain','Cut sheaf tied at its waist, with seed heads and long awns.')
def harvested(b):
    for i,(u,v) in enumerate(ring(16)):
        with b.at(0,0,0,TAU*i/16):
            h=.967+.146*sin(i*2.17)
            b.pipe('Wheat',[(.242,0,.013),(.113,0,.477),(.223,0,h)],[.026,.027,.018],6)
            b.pipe('Chaff',[(.196,0,h-.09),(.224,0,h),(.291,0,h+.146)],[.035,.059,.011],7)
            b.rod('WheatSeed',(.267,0,h+.106),(.326,0,h+.237),.008,6)
    b.turn('Chaff',0,0,[(.018,.231),(.487,.126),(.946,.228),(1.091,.143)],13)
    for k in range(3):b.band('Twine',0,0,.439+.033*k,.145,.018,16)
@mill('Flour-Weathercock','Street','Weather vane with a brass cockerel and east-west marks on a post.')
def weather_mill(b):
    pole(b,2.761,'Iron',.068)
    b.box('Brass',0,0,2.347,1.282,.059,.046,.006)
    for s,letter in [(-1,'W'),(1,'E')]:
        letters(b,letter,s*.542,0,2.447,.167,'Iron')
    b.rod('Copper',(-.65,0,2.748),(.651,0,2.748),.024)
    b.profile('Brass',[(.416,2.65),(.714,2.748),(.422,2.854)],-.033,.033)
    b.profile('Brass',[(-.416,3.163),(-.288,3.214),(-.232,3.197),(-.171,3.376),(-.051,3.262),(.032,3.141),
             (.208,3.195),(.376,3.246),(.476,3.129),(.371,3.036),(.304,3.116),(.154,2.927),(-.119,2.927),(-.177,3.041),(-.208,3.127)],-.041,.041)
    b.rod('Bronze',(0,0,2.717),(0,0,3.086),.023)
@mill('Bakers-Truck','Vehicle','Push trolley with three divided wooden shelves and a rolled awning.')
def bake_truck(b):
    for x in (-.679,.679):
        for y in (-.37,.37):
            trolley_wheel(b,x,y,.169,.169,'Soot','Iron',7,.027)
            b.box('Weathered',x,y,1.031,.073,.076,1.732,.009)
    for z in (.418,.996,1.536):
        b.box('Maple',0,0,z,1.574,.817,.091,.012)
        for sign in (-1,1):b.box('Oak',sign*.715,0,z+.09,.058,.775,.14,.009)
    for x in (-.667,.667):b.box('Cedar',x,0,1.86,.087,.797,.109,.008)
    b.rod('Briar',(-.811,-.373,1.911),(.811,-.373,1.911),.097,14)
    for x in (-.592,.592):b.rod('Brass',(x-.018,-.373,1.91),(x+.018,-.373,1.91),.104,14)
@mill('Rolling-Pin','Tools','A beech rolling pin with a pair of turned handles.')
def rolling(b):
    b.rod('Maple',(-.278,0,.072),(.278,0,.072),.073,14)
    for s in (-1,1):
        b.rod('Polish',(.256*s,0,.072),(.406*s,0,.072),.033,10)
        b.oval('Walnut',.398*s,0,.072,.023,.041,.041,10,6)
@mill('Bread-Peel','Tools','Long-handled peel with a bevelled paddle and a leather grip.')
def peel(b):
    b.slab('Maple',[(-.257,-.686),(.257,-.686),(.274,-.622),(.274,-.23),(.051,-.117),(-.051,-.117),(-.274,-.23),(-.274,-.622)],0,.036)
    b.rod('Cedar',(0,-.318,.037),(0,1.238,.041),.031)
    b.rod('Leather',(0,1.056,.042),(0,1.241,.042),.039)
@mill('Proofing-Basket','Bread','Coiled cane banneton with rising dough inside.')
def proofing(b):
    body(b,'Basket',[(0,.171,.111),(.125,.241,.189),(.153,.244,.191)])
    for i in range(5):rib(b,'Dune',.029+i*.029,.193+.014*i,.133+.015*i,.016)
    b.oval('Flour',0,0,.148,.211,.167,.081)
@mill('Baking-Jug','Tools','Milk jug with a tilted lip and a looped blue handle.')
def pitcher(b):
    body(b,'CeramicBlue',[(0,.106,.105),(.032,.118,.119),(.153,.133,.134),(.236,.077,.081),(.313,.096,.097),(.339,.116,.105,0,-.028)])
    b.oval('Linen',-.024,0,.338,.096,.087,.005)
    b.pipe('CeramicBlue',[(.051,0,.281),(.153,0,.301),(.194,0,.254),(.174,0,.174),(.097,0,.086)],.021)
    rib(b,'Cream',.143,.134,.134,.009)
@mill('Bakery-Scale','Equipment','Mechanical scale with an enamel dial and a steel weighing bowl.')
def bakery_scale(b):
    b.box('Crimson',0,0,.053,.483,.321,.106,-.039)
    b.turn('RoyalMail',0,0,[(.062,.159),(.341,.114),(.413,.063)],10)
    round_dial(b,0,-.119,.261,.159,'Cream','Iron',-.329)
    b.turn('Tin',0,0,[(.374,.087),(.416,.15),(.522,.294),(.54,.282),(.429,.129)],13)
@mill('Dough-Bowl','Bread','Ceramic mixing bowl with batter and a long wooden spoon.')
def mix_bowl(b):
    b.turn('Bone',0,0,[(0,.128),(.032,.139),(.166,.227),(.232,.248),(.249,.227)],16)
    b.band('CeramicBlue',0,0,.207,.243,.014,16)
    b.oval('Butter',0,0,.244,.214,.213,.033)
    b.rod('Maple',(0,0,.251),(.294,.047,.566),.019,8)
@mill('Biscuit-Tray','Bread','Dark oven tray with twelve thumbprint biscuits and jam centres.')
def bake_tray(b):
    b.box('Steel',0,0,.018,.688,.477,.036,.027)
    for x in (-.277,.277):b.box('Iron',x,0,.033,.031,.478,.037,.006)
    for j in range(4):
        for i in range(3):
            x=(j-1.5)*.14;y=(i-1)*.148
            b.oval('BreadPale',x,y,.073,.069,.064,.042,9,5)
            b.oval('Jam',x,y,.112,.028,.026,.009,8,4)
@mill('Pretzel-Pole','Bread','Four bagel-like twisted pretzels on the arms of a freestanding bread pole.')
def twisted_bread(b):
    b.turn('Cedar',0,0,[(0,.194),(.033,.196),(.084,.051),(.982,.039),(1.041,.064)],11)
    for z in (.502,.928):
        b.rod('Walnut',(-.417,0,z),(.417,0,z),.024)
        for s in (-1,1):
            with b.at(.241*s,0,z-.147,pi/2):
                # The two arms cross in depth and bend back onto the lower strand.
                strand=[(-.068,-.034,-.048),(-.039,-.018,.032),(0,.034,.101),(.039,.022,.17),
                     (.078,0,.208),(.127,0,.201),(.159,0,.146),(.169,0,.06),(.149,0,-.021),
                     (.093,0,-.087),(0,0,-.115),(-.093,0,-.087),(-.149,0,-.021),(-.169,0,.06),
                     (-.159,0,.146),(-.127,0,.201),(-.078,0,.208),(-.039,-.026,.17),(0,-.044,.101),
                     (.041,-.041,.026),(.068,-.03,-.048)]
                b.pipe('Baguette',strand,.027,10)
                for x in (-.068,.068):b.oval('Baguette',x,-.026,-.064,.028,.026,.032,10,6)
@mill('Flour-Sieve','Tools','A sieve with crossing wire mesh and a bent beech rim.')
def sieve(b):
    b.turn('Maple',0,0,[(0,.223),(.139,.221),(.139,.203),(.004,.204)],17)
    for u in range(2):
        with b.at(az=pi*u/2):
            for j in range(-7,8):
                v=.027*j
                d=sqrt(.219**2-v**2)
                b.box('Tin',v,0,.031+.004*u,.005,d*2,.006)
    b.band('Iron',0,0,.11,.224,.011,18)
@mill('Bread-Board','Street','A street chalkboard announcing hot bread and buns.')
def baked_today(b):
    for x in (-.455,.455):
        b.box('Weathered',x,0,.786,.081,.088,1.571,.009)
        b.box('Walnut',x,0,.049,.131,.672,.098,.011)
    frame_board(b,0,0,.917,.892,1.19,'Cedar','Chalk')
    for z,t in [(1.296,'HOT'),(.962,'BREAD'),(.571,'BUNS')]:
        letters(b,t,0,-.044,z,.149,'Linen' if t!='BUNS' else 'Chaff')
    b.box('Maple',0,-.043,.786,.669,.019,.019)
@mill('Firewood','Grain','Stacked split logs on a timber rest for the oven.')
def logpile(b):
    for y in (-.268,.268):b.box('Walnut',0,y,.054,1.274,.107,.108,.009)
    for i in range(4):
        for j in range(5-i):
            x=(j-(4-i)*.5)*.23;z=.212+.183*i
            l=.359+.04*cos(i+j*2)
            b.rod('Bark' if j%2 else 'Walnut',(x,-l,z),(x,l,z),.116,9)
            for sign in (-1,1):b.rod('Clinker',(x,sign*(l-.02),z),(x,sign*(l+.006),z),.09,10)
@mill('Mill-Hopper','Equipment','Free-standing hopper for collecting dry grain or flour.')
def hopper_mill(b):
    for u,v in rect(.863,.874):
        b.box('MillWood',u,v,.636,.082,.083,1.272,.01)
        b.box('Zinc',u,v,.107,.098,.104,.083,.011)
    b.loft('Weathered',[[(x,y,h) for x,y in rect(w,w)] for h,w in [(.324,.17),(1.097,1.051),(1.321,1.096),(1.321,.991),(1.104,.962),(.389,.116)]])
    b.box('Iron',0,0,.346,.321,.281,.082,.008)
    b.box('Brass',0,-.212,.363,.173,.184,.023,.006)

