"""Lakeside provisions. Pastries, preserves, dairy and the fish landing."""
from bounty import *

@item('Pickles','Cucumber spears and sprigs visible inside a sealed jar.')
def pickles(b):
    b.turn('Clear',0,0,[(0,.046),(.007,.054),(.121,.054),(.132,.046),(.139,.046),(.139,.042),(.011,.048)],18,True)
    for u,v in ring(5):
        with b.at(.026*u,.026*v,.006,rx=.038*u):
            b.oval('Peel' if v>0 else 'Olive',0,0,.059,.016,.016,.058,9,5)
    b.oval('Basil',0,0,.065,.013,.013,.061)
    b.turn('Poppy',0,0,[(.135,.049),(.146,.05),(.15,.046)],18)
    b.band('Linen',0,0,.142,.049,.0025,18,4)
    b.turn('Basil',0,0,[(.149,.023),(.151,.023)],13)

@item('Oil-flask','Green cruet with an olive label and side handle.')
def oil(b):
    b.turn('GreenGlass',0,0,[(0,.036),(.016,.048),(.121,.049),(.16,.029),(.19,.016),(.242,.016),(.252,.024),(.263,.024)],16,True)
    b.turn('Cork',0,0,[(.243,.012),(.277,.016)],10)
    b.pipe('Bottle',[(.014,0,.204),(.052,0,.213),(.067,0,.191),(.057,0,.157),(.031,0,.137)],.007,8)
    b.turn('Vanilla',0,0,[(.039,.05),(.112,.05)],16)
    for s in (-1,1):
        b.oval('Olive',.012*s,-.048,.07,.012,.005,.017)
        blade(b,'Olive',(0,-.051,.083),(.019*s,-.052,.1),.008,1.)

def sack(b,coffee=True):
    base='Rattan' if coffee else 'Canvas'
    body(b,base,[(0,.151,.13),(.055,.189,.158),(.14,.204,.156),(.338,.176,.147),(.427,.164,.147),
                  (.441,.181,.161),(.469,.183,.162),(.485,.152,.143),(.427,.146,.127),(.357,.141,.114)],16)
    rib(b,'Loop',.46,.184,.164,.006)
    for s in (-1,1):
        b.pipe('Cut' if coffee else 'Oiled',[(.147*s,0,.0),(.192*s,0,.062),(.203*s,0,.151),(.179*s,0,.328),(.167*s,0,.427)],.004,6)
    b.oval('Mocha' if coffee else 'Flour',0,0,.424,.152,.127,.043)
    if coffee:
        for j in range(63):
            r=.129*sqrt(j/63)
            x,y=r*cos(2.4*j),r*sin(2.4*j)*.875
            with b.at(x,y,.464-r*r*1.91,j*1.71):
                b.oval('Toffee' if j%4 else 'Chocolate',0,0,0,.021,.013,.011,7,4)
                b.rod('Caramel',(-.015,0,.008),(.014,0,.009),.0016,4)
    with b.at(0,-.154,.235,rx=pi/2):
        for k in (.078,.093):
            b.band('Linen' if coffee else 'Oak',0,0,0,k,.004,18)
        if coffee:
            for s in (-1,1):
                with b.at(s*.015,0,.002,az=.37):
                    b.oval('Cocoa',0,0,0,.023,.051,.012)
        else:
            for k in range(4):
                for s in (-1,1):
                    blade(b,'Oak',(0,-.055+.023*k,.005),(.031*s,-.019+.023*k,.005),.009,.1)
            b.rod('Oak',(0,-.064,.004),(0,.059,.004),.003,5)
            b.rod('Oak',(0,-.063,.004),(0,-.063,-.012),.003,5)

@item('Flour-sack','Folded sack of flour with a wheat emblem.')
def flour(b):sack(b,False)
@item('Coffee-sack','Open sack of beans with a stitched seam.')
def coffee(b):sack(b)

@item('Baguette','Long sourdough stick with diagonal cuts.')
def long_bread(b):
    b.oval('HoneyCake',0,0,.042,.299,.051,.044,24,8)
    for j in range(7):
        x=(j-3)*.067
        with b.at(x,0,.083-.012*(x/.2)**2,.56,ry=.28*x):
            b.oval('Almond',0,0,0,.036,.008,.004,9,4)
            b.oval('Toast',0,-.004,.001,.031,.003,.004,9,4)

