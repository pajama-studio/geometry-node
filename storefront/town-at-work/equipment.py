"""Each tool is drawn around its standard grip, in metres, -Y front and Z up."""
from core import *
PALETTE.update(BreadGold='DA883A',Crust='AA4E25',Flour='F5D198',IrisBlue='365E84',CherryPetal='CF5244',Notebook='244D46',
  PaperLeaf='FFF4CF',DarkInk='384C45',TomatoRed='DE4434',Bone='F4E2C1',Warming='EAA74E',PureWhite='FFF6E6')
def plank(b,c,x,y,z,w,d,h,r=.011):
    b.box(c,x,y,z,w,d,h,-min(.25*h,.25*d,.25*w,r))
def mounting(b,w=.363,d=.187,c='Cherrywood',trim='Ash',depth=.022):
    pad(b,c,0,0,depth/2,w,d,depth,.021,.006)
    outline(b,trim,0,0,depth,w-.012,d-.012,.016,.007)
def grip(b,c,low,high,r=.01155):
    b.turn(c,0,0,[(low,r*.73),(low+.005,r),(high-.005,r),(high,r*.78)],14,True)
def handle(b,c='WalnutShade',d=.115,z=-.121):
    b.pipe(c,[(-d,0,z),(-d,0,-.04),(-d+.011,0,-.014),(-d+.039,0,0),(d-.039,0,0),(d-.011,0,-.014),(d,0,-.04),(d,0,z)],.01156,12)
    for x in (-d,d):
        b.box('Brass',x,0,z+.008,.037,.028,.021,-.004)
def journal(b):
    pad(b,'Notebook',0,0,.008,.183,.203,.016,.019,.006)
    pad(b,'PaperLeaf',-.002,.0,.022,.172,.19,.024,.014,.004)
    pad(b,'Notebook',0,0,.04,.183,.203,.013,.016,.005)
    for j in range(5):
        with b.at(-.087,-.07+.035*j,.024,rx=pi/2):b.band('Brass',0,0,0,.024,.0031,12,6)
    plank(b,'Leather',.063,0,.047,.014,.199,.004)
    plank(b,'Tusk',-.004,.006,.048,.08,.053,.004)
    for j in range(2):plank(b,'Cypress',-.006,.012-j*.012,.050,.048-.009*j,.004,.002)
    with b.at(.0,-.063,.053,az=.052):
        b.rod('Madras',(-.054,0,0),(.05,0,0),.0073,11)
        b.rod('Gold',(.022,0,0),(.054,0,0),.0076,11)
        b.rod('WalnutShade',(-.059,0,0),(-.05,0,0),.005)
def bag(b,first=False):
    c='Terra' if first else 'Leather'
    handle(b,'Inkwood',.095,-.105)
    pad(b,c,0,0,-.21,.347,.166,.233,.036,.02)
    for s in [-1,1]:
        b.box('Inkwood',s*.104,-.084,-.197,.028,.015,.193,-.004)
        for k in (.181,.201):plank(b,'Brass',s*.104,-.091,-k,.036,.008,.011)
    pad(b,'Ivory' if first else 'Cherrywood',0,-.083,-.204,.13,.021,.109,.012,.007)
    if first:
        for s in [-1,1]:b.rod('Cypress',(s*.036,-.095,-.204),(0,-.095,-.204),.009)
        b.rod('Cypress',(0,-.095,-.236),(0,-.095,-.172),.009)
    else:
        angled_disc(b,'Brass',(0,-.092,-.203),.033,.009)
        angled_disc(b,'Walnut',(0,-.1,-.203),.02,.005)
def baguettes(b):
    mounting(b,.43,.241,'Walnut','Straw')
    for i in range(3):
        with b.at((i-1)*.111,0,.078,az=.05*(i-1)):
            b.oval('BreadGold',0,0,0,.059,.108-.007*abs(i-1),.06,17,9)
            for k in range(3):
                with b.at(.002,-.047+k*.047,.052-.005*abs(k-1),az=.55):
                    b.oval('Flour',0,0,0,.033,.009,.009,12,6)
def tulips(b):
    grip(b,'Laurel',-.145,.099)
    for i in range(9):
        t=i*2.399;x,y=.034*sqrt(i)*cos(t),.031*sqrt(i)*sin(t)
        z=.256+.022*sin(3*t)-.005*i
        b.pipe('Leaf',[(0,0,.075),(x*.51,y*.51,.139),(x,y,z)],.0058,7)
        shade=('CherryPetal','Saffron','Petra','ShellPink')[i%4]
        b.oval(shade,x,y,z,.028,.028,.039,11,7)
        for a,d in ring(4):b.oval(shade,x+.017*a,y+.017*d,z+.009,.017,.016,.033,9,6)
        blade(b,'Laurel',(0,0,.083),(1.39*x,1.39*y,z+.012),.021,t)
    b.oval('Ivory',0,0,.096,.029,.026,.015,13,6)
    for s in [-1,1]:b.pipe('Ivory',[(0,0,.097),(.031*s,-.019,.085),(.033*s,-.035,.049)],.006,6)

tools={1:journal,2:bag,6:lambda b:bag(b,True),11:baguettes,21:tulips}
def gear(i):
    def deco(f):
        assert i not in tools
        tools[i]=f
        return f
    return deco
def create(b,p):tools[p.id+1](b)
def mm(b,m,x,y,z,r,h,n=18):
    disc(b,m,x,y,z,r,h,n,min(.003,.23*h))
def wheel(b,c,x,y,z,r,h,n=18):
    with b.at(x,y,z,rx=pi/2):mm(b,c,0,0,-h*.5,r,h,n)
def hoop(b,c,x,y,z,r,w,n=24):
    with b.at(x,y,z,rx=pi/2):b.band(c,0,0,0,r,w,n,7)
def rivet(b,x,y,z,r=.007,m='Brass'):
    b.oval(m,x,y,z,r,.006,r,9,5)
def package(b,m,x,y,z,w,d,h,bow='Tusk'):
    plank(b,m,x,y,z+h*.5,w,d,h)
    for f in (-1,1):
        plank(b,bow,x+f*w*.5,y,z+h*.5,.005,.018,h,.001)
        plank(b,bow,x,y+f*d*.5,z+h*.5,.018,.005,h,.001)
    plank(b,bow,x,y,z+h,w,.018,.004,.001)
    plank(b,bow,x,y,z+h,.018,d,.006,.001)
    for s in [-1,1]:
        b.pipe(bow,[(x,y,z+h+.004),(x+s*.023,y-.012,z+h+.013),(x+s*.032,y,z+h+.021),
          (x+s*.019,y+.009,z+h+.014),(x,y,z+h+.004)],.004,7)
    b.oval(bow,x,y,z+h+.006,.01,.011,.01,9,5)
def jar(b,material,x,y,z,r=.053,h=.131,cap='Brass',label='Ivory'):
    b.turn(material,x,y,[(z,r*.86),(z+.007,r),(z+h*.68,r),(z+h*.79,r*.93),(z+h*.86,r*.707),(z+h*.91,r*.7)],16,True)
    mm(b,cap,x,y,z+h*.87,r*.803,h*.127)
    if label:
        mm(b,label,x,y,z+h*.204,r*1.012,h*.362,20)
        rivet(b,x,y-r,z+h*.389,.008,cap)
def leaves(b,start,tips,rad=.016):
    for i,t in enumerate(tips):
        b.rod('Stem',start,t,.0028,6)
        blade(b,('Leaf','Laurel','Vine')[i%3],start,t,rad,i*1.764)
def strips(b,material,x,y,z,length,n):
    for i in range(n):plank(b,material,x,y,z-.012*i,length-(i%2)*.014,.0045,.0035,.0005)
def fastening(b,x,y,z):
    plank(b,'Leather',x,y,z,.036,.013,.066)
    plank(b,'Brass',x,y-.005,z+.005,.028,.008,.021)
    rivet(b,x,y-.009,z+.005,.005,'Walnut')
def card(b,c,x,y,z,w,d,h,tab=None):
    plank(b,c,x,y,z+h*.5,w,d,h,.006)
    plank(b,'Ivory',x,y-d*.5,z+h*.5,w*.68,.004,h*.64,.001)
    if tab:plank(b,tab,x,y-d*.5-.002,z+h*.5,w*.33,.003,h*.26,.001)
@gear(3)
def bandages(b):
    mounting(b,.367,.208,'Pewter','Mist')
    for x in (-.117,-.034):
        with b.at(x,-.017,.0639,rx=pi/2):
            mm(b,'Ivory',0,0,-.062,.043,.126,20)
            mm(b,'Canvas',0,0,.062,.026,.005)
            mm(b,'WalnutShade',0,0,.064,.015,.005)
            for z in (-.041,.021):mm(b,'Twill',0,0,z,.044,.015)
    for i,c in enumerate(('Teal','Lido','Mint')):
        if i==2:break
        jar(b,c,.061+.067*i,.005,.021,.036,.116-.024*i,'Oatmilk')
@gear(4)
def dentist(b):
    grip(b,'Pewter',-.119,.164)
    for i in range(5):b.band('Iron',0,0,.078+.012*i,.011,.0023,12,5)
    b.pipe('Pewter',[(0,0,.156),(0,0,.204),(.015,0,.235),(.04,0,.249)],.007,10)
    with b.at(.078,0,.279,rx=-.15,ry=.26):
        wheel(b,'Tin',0,0,0,.056,.011,24)
        wheel(b,'Haze',0,-.006,0,.051,.005,24)
        hoop(b,'Steel',0,-.005,0,.055,.004,26)
        b.rod('Ivory',(-.037,-.008,.008),(-.009,-.008,.032),.0034,8)
