"""Still backwater with stone edging, an arched timber bridge and loose dock fittings."""
from transport import *

PALETTE.update(Backwater='599E9D',Wake='A0D2BC',Ripple='7EBCB4',Cobble='B2987C',
    Bollard='324856',Tar='344349',NavyHull='244E65',OarStripe='EEAB56',Driftwood='B88C68',
    Clinker='CAA483',Oar='AC6736',CorkRed='CB4729',Buoy='F7E6BD')
WATER_Z=-.19

def canal(b,courses=0,length=3):
    b.block('Backwater',0,3,0,length,-.345,WATER_Z)
    # Hand-placed interrupted highlights, all slightly inset from the shared edge.
    glints=[(.484,.717,.39),(1.178,1.066,.348),(1.583,1.053,.102),(2.312,2.597,.188),
            (2.366,1.684,.622),(.971,2.042,.501),(.85,2.121,.231)]
    with b.section('Wake'):
        for half in range(length//3):
            for j,(x,y,w) in enumerate(glints):
                if half:x,y=3-x,3-y
                b.box('Wake' if j in (0,5,3) else 'Ripple',x,y+half*3,WATER_Z-.001,w,.024 if j%2 else .017,.007,.009)
    with b.section('Coping'):
        for side in range(courses):
            with b.at(0,0 if not side else 3,0,az=-side*pi/2):
                a=.263 if courses==2 and not side else 0
                end=3. if side==0 else 2.737
                b.block('Silt',a,end,.004,.238,-.191,-.052)
                for i in range(5):
                    x=a+(end-a)*i/5
                    b.block(('Limestone','Flag','Paving','BuffStone','Limestone')[i],x+.003,x+(end-a)/5-.003,0,.262,-.112,0,-.009)
        if courses==2:
            b.block('Silt',.003,.262,.004,.262,-.191,-.053)
            b.block('Limestone',0,.263,0,.263,-.108,0,-.009)


@item('Canal-3x3','3 m still water. The top is 19 cm below paving.','Basin',(3,3))
def pool_tile(b):canal(b)
@item('Quay-bank-3x3','One stone edge along local south. Water at -0.19 m.','Basin',(3,3))
def stone_edge(b):canal(b,1)
@item('Quay-corner-3x3','Two stone edges at the southwest corner. Water at -0.19 m.','Basin',(3,3))
def elbow(b):canal(b,2)

def rise(y):return .417*(1-((y-3)/3)**2)

@item('Footbridge-3x6','An arched footpath spans 6 m along Y. Includes the water underneath.','Basin',(3,6))
def footbridge(b):
    canal(b,length=6)
    with b.section('Bridge'):
        for end in (0.,5.722):
            b.block('Cobble',.004,2.996,end+.003,end+.275,-.191,-.089)
            for j in range(6):
                b.block('Calcite',.5*j+.002,.5*j+.499,end,end+.278,-.122,-.027,-.006)
        for x in (.239,1.497,2.761):
            b.loft('Oiled',[[(x+dx,y,rise(y)+dz) for dx,dz in [(-.086,-.234),(.086,-.234),(.086,-.064),(-.086,-.064)]]
                   for y in [i*.2 for i in range(31)]])
        for i in range(30):
            a=i*.2
            c=a+.2
            b.loft(('Grain','Clinker','Driftwood','Clinker','Ash','Clinker','Grain')[i%7],
                  [[(x,y,rise(y)+dz) for x,dz in [(.062,-.079),(2.938,-.079),(2.938,0),(.062,0)]] for y in (a+.0008,c-.0008)])
            for x in (.477,2.523):
                z=rise(a+.1)
                b.turn('Brass',x,a+.1,[(z-.014,.012),(z+.002,.012)],7)
    with b.section('Rails'):
        for x in (.255,2.745):
            for j in range(9):
                y=.128+.718*j
                z=rise(y)
                b.box('Beam',x,y,z+.435,.143,.143,1.074,.015)
                b.box('Enamel',x,y,z+.128,.17,.164,.104,.008)
                b.turn('Gold',x,y,[(z+.96,.11),(z+.988,.112),(z+1.033,.06)],8)
                b.oval('Brass',x,y,z+1.045,.055,.055,.062,9,5)
                if j<8:
                    for k in (-1,1):
                        b.beam('Rail',(x+.027*k,y,z+.527+.316*k),
                               (x+.027*k,y+.718,rise(y+.718)+.527-.316*k),.044)
            for h,r,m in ((.207,.04,'Rail'),(.913,.061,'Beam')):
                b.pipe(m,[(x,y,rise(y)+h) for y in [.103+.2069*i for i in range(29)]],r,9)

@item('Landing-stage','Floating pier. Place its front centre at the bank, Z -0.19 m.','Pier')
def landing(b):
    for i in (-1,1):
        b.box('Tar',i*.727,1.203,.071,.183,2.393,.142,.037)
        for y in (.271,1.911):
            b.turn('Oiled',i*.854,y,[(.0,.098),(.366,.099),(.395,.087)],11)
            for h in (.279,.311,.343):b.band('Loop',i*.854,y,h,.104,.017,13)
            b.turn('Tar',i*.854,y,[(.39,.108),(.416,.108),(.451,.072)],13)
    for j in range(12):
        b.box(('Driftwood','Grain','Clinker','Driftwood','Birch')[j%5],0,j*.2+.1,.161,
                       1.907,.195,.058,-.004)
        for s in (-1,1):
            b.turn('Iron',s*.724,j*.2+.088,[(.184,.011),(.193,.011)],6)
    for x in (-.53,.53):
        b.turn('Bollard',x,2.271,[(.189,.083),(.219,.082),(.225,.051),(.324,.048),(.33,.087),(.364,.084)],11)

@item('Dinghy','Larch dinghy with thwarts, rowlocks, interior ribs and a bow painter. Place the keel on water.','Hull')
def dinghy(b):
    # Widths and freeboard at successive stations, transom to bow.
    stations=[(-1.428,.321,.113),(-1.216,.464,.061),(-.788,.574,.018),(-.336,.616,0),
              (.14,.604,0),(.53,.56,.029),(.909,.441,.073),(1.254,.253,.151),(1.485,.051,.224)]
    def hull_section(x,w,h):
        return [(x,u*w,v+h) for u,v in [(-1,.462),(-.93,.263),(-.73,.104),(-.44,.025),(-.24,.023),
                       (.24,.023),(.44,.025),(.73,.104),(.93,.263),(1,.462),(.911,.462),
                       (.848,.276),(.66,.148),(.372,.086),(-.372,.086),(-.66,.148),(-.848,.276),(-.911,.462)]]
    b.loft('CreamVan',[hull_section(*q) for q in stations_between(stations,7)])
    for side in (-1,1):
        for c,wd,dz,dep in (('NavyHull',1.,.437,.043),('CorkRed',.947,.293,.015),('Oiled',.928,.475,.023)):
            b.pipe(c,[(x,w*side*wd,h+dz) for x,w,h in stations],dep,8)
    b.pipe('Oiled',[(x,0,h+.022) for x,w,h in stations],.022)
    b.rod('Oiled',(1.484,0,.236),(1.495,0,.746),.057)
    b.rod('Oiled',(-1.429,-.317,.574),(-1.429,.317,.574),.036)
    # Close the transom and bow, while the central hull remains hollow.
    for x,w,h in (stations[0],stations[-1]):
        b.loft('Grain',[[(x+dx,w*u,h+v) for u,v in [(-1,.46),(-.92,.266),(-.71,.11),(-.43,.022),(.43,.022),(.71,.11),(.92,.266),(1,.46)]] for dx in (-.021,.021)])
    with b.section('Thwarts'):
        for x,w,h in stations[1:-1]:
            b.pipe('Rafter',hull_section(x,w,h)[10:],.022,6)
        for x,w,z in [(-1.096,.912,.392),(-.116,1.091,.346),(.777,.902,.389)]:
            b.box('Clinker',x,0,z,.271,w,.044,.012)
            for s in (-1,1):
                b.turn('Brass',x,s*(w*.5-.06),[(z+.015,.014),(z+.025,.014)],7)
        for s in (-1,1):
            b.pipe('Brass',[(.234,s*.62,.535),(.228,s*.57,.503),(.231,s*.539,.524)],.013)
            b.rod('Brass',(.231,s*.57,.453),(.228,s*.57,.506),.015)
        with b.at(.897,0,.31):
            for j in range(3):trim(b,'Loop',.097+.019*j,.133-j*.011,.017,17)
            b.pipe('Loop',[(.116,0,.136),(.381,0,.23),(.601,0,.399)],.014)

@item('Mooring-buoy','Red and white harbour float with a pin through the top eye.','Float')
def mooring(b):
    b.turn('Buoy',0,0,[(0,.176),(.044,.242),(.17,.271),(.261,.214),(.318,.074)],16,True)
    b.turn('CorkRed',0,0,[(.083,.257),(.166,.276),(.192,.267)],16,True)
    trim(b,'NavyHull',.046,.233,.022,16)
    b.turn('NavyHull',0,0,[(.298,.096),(.346,.095),(.362,.061)],13)
    with b.at(0,0,.398,rx=pi/2):trim(b,'Brass',0,.056,.014,14)

@item('Fishing-basket','Woven fishing creel with a hinged lid, opening and carrying strap.','Creel')
def creel(b):
    for a in range(14):
        z=a*.022+.012
        b.turn('Rattan' if a%2 else 'Biscuit',0,0,[(z-.012,.192+.037*sin(z*10)),(z,.201+.037*sin(z*10)),(z+.011,.195+.037*sin(z*10))],18)
    for i,(u,v) in enumerate(ring(18)):
        b.pipe('Grain' if i%2 else 'Rush',[(u*(.198+.036*sin(z*10)),v*(.198+.036*sin(z*10)),z) for z in (.011,.087,.153,.218,.289)],.0056,6)
    b.turn('Grain',0,0,[(.303,.208),(.319,.214),(.323,.079),(.307,.076)],18)
    trim(b,'Oiled',.324,.077,.011,18)
    b.turn('Mocha',0,0,[(.305,.076),(.313,.076)],18)
    b.box('Leather',0,-.21,.253,.056,.034,.141,-.005)
    b.box('Brass',0,-.229,.229,.045,.013,.034,.004)
    b.pipe('Leather',[(-.217,0,.137),(-.282,.01,.281),(-.213,.049,.514),(.042,.058,.658),(.222,.037,.596),(.287,0,.37),(.214,0,.137)],.018)

@item('Life-ring','Lifesaving ring with four wraps, rope and an anchored wall post.','Rescue')
def rescue(b):
    b.turn('NavyHull',0,0,[(0,.163),(.054,.164),(.089,.096),(.239,.099),(.318,.052),(1.569,.055),(1.621,.092),(1.652,.061)],11)
    b.rod('Oiled',(0,.017,1.412),(0,-.188,1.412),.036)
    with b.at(0,-.123,1.105,rx=pi/2):
        b.band('CorkRed',0,0,0,.344,.069,32,10)
        trim(b,'Loop',0,.459,.012,28)
        for side in range(4):
            with b.at(az=side*pi/2):
                b.loft('Linen',[[(.344*cos(a)+.073*u*cos(a),.344*sin(a)+.073*u*sin(a),.073*v) for u,v in ring(10)]
                              for a in [(i-2)*.093 for i in range(5)]])
                b.rod('Loop',(.373,0,0),(.466,0,0),.017)

@item('Rack-of-oars','A braced wooden stand with four painted oars.','Rack')
def oars(b):
    for s in (-1,1):
        b.box('Oiled',.638*s,0,.054,.13,.641,.108,.018)
        b.box('Grain',.638*s,0,.932,.091,.083,1.845,.008)
        b.beam('Grain',(.638*s,-.271,.092),(.638*s,-.031,.502),.054)
    for h in (.174,1.122,1.61):b.box('Oiled',0,-.059,h,1.363,.081,.091,.012)
    for j in range(4):
        x=(j-1.5)*.288
        with b.at(x,-.117,.103,ry=.031*(j-1.5)):
            b.turn('Oar',0,0,[(0,.033),(.124,.041),(.149,.027),(1.38,.028),(1.513,.041)],10)
            b.profile('Birch',[(-.032,1.38),(-.105,1.581),(-.111,2.021),(-.093,2.051),(.093,2.051),(.111,2.021),(.105,1.581),(.032,1.38)],-.022,.022)
            for s in (-1,1):
                b.box(('NavyHull','Jade','CorkRed','NavyHull')[j],0,s*.022,1.911,.219,.007,.109)
                b.box('OarStripe',0,s*.022,1.819,.216,.008,.025)
            b.pipe('Brass',[(-.042,.044,1.024),(-.042,-.041,1.024),(.042,-.041,1.024),(.042,.044,1.024)],.008)
