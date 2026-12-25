"""Six full display counters complementing the twelve generated canopy designs."""
from booth import *

_ZMIN={}
def seat(b,name,x,y,z=0,yaw=0,size=1,layer=None):
    # Use the measured low point of the mesh, not the centre of a rounded foot.
    if name not in _ZMIN:
        raw=Builder()
        MODELS[name][0](raw)
        _ZMIN[name]=min(v.z for coords,*_ in raw.layers.values() for v in coords)
    put_item(b,name,x,y,z-_ZMIN[name]*size,yaw,size=size,layer=layer)

def trestles(b,w,d,top,wood='Grain',frame='Rail'):
    for s in (-1,1):
        x=s*(w/2-.149)
        for t in (-1,1):
            b.beam(frame,(x,t*(d/2-.037),.036),(x,t*(d/2-.187),top-.066),.081,.083,.007)
            b.box('Iron',x,t*(d/2-.037),.026,.088,.096,.052,-.005)
        b.box(frame,x,0,.264,.106,d-.116,.072,.004)
        b.box(wood,x,0,top-.083,.131,d,.081,.009)
    b.box('Oiled',0,0,.25,w-.157,.061,.107,.006)
    b.box(wood,0,0,top-.033,w,d,.066,-.008)

@item('Fish-on-ice','A zinc cold bed with whole trout, shellfish and a brass counter sign.','Frame')
def ice_table(b):
    trestles(b,2.307,.873,.832,'Marine','Beam')
    with b.section('Ice'):
        b.box('Pewter',0,0,.876,2.292,.855,.093,.073)
        b.box('Ice',0,0,.929,2.246,.801,.095,.055)
        for s in (-1,1):
            b.box('Steel',0,.413*s,.952,2.172,.034,.101,.006)
            b.box('Steel',1.121*s,0,.952,.051,.746,.106,.011)
        for i in range(27):
            x=(i%9-4)*.235
            y=((-1)**i)*.355
            b.oval('SeaSalt',x+.045*sin(1.1*i),y,.977,.048,.041,.026,7,4,False)
        for x in (-.464,.329):
            b.box('Pewter',x,0,.945,.027,.814,.13,.009)
    with b.section('Catch'):
        for j in range(4):
            seat(b,'Trout',-.786,-.236+.157*j,.973,.051*j,.947)
        for j in range(2):
            seat(b,'Crab',-.236+.33*j,-.164,.976,.021-j*.104)
            seat(b,'Oysters',-.221+.332*j,.147,.976,.024)
        for k in range(6):
            seat(b,'Prawn',.538+(k%3)*.194,-.245+(k//3)*.17,.976,.529+.463*k)
        for k in range(9):
            seat(b,'Mussel',.489+(k%5)*.119,.08+(k//5)*.126,.976,.132*k)
    with b.section('Board'):
        for s in (-1,1):b.box('Marine',.441*s,.412,1.104,.068,.053,.586)
        placard(b,'LAKE FISH',0,.37,1.392,1.408,.268,'Marine','Cream','Brass',.537)

@item('Honey-cart','A twin-wheel apiary cart with open comb, half-sold jars and a hanging bee plaque.','Cart')
def hive_cart(b):
    for s in (-1,1):
        cycle_wheel(b,-.311,s*.479,.378,.039,12,'Oiled')
        b.box('Oak',0,s*.269,.467,1.544,.084,.096,.014)
        b.beam('Grain',(.455,s*.268,.48),(1.141,s*.324,.781),.065)
        b.rod('Grain',(.576,s*.277,.042),(.496,s*.267,.483),.036)
        b.box('Oiled',.576,s*.277,.027,.067,.074,.054)
        b.rod('Iron',(-.311,0,.378),(-.311,s*.546,.378),.039)
        b.box('Oiled',-.311,s*.273,.407,.145,.104,.147,.014)
    b.box('HoneyCake',0,0,.643,1.521,.803,.345,.031)
    b.box('Birch',0,0,.837,1.571,.828,.065,.018)
    placard(b,'HONEY',.301,-.418,.647,.823,.257,'Oiled','Cream','Gold',.516)
    with b.section('Jars'):
        b.box('Grain',0,.237,.949,1.489,.296,.16,.018)
        for i in range(9):
            seat(b,'Honey-pot',.151*(i-4),.222,1.029,.035*cos(i),1.04)
        for i in range(7):
            if i==2:continue
            seat(b,'Honey-pot',.14*(i-2),-.214,.8695,.052*sin(i))
        seat(b,'Honey-dipper',-.529,-.223,.8695,-.253,.911)
        seat(b,'Honeycomb',.422,.032,.8695)
        b.box('Oiled',.426,.065,.887,.541,.041,.066,.006)
    with b.section('Awning'):
        for s in (-1,1):b.rod('Grain',(.686*s,.342,.843),(.686*s,.341,1.747),.031)
        b.rod('Grain',(-.803,.341,1.748),(.803,.341,1.748),.032)
        for i in range(9):
            m='Maize' if i%2 else 'Linen'
            x=(i-4)*.189
            panel(b,m,x,.189,-.528,.351,1.537,1.789,.027)
            panel(b,m,x,.189,.351,.482,1.789,1.679,.027)
            hem(b,m,x,.189,-.522,1.531,.107)
        for s in (-1,1):
            b.beam('Oak',(.682*s,.341,1.282),(.676*s,-.459,1.533),.033)
        b.rod('Oiled',(-.442,.333,1.757),(-.442,.319,1.391),.019)
        with b.at(-.442,.302,1.369,rx=pi/2):
            b.turn('Oiled',0,0,[(-.036,.171),(.036,.172)],6)
            b.oval('Gold',0,0,.043,.098,.051,.024)
            for x in (-.022,.037):b.box('Oiled',x,0,.063,.013,.081,.015)
            for x in (-.055,.021):b.oval('Cream',x,.053,.048,.044,.044,.012)

@item('Pottery-shelf','Stepped kilnshelf with terracotta, celadon and slipped pottery. All stock is on separate layers.','Shelving')
def pot_shelf(b):
    for s in (-1,1):
        b.box('Oiled',.883*s,.219,.989,.092,.111,1.978,.014)
        b.beam('Grain',(.883*s,-.336,.027),(.883*s,.147,1.907),.081)
        b.box('Oiled',.883*s,-.343,.036,.093,.11,.072,.018)
        b.beam('Grain',(.886*s,.26,.152),(-.883*s,.26,1.889),.044)
    for i in range(4):
        b.box('Clinker',0,-.045+i*.062,.148+i*.512,1.917,.654-i*.126,.056,-.006)
    for n,row in enumerate([
      [('Amphora',-.587),('Tagine',-.143),('Fruit-bowl',.342),('Bud-vase',.661)],
      [('Lidded-crock',-.623),('Preserving-pot',-.195),('Milk-jug',.224),('Soup-bowl',.574)],
      [('Teapot',-.568),('Tea-cup',-.236),('Tea-cup',.021),('Tea-cup',.266),('Lidded-crock',.609)],
      [('Bud-vase',-.624),('Goblet',-.368),('Milk-jug',-.033),('Tea-cup',.284),('Tea-cup',.577)]]):
        for j,(name,x) in enumerate(row):
            seat(b,name,x,-.052+n*.058,.176+n*.512,.072*sin(3*j+n),.901 if n>1 else .952,layer='Stock '+str(n+1))

@item('Coffee-bar','A slatted counter, brass espresso machine with two handles, coffee mill and cups.','Counter')
def coffee_counter(b):
    b.box('Oiled',0,0,.098,1.956,.763,.196,.071)
    b.box('Beam',0,0,.533,2.003,.783,.841,.03)
    for k in range(14):
        b.box('Jade' if k%2 else 'Rail',(k-6.5)*.136,-.393,.551,.132,.031,.731,.007)
    b.box('Oiled',0,0,.941,2.143,.841,.082,.021)
    b.box('Gypsum',0,0,.991,2.169,.886,.054,-.009)
    placard(b,'COFFEE',0,-.422,.546,1.408,.374,'Bottle','Cream','Brass',.526)
    with b.section('Machine'):
        with b.at(-.374,.075,1.018):
            b.box('Steel',0,0,.051,.936,.539,.102,-.013)
            for j in range(13):b.box('Pewter',.061*(j-6),-.124,.102,.021,.217,.018)
            b.box('Cherry',0,.147,.267,.941,.25,.464,-.036)
            for s in (-1,1):
                b.box('CorkRed',.416*s,.051,.273,.119,.423,.447,-.021)
            b.box('CorkRed',0,.013,.493,.972,.535,.257,-.053)
            b.box('Pewter',0,-.222,.476,.916,.107,.117,.03)
            for s in (-1,1):
                x=s*.216
                b.turn('Brass',x,-.126,[(.303,.097),(.339,.102),(.353,.077),(.38,.078)],14)
                b.rod('Brass',(x,-.126,.318),(x,-.126,.251),.019)
                b.rod('Iron',(x,-.191,.319),(x+s*.119,-.384,.314),.023)
                seat(b,'Espresso-cup',x,-.114,.111,0,.934)
                for j in range(3):b.oval('Ink',x+.066*(j-1),-.275,.477,.023,.016,.024)
            with b.at(0,-.269,.511,rx=pi/2):
                b.turn('Brass',0,0,[(-.027,.074),(.023,.073)],16)
                b.turn('Cream',0,0,[(.021,.061),(.029,.061)],16)
                b.rod('Iron',(-.013,-.012,.032),(.036,.033,.032),.006)
            for j in range(4):seat(b,'Espresso-cup',.165*(j-1.5),-.061,.621,0,.846)
        seat(b,'Coffee-grinder',.369,.113,1.018,-.136)
        seat(b,'Milk-jug',.686,.038,1.018,.454)
        for x in (.261,.471,.681):seat(b,'Espresso-cup',x,-.217,1.018,.043)


@item('Seedling-bench','A potting table with seedlings, terracotta pots and a half-filled lower shelf.','Bench')
def pottings(b):
    trestles(b,1.991,.808,.861,'Grain','Myrtle')
    b.box('Oak',0,0,.341,1.735,.66,.095,.012)
    with b.section('Nursery'):
        for s in (-1,1):
            b.box('Myrtle',s*.831,.347,1.127,.061,.061,.662,.007)
        b.box('Grain',0,.337,1.433,1.907,.061,.198,.009)
        letters(b,'HERBS',0,.303,1.442,.114,'Cream')
        for k in range(12):
            x=(k%6-2.5)*.288
            y=-.16 if k<6 else .133
            if k in (4,5):continue
            with b.at(x,y,.861,az=2.17*k):
                earth_tub(b,.126,.182)
                for j in range(7):
                    a=j*2.4
                    blade(b,('Myrtle','Leaf','Thyme','Sprig')[(j+k)%4],(0,0,.163),
                       (.132*cos(a),.127*sin(a),.353+.071*cos(a+k)),.038,a)
                    if k in (1,7,8) and j in (0,3):bloom(b,(0,0,.162),(.077*cos(a),.077*sin(a),.399),'Violet',.041,False)
        for x in (.463,.619,.788):
            with b.at(x,-.205,.861):
                hollow(b,'Clay',[(0,.046),(.099,.069),(.105,.071)],.007)
                trim(b,'ClayRim',.091,.069,.006,11)
        for x in (-.601,-.316): 
            with b.at(x,0,.3885):earth_tub(b,.124,.191)
        seat(b,'Watering-can',.256,-.014,.3885,.021,.797)

@item('Pastry-case','Glazed cake shop counter, two display decks and a removable glass layer.','Cabinet')
def bakery_window(b):
    b.box('Oiled',0,0,.121,1.736,.688,.242,.046)
    b.box('Rafter',0,0,.446,1.823,.751,.692,-.013)
    for j in range(3):
        b.box('Grain',(j-1)*.594,-.376,.446,.536,.026,.531,-.011)
        b.box('Oiled',(j-1)*.594,-.392,.446,.446,.021,.436,-.011)
        b.box('Wine',(j-1)*.594,-.406,.446,.412,.017,.405,-.01)
    for h in (.775,1.14,1.479):
        b.box('Brass',0,0,h,1.937,.799,.053,-.004)
        b.box('Limestone',0,0,h+.027,1.904,.784,.032,-.004)
    for s in (-1,1):
        for t in (-1,1):b.box('Oiled',.912*s,.344*t,1.117,.046,.052,.703,.009)
    with b.section('Glass'):
        for j in (-1,1):
            b.box('Clear',.923*j,0,1.113,.016,.722,.667)
            b.box('Clear',0,.356*j,1.113,1.849,.016,.671)
    with b.section('Baking'):
        for x,code in [(-.624,'Plum-pie'),(-.247,'Sponge-cake'),(.146,'Berry-tart'),(.556,'Plum-pie')]:
            seat(b,code,x,.018,.818,.24)
        for i in range(6):
            seat(b,'Croissant' if i<4 else 'Pretzel',(i-2.5)*.267,-.146,1.183,.115,.928)
            if i!=4:
                seat(b,'Muffin',(i-2.5)*.267,.128,1.183,.127,1.194)
        seat(b,'Biscuit-tin',.673,.009,1.522,.072)
