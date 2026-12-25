"""Furnishings for the surrounding houses. Original small household and service pieces."""
from green import *
from inn_goods import padded
PALETTE.update(CreamStove='EEE1B9',EnamelRed='A8432C',BraidMat='BB5838',RugMint='749F85',BlindBlue='4D8388',
 ChestOak='8D4B28',ChestDoor='BC7844',PorcelainBlue='387490',InsideCupboard='725032')
def kettle_g(b):
    b.turn('Copper',0,0,[(0,.105),(.037,.14),(.145,.143),(.209,.128),(.247,.069)],14)
    b.turn('CopperPan',0,0,[(.231,.105),(.252,.107),(.263,.048)],13)
    b.oval('Walnut',0,0,.274,.03,.029,.029)
    b.pipe('Copper',[(-.101,0,.061),(-.163,0,.111),(-.191,0,.22),(-.239,0,.244)],[.047,.047,.024,.029],10)
    arch(b,'Iron',0,.188,.13,.219,.019,-.013,.026)
    b.rod('Walnut',(-.077,0,.394),(.079,0,.394),.023,10)
@common('Kitchen-Range','Furniture','Enamel range with a two-part oven door, warming plate, copper kettle and tiled back.')
def stove_g(b):
    for x,y in rect(1.031,.603):
        b.turn('Iron',x,y,[(0,.066),(.063,.069),(.103,.043),(.164,.073)],8)
    b.box('Iron',0,0,.491,1.219,.744,.771,-.036)
    b.box('CreamStove',0,0,.505,1.242,.752,.692,-.046)
    for u,w,h in [(-.244,.656,.551),(.329,.369,.246)]:
        for i in ([-1,1] if u>0 else [0]):
            z=.481+.143*i
            b.box('NightWood',u,-.381,z,w,.066,h,-.012)
            b.box('EnamelRed',u,-.431,z,w-.057,.046,h-.05,-.009)
            b.box('Iron',u,-.458,z,w*.734,.019,h*.537,.018)
            for x in (u-w*.27,u+w*.27):b.rod('Brass',(x,-.443,z+.04),(x,-.504,z+.04),.017)
            b.rod('Brass',(u-w*.331,-.504,z+.04),(u+w*.331,-.504,z+.04),.023)
    b.box('Iron',0,0,.881,1.313,.838,.068,-.014)
    for j in (-1,1):
        b.turn('Steel',j*.291,-.044,[(.907,.247),(.931,.244)],16)
        b.band('Iron',j*.291,-.044,.93,.137,.013,16)
    with b.at(-.3,-.014,.935,.286):kettle_g(b)
    b.box('Iron',0,.358,1.103,1.292,.091,.469,.038)
    for j in range(7):
        for i in range(2):
            b.box('PorcelainBlue' if (i+j)%2 else 'Towel',.17*(j-3),.303,1.014+.17*i,.164,.032,.164,.006)
    b.box('Brass',0,.341,1.361,1.341,.164,.062,.009)
@common('Kitchen-Drainer','Furniture','Wet kitchen bench with inset sink, ribbed drainer, swan-neck tap and lower shelf.')
def drainer(b):
    board(b,0,0,1.491,.793,.809,'Cedar','SpruceDoor',.092,True)
    b.box('Cedar',0,0,.182,1.42,.663,.068,.008)
    b.box('MilkPitcher',-.249,-.051,.824,.84,.656,.091,-.018)
    b.box('Tin',-.248,-.056,.874,.702,.537,.019,.036)
    b.box('MistedBlue',-.251,-.056,.887,.662,.489,.017,.054)
    b.turn('Steel',-.115,.083,[(.879,.044),(.899,.043)],10)
    for i in range(6):b.box('MilkPitcher',.231+i*.091,-.021,.838,.079,.682,.071,.014)
    b.pipe('Brass',[(-.261,.311,.792),(-.261,.311,1.211),(-.261,.067,1.211),(-.261,.041,1.116)],.027,9)
    for s in (-1,1):
        x=-.261+s*.209
        b.turn('Brass',x,.322,[(.802,.047),(.927,.039),(.954,.012)],9)
        b.rod('PorcelainBlue' if s<0 else 'EnamelRed',(x-.059,.322,.953),(x+.059,.322,.953),.023)