@item('Croissant','Curved pastry with rolled laminated folds.')
def croissant(b):
    pts=[(.103*cos(i*pi/12),.065*sin(i*pi/12),.014+.017*sin(i*pi/12)) for i in range(13)]
    b.pipe('Biscuit',pts,[.011+.026*sin(i*pi/12) for i in range(13)],12)
    for k in range(1,12):
        a=k*pi/12
        r=.014+.029*sin(a)
        with b.at(*pts[k],az=a-pi/2):
            b.oval('HoneyCake' if k%3 else 'Biscuit',0,0,.003,.018,r,r*.78,12,6)
            with b.at(ry=pi/2):b.band('Crumb',0,0,0,r*.78,.002,12,4)

@item('Pretzel','Twisted baked dough with sea salt.')
def pretzel(b):
    p=[(-.053,-.003,.039),(-.035,.021,.028),(0,.052,.017),(.032,.087,.017),(.061,.102,.017),
       (.092,.095,.017),(.112,.066,.017),(.109,.023,.017),(.09,-.005,.017),(.055,-.03,.017),(0,-.04,.017),
       (-.055,-.03,.017),(-.09,-.005,.017),(-.109,.023,.017),(-.112,.066,.017),(-.092,.095,.017),
       (-.061,.102,.021),(-.032,.087,.04),(0,.052,.055),(.035,.021,.046),(.053,-.003,.039)]
    b.pipe('Cinnamon',p,.0165,10)
    for x in (-.053,.053):b.oval('Cinnamon',x,-.013,.032,.018,.018,.017,11,6)
    for j,(x,y,z) in enumerate(p):
        b.box('Cloud',x,y,z+(.012 if j in (0,len(p)-1) else .0155),.008,.006,.006,.001)
        if j%2:b.oval('Linen',x+.007,y-.002,z+.013,.004,.004,.006,6,3)

def tart(b,pie=True):
    lobed(b,'Biscuit',[(0,.117),(.019,.132),(.041,.146),(.057,.144),(.055,.129),(.029,.118)],18,.025)
    b.turn('Jam' if pie else 'Custard',0,0,[(.028,.126),(.052,.129)],24)
    if pie:
        for j in range(2):
            with b.at(az=pi*.5*j):
                for k in range(-3,4):
                    y=k*.039
                    b.box('Crumb' if (k+j)%3 else 'HoneyCake',0,y,.056+.007*j,
                          2*sqrt(.132**2-y*y),.02,.009,-.002)
    else:
        for i in range(14):
            a=i*TAU/14
            with b.at(matrix=pose(.098*cos(a),.098*sin(a),.051,a)@Matrix.Scale(.686,4)):
                new_good(b,'Strawberry',i,False)
        for i in range(13):
            r=.053*sqrt(i/13)
            b.oval('Bilberry',r*cos(i*2.4),r*sin(i*2.4),.06,.019,.019,.018,8,5)
    b.band('Crumb',0,0,.059,.137,.008,24)

@item('Plum-pie','Plum pie with a lattice of pastry strips.')
def plum_pie(b):tart(b)
@item('Berry-tart','Custard tart garnished with berries.')
def berry_tart(b):tart(b,False)

@item('Muffin','A fluted paper cup around a blueberry muffin.')
def muffin(b):
    lobed(b,'Linen',[(0,.035),(.039,.044),(.049,.045)],17,.043,False)
    b.oval('HoneyCake',0,0,.055,.048,.048,.031,14,7)
    for i in range(8):
        r=.041*sqrt(i/8)
        b.oval('Bilberry',r*cos(i*2.4),r*sin(i*2.4),.082-.013*(i/7),.006,.006,.006,7,4)

@item('Sponge-cake','Three sponge layers with cream and cherries.')
def cake(b):
    for j in range(3):
        h=.045*j
        b.turn('HoneyCake',0,0,[(h,.148),(h+.032,.148)],24)
        b.turn('Fondant' if j==1 else 'Cloud',0,0,[(h+.032,.152),(h+.046,.152)],24)
    for i,(u,v) in enumerate(ring(13)):
        b.oval('Cloud',u*.122,v*.122,.146,.025,.025,.018)
        b.oval('Cherry',u*.122,v*.122,.164,.016,.016,.017,9,6)
    leaves(b,.135,.059,.025,.032,4)