@gear(5)
def lenses(b):
    pad(b,'Damson',0,0,.015,.213,.153,.03,.018,.008)
    plank(b,'Tusk',0,0,.031,.195,.141,.009)
    for j,c in enumerate(('SeaGlass','Clear')):
        for i in range(3):
            x=(i-1)*.062;y=-.031+j*.061
            mm(b,c,x,y,.035,.025,.008)
            b.band('Brass' if j==0 else 'Cypress',x,y,.042,.025,.0036,16)
    with b.at(0,.063,.029,rx=-.23):
        plank(b,'Damson',0,0,.067,.208,.017,.14)
        plank(b,'Fig',0,-.009,.069,.18,.009,.109)
        for s in (-1,1):hoop(b,'SoftGold',s*.039,-.018,.077,.032,.004,16)
        b.rod('Gold',(-.011,-.017,.082),(.011,-.017,.082),.004)
@gear(7)
def mat(b):
    pad(b,'Pool',0,0,.012,.385,.171,.026,.016,.006)
    with b.at(z=.035):rolled(b)
def rolled(b):
    with b.at(0,.016,.067,ry=pi/2):
        # True elliptical roll above the supporting mat. The strap flattens beneath it.
        b.loft('Lido',[[(.080*u,.084*v,z) for u,v in ring(28)] for z in [-.213,.213]],True)
        for z in [-.214,.214]:
            for r in [.02,.041,.061,.079]:b.band('Foam',0,0,z,r,.0036,20,5)
        for z in [-.068,.068]:mm(b,'Inkwood',0,0,z-.012,.087,.024,24)
    b.pipe('Inkwood',[(-.077,.023,.157),(-.062,.023,.181),(0,.023,.188),(.061,.023,.181),(.077,.023,.157)],.009,8)
@gear(8)
def swaddle(b):
    for i,c in enumerate(('Teal','PaleWillow','Ivory')):
        pad(b,c,0,0,.021+.039*i,.233-i*.011,.172,.043,.038,.018)
        b.pipe('Lichen',[(v,-.085,.019+.039*i) for v in (-.071,0,.071)],.0038)
    for x in (-.083,.083):
        plank(b,'ApronString',x,0,.12,.013,.142,.007)
        plank(b,'ApronString',x,-.08,.071,.013,.012,.089)
    with b.at(.0,-.005,.122,rx=.043):blossom(b,0,0,0,.032,'Petra')
@gear(9)
def mortar(b):
    b.turn('Ivory',0,0,[(0,.069),(.012,.076),(.038,.063),(.064,.105),(.118,.116),(.128,.121),(.128,.105),(.069,.098),(.047,.06)],23,True)
    b.band('Teal',0,0,.107,.115,.005,26)
    b.rod('Twill',(-.034,-.005,.055),(.124,0,.23),.025,12)
    b.oval('Twill',-.034,-.005,.071,.039,.035,.037,13,7)
    b.oval('Ivory',.124,0,.23,.026,.026,.027)
    for i in range(5):b.oval('Leaf',-.032+.015*i,-.034,.081,.025,.027,.027)
@gear(10)
def carrier(b):
    handle(b,'Inkwood',.103,-.119)
    pad(b,'OldPine',0,0,-.254,.367,.24,.278,.044,.022)
    pad(b,'Mist',0,0,-.171,.372,.244,.141,.044,.021)
    rim='Tusk'
    outline(b,rim,0,0,-.226,.378,.25,.036,.008)
    b.box('Inkwood',0,-.119,-.262,.211,.016,.198,-.006)
    for i in range(-3,4):b.rod(rim,(i*.029,-.129,-.354),(i*.029,-.129,-.171),.005,7)
    for z in (-.334,-.204):b.rod(rim,(-.1,-.131,z),(.1,-.131,z),.006)
    for x in (-.137,.137):fastening(b,x,-.12,-.235)
@gear(12)
def coffee(b):
    b.turn('Porcelain',0,0,[(0,.077),(.006,.093),(.014,.112),(.02,.112),(.021,.097),(.014,.059)],23,True)
    b.turn('Teal',0,0,[(.013,.042),(.022,.052),(.068,.074),(.089,.074),(.097,.077),(.097,.069),(.079,.069),(.042,.058)],23,True)
    mm(b,'Coffee',0,0,.079,.0695,.011,24)
    b.oval('Oatmilk',0,0,.09,.041,.032,.002,16)
    for s in (-1,1):b.oval('Ivory',.019*s,.006,.091,.022,.027,.002,11)
    with b.at(.074,0,.061,rx=pi/2):b.band('Teal',0,0,0,.029,.008,20)
@gear(13)
def ladle(b):
    grip(b,'WoodWax',-.184,.205)
    b.band('Gold',0,0,-.158,.011,.0024,13)
    b.oval('Cherrywood',0,0,.246,.047,.019,.079,17,9)
    b.oval('Teak',0,-.013,.253,.034,.009,.057,17,9)
@gear(14)
def cake(b):
    mm(b,'Ivory',0,0,0,.117,.014,28)
    for z,c in ((.012,'Flour'),(.043,'Jam'),(.051,'Flour'),(.081,'Ivory')):
        mm(b,c,0,0,z,.096,.034 if c=='Flour' else .016)
    for x,y in ring(8):b.oval('PureWhite',.074*x,.074*y,.102,.021,.021,.018,11,6)
    for j in [-1,1]:
        b.oval('Cherry',.023*j,0,.117,.023,.023,.022,11)
        b.pipe('Vine',[(.023*j,0,.12),(.019*j,0,.149),(.006*j,0,.166)],.003)
@gear(15)
def market(b):
    handle(b,'Leather',.139,-.161)
    b.turn('Straw',0,0,[(-.342,.11),(-.32,.132),(-.162,.163),(-.153,.161)],20)
    for j in range(7):b.band('WoodWax',0,0,-.311+j*.024,.134+.0048*j,.0046,20)
    for i,(x,y) in enumerate(ring(7)):b.oval(('TomatoRed','Carrot','Honey','Leaf')[i%4],.104*x,.101*y,-.147,.046,.043,.048,11,6)
    b.oval('Leaf',0,0,-.16,.076,.071,.052,11,6)