@common('Farm-Table','Furniture','Trestle kitchen table with breadboard ends and a braced centre rail.')
def farm_table(b):
    for s in (-1,1):
        x=.697*s
        b.box('ChestOak',x,0,.057,.147,.836,.114,.027)
        b.box('ChestOak',x,0,.721,.143,.871,.087,.009)
        for i in (-1,1):
            b.beam('ChestDoor',(x,.297*i,.088),(x,.185*i,.711),.097,.114,.008)
        b.box('ChestOak',x,0,.29,.101,.537,.079,.007)
        b.box('Cedar',s*.941,0,.777,.148,1.02,.104,-.008)
    b.box('ChestOak',0,0,.338,1.679,.092,.134,.008)
    for i in range(5):b.box('Maple' if i%3 else 'Larch',0,(i-2)*.203,.777,1.737,.202,.104,-.007)
@common('Ladder-Chair','Furniture','Painted ladder-back chair with two rails and a pine seat.')
def ladderback(b):
    for s in (-1,1):
        b.turn('SpruceDoor',s*.206,.204,[(0,.033),(.389,.029),(.647,.031),(.996,.033),(1.03,.046),(1.063,.027)],9)
        b.turn('SpruceDoor',s*.206,-.204,[(0,.033),(.182,.026),(.329,.036),(.474,.034)],9)
        b.rod('SpruceDoor',(s*.206,-.211,.193),(s*.206,.217,.193),.021)
        b.box('ParkGreen',0,.204,.817+s*.079,.427,.051,.11,.009)
    b.rod('SpruceDoor',(-.225,.204,.177),(.224,.204,.177),.021)
    b.box('Maple',0,0,.464,.538,.533,.086,-.014)
@common('Rocking-Chair','Furniture','Sloped spindle back, twin bow runners and a red cushion.')
def rocking(b):
    for s in (-1,1):
        x=.291*s
        b.pipe('ChestOak',[(x,-.586,.133),(x,-.321,.061),(x,-.067,.03),(x,.119,.031),(x,.394,.066),(x,.631,.157)],.036,8)
        b.beam('ChestDoor',(x,-.277,.058),(x,-.168,.681),.047,.061,.007)
        b.beam('ChestDoor',(x,.279,.041),(x,.133,.436),.056,.061,.006)
        b.beam('ChestOak',(x,.123,.397),(x,.394,1.17),.061,.051,.005)
        b.box('ChestOak',x,0,.693,.092,.609,.073,.011)
    b.box('Cedar',0,0,.425,.666,.591,.073,-.014)
    with b.at(0,-.049,.451):padded(b,'Velour',.549,.482,.096)
    b.box('ChestOak',0,.377,1.101,.64,.066,.13,.011)
    for i in range(7):b.rod('ChestDoor',(.079*(i-3),.134,.429),(.08*(i-3),.36,1.096),.019,8)
@common('Pine-Cradle','Furniture','Rocking cradle with two arched ends and a tucked mint blanket.')
def cradle(b):
    for s in (-1,1):
        x=.537*s
        b.pipe('ChestOak',[(x,-.511,.146),(x,-.231,.058),(x,0,.029),(x,.231,.058),(x,.511,.146)],.031,8)
        b.box('Cedar',x,0,.357,.082,.689,.58,.014)
        with b.at(x,0,.627,pi/2):arch(b,'Cedar',0,0,.341,.212,.072,-.041,.082)
        b.box('ChestDoor',0,s*.321,.543,1.117,.054,.053,.009)
        for i in range(9):b.rod('ChestDoor',((i-4)*.112,s*.319,.219),((i-4)*.112,s*.319,.554),.018)
    b.box('Cedar',0,0,.194,1.074,.676,.091,.021)
    b.box('Cream',0,0,.282,1.046,.609,.104,-.016)
    b.box('RugMint',.124,0,.367,.774,.586,.112,-.024)
    with b.at(-.335,0,.339,pi/2):padded(b,'Towel',.442,.32,.104)