@item('Sandwich','Toasted sandwich with a cheese corner and lettuce leaves.')
def sandwich(b):
    for j in range(2):
        z=.053*j
        b.slab('Toast',[(-.099,-.081),(.1,-.081),(-.099,.117)],z,z+.032)
        b.slab('Almond',[(-.093,-.075),(.086,-.075),(-.093,.103)],z+.031,z+.033)
    b.slab('Maize',[(-.083,-.107),(.099,-.07),(-.107,.131)],.032,.042)
    for x,y in ((-.059,-.056),(-.058,.037),(.022,-.051)):
        lobes=ring(14)
        b.slab('Leaf',[(x+u*(.047+.008*(k%2)),y+v*(.047+.008*(k%2))) for k,(u,v) in enumerate(lobes)],.042,.047)
        b.turn('Poppy',x,y,[(.046,.039),(.054,.039)],12)


@item('Trout','Whole market trout with dorsal fins, gill markings and a forked tail.')
def trout(b):
    outline=[(-.233,.004,.005),(-.221,.029,.02),(-.174,.053,.036),(-.101,.063,.044),(-.015,.061,.043),
                (.057,.053,.039),(.124,.031,.023),(.172,.017,.013),(.183,.017,.011)]
    b.loft('Trout',[[(x,r*u,.044+h*v) for u,v in ring(14)] for x,r,h in outline],True)
    b.slab('Bass',[(.162,.015),(.247,.049),(.225,.005),(.251,-.047),(.158,-.014)],.038,.049)
    b.slab('Bass',[(-.068,.052),(-.029,.086),(.021,.081),(.018,.05)],.036,.052)
    for s in (-1,1):
        with b.at(0,0,.044,rx=0 if s==1 else pi):
            b.oval('SilverFish',-.052,-.027,.022,.143,.033,.02,14,6)
            b.pipe('SilverFish',[(-.198,-.017,.027),(-.104,-.013,.045),(.011,-.011,.041),(.144,-.007,.014)],.004,6)
            b.oval('Mist',-.184,.012,.036,.014,.014,.005)
            b.oval('Eye',-.185,.011,.039,.009,.009,.004)
            b.oval('Cloud',-.188,.008,.043,.003,.003,.0015,6,4)
            b.pipe('Bass',[(-.153,-.037,.027),(-.14,-.011,.041),(-.148,.022,.037),(-.161,.041,.023)],.0031)
            b.slab('Bass',[(-.131,-.013),(-.062,-.032),(-.078,-.006)],.035,.043)
            for i in range(14):
                x=(i%7)*.034-.127
                y=.017+(i//7)*.018
                z=.044*sqrt(max(0,1.-((x+.056)/.234)**2-(y/.066)**2))
                b.oval('Bass',x,y,z,.0054,.0045,.0047,6,4)

@item('Crab','A market crab with paired pincers and jointed legs.')
def crab(b):
    b.oval('Crab',0,0,.038,.081,.059,.038,14,6)
    b.oval('Peach',0,0,.024,.067,.054,.023,13,6)
    for s in (-1,1):
        b.oval('Eye',s*.038,-.045,.055,.007,.007,.009,9,4)
        for j in range(4):
            y=-.037+.021*j
            b.pipe('Crab',[(s*.06,y,.032),(s*(.105-.01*j),y*1.48+.028,.044),(s*(.129-.012*j),y*1.83+.041,.003)],
                   [.009,.007,.002],7)
        b.pipe('Crab',[(s*.041,-.033,.034),(s*.105,-.061,.024),(s*.108,-.097,.04)],.011,8)
        with b.at(.104*s,-.097,.044,az=-.45*s):
            b.oval('Crab',0,0,0,.023,.032,.019)
            for k in (-1,1):
                b.pipe('Poppy',[(.011*k,-.004,0),(.017*k,-.028,.003),(.005*k,-.048,.012)],[.011,.008,.002],7)

@item('Mussel','A dark mussel in an open shell.')
def mussel(b):
    for j in (0,1):
        with b.at(0,.042,.016,rx=-.74*j):
            b.oval('Mussel',0,-.042,0,.031,.051,.016,13,7)
            b.oval('PierBlue',0,-.043,.006 if j==0 else -.006,.026,.046,.012,13,7)
    b.oval('Squash',0,-.013,.028,.021,.026,.011,10,6)

@item('Prawn','Curled prawn with a segmented shell and antennae.')
def prawn(b):
    for i in range(10):
        a=.47*i
        r=.016-.0009*i
        with b.at(.037*cos(a),.037*sin(a),r,a):
            b.oval('Peach' if i%2 else 'Strawberry',0,0,0,r,.021,r,9,6)
    for s in (-1,1):
        b.oval('Ink',.038+.008*s,-.013,.025,.003,.003,.003,6,4)
        b.pipe('Crab',[(.037+.004*s,-.017,.015),(.041+.009*s,-.037,.019),(.055+.023*s,-.066,.021)],.0013,5)
        with b.at(.001,-.036+s*.006,.007,.32*s):b.oval('Crab',0,0,0,.021,.009,.006,8,4)

@item('Oysters','Three shucked oysters in a shallow dish of salt.')
def oysters(b):
    b.turn('Delft',0,0,[(0,.079),(.009,.116),(.021,.122),(.025,.116),(.012,.104)],20)
    b.turn('SeaSalt',0,0,[(.01,.109),(.02,.113)],20)
    for j in range(3):
        with b.at(az=j*TAU/3):
            with b.at(0,.059,.019):
                lobed(b,'Steel',[(0,.03),(.018,.048),(.027,.047),(.026,.042),(.016,.032)],9,.054,False)
                b.oval('Cloud',0,0,.02,.042,.041,.009,12,5)
                b.oval('Stone',0,0,.026,.024,.031,.01,9,5)
    put_item(b,'Citrus-half',0,0,.019,size=.54)

@item('Egg-carton','Five eggs in an open paper carton with one empty place.')
def eggs(b):
    b.box('Stone',0,0,.009,.196,.135,.018,-.004)
    for i in range(6):
        x,y=(i%3-1)*.061,(i//3-.5)*.062
        b.turn('Bed',x,y,[(.009,.023),(.038,.031),(.038,.028),(.018,.021)],8)
        if i!=1:b.oval('Cloud' if i%2 else 'Sandbar',x,y,.046,.025,.025,.034,11,7)
    with b.at(0,.062,.015,rx=-.27):
        b.box('Stone',0,0,.066,.194,.021,.132,-.004)
        b.box('Linen',0,-.014,.076,.133,.008,.064,.004)
        letters(b,'EGGS',0,-.018,.076,.032,'Oiled')

@item('Butter-dish','A pat of butter on a blue-edged dish.')
def butter(b):
    b.box('Delft',0,0,.009,.197,.116,.018,-.004)
    b.box('Milk',0,0,.016,.185,.106,.011,-.003)
    b.box('Buttercup',.018,0,.05,.123,.079,.063,-.006)
    for i in range(3):b.box('Vanilla',-.079+i*.012,0,.044,.009,.079,.048,-.002)

@item('Cheese-wedge','A cut wedge with a butter-coloured rind.')
def cheese_slice(b):
    for r,z,mat in ((.169,.0,'Mustard'),(.164,.009,'Vanilla')):
        a=.107 if z else .105
        b.slab(mat,[(0,0)]+[(r*cos(i*a),r*sin(i*a)) for i in range(-4,5)],z,.092 if z else .089)
    for x,y,size in [( .08,.013,.011),(.121,-.016,.014),(.143,.025,.008),(.057,-.004,.006)]:
        b.oval('Crumb',x,y,.091,size,size,.002)

@item('Sausage-coil','Coil of smoked sausage with a tied end.')
def coil(b):
    p=[((.016+.00175*i)*cos(.344*i),(.016+.00175*i)*sin(.344*i),.014) for i in range(59)]
    b.pipe('Wine',p,.014,10)
    b.pipe('Linen',[p[-1],(.043,.118,.015),(.028,.125,.019)],.003,6)

@item('Pasta-nest','Folded ribbons of egg pasta in a nest.')
def pasta(b):
    for j in range(3):
        b.pipe('Vanilla' if j!=1 else 'Buttercup',[(.043*cos(.438*i+j),(.043+.006*sin(i*.7))*sin(.438*i+j),.007+.00122*i+.0017*sin(.68*i+j)) for i in range(47)],.0054,7)

@item('Waffle','Grid waffle with a square of butter.')
def waffle(b):
    b.box('Cinnamon',0,0,.011,.127,.127,.022,.009)
    for j in range(2):
        with b.at(az=j*pi/2):
            for i in range(6):
                b.box('Crumb',0,.023*(i-2.5),.023+.001*j,.122,.008,.015,-.002)
    with b.at(.015,.012,.035,az=.45):b.box('Buttercup',0,0,0,.04,.039,.013,-.003)

@item('Pancakes','Stack of pancakes with syrup and berry toppings.')
def pancakes(b):
    b.turn('Cloud',0,0,[(0,.081),(.014,.131),(.022,.133),(.016,.112)],18)
    for i in range(4):
        b.turn('Crumb',.004*sin(i*2.4),0,[(.016+.02*i,.092),(.025+.02*i,.097),(.036+.02*i,.094)],18,True)
    lobed(b,'Maple',[(.094,.045),(.099,.055)],7,.21)
    put_item(b,'Strawberry',-.014,.006,.098,size=.77)
    for i in range(4):b.oval('Bilberry',.026+i*.003,-.031+i*.021,.107,.011,.011,.011,8,4)

@item('Chocolate-bar','Broken chocolate bar in an open paper sleeve.')
def chocolate(b):
    b.box('Fudge',0,0,.006,.107,.191,.012,.002)
    for i in range(5):
        for j in range(3):
            if i==4 and j==2:continue
            b.box('Cocoa',.035*(j-1),.038*(i-2),.014,.033,.035,.015,-.002)
    b.box('Mist',0,-.037,.011,.11,.122,.024,.002)
    b.box('Wine',0,-.047,.012,.112,.107,.025,.003)
    b.box('Gold',0,-.046,.025,.075,.049,.003,.002)
    b.box('Fudge',0,-.046,.027,.067,.041,.002,.001)

@item('Biscuit-tin','A hinged tin opened to show two rows of shortbread.')
def biscuits(b):
    b.box('Poppy',0,0,.032,.253,.171,.064,-.009)
    b.box('Gold',0,0,.063,.254,.172,.011,.01)
    for i in range(8):
        with b.at(.058*(i%4-1.5),.076*(i//4-.5),.068):
            b.box('HoneyCake',0,0,0,.05,.069,.025,-.004)
            for s in (-1,1):
                for j in (-1,0,1):b.oval('Caramel',s*.011,.021*j,.012,.003,.003,.002,5,3)
    with b.at(0,.079,.063,rx=-.28):
        b.box('Poppy',0,0,.086,.253,.021,.172,-.004)
        b.box('Gold',0,-.012,.087,.216,.004,.137,.002)
        b.box('Vanilla',0,-.014,.087,.199,.004,.121,.002)
        letters(b,'BUTTER',0,-.018,.087,.037,'Toast')

@item('Sugar-cone','Waffle cone with two scoops, standing in a ring holder.')
def cone(b):
    b.turn('Iron',0,0,[(0,.053),(.008,.051),(.013,.019)],12)
    for x,y in ring(3):
        b.rod('Brass',(.031*x,.031*y,.007),(.035*x,.035*y,.087),.003,6)
    b.band('Brass',0,0,.086,.035,.004,12)
    b.turn('HoneyCake',0,0,[(.011,.004),(.126,.05),(.137,.049)],14)
    for t in (.068,.094,.123):b.band('Biscuit',0,0,t,.004+(t-.011)*.396,.003,14,4)
    b.oval('Cloud',0,0,.146,.053,.053,.049,13,8)
    b.oval('Pink',.003,0,.207,.048,.049,.046,13,8)

@item('Honeycomb','A wooden hive frame with open hexagonal beeswax cells.')
def comb(b):
    b.box('Honey',0,0,.129,.367,.021,.215)
    for j in range(7):
        for i in range(11):
            x=.031*(i-5)+.00775*(2*(j%2)-1)
            with b.at(x,0,.051+j*.027,rx=pi/2,az=0):
                with b.at(az=pi/6):
                    b.band('Wax',0,0,.012,.018,.0022,6,4)
                    if (i*3+j*7)%13==0:b.turn('Vanilla',0,0,[(.009,.015),(.012,.015)],6)
    for s in (-1,1):
        b.box('Ash',.191*s,0,.13,.022,.041,.234,.004)
        b.box('Birch',0,0,.129+s*.117,.44 if s==1 else .382,.047,.024,.002)