@gear(16)
def cheese(b):
    mounting(b,.401,.209,'Ash','Leather')
    mm(b,'Straw',-.079,0,.02,.097,.118,21)
    for z in (.039,.117):b.band('Honey',-.079,0,z,.097,.005,23)
    mm(b,'Oatmilk',-.079,0,.137,.077,.005)
    b.slab('CornSilk',[(.032,.061),(.183,-.061),(.181,.067)],.022,.121)
    for j in range(4):b.oval('Honey',.108+.022*(j%3),.032-.017*(j//2),.12,.009,.011,.002)
@gear(17)
def cloche(b):
    b.turn('Tin',0,0,[(0,.084),(.01,.132),(.021,.137),(.023,.129)],26,True)
    b.turn('Pewter',0,0,[(.022,.118),(.032,.122),(.054,.115),(.095,.094),(.12,.061),(.127,.021)],25,True)
    b.band('Brass',0,0,.033,.121,.005,26)
    mm(b,'Brass',0,0,.123,.013,.026)
    b.oval('Brass',0,0,.147,.024,.024,.016)
@gear(18)
def tea(b):
    mm(b,'Brass',0,0,0,.086,.011,24)
    b.turn('Cypress',0,0,[(.007,.074),(.017,.063),(.154,.063),(.161,.05)],18)
    for z in (.015,.128,.149):b.band('Gold',0,0,z,.063,.0035,18)
    mm(b,'Brass',0,0,.16,.054,.02)
    wheel(b,'Ivory',0,-.063,.071,.034,.006)
    b.oval('Vine',0,-.068,.071,.012,.003,.02,10)
@gear(19)
def honey(b):
    handle(b,'Tin',.137,-.171)
    b.turn('Honey',0,0,[(-.386,.11),(-.373,.124),(-.171,.144),(-.16,.146)],18)
    for z,r in [(-.377,.121),(-.168,.145)]:b.band('Pewter',0,0,z,r,.008,20)
    mm(b,'Tusk',0,0,-.162,.141,.014,20)
    wheel(b,'Ivory',0,-.131,-.268,.071,.014)
    for s in (-1,1):b.oval('Pond',.021*s,-.143,-.248,.02,.006,.023)
    b.oval('Walnut',0,-.146,-.274,.036,.007,.023)
    for x in (-.01,.011):b.oval('Gold',x,-.151,-.274,.006,.004,.022)
@gear(20)
def sweets(b):
    mounting(b,.381,.206,'Fig','Brass',.042)
    for x in (-.141,-.071,0,.071,.141):
        for i in range(3):
            y=(i-1)*.061
            b.oval('Twill',x,y,.041,.032,.03,.015,10,5)
            b.oval(('Chocolate','Toffee','WalnutShade')[i],x,y,.058,.026,.024,.022,10,6)
            b.oval('Flour' if i!=1 else 'Cherry',x,y,.079,.009,.008,.005,8,4)


# Garden stalls and park trades
@gear(22)
def trowel(b):
    grip(b,'Cherrywood',-.123,.111)
    mm(b,'Brass',0,0,.087,.014,.03)
    mm(b,'Steel',0,0,.11,.008,.051)
    b.profile('Pewter',[(-.018,.151),(-.041,.169),(-.043,.251),(-.022,.285),(0,.3),(.022,.285),(.043,.251),(.041,.169),(.018,.151)],-.004,.004)
    for s in (-1,1):
        b.pipe('Tin',[(0,0,.153),(.033*s,-.006,.178),(.038*s,-.006,.246),(.023*s,-.004,.278),(0,0,.298)],.005)
    b.rod('Steel',(0,-.004,.146),(0,-.006,.231),.0058)
def crate(b,w=.413,d=.214,h=.123):
    mounting(b,w,d,'Birch','Cherrywood',.019)
    for s in [-1,1]:
        for j in [-1,1]:plank(b,'Cut',s*(w/2-.019),j*(d/2-.019),h*.54,.026,.026,h)
        for z in [.29*h,.58*h,.89*h]:
            plank(b,'Ash',0,s*(d/2-.008),z,w,.014,h*.245)
            plank(b,'Grain',s*(w/2-.008),0,z,.014,d,h*.245)
            for x in (-1,1):rivet(b,x*(w/2-.019),s*d/2,z,.0045,'Iron')
@gear(23)
def orchard(b):
    crate(b)
    for row in [0,1]:
        for j in range(4):
            x=(j-1.5)*.089;y=(row-.5)*.085
            c=['Apple','AppleShade','PearSun','TomatoRed'][(j+row*2)%4]
            z=.070+.002*sin(j+row)
            b.oval(c,x,y,z,.048,.049,.053,12,7)
            b.rod('Stem',(x,y,z+.04),(x+.011,y,z+.073),.003)
            if (j+row)%2:blade(b,'Vine',(x+.009,y,z+.063),(x-.029,y-.018,z+.071),.009,.3)
@gear(24)
def specimen(b):
    pad(b,'ClayRim',0,0,.008,.181,.166,.017,.043,.006)
    b.turn('Clay',0,0,[(.013,.048),(.095,.073),(.104,.075)],16,True)
    mm(b,'ClayRim',0,0,.085,.079,.022)
    mm(b,'Soil',0,0,.105,.069,.009)
    for i,(x,y) in enumerate(ring(5)):
        with b.at(0,0,.108,az=i*TAU/5):
            pts=[(0,0,0),(.046,0,.087),(.091,0,.132),(.126,0,.138),(.144,0,.13)]
            b.pipe('Basil',pts,.003,7)
            for j in range(1,7):
                a=j*.55
                u,v=Vector(pts[int(a)]),Vector(pts[int(a)+1])
                t=u.lerp(v,a%1)
                for s in (-1,1):
                    blade(b,['Thyme','Leaf','Vine'][i%3],t,t+Vector((.028,s*(.043-.003*j),.019-.002*j)),.009,i*.6)
    leaves(b,(0,0,.11),[(.016,.01,.284),(-.022,0,.301)],.018)
@gear(25)
def churn(b):
    handle(b,'Leather',.116,-.217)
    b.turn('Tin',0,0,[(-.501,.105),(-.493,.119),(-.234,.119),(-.213,.105),(-.189,.073),(-.157,.073)],22,True)
    for z,r in [(-.482,.119),(-.251,.119),(-.166,.076)]:b.band('Pewter',0,0,z,r,.009,22)
    mm(b,'IrisBlue',0,0,-.16,.088,.021)
    plank(b,'Pewter',0,0,-.133,.074,.027,.022)
    wheel(b,'Ivory',0,-.119,-.328,.055,.011)
    for x in (-.027,.027):b.oval('Delft',x,-.126,-.329,.015,.006,.024)
@gear(26)
def seedbox(b):
    pad(b,'Laurel',0,0,.039,.208,.157,.078,.014,.005)
    outline(b,'Gold',0,0,.078,.207,.156,.014,.0055)
    for j in range(3):
        for s in (-1,1):
            x=.047*s;y=.045*(j-1);z=.171+.021*j
            c=['Tusk','Peach','Moss','CherryPetal','Lake','Wax'][(j*2+(s>0))%5]
            card(b,c,x,y,.062,.089,.021,z-.062,'Laurel')
            b.oval('Apple' if s<0 else 'Honey',x,y-.015,.121,.021,.005,.021)
            strips(b,'Bottle',x,y-.011,z-.023,.042,1)
@gear(27)
def rake(b):
    grip(b,'Birch',-.657,.552)
    mm(b,'Petrol',0,0,.509,.017,.053)
    for j in range(-7,8):
        x=j*.021
        b.pipe('Laurel',[(0,0,.554),(x*.58,0,.642),(x,0,.747),(x,-.032,.777)],.0044,7)
    plank(b,'Petrol',0,0,.662,.215,.015,.015)
    for z in (-.632,-.614):b.band('Walnut',0,0,z,.0115,.002,12)
@gear(28)
def seedlings(b):
    mounting(b,.416,.207,'Laurel','Mint',.035)
    for j in range(4):
        for k in range(2):
            x=(j-1.5)*.097;y=(k-.5)*.093
            b.turn('ClayRim',x,y,[(.033,.031),(.091,.045),(.098,.044)],12)
            mm(b,'Soil',x,y,.097,.039,.007,11)
            if j==3 and not k:continue
            h=.176+.017*cos(j+k)
            b.rod('Leaf',(x,y,.1),(x,y,h),.003,6)
            leaves(b,(x,y,.142),[(x-.045,y-.013,h),(x+.033,y-.02,h+.01),(x+.002,y+.031,h+.037)],.015)
    plank(b,'Birch',.14,-.046,.126,.007,.006,.091)
    plank(b,'Ivory',.14,-.046,.172,.068,.008,.036)
    strips(b,'Terra',.14,-.051,.17,.041,1)
@gear(29)
def binoculars(b):
    pad(b,'Leather',0,0,.011,.206,.193,.023,.031,.006)
    for x in (-.05,.05):
        with b.at(x,-.085,.072,rx=-pi/2):
            b.turn('Iron',0,0,[(-.022,.051),(.037,.051),(.088,.036),(.141,.035),(.163,.026)],18,True)
            for z,r in [(-.025,.049),(.009,.051),(.132,.035)]:b.band('Brass',0,0,z,r,.0041,18)
            mm(b,'Lake',0,0,-.035,.044,.018)
            mm(b,'ShadowBlue',0,0,.161,.028,.026)
    wheel(b,'Black',0,0,.073,.025,.118)
    wheel(b,'Pewter',0,-.049,.073,.024,.035)
@gear(30)
def trug(b):
    handle(b,'Birch',.162,-.211)
    body(b,'Straw',[(-.329,.148,.086,0),(-.318,.169,.096,0),(-.213,.189,.119,0),(-.204,.183,.119,0)],24)
    for i in range(6):
        t=i/5
        closed(b,'Grain',[(x*(.167+.02*t),y*(.095+.024*t),-.318+.107*t)for x,y in ring(24)],.005,7)
    for i in range(2):
        for j in range(4):
            x=(j-1.5)*.079;y=(i-.5)*.087
            h=-.142+.019*sin(j+i)
            b.rod('Ivory',(x,y,-.221),(x,y,h),.023,10)
            b.oval(('Toffee','Walnut','Clay')[(i+j)%3],x,y,h,.048,.046,.032,13,7)
# Workshop trades
@gear(31)
def plane(b):
    pad(b,'Steel',0,0,.009,.286,.144,.018,.022,.004)
    pad(b,'Cherrywood',0,0,.031,.279,.106,.035,.021,.007)
    with b.at(-.013,0,.057,ry=-.613):
        plank(b,'Tin',0,0,.009,.027,.073,.111)
        plank(b,'Iron',-.011,0,.018,.019,.083,.045)
        mm(b,'Brass',0,0,.061,.014,.01,14)
    b.pipe('Walnut',[(.085,0,.039),(.111,0,.079),(.102,0,.118),(.076,0,.129),(.055,0,.096),(.055,0,.041)],.015,10)
    b.turn('WoodWax',-.104,0,[(.043,.026),(.067,.022),(.087,.027),(.098,.017)],13,True)
    for x in [-.1,.052]:rivet(b,x,-.052,.034)
@gear(32)
def hod(b):
    mounting(b,.437,.212,'Birch','Grain',.028)
    for s in [-1,1]:plank(b,'Oiled',0,s*.096,.068,.432,.018,.092)
    plank(b,'Cut',-.21,0,.095,.016,.194,.139)
    for i in range(4):
        x=(i-1.5)*.098
        z=.08
        plank(b,['Clay','Terra','ClayRim','Poppy'][i],x,0,z,.092,.162,.105,.006)
        for y in (-.047,0,.047):mm(b,'Crust',x,y,.132,.016,.003,9)
@gear(33)
def tester(b):
    grip(b,'Raincoat',-.137,.145)
    b.turn('Iron',0,0,[(.081,.013),(.098,.021),(.215,.021),(.234,.014)],14,True)
    plank(b,'Gold',0,-.012,.171,.046,.024,.088)
    plank(b,'Petrol',0,-.024,.178,.037,.007,.05)
    wheel(b,'Apple',0,-.026,.142,.01,.006)
    for j in range(3):plank(b,'Ivory',-.009+.009*j,-.028,.173,.004,.003,.012+.009*j)
    mm(b,'Pewter',0,0,.228,.006,.047,11)
    b.band('Ink',0,0,-.111,.0114,.003,12)
@gear(34)
def wrench(b):
    grip(b,'Clay',-.148,.14)
    mm(b,'Iron',0,0,.113,.016,.045,15)
    plank(b,'Poppy',0,0,.149,.058,.032,.057)
    plank(b,'Tin',-.026,0,.194,.018,.031,.082)
    for z in (.144,.218):plank(b,'Steel',.008,0,z,.084,.043,.027)
    for j in range(5):
        for z in (.161,.201):plank(b,'Pewter',.001+j*.01,0,z,.005,.041,.011,.001)
    mm(b,'Pewter',0,0,.104,.023,.031)
    for z in (.109,.118,.127):b.band('Iron',0,0,z,.023,.0026,14)
    rivet(b,0,-.022,.143,.008)
    hoop(b,'Clay',0,0,-.159,.016,.006,15)
@gear(35)
def paint(b):
    handle(b,'Tin',.119,-.193)
    b.turn('Cypress',0,0,[(-.369,.115),(-.361,.121),(-.144,.121),(-.135,.118)],24)
    for z in (-.359,-.139):b.band('Pewter',0,0,z,.121,.0064,24)
    mm(b,'Peach',0,0,-.136,.114,.007,22)
    wheel(b,'Tusk',0,-.119,-.264,.061,.014)
    for x,z in [(-.044,-.067),(-.025,-.036),(.066,-.05)]:
        y=-sqrt(.121**2-x*x)
        b.pipe('Peach',[(x,y*.82,-.132),(x,y,-.135),(x,y,-.15),(x,y,-.135+z)],.009)
    with b.at(0,.038,-.132,az=.23,ry=.65):
        mm(b,'WoodWax',0,0,-.046,.011,.174,10)
        b.band('Steel',0,0,.113,.011,.003)
@gear(36)
def suction(b):
    handle(b,'Raincoat',.106,-.12)
    plank(b,'Gold',0,0,-.13,.292,.056,.04)
    for x in (-.112,.112):
        b.turn('Iron',x,0,[(-.199,.086),(-.182,.09),(-.152,.043),(-.141,.035)],20,True)
        b.band('Black',x,0,-.197,.086,.005,20)
        with b.at(x,-.015,-.129,rx=.62):plank(b,'Petrol',0,-.036,0,.022,.116,.019)
        rivet(b,x,-.031,-.121)
@gear(37)
def spokes(b):
    # Shallow truing cradle supports a wheel while leaving both hands under its base.
    mounting(b,.401,.162,'Iron','Tin',.023)
    for x in [-.091,.091]:
        b.rod('Delft',(x,.035,.016),(0,-.046,.116),.013,10)
    b.rod('Brass',(0,-.004,.019),(0,-.064,.16),.016,12)
    with b.at(0,-.064,.16,rx=-1.192):
        hoop(b,'Iron',0,0,0,.269,.024,44)
        hoop(b,'Pewter',0,0,0,.246,.009,44)
        for i,(x,z)in enumerate(ring(20)):
            b.rod('Tin',(0,.031*(-1)**i,0),(.246*x,0,.246*z),.0022,6)
        wheel(b,'Pewter',0,0,0,.033,.093,15)
        wheel(b,'Brass',0,0,0,.014,.119,11)
@gear(38)
def pole(b):
    grip(b,'Tusk',-.951,.776)
    for j in range(-5,5):
        z=j*.182
        if z<-.089 or z>.065:mm(b,'Poppy',0,0,z,.013,.081,12)
    mm(b,'Black',0,0,-.983,.013,.042,12)
    plank(b,'Raincoat',0,0,.782,.096,.033,.11)
    wheel(b,'Pewter',0,-.019,.783,.039,.016,12)
    wheel(b,'Cypress',0,-.026,.783,.026,.007,10)
    for y in (-.031,.031):plank(b,'Ink',y,-.019,.828,.023,.011,.012)
@gear(39)
def keys(b):
    pad(b,'Walnut',0,0,.012,.225,.16,.024,.018,.005)
    plank(b,'Teak',0,.032,.118,.214,.036,.203)
    plank(b,'Ash',0,.032,.225,.231,.052,.018)
    for j in range(3):
        x=.063*(j-1)
        wheel(b,'Iron',x,0,.179,.007,.049,9)
        c=('Brass','Tin','Gold')[j]
        hoop(b,c,x,-.01,.165,.021,.006,17)
        plank(b,c,x,-.01,.102,.012,.014,.088)
        for k in range(2):plank(b,c,x+.008,-.01,.062+k*.018,.028-k*.007,.014,.011)
@gear(40)
def lantern(b):
    handle(b,'Iron',.112,-.176)
    pad(b,'Raincoat',0,0,-.23,.267,.146,.147,.031,.011)
    wheel(b,'Iron',0,-.034,-.174,.104,.057,23)
    wheel(b,'Gold',0,-.072,-.174,.092,.039,24)
    wheel(b,'Peach',0,-.09,-.174,.066,.023,24)
    for r in (.038,.055):hoop(b,'Warming',0,-.102,-.174,r,.003)
    for x in (-.106,.106):
        rivet(b,x,-.073,-.265,.009,'Iron')
        plank(b,'Ink',x,0,-.306,.046,.121,.019)


# Arts and the performing professions
@gear(41)
def longbrush(b):
    grip(b,'Cherrywood',-.212,.178)
    mm(b,'Brass',0,0,.127,.015,.059,14)
    for z in (.136,.146):b.band('Tin',0,0,z,.015,.0021,15)
    b.turn('Tusk',0,0,[(.18,.012),(.199,.02),(.235,.017),(.247,.012)],14,True)
    b.turn('Petrol',0,0,[(.223,.019),(.242,.018),(.257,.011),(.269,.003)],14,True)
@gear(42)
def fiddle(b):
    handle(b,'Walnut',.104,-.137)
    def shape(w):
        b.profile('WalnutShade',[(-.322,-.21),(-.289,-.154),(-.127,-.128),(.008,-.126),
           (.196,-.155),(.33,-.188),(.358,-.224),(.349,-.276),(.316,-.297),
           (.185,-.302),(.002,-.335),(-.211,-.35),(-.282,-.334),(-.323,-.288)],-w,w)
    shape(.077)
    seam=[(-.317,-.21),(-.286,-.161),(-.127,-.137),(.008,-.135),(.19,-.162),(.324,-.194),
        (.35,-.225),(.341,-.271),(.314,-.289),(.179,-.293),(.002,-.326),(-.209,-.342),(-.278,-.325),(-.314,-.284)]
    for y in (-.078,.078):
        closed(b,'Leather',[(x,y,z)for x,z in seam],.006,7)
    for x in (-.201,.152):fastening(b,x,-.077,-.184)
    plank(b,'Tusk',-.131,-.079,-.253,.093,.008,.054)
    strips(b,'WalnutShade',-.13,-.084,-.245,.052,2)
@gear(43)
def camera_box(b):
    pad(b,'WalnutShade',0,0,.101,.168,.152,.203,.014,.009)
    for z in (.014,.19):pad(b,'Pewter',0,0,z,.173,.154,.016,.012,.004)
    for i in [0,1]:
        z=.061+.082*i
        wheel(b,'Black',0,-.083,z,.044,.044,23)
        hoop(b,'Pewter',0,-.105,z,.037,.005)
        wheel(b,'Lake',0,-.105,z,.027,.007)
        rivet(b,-.011,-.111,z+.009,.005,'Dove')
    for s in (-1,1):
        with b.at(s*.087,.009,.138,ry=pi/2):mm(b,'Tin',0,0,-.014,.023,.029,13)
    plank(b,'Black',0,0,.208,.138,.132,.024)
    plank(b,'Brass',.061,-.078,.159,.018,.012,.027)
@gear(44)
def pottery(b):
    b.turn('ApronClay',0,0,[(0,.067),(.015,.084),(.074,.107),(.133,.101),(.173,.081),(.208,.059),(.216,.061)],25,True)
    for z,r in [(.021,.086),(.149,.093),(.157,.089),(.21,.058)]:b.band('Tusk',0,0,z,r,.005,25)
    for x,y in ring(16):
        b.oval('ClayRim',x*.104,y*.104,.091,.011,.011,.045,9,6)
    b.band('Cherrywood',0,0,.218,.057,.008,24)
    mm(b,'Chocolate',0,0,.215,.054,.003)
    for s in (-1,1):b.pipe('ApronClay',[(s*.066,0,.19),(s*.124,0,.187),(s*.142,0,.124),(s*.104,0,.071)],.011,9)
@gear(45)
def slippers(b):
    mounting(b,.379,.236,'Cameo','Ivory',.021)
    for s in (-1,1):
        with b.at(s*.078,0,.045,az=-s*.26):
            b.oval('BrickBlush',0,0,0,.057,.112,.033,21,10)
            b.oval('ShellPink',0,-.058,.011,.049,.059,.029,17,8)
            b.oval('Terra',0,.035,.021,.036,.066,.009,15,7)
            for i in [1,-1]:
                b.pipe('Tusk',[(.049*i,.011,.007),(.027*i,.024,.034),(-.033*i,.043,.033),(-.048*i,.045,.009)],.0057,7)
                closed(b,'Ivory',[(0,-.033,.032),(.026*i,-.032,.052),(.032*i,-.048,.056),(.016*i,-.049,.046)],.003)
def folio(b,x,y,z,w,d,h,c,strap=False):
    pad(b,c,x,y,z+.005,w,d,.01,.009,.003)
    pad(b,'PaperLeaf',x-.002,y,z+h*.5,w-.012,d-.014,h-.013,.006,.004)
    pad(b,c,x,y,z+h-.005,w,d,.01,.009,.003)
    plank(b,c,x-w/2+.006,y,z+h/2,.013,d,h,.004)
    if strap:
        plank(b,'Leather',x+w*.26,y,z+h,.016,d,.006)
        plank(b,'Leather',x+w*.26,y-d*.5,z+h*.5,.016,.011,h)
    plank(b,'Gold',x-.014,y,z+h,.077,.054,.004)
@gear(46)
def prompt(b):
    folio(b,0,0,0,.192,.234,.065,'Fig',True)
    for i,col in enumerate(['Gold','Poppy','Petrol']):
        plank(b,col,.093,-.052+.039*i,.027+.007*i,.032,.024,.004)
    plank(b,'Fig',-.015,0,.067,.059,.038,.003)
    for y in (-.016,0,.016):plank(b,'Ivory',-.014,y,.069,.035,.003,.003)
@gear(47)
def stage(b):
    handle(b,'Black',.164,-.225)
    with b.at(0,.004,-.222,rx=-.18):
        wheel(b,'Iron',0,0,0,.13,.207,20)
        wheel(b,'Gold',0,-.107,0,.115,.031,20)
        wheel(b,'Tusk',0,-.121,0,.101,.018,20)
        for y in (-.074,.058,.091):hoop(b,'Steel',0,y,0,.13,.008,21)
        for s in (-1,1):
            with b.at(.118*s,-.151,0,az=.265*s):plank(b,'Iron',0,0,0,.012,.123,.171)
        for s in (-1,1):
            with b.at(0,-.159,.121*s,rx=-s*.407):plank(b,'Steel',0,0,0,.193,.126,.011)
    for s in (-1,1):b.rod('Brass',(.122*s,0,-.225),(.182*s,0,-.225),.025,12)
@gear(48)
def puppet(b):
    grip(b,'Birch',-.153,.166)
    b.turn('Terra',0,0,[(.118,.071),(.14,.074),(.202,.045),(.213,.04)],16,True)
    b.oval('Ivory',0,0,.246,.075,.067,.072,18,9)
    for s in (-1,1):
        with b.at(s*.032,0,.337,ry=s*.18):
            b.oval('Ivory',0,0,0,.023,.017,.065,13,7)
            b.oval('ShellPink',0,-.013,.006,.012,.008,.044,11)
        b.oval('WalnutShade',.026*s,-.062,.252,.007,.007,.008)
        b.oval('Ivory',.059*s,-.017,.17,.021,.025,.029)
        b.oval('Petrol',.014*s,-.057,.199,.019,.014,.014)
    b.oval('Pink',0,-.067,.233,.011,.008,.009)
@gear(49)
def baton(b):
    grip(b,'Oiled',-.081,.087)
    b.oval('Walnut',0,0,-.085,.016,.016,.023)
    mm(b,'Brass',0,0,.076,.012,.023)
    b.turn('Ivory',0,0,[(.093,.006),(.101,.007),(.423,.003),(.426,.0015)],10,True)
@gear(50)
def vocal(b):
    grip(b,'Iron',-.112,.107)
    mm(b,'Black',0,0,-.14,.009,.039)
    mm(b,'Brass',0,0,.083,.016,.027)
    b.oval('Steel',0,0,.145,.044,.044,.052,18,12)
    for i in range(7):
        z=(i-3)*.012
        b.band('Brass' if i==3 else 'Pewter',0,0,.145+z,.0436*sqrt(1-(z/.052)**2),.0027 if i!=3 else .0047,18,6)
    for i in range(4):
        with b.at(z=.145,az=i*pi/4):
            closed(b,'Tin',[(x*.044,0,y*.052) for x,y in ring(18)],.0016,5)


# Learning, cultures and books
@gear(51)
def returns(b):
    mounting(b,.389,.216,'Leather','Brass')
    for k,c in enumerate(['Tweed','Cypress','Fig','Honey']):
        with b.at(z=.022+k*.047,az=.041*(-1)**k,rx=0):
            folio(b,.006*k,0,0,.331-k*.022,.193-.009*k,.047,c)
            plank(b,c,.006*k,-.094+.0045*k,.022,.308-.022*k,.013,.046)
            for x in (-.107+.011*k,.116-.006*k):
                for i in range(2):plank(b,'Gold',x-.009*i,-.101+.0045*k,.021,.004,.004,.037)
            strips(b,'Ivory',.0,-.1+.0045*k,.029,.089-.009*k,2)
@gear(52)
def slate(b):
    pad(b,'Birch',0,0,.012,.274,.164,.024,.017,.006)
    with b.at(0,0,.024,rx=-.19):
        plank(b,'WoodWax',0,0,.092,.274,.021,.192)
        plank(b,'Bottle',0,-.012,.093,.251,.011,.164)
        letters(b,'ABC',0,-.018,.116,.067,'Ivory',.76,.055,.53)
        strips(b,'Tusk',0,-.018,.055,.169,1)
    b.rod('PureWhite',(-.059,-.057,.029),(.011,-.057,.029),.007,8)
    plank(b,'Clay',.079,-.052,.0325,.078,.033,.018)
@gear(53)
def indexcards(b):
    mounting(b,.409,.22,'WoodWax','Ash',.108)
    for s in (-1,1):
        for j in range(6):
            x=.094*s;y=.0295*(j-2.5)
            c=['Tusk','Pond','Flour','Straw','Twill','Ivory'][j]
            plank(b,c,x,y,.119,.167,.0295,.083+j*.009)
            plank(b,c,x+(j%3-1)*.05,y,.162+j*.0045,.051,.016,.028)
            strips(b,'WalnutShade',x+(j%3-1)*.05,y-.008,.17+j*.0045,.028,1)
        plank(b,'Brass',.094*s,-.11,.055,.094,.012,.053)
        plank(b,'Ivory',.094*s,-.118,.055,.071,.007,.033)
        strips(b,'WalnutShade',.094*s,-.122,.06,.045,2)
    plank(b,'Cherrywood',0,0,.096,.012,.21,.106)
@gear(54)
def pennant(b):
    grip(b,'Walnut',-.211,.524)
    b.oval('Gold',0,0,.527,.022,.022,.023)
    with b.at(az=pi):
        b.profile('Delft',[(0,.334),(.284,.417),(0,.499)],-.006,.006)
        b.rod('Tusk',(.01,-.006,.35),(.234,-.006,.416),.004,7)
        b.rod('Tusk',(.01,-.006,.484),(.234,-.006,.416),.004,7)
        wheel(b,'Gold',.067,-.006,.417,.036,.007)
        wheel(b,'Gold',.067,.006,.417,.036,.007)
    for z in (.35,.482):b.band('Brass',0,0,z,.013,.003,12)
@gear(55)
def globe(b):
    mm(b,'Oiled',0,0,0,.102,.023,23)
    mm(b,'Brass',0,0,.021,.039,.036,14)
    with b.at(z=.174,ry=-.272):
        hoop(b,'Brass',0,0,0,.128,.006,30)
        mm(b,'Oiled',0,0,-.138,.008,.277,11)
        b.oval('Delft',0,0,0,.109,.109,.109,28,17)
        for k in range(-2,3):
            z=k*.037
            b.band('Lido',0,0,z,sqrt(.109**2-z*z),.0015,28,5)
        for lon,lat,w,h in [(-.6,.51,.044,.037),(-.52,.19,.023,.045),(-.31,-.23,.025,.068),
           (.51,.53,.065,.029),(.36,.06,.041,.055),(1.15,.13,.023,.036),(1.22,-.67,.029,.025),
           (2.17,.44,.061,.036),(2.96,-.24,.034,.068),(-1.28,.81,.026,.018),(-2.5,.02,.024,.046)]:
            with b.at(az=lon):
                with b.at(rx=-lat):
                    b.oval('Straw',0,-.101,0,w,.014,h,14,7)
@gear(56)
def feather(b):
    grip(b,'Oiled',-.209,.114)
    mm(b,'Brass',0,0,.092,.025,.039,16)
    for j in range(-5,6):
        t=j/5
        with b.at(x=t*.014,z=.124,ry=t*.54):
            b.oval('Ivory' if (j%2) else 'Flour',0,0,.087,.017,.022,.106-.021*t*t,11,7)
@gear(57)
def bell(b):
    grip(b,'Walnut',-.132,.087)
    b.oval('Cherrywood',0,0,.088,.024,.024,.026)
    b.turn('Brass',0,0,[(-.232,.097),(-.223,.096),(-.19,.064),(-.137,.052),(-.116,.026),(-.11,.012)],24,True)
    for z,r in [(-.23,.096),(-.163,.056),(-.128,.044)]:b.band('Gold',0,0,z,r,.004,24)
    mm(b,'Bronze',0,0,-.237,.084,.007)
    b.oval('Iron',0,0,-.239,.025,.026,.028)
@gear(58)
def clothbook(b):
    folio(b,0,0,0,.228,.249,.078,'Maroon')
    for j in range(4):
        y=(j-1.5)*.054
        plank(b,'Gold',-.112,y,.039,.009,.008,.07)
        plank(b,'Gold',-.094,y,.076,.043,.008,.009)
    for s in [-1,1]:
        plank(b,'Gold',s*.079,0,.078,.004,.213,.003)
        plank(b,'Gold',0,s*.106,.078,.159,.004,.003)
    plank(b,'Fig',-.014,0,.08,.063,.043,.002)
    blossom(b,-.014,0,.081,.021,'Ivory')
    plank(b,'IrisBlue',.056,-.125,.039,.027,.079,.006)
@gear(59)
def alphabet(b):
    mounting(b,.387,.183,'Cypress','Tusk')
    for i in range(3):
        x=.117*(i-1);c=['Maroon','Delft','Gold'][i]
        plank(b,c,x,0,.078,.113,.113,.113,.01)
        plank(b,'Ash',x,-.056,.078,.087,.009,.087,.004)
        letters(b,'ABC'[i],x,-.061,.078,.069,c,.79,.072)
        for j in range(i+1):mm(b,'Ivory',x+(j-i*.5)*.027,0,.134,.01,.003,9)
@gear(60)
def receiver(b):
    pad(b,'IrisBlue',0,0,.063,.142,.169,.126,.036,.016)
    plank(b,'Iron',0,-.082,.065,.115,.015,.099)
    for j in range(6):
        plank(b,'Pewter',-.014,-.09,.041+j*.011,.059,.005,.004)
    wheel(b,'Raincoat',.032,-.092,.062,.014,.009)
    mm(b,'Steel',-.043,.022,.122,.008,.132,10)
    b.oval('Black',-.043,.022,.251,.011,.011,.013)
    mm(b,'Brass',.032,0,.121,.02,.024)
    b.pipe('Black',[(.043,.017,.135),(.11,.025,.164),(.121,-.019,.101),(.105,-.074,.048),(.069,-.07,.05)],.004)
    wheel(b,'Pewter',.063,-.067,.052,.021,.024)


# Services around town
@gear(61)
def letters_bundle(b):
    for j,c in enumerate(['Twill','PaperLeaf','Ivory','PaperLeaf','Ivory']):
        with b.at(x=.004*cos(j*1.52),z=j*.018,az=.039*sin(j)):
            plank(b,c,0,0,.009,.219,.148,.019,.004)
            if j==4:
                plank(b,'IrisBlue',.073,.044,.019,.036,.039,.003)
                plank(b,'Flour',.073,.044,.021,.024,.026,.002)
                for y in [-.019,-.032,-.045]:plank(b,'Steel',-.019,y,.019,.101,.003,.002)
    for x in (-.041,.041):
        closed(b,'Leather',[(x,-.071,.002),(x,-.075,.009),(x,-.075,.084),(x,-.068,.093),
            (x,.068,.093),(x,.075,.085),(x,.075,.009),(x,.071,.002)],.004,8)
    b.rod('Leather',(-.039,0,.091),(.039,0,.091),.004,7)
@gear(62)
def punch(b):
    grip(b,'Iron',-.104,.132)
    mm(b,'Gold',0,0,.081,.016,.036)
    plank(b,'Steel',0,0,.135,.027,.035,.087)
    with b.at(-.011,0,.138,ry=-.62):plank(b,'Tin',0,0,.018,.022,.033,.103)
    for z in (.158,.182):plank(b,'Iron',.017,0,z,.073,.041,.014)
    wheel(b,'Brass',-.008,0,.13,.016,.046)
    with b.at(.068,0,.17,az=.21):plank(b,'Tusk',0,0,0,.097,.05,.011)
    mm(b,'Brass',.041,0,.15,.009,.04,11)
@gear(63)
def crossing(b):
    grip(b,'Tusk',-.237,.613)
    wheel(b,'Ivory',0,0,.676,.15,.022,8)
    wheel(b,'Poppy',0,-.011,.676,.133,.008,8)
    letters(b,'STOP',0,-.015,.676,.064,'Ivory',.69,.066,.44)
    for z in (.131,.167,-.189):b.band('Poppy',0,0,z,.012,.005,14)
@gear(64)
def broom(b):
    grip(b,'Birch',-.722,.428)
    b.turn('Straw',0,0,[(-.912,.091),(-.889,.088),(-.706,.035),(-.674,.014)],19,False)
    for z,r in [(-.704,.034),(-.727,.041),(-.773,.055)]:b.band('Terra',0,0,z,r,.006,19)
    for j,(x,y) in enumerate(ring(19)):
        b.rod(['Ash','Honey','Grain'][j%3],(x*.033,y*.033,-.702),(x*.093,y*.093,-.926+.013*sin(j)),.007,6)
@gear(65)
def recycle(b):
    handle(b,'Petrol',.149,-.146)
    pad(b,'Cypress',0,0,-.251,.371,.21,.246,.022,.008)
    pad(b,'Bottle',0,0,-.133,.384,.225,.039,.024,.009)
    for x in (-.086,.086):
        plank(b,'Iron',x,0,-.111,.124,.027,.009)
        plank(b,'Ivory',x,-.104,-.241,.119,.009,.12)
        if x<0:
            plank(b,'Jade',x,-.108,-.252,.034,.008,.059)
            plank(b,'Jade',x,-.108,-.217,.016,.008,.031)
        else:
            for j in range(3):plank(b,'Jade',x,-.108,-.217-j*.021,.066,.008,.011)
@gear(66)
def coil(b):
    mounting(b,.395,.203,'Iron','Raincoat')
    for x in (-.093,.093):
        plank(b,'Leather',x,.026,.059,.032,.08,.083)
        b.rod('Iron',(x,.053,.025),(x,.015,.204),.013,10)
    with b.at(0,-.028,.158,rx=-.783):
        with b.at(z=-.211):
            for i in range(5):
                r=.056+i*.03
                hoop(b,'ClayRim',0,0,.211,r,.017,34)
            b.pipe('Poppy',[(.039,0,.216),(.023,-.026,.211),(.011,-.04,.144),(.079,-.062,.096),(.135,-.073,.092)],.016)
            b.rod('Brass',(.116,-.072,.092),(.176,-.072,.092),.025,14)
            for s in (-1,1):
                with b.at(0,0,.211,ry=.85*s):
                    plank(b,'Leather',0,-.018,.116,.026,.012,.156)
                    rivet(b,0,-.026,.128)
@gear(67)
def fares(b):
    pad(b,'Maroon',0,0,.083,.199,.147,.166,.023,.009)
    pad(b,'Iron',0,0,.171,.208,.154,.019,.021,.006)
    plank(b,'Brass',0,0,.181,.123,.04,.006)
    plank(b,'Black',0,0,.185,.106,.018,.005)
    plank(b,'Tusk',0,-.073,.11,.15,.01,.058)
    for i in range(4):
        x=(i-1.5)*.034
        plank(b,'Steel',x,-.079,.11,.025,.005,.044)
        strips(b,'Ivory',x,-.082,.112,.016,2)
    wheel(b,'Brass',0,-.074,.044,.015,.021,12)
    plank(b,'Iron',0,-.085,.043,.005,.004,.013)
@gear(68)
def parcels(b):
    mounting(b,.409,.231,'WoodWax','Tusk',.019)
    package(b,'Cut',-.088,0,.017,.2,.198,.157)
    with b.at(x=.099,az=-.074):package(b,'Straw',0,0,.017,.147,.17,.209,'Maroon')
    for x,z in [(-.046,.122),(.074,.16)]:
        plank(b,'PaperLeaf',x,-.1 if x<0 else -.086,z,.064,.007,.045)
        strips(b,'WalnutShade',x,-.105 if x<0 else -.09,z+.005,.046,2)
@gear(69)
def stamp(b):
    grip(b,'Walnut',-.115,.094)
    b.oval('Cherrywood',0,0,.098,.032,.032,.024)
    mm(b,'Gold',0,0,-.116,.018,.032)
    pad(b,'Oiled',0,0,-.126,.124,.083,.031,.016,.006)
    pad(b,'Maroon',0,0,-.145,.119,.078,.013,.016,.003)
    for s in [-1,1]:rivet(b,s*.04,-.041,-.125,.004)
@gear(70)
def hotel(b):
    mm(b,'WalnutShade',0,0,0,.096,.028,26)
    b.band('Brass',0,0,.021,.095,.005,24)
    b.turn('Brass',0,0,[(.024,.061),(.036,.081),(.048,.079),(.075,.069),(.094,.045),(.099,.02)],24,True)
    mm(b,'Iron',0,0,.092,.009,.028,11)
    mm(b,'Gold',0,0,.115,.021,.013,16)


# Waterfront and boatyard
@gear(71)
def clinker(b):
    mounting(b,.431,.174,'Cherrywood','Ash',.019)
    for x in (-.117,.117):
        plank(b,'Walnut',x,0,.043,.039,.14,.053)
    profile=[]
    for j in range(21):
        u=(j-10)/10;x=u*.251
        w=.094*(1-.868*u*u)
        h=.05+.047*u*u
        profile.append((x,w,h))
    def row(x,w,h):
        return [(x,a*w,h+c)for a,c in [(-.28,0),(-.57,.012),(-.9,.047),(-1,.083),(-.861,.086),
            (-.759,.053),(-.496,.023),(-.23,.014),(.23,.014),(.496,.023),(.759,.053),(.861,.086),(1,.083),(.9,.047),(.57,.012),(.28,0)]]
    b.loft('Petrol',[row(*item) for item in profile],True)
    for s in [-1,1]:
        for a,c,d,r in [(1,.083,'WoodWax',.006),(.931,.06,'Ivory',.004),(.736,.031,'Lake',.003)]:
            b.pipe(d,[(x,s*a*w,h+c) for x,w,h in profile],r,8)
        x,w,h=profile[0 if s==-1 else -1]
        plank(b,'Cherrywood',x,0,h+.044,.015,w*2,.101)
    for x,w,h in profile[5:16:5]:
        for s in (-1,1):plank(b,'Walnut',x,.772*s*w,h+.052,.04,w*.117,.022)
        plank(b,'Birch',x,0,h+.064,.036,w*1.7,.011)
@gear(72)
def flag(b):
    grip(b,'Cut',-.239,.516)
    b.oval('Gold',0,0,.516,.017,.017,.019)
    for j,c in enumerate(['Poppy','Tusk','Poppy']):
        z=.388+.065*(j-1)
        b.loft(c,[[(x,.017*sin(18*x)+y,z+a)for y,a in [(-.005,-.033),(.005,-.033),(.005,.033),(-.005,.033)]]
            for x in [.024*i for i in range(14)]],True)
    b.band('Brass',0,0,.285,.012,.004,13)
@gear(73)
def rope(b):
    mm(b,'Oiled',0,0,0,.115,.015,26)
    for j in range(4):
        for i in range(3):
            b.band('Loop' if (j+i)%3==0 else 'Straw',0,0,.023+.019*j,.054+.021*i,.011,26,8)
    for j in (-1,1):
        closed(b,'Leather',[(j*x,0,z)for x,z in [(.043,.028),(.056,.015),(.098,.016),(.107,.027),(.107,.084),(.096,.092),(.052,.092),(.042,.077)]],.0055,8)
    b.pipe('Loop',[(.093,0,.083),(.093,-.033,.101),(.052,-.054,.118),(.016,-.114,.071),(.016,-.113,.018)],.009,9)
@gear(74)
def catch(b):
    mounting(b,.426,.248,'Lake','Ivory',.039)
    for i in range(3):
        with b.at(0,.067*(i-1),.076,az=.038*(i-1)+(pi if i==1 else 0)):
            b.oval('Tin',-.035,0,0,.139,.037,.039,18,8)
            b.oval('Delft',-.035,0,.013,.136,.035,.029,18,8)
            b.slab('Lake',[(.071,-.011),(.166,-.051),(.141,0),(.166,.051),(.071,.011)],-.01,.011)
            for s in (-1,1):b.oval('Pewter',-.062,.036*s,.011,.031,.014,.006)
            b.oval('Ivory',-.119,0,.037,.011,.011,.007)
            b.oval('Inkwood',-.12,0,.043,.006,.006,.004)
@gear(75)
def storm(b):
    handle(b,'Iron',.112,-.196)
    b.turn('Maroon',0,0,[(-.449,.093),(-.436,.103),(-.396,.097),(-.376,.074)],21,True)
    b.turn('Warming',0,0,[(-.382,.055),(-.35,.071),(-.309,.078),(-.198,.054)],20,True)
    b.turn('Maroon',0,0,[(-.204,.088),(-.189,.089),(-.179,.058),(-.149,.04),(-.132,.041)],21,True)
    for z,r in [(-.436,.102),(-.376,.074),(-.201,.09),(-.132,.043)]:b.band('Brass',0,0,z,r,.0064,22)
    for s in (-1,1):
        b.pipe('Iron',[(s*.063,0,-.391),(s*.116,0,-.346),(s*.116,0,-.207),(s*.092,0,-.173),(s*.041,0,-.166)],.011,9)
        b.rod('Brass',(-s*.051,-.063,-.39),(s*.044,-.069,-.197),.005,7)
@gear(76)
def chart(b):
    grip(b,'Leather',-.125,.123)
    for s in (-1,1):
        with b.at(ry=pi if s==-1 else 0):
            b.turn('Bottle',0,0,[(.086,.015),(.108,.039),(.316,.039),(.323,.041)],16,True)
            for z in (.125,.302,.322):b.band('Brass',0,0,z,.039,.004,16)
            mm(b,'Tusk',0,0,.32,.033,.013)
            b.band('Ash',0,0,.333,.024,.0025,17)
    wheel(b,'Ivory',0,-.039,.231,.024,.008)
    b.pipe('Leather',[(0,.032,.262),(.019,.084,.178),(.036,.125,0),(.017,.089,-.151),(0,.033,-.26)],.006)
@gear(77)
def spool(b):
    for h in [0,.157]:
        mm(b,'Birch',0,0,h,.095,.021,21)
    mm(b,'Tusk',0,0,.017,.049,.171,18)
    mm(b,'Walnut',0,0,.187,.031,.003,15)
    for j in range(10):b.band('Ivory' if j%4!=2 else 'Tusk',0,0,.026+.014*j,.063,.017,19,6)
    mm(b,'Ivory',0,0,.021,.062,.142)
    b.pipe('Tusk',[(.064,0,.147),(.091,-.042,.13),(.069,-.091,.066),(.039,-.084,.021)],.005)
@gear(78)
def water(b):
    handle(b,'Birch',.147,-.2)
    with b.at(z=-.32):crate(b,.397,.177,.121)
    for i in range(4):
        x=(i-1.5)*.09
        jar(b,['Lake','Lido','Petrol','Pond'][i],x,0,-.305,.043,.163,'Tusk','Ivory')
        for k in range(i+1):plank(b,'Inkwood',x+(k-i/2)*.008,-.041,-.195,.003,.008,.016)
@gear(79)
def paddle(b):
    grip(b,'WoodWax',-.732,.613)
    b.rod('Cherrywood',(-.055,0,.614),(.055,0,.614),.02,12)
    b.band('Inkwood',0,0,.552,.011,.003,13)
    b.profile('Ash',[(-.012,-.456),(-.065,-.636),(-.081,-.891),(-.059,-.92),(.059,-.92),(.081,-.891),(.065,-.636),(.012,-.456)],-.012,.012)
    for z,c in [(-.821,'Poppy'),(-.777,'Delft')]:plank(b,c,0,0,z,.157,.025,.024)
    for y in [-.013,.013]:plank(b,'WoodWax',0,y,-.579,.018,.006,.24)
@gear(80)
def buoy(b):
    mm(b,'Walnut',0,0,0,.096,.013,23)
    b.oval('Terra',0,0,.119,.115,.115,.117,22,13)
    b.turn('Ivory',0,0,[(.094,.114),(.115,.117),(.147,.114)],22,True)
    mm(b,'Iron',0,0,.224,.038,.034,16)
    hoop(b,'Iron',0,0,.279,.032,.009,17)
    for z in (.071,.168):b.band('Honey',0,0,z,.104,.004,20)


# Small independent shops
@gear(81)
def dressform(b):
    mm(b,'Walnut',0,0,0,.083,.015)
    mm(b,'Brass',0,0,.01,.012,.186,12)
    body(b,'Oatmilk',[(.096,.073,.056),(.123,.081,.06),(.152,.072,.051),(.169,.058,.042),
            (.198,.061,.05),(.232,.08,.061),(.262,.087,.051),(.278,.046,.038),(.295,.031,.027)],20)
    mm(b,'Gold',0,0,.286,.032,.018)
    b.oval('Oiled',0,0,.314,.014,.015,.019)
    for z,x,y in [(.114,.08,.06),(.172,.059,.043),(.238,.082,.061)]:
        closed(b,'Maroon',[(a*x,c*y,z) for a,c in ring(20)],.0036,7)
    b.pipe('Cherrywood',[(0,y,z)for z,y in [(.1,-.055),(.123,-.06),(.169,-.042),(.232,-.061),(.262,-.051),(.292,-.027)]],.003)
@gear(82)
def shoeform(b):
    pad(b,'Cherrywood',0,0,.011,.261,.143,.022,.024,.007)
    b.oval('Black',0,0,.043,.127,.064,.026,18)
    b.oval('Leather',-.016,0,.071,.118,.064,.039,18,9)
    b.oval('WoodWax',.061,0,.108,.062,.058,.062,15,10)
    mm(b,'Ash',.074,0,.145,.034,.031)
    mm(b,'Oiled',.074,0,.174,.012,.005)
    for j in range(4):
        x=-.053+j*.017
        b.pipe('Tusk',[(x,-.052,.084),(x,-.032,.103),(x,.032,.103),(x,.052,.084)],.003)
@gear(83)
def mantel(b):
    mounting(b,.384,.177,'WalnutShade','Brass',.026)
    pad(b,'Oiled',0,0,.09,.31,.133,.133,.015,.005)
    wheel(b,'Oiled',0,0,.164,.135,.132,32)
    wheel(b,'Gold',0,-.069,.161,.116,.019,32)
    wheel(b,'Ivory',0,-.079,.161,.105,.009,32)
    for i,(x,z) in enumerate(ring(12)):
        wheel(b,'Inkwood',.089*x,-.083,.161+.089*z,.0076 if i%3==0 else .0046,.005,9)
    b.rod('Iron',(0,-.087,.161),(.059,-.087,.202),.0047,7)
    b.rod('Walnut',(0,-.087,.161),(-.042,-.087,.192),.007,8)
    rivet(b,0,-.09,.161,.011)
    for x in [-.151,.151]:plank(b,'Cherrywood',x,0,.065,.036,.149,.099)
@gear(84)
def ringcase(b):
    pad(b,'Fig',0,0,.029,.134,.143,.058,.018,.011)
    outline(b,'Gold',0,0,.054,.131,.14,.017,.0036)
    for s in [-1,1]:b.oval('Maroon',0,s*.027,.057,.062,.032,.019,12)
    hoop(b,'Gold',0,0,.087,.029,.004,19)
    mm(b,'Brass',0,0,.111,.012,.011,8)
    b.turn('Lido',0,0,[(.118,.008),(.125,.013),(.133,.009)],9)
    with b.at(0,.061,.056,rx=-.27):
        plank(b,'Fig',0,0,.063,.136,.043,.139,.01)
        plank(b,'Tusk',0,-.021,.064,.112,.018,.109,.004)
        wheel(b,'Gold',0,-.031,.08,.011,.003,11)
@gear(85)
def stripes(b):
    grip(b,'Iron',-.156,.111)
    b.turn('Tin',0,0,[(.081,.016),(.104,.055),(.137,.055),(.149,.046)],17,True)
    mm(b,'Ivory',0,0,.139,.047,.245,18)
    for k,c in enumerate(['Poppy','Delft','Poppy','Delft']):
        b.pipe(c,[(.047*cos(j*.276+k*pi/2),.047*sin(j*.276+k*pi/2),.143+.006*j)for j in range(41)],.0095,7)
    mm(b,'Pewter',0,0,.375,.058,.028,18)
    b.oval('Ivory',0,0,.416,.049,.049,.045,17,10)
    for z in (.12,.391):b.band('Gold',0,0,z,.056,.005,19)
@gear(86)
def loom(b):
    mounting(b,.396,.179,'Cut','Ash',.025)
    with b.at(z=.019,rx=-.167):
        for s in (-1,1):plank(b,'Birch',.177*s,0,.132,.024,.046,.281)
        for z in (.022,.262):plank(b,'WoodWax',0,0,z,.368,.021,.026)
        for i in range(15):
            x=(i-7)*.021
            b.rod('Ivory',(x,0,.018),(x,0,.259),.0035,7)
        for j in range(9):
            z=.051+j*.015
            b.pipe(['Plum','Tusk','CherryPetal','Gold'][j//2%4],
              [((i-7)*.021,(-1)**(i+j)*.006,z)for i in range(15)],.0078,7)
        b.rod('Leather',(-.16,-.005,.184),(.157,-.005,.221),.0078,7)
@gear(87)
def train(b):
    pad(b,'Laurel',0,0,.011,.288,.156,.022,.032,.007)
    plank(b,'Terra',0,0,.064,.238,.094,.027)
    for x in (-.083,.008,.087):
        for s in (-1,1):
            wheel(b,'Iron',x,.051*s,.053,.034,.018)
            wheel(b,'Gold',x,.062*s,.053,.014,.008,10)
    with b.at(x=-.112,z=.113,ry=pi/2):mm(b,'Petrol',0,0,0,.048,.142)
    mm(b,'Black',-.077,0,.141,.021,.069)
    mm(b,'Brass',-.077,0,.201,.029,.014)
    plank(b,'Poppy',.073,0,.127,.092,.098,.116)
    plank(b,'Iron',.073,0,.189,.105,.131,.017)
    for s in (-1,1):plank(b,'Tusk',.075,.049*s,.147,.052,.01,.05)
    for x in (.047,.1):hoop(b,'Gold',x,0,.229,.026,.006,15)
    mm(b,'Brass',.073,0,.185,.006,.053)
@gear(88)
def tapers(b):
    grip(b,'WoodWax',-.112,.152)
    b.rod('Cherrywood',(-.141,0,.136),(.141,0,.136),.012,11)
    for i,x in enumerate([-.121,-.085,.085,.121]):
        b.rod('String',(x,0,.143),(x,0,.063),.0037,7)
        lo=-.214-.032*(i%2)
        b.turn('Ivory' if i<2 else 'Honey',x,0,[(lo,.015),(lo+.013,.016),(.061,.014),(.081,.007)],12,True)
        b.band('Flour',x,0,.041,.014,.0027,12)
@gear(89)
def satchel(b):
    handle(b,'Oiled',.119,-.121)
    pad(b,'Cherrywood',0,0,-.247,.401,.174,.271,.026,.019)
    pad(b,'Leather',0,0,-.169,.409,.193,.121,.029,.016)
    for s in (-1,1):
        plank(b,'Oiled',s*.119,-.091,-.264,.032,.017,.196)
        fastening(b,s*.119,-.102,-.235)
        rivet(b,s*.119,-.101,-.309)
    plank(b,'Cut',0,-.097,-.172,.092,.008,.051)
    strips(b,'WalnutShade',0,-.102,-.165,.052,2)
@gear(90)
def boater(b):
    mm(b,'Straw',0,0,0,.154,.024,32)
    for r in [.122,.134,.146]:b.band('Grain',0,0,.023,r,.0024,28,6)
    mm(b,'Straw',0,0,.017,.099,.106,26)
    for z in [.083,.096,.109]:b.band('Ash',0,0,z,.099,.003,26)
    mm(b,'IrisBlue',0,0,.035,.104,.036,26)
    for s in [-1,1]:
        b.oval('Maroon',s*.023,-.101,.051,.026,.009,.018,11)
    plank(b,'Gold',0,-.108,.051,.017,.009,.028)


# Lab, fieldwork and technology
@gear(91)
def telescope(b):
    mm(b,'Oiled',0,0,0,.103,.019,22)
    mm(b,'Gold',0,0,.015,.015,.125,12)
    for x,y in ring(3):b.rod('Cherrywood',(.082*x,.082*y,.013),(0,0,.113),.009,9)
    wheel(b,'Brass',0,0,.159,.041,.081)
    with b.at(0,0,.188,ry=1.157):
        for z,r,h,c in [(-.191,.023,.079,'WalnutShade'),(-.131,.031,.122,'Gold'),(-.019,.039,.163,'Brass'),(.136,.049,.056,'Cherrywood')]:
            mm(b,c,0,0,z,r,h)
            b.band('Oiled',0,0,z+.009,r,.0037,17)
        mm(b,'Lake',0,0,.191,.044,.006,17)
    rivet(b,0,-.043,.158,.012,'WalnutShade')
@gear(92)
def windcups(b):
    grip(b,'Steel',-.423,.288)
    b.turn('Tusk',0,0,[(.189,.032),(.201,.036),(.258,.036),(.271,.019)],16,True)
    b.band('Raincoat',0,0,.212,.036,.006,16)
    mm(b,'Brass',0,0,.277,.02,.033,13)
    for j in range(3):
        with b.at(az=j*TAU/3):
            b.rod('Iron',(0,0,.294),(.136,0,.294),.006,9)
            b.oval('Pewter',.143,.007,.294,.045,.038,.045,14,8)
            wheel(b,'Iron',.143,-.023,.294,.041,.019)
            hoop(b,'Tusk',.143,-.032,.294,.041,.0042,15)
@gear(93)
def cottage(b):
    mounting(b,.427,.267,'Birch','Cypress',.021)
    pad(b,'SofaSage',0,0,.029,.41,.248,.02,.02,.005)
    plank(b,'Oatmilk',-.023,.014,.105,.239,.174,.139)
    b.profile('Ivory',[(-.142,.17),(.097,.17),(-.023,.261)],-.073,.101)
    for s in (-1,1):
        with b.at(-.023+s*.069,.014,.214,ry=s*.613):
            plank(b,'Terra',0,0,0,.181,.208,.017)
    plank(b,'Clay',.048,.066,.235,.03,.031,.099)
    plank(b,'Inkwood',-.025,-.073,.088,.043,.011,.098)
    for x in (-.096,.048):
        plank(b,'Lake',x,-.073,.112,.058,.014,.057)
        plank(b,'Tusk',x,-.081,.112,.004,.004,.059)
        plank(b,'Tusk',x,-.081,.112,.058,.004,.005)
    b.rod('Oiled',(.154,0,.033),(.154,0,.154),.011,9)
    b.oval('Laurel',.154,0,.162,.05,.052,.073,13,8)
    for x in (-.132,-.104):b.oval('Leaf',x,-.09,.052,.028,.021,.025)
@gear(94)
def rockpick(b):
    grip(b,'WoodWax',-.212,.183)
    mm(b,'Leather',0,0,-.221,.014,.097,14)
    mm(b,'Gold',0,0,.129,.016,.028,11)
    plank(b,'Steel',-.019,0,.18,.154,.043,.048)
    plank(b,'Tin',-.098,0,.18,.026,.059,.057)
    b.profile('Pewter',[(.049,.16),(.079,.162),(.149,.146),(.122,.171),(.049,.204)],-.018,.018)
    rivet(b,0,-.021,.18,.009,'Iron')
@gear(95)
def samples(b):
    for z in [.012,.106]:pad(b,'Delft',0,0,z,.247,.152,.023,.018,.006)
    for s in [-1,1]:plank(b,'IrisBlue',s*.113,0,.06,.019,.14,.089)
    for j in range(4):
        x=(j-1.5)*.052
        for i in [0,1]:
            y=(i-.5)*.062
            c=['Petrol','Maize','Plum','Terra'][(i+j)%4]
            mm(b,'Pond',x,y,.021,.021,.16,14)
            mm(b,c,x,y,.021,.022,.062,14)
            mm(b,'PaperLeaf',x,y,.125,.022,.033,14)
            mm(b,c,x,y,.171,.023,.025,14)
            if i==0:strips(b,'Inkwood',x,-.053,.147,.021,2)
@gear(96)
def sound(b):
    handle(b,'Black',.14,-.132)
    pad(b,'Iron',0,0,-.249,.362,.177,.254,.026,.012)
    plank(b,'WalnutShade',0,-.093,-.251,.332,.018,.219)
    for x in (-.081,.081):
        wheel(b,'Tin',x,-.106,-.223,.072,.025,24)
        wheel(b,'Iron',x,-.119,-.223,.02,.013,14)
        for a,d in ring(5):wheel(b,'Black',x+.043*a,-.118,-.223+.043*d,.017,.009,11)
    for i in range(6):
        x=(i-2.5)*.044
        plank(b,'Poppy' if i==5 else 'Tusk',x,-.111,-.325,.036,.036,.024)
    for s in [-1,1]:mm(b,'Pewter',s*.141,0,-.135,.018,.037,11)
@gear(97)
def rover(b):
    mounting(b,.414,.231,'Tin','IrisBlue')
    pad(b,'Raincoat',0,0,.109,.32,.142,.104,.02,.009)
    for x in (-.104,.104):
        for s in (-1,1):
            wheel(b,'Iron',x,s*.079,.077,.058,.044)
            wheel(b,'Tin',x,s*.103,.077,.035,.009,12)
            wheel(b,'Brass',x,s*.109,.077,.013,.006,10)
    plank(b,'Iron',-.011,0,.185,.024,.028,.092)
    pad(b,'Tusk',-.011,0,.234,.181,.104,.068,.021,.009)
    for x in [-.05,.031]:
        wheel(b,'Steel',x,-.052,.237,.029,.018,14)
        wheel(b,'Lake',x,-.063,.237,.019,.012,14)
    mm(b,'Pewter',.122,.013,.149,.005,.143,9)
    b.oval('Cherry',.122,.013,.296,.014,.014,.014)
@gear(98)
def laptop(b):
    pad(b,'Tin',0,0,.009,.305,.211,.019,.014,.005)
    with b.at(0,.098,.017,rx=-.208):
        plank(b,'Steel',0,0,.096,.301,.016,.201)
        plank(b,'Inkwood',0,-.009,.096,.281,.007,.174)
        for i in range(12):
            left=-.121+(i%4)*.013
            length=.036+.102*abs(cos(1.24*i))
            plank(b,['Pond','Lido','Honey','Ash'][i%4],left+length*.5,-.013,.157-.011*i,length,.003,.004)
    for i in range(4):
        for j in range(12):
            plank(b,'Iron',.021*(j-5.5),.062-.022*i,.019,.018,.018,.004,.0008)
    plank(b,'Steel',0,-.057,.019,.083,.048,.003)
@gear(99)
def contour(b):
    mounting(b,.421,.262,'Oiled','WoodWax')
    pad(b,'Lake',0,0,.029,.409,.251,.018,.012,.004)
    for x,y,r,d in [(-.057,.013,.113,.101),(.101,.027,.085,.075),(.039,-.073,.041,.034)]:
        for j,c in enumerate(['Straw','Sprig','Leaf','Laurel','Fennel','Tusk']):
            s=1-.142*j
            pts=[]
            for i,(a,t) in enumerate(ring(19)):
                radius=1+.083*cos(.916*i)+.038*sin(1.287*i+.934)
                pts.append((x+r*radius*s*a-.002*j,y+d*radius*s*t+.005*j))
            z=.037+j*.14*d
            # Use fans on these shallow concave rings. A long triangulated n-gon
            # otherwise develops slivers after a large wrist rotation.
            n=len(pts);vertices=[(u,v,h) for h in (z,z+.141*d)for u,v in pts]+[(x-.002*j,y+.005*j,h) for h in (z,z+.141*d)]
            polys=[]
            for t in range(n):
                f=(t+1)%n
                polys.extend([(t,f,n+f,n+t),(2*n,f,t),(2*n+1,n+t,n+f)])
            b.geometry(c,vertices,polys)
    for x,y,z in [(-.069,.038,.119),(.089,.05,.098)]:
        b.rod('Oiled',(x,y,z-.021),(x,y,z+.067),.0036,7)
        plank(b,'Poppy',x+.013,y,z+.053,.031,.006,.022)
@gear(100)
def broadcast(b):
    grip(b,'Brass',-.148,.168)
    mm(b,'Iron',0,0,.1,.019,.042)
    for x in [-.071,.071]:
        b.pipe('Steel',[(0,0,.121),(x*.86,0,.121),(x,0,.138),(x,0,.24)],.0081,9)
    b.rod('Brass',(-.082,0,.223),(.082,0,.223),.011,11)
    b.oval('Tin',0,0,.226,.057,.051,.092,19,12)
    for i in range(-4,5):
        z=.014*i
        v=.051*sqrt(1-(z/.092)**2)
        b.rod('Iron',(-.035,-v*.874,.226+z),(.035,-v*.874,.226+z),.0055,8)
    plank(b,'Brass',0,-.052,.226,.013,.011,.146)
    wheel(b,'Maroon',0,-.056,.226,.016,.007,12)