@common('Cabin-Bed','Furniture','Small boxed-in bed with a patchwork runner, pillow and two pull-out drawers.')
def cabin_bed(b):
    locker(b,2.134,1.237,.472,'Cedar','ChestOak',2,1)
    b.box('Cream',0,0,.537,2.096,1.166,.179,-.027)
    b.box('BlindBlue',.289,0,.633,1.502,1.173,.106,-.021)
    b.box('Cedar',-1.024,0,.696,.096,1.234,.643,.039)
    for i in range(6):
        for j in range(2):
            b.box('BraidMat' if (i+j)%2 else 'Ruffle',.522+.184*j,(i-2.5)*.191,.686,.182,.186,.021,.004)
    with b.at(-.737,0,.619,pi/2):padded(b,'Towel',.843,.423,.149)
@common('Braided-Mat','Textiles','Elliptical woven mat with five nested colour bands.')
def mat(b):
    body(b,'BraidMat',[(0,.947,.669),(.015,.947,.669)],24)
    for i,c in enumerate(('Silk','BraidMat','RugMint','Ruffle','BraidMat','RugMint','Ruffle')):
        rib(b,c,.02,.922-i*.103,.644-i*.065,.016)
@common('Coal-Bin','Furniture','Tapered coal scuttle with rounded top, iron scoop and visible lumps of coal.')
def coalbin(b):
    body(b,'PewterBlue',[(0,.217,.179),(.347,.256,.187),(.451,.276,.238),(.47,.284,.242),(.491,.273,.233),(.421,.249,.201)],15)
    rib(b,'Brass',.458,.278,.24,.024)
    for i,(x,y) in enumerate(ring(7)):
        b.oval('Ink' if i%3 else 'Soot',x*.167,y*.13,.459,.076,.071,.069,8,5,False)
    b.oval('Iron',0,0,.461,.144,.141,.118)
    b.pipe('Iron',[(.165,0,.469),(.284,0,.694),(.311,0,.785)],.019)
    b.rod('Polish',(.294,0,.704),(.334,0,.864),.026)
    b.box('Iron',.154,0,.477,.081,.159,.069,.015)
@common('Plate-Dresser','Furniture','Freestanding hutch with hand-painted blue and white plate motifs and two drawers.')
def dish_dresser(b):
    locker(b,1.741,.662,.856,'ParkGreen','ChestOak',2,1)
    for s in (-1,1):
        b.box('ParkGreen',s*.799,.132,1.552,.102,.371,1.449,.009)
    b.box('ChestOak',0,.279,1.546,1.65,.067,1.441)
    for j in range(3):
        z=1.017+j*.431
        b.box('Cedar',0,.113,z,1.627,.406,.072,.009)
        for i in range(4):
            x=(i-1.5)*.367
            with b.at(x,.161,z+.1977,rx=pi/2-.196):
                b.turn('MilkPitcher',0,0,[(-.026,.091),(-.011,.117),(.014,.17),(.031,.165),(.018,.091)],13)
                b.band('PorcelainBlue',0,0,.026,.139,.008,14,4)
                b.oval('PorcelainBlue',0,0,.021,.034,.034,.008)
    b.box('ParkPine',0,.116,2.275,1.847,.456,.107,.008)
@common('Parlour-Clock','Decor','Ornate mantel clock with a twelve-hour dial, finials and bun feet.')
def mantle(b):
    for x,y in rect(.609,.183):
        b.oval('Brass',x,y,.035,.053,.053,.035)
    b.box('ChestOak',0,0,.093,.781,.279,.088,-.009)
    b.box('NightWood',0,0,.248,.582,.231,.247,.023)
    with b.at(0,0,.368,rx=pi/2):b.turn('NightWood',0,0,[(-.117,.262),(.117,.266)],17)
    with b.at(0,-.133,.361,rx=pi/2):
        b.turn('Towel',0,0,[(-.044,.224),(.021,.223)],20)
        b.band('Brass',0,0,.022,.212,.017,24,6)
        for u,v in ring(12):
            b.rod('NightWood',(u*.157,v*.157,.022),(u*.191,v*.191,.022),.007,6)
        b.rod('NightWood',(0,0,.027),(.059,.101,.027),.011)
        b.rod('NightWood',(0,0,.027),(-.134,.077,.027),.008)
        b.oval('Gold',0,0,.027,.021,.021,.016)

    for x in (-.324,.324):b.turn('Brass',x,0,[(.11,.048),(.187,.036),(.241,.023),(.269,.033),(.303,.021)],9)
    b.oval('Harp',0,0,.648,.061,.057,.064)
