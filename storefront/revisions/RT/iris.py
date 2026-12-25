"""Video Office | static call screens and small-room audio equipment."""
from circle import *
def avatar(b,x,y,z,w):
    with b.at(x,y,z,matrix=Matrix.Translation((x,y,z))@Matrix.Scale(w,4)):
        b.box('Haze',0,0,0,1,.018,.685,.026)
        b.profile('Terra',[(-.324,-.339),(.324,-.339),(.291,-.234),(.239,-.173),(.089,-.113),(-.109,-.113),(-.23,-.162),(-.273,-.193)],-.041,-.009)
        angled_disc(b,'Coffee',(0,-.009,.072),.238,.023,26)
        angled_disc(b,'Coffee',(.094,-.011,.226),.102,.019,19)
        angled_disc(b,'Skin5',(0,-.032,.034),.166,.019,23)
        for s in (-1,1):
            angled_disc(b,'Eye',(.061*s,-.050,.026),.016,.009,11)
            angled_disc(b,'Skin5',(.16*s,-.031,.035),.029,.015,13)
        b.pipe('WalnutShade',[(-.036,-.055,-.034),(0,-.055,-.053),(.036,-.055,-.034)],.008,6)
        b.rod('Tusk',(-.121,-.051,-.15),(0,-.051,-.247),.013,7)
        b.rod('Tusk',(0,-.051,-.247),(.121,-.051,-.15),.013,7)
def monitor(b,cam=False):
    pad(b,'Ironwork',0,0,.017,.344,.222,.034,.044,.006)
    b.box('Charcoal',0,.046,.212,.077,.059,.398,-.013)
    pad(b,'Charcoal',0,0,.443,.736,.064,.451,.024,.009)
    b.box('Inkwood',0,-.032,.444,.708,.012,.411,-.006)
    b.box('Tin',0,.034,.442,.162,.023,.119,-.003)
    for i in range(11):b.box('WalnutShade',.028*i-.14,.033,.564,.014,.005,.046)
    with b.section('Call graphic'):
        avatar(b,-.071,-.041,.473,.472)
        b.box('Pond',.252,-.042,.539,.169,.008,.148,-.004)
        angled_disc(b,'Lido',(.252,-.046,.536),.048,.005,17)
        for i in range(3):b.box('Pool',.253,-.043,.394-.031*i,.154-.016*i,.011,.014,-.003)
        for i,c in enumerate(('Glaze','Glaze','Pimento')):angled_disc(b,c,((i-1)*.071,-.037,.274),.022,.011,15)
def webcam(b):
    pad(b,'Iron',0,0,.014,.102,.061,.028,.021,.004)
    pad(b,'Ironwork',0,-.013,.047,.152,.054,.063,.021,.009)
    angled_disc(b,'Charcoal',(0,-.0395,.048),.025,.018,21)
    angled_disc(b,'Pond',(0,-.057,.048),.017,.005,17)
    angled_disc(b,'Inkwood',(0,-.0615,.048),.011,.003,15)
    b.oval('Tusk',.005,-.066,.052,.004,.003,.004)
    b.oval('NewLeaf',.053,-.039,.048,.006,.003,.006)
def keyboard(b,n=12,desk=True):
    w=n*.029+.02
    pad(b,'Charcoal' if desk else 'Tin',0,0,.014 if desk else .006,w,.163,.028 if desk else .012,.013,.004)
    for j in range(5):
        for i in range(n):
            x=(i-(n-1)/2)*.029
            if j==0 and 2<i<n-3:
                if i!=3:continue
                x=0
            b.box(('Pond' if j==4 and i==0 else 'DelftWhite' if desk else 'Charcoal'),x,(j-2)*.029,.032 if desk else .015,.029*(n-6)-.003 if j==0 and i==3 else .026,.026,.011,-.002)
def mouse(b):
    pad(b,'Cypress',0,0,.005,.184,.232,.01,.036,.003)
    b.oval('Tusk',-.011,-.026,.038,.043,.074,.035,17,8)
    b.rod('Walnut',(-.01,-.026,.072),(-.01,.032,.06),.002)
    b.oval('Charcoal',-.01,-.002,.072,.006,.013,.006)
def laptop(b):
    pad(b,'Pewter',0,0,.011,.41,.321,.022,.017,.004)
    with b.at(0,.043,.021):keyboard(b,12,False)
    b.box('SkyGrey',0,-.087,.022,.131,.087,.004,-.001)
    with b.at(0,.144,.022,rx=-.217):
        b.box('Charcoal',0,0,.133,.411,.024,.266,-.005)
        b.box('Canal',0,-.012,.131,.382,.007,.235,-.003)
        angled_disc(b,'Pewter',(0,-.011,.254),.006,.005,11)
        with b.section('Call graphic'):
            avatar(b,0,-.0175,.139,.287)
            for s in (-1,1):angled_disc(b,'Lichen' if s<0 else 'Pimento',(.052*s,-.015,.028),.011,.006)
def mic(b):
    disc(b,'Charcoal',0,0,0,.111,.02,22)
    b.rod('Brass',(0,0,.019),(0,0,.157),.013)
    b.pipe('Inkwood',[(-.098,0,.283),(-.098,0,.154),(-.074,0,.133),(.074,0,.133),(.098,0,.154),(.098,0,.283)],.012)
    for s in (-1,1):b.rod('Brass',(.058*s,0,.273),(.112*s,0,.273),.018,10)
    with b.at(0,0,.266,rx=.315):
        disc(b,'Inkwood',0,0,-.082,.066,.163,22)
        b.oval('Tin',0,0,.088,.064,.064,.081,18,9)
        for k in range(4):b.band('Charcoal',0,0,.071+k*.017,.063-.0018*k,.003,21)
        angled_disc(b,'Brass',(0,-.06,-.023),.022,.016,18)
def headphones(b):
    pad(b,'Walnut',0,0,.029,.309,.216,.058,.036,.014)
    b.rod('Teak',(0,.066,.054),(0,.066,.45),.019,11)
    b.rod('Teak',(0,.073,.443),(0,-.092,.443),.022,11)
    b.pipe('Inkwood',[(.13*cos(j*pi/23),-.022,.273+.189*sin(j*pi/23)) for j in range(24)],.014,10)
    for s in [-1,1]:
        b.oval('Cypress',.123*s,-.023,.229,.042,.092,.108,14)
        b.oval('Charcoal',.09*s,-.023,.229,.032,.083,.09,14)
        b.oval('Brass',.164*s,-.023,.229,.006,.041,.049)
def softlight(b):
    for u,v in ring(3):
        disc(b,'Charcoal',u*.294,v*.294,0,.034,.024,13)
        b.rod('Inkwood',(.294*u,.294*v,.02),(0,0,.386),.013)
    b.rod('Charcoal',(0,0,.173),(0,0,1.263),.017,11)
    disc(b,'Brass',0,0,.956,.032,.067,12)
    with b.at(0,0,1.532,rx=pi/2):
        b.band('Inkwood',0,0,0,.314,.031,47,9)
        b.band('Lamp',0,0,.028,.314,.024,47,8)
def screen(b):
    for j in range(3):
        with b.at(x=.64*(j-1),y=.183*abs(j-1),az=(j-1)*.545):
            pad(b,'Walnut',0,0,.917,.726,.078,1.829,.027,.012)
            pad(b,'Cameo' if j==1 else 'Crocus',0,-.041,.957,.641,.026,1.61,.019,.011)
            for u in range(6):
                b.box('Tusk',.077*(u-2.5),-.057,.959,.011,.009,1.411-.044*u)
            for s in [-1,1]:
                b.box('Brass',s*.357,0,.381,.024,.096,.074,-.003)
                b.box('Brass',s*.357,0,1.449,.024,.096,.074,-.003)
def mixer(b):
    pad(b,'Ironwork',0,0,.029,.344,.236,.058,.028,.009)
    for j in range(5):
        x=.061*(j-2)
        b.box('Tusk',x,-.027,.059,.004,.122,.005)
        b.box('Pimento' if j==0 else 'Steel',x,-.026+.034*sin(j*2),.07,.035,.026,.021,-.003)
        disc(b,'Tusk' if j==4 else 'Lido',x,.071,.056,.017,.031,14)
def absorption(b,m='Tweed',v=0):
    b.box('Walnut',0,-.033,.576,.591,.066,1.152,-.009)
    for i in range(7):
        with b.at(.077*(i-3),-.071,.578,ry=.017*sin(i+v)):
            pad(b,m if i%3 else 'Tweed',0,0,0,.064,.069,1.063-.079*((i+v)%3),.026,.022)
def modem(b):
    pad(b,'Dove',0,0,.027,.259,.179,.054,.029,.009)
    for s in (-1,1):b.rod('Ivory',(.088*s,.066,.024),(.118*s,.083,.242),.009,8)
    for i in range(6):b.box('Lido' if i!=4 else 'OrangePeel',-.079+.027*i,-.089,.026,.014,.006,.007)
def signal(b):
    b.box('Brass',0,-.02,.111,.689,.04,.222,-.009)
    b.box('Maroon',0,-.042,.111,.652,.016,.186,-.005)
    letters(b,'IN USE',0,-.053,.113,.079,'Tusk',.734,.072,.362)
    angled_disc(b,'Lamp',(-.269,-.049,.111),.022,.013)
def small_pc(b):
    pad(b,'Charcoal',0,0,.072,.43,.267,.144,.031,.019)
    b.box('Inkwood',0,-.133,.069,.361,.009,.087,-.003)
    for i in range(3):b.box('Pewter',-.146+.054*i,-.14,.071,.033,.011,.013)
    angled_disc(b,'Glaze',(.122,-.137,.073),.021,.011)
    for i in range(10):b.box('Tin',-.119+.028*i,.011,.143,.009,.108,.006)
def backdrop(b):
    b.box('Teak',0,-.033,.396,1.59,.066,.792,-.019)
    b.box('Creamy',0,-.07,.396,1.522,.016,.725,-.004)
    for i in range(7):
        x=(i-3)*.197
        z=.274+.097*sin(i*1.711)
        b.box(('Glaze','Cypress','Cameo','Saffron','FadedFig','Lido','Cameo')[i],x,-.083,(z+.101)/2,.162,.031,z-.089,-.009)
        angled_disc(b,('Agave','Lido','Terra','Honey','Damson','Inkwood','Cayenne')[i],(x,-.077,z+.119),.081,.028,22)
def tablet(b):
    pad(b,'Teak',0,0,.026,.257,.158,.052,.019,.012)
    with b.at(y=-.056,z=.026,rx=-.46):
        b.box('Charcoal',0,0,.173,.229,.028,.325,-.006)
        b.box('CloudCover',0,-.016,.173,.206,.006,.281,-.002)
        for i in range(5):
            b.box('Lido' if i==0 else 'Tweed',-.037+.019*sin(i),-.021,.269-.041*i,.079+.024*cos(i),.005,.016)
def boom(b):
    disc(b,'Charcoal',0,0,0,.218,.035)
    b.rod('Ironwork',(0,0,.033),(0,0,1.295),.018)
    for h in (.387,.908,1.249):disc(b,'Brass',0,0,h,.028,.03,15)
    b.rod('Charcoal',(-.35,0,1.433),(.17,0,1.166),.014)
    b.rod('Brass',(-.358,0,1.437),(-.359,0,1.356),.016)
    b.oval('Ironwork',-.356,0,1.339,.055,.055,.112,17)
    cord(b,[(-.348,.003,1.448),(-.122,.004,1.288),(0,.019,1.239),(.019,.019,.036),(.058,.023,.023)],'Charcoal')

def office_set():
    s=room_set(7)
    p=s.piece;on=s.on
    p('Iris-Rug','Rug','Large oval carpet with a flower medallion.',study_rug,(0,-.162),4.072,3.711,'Tusk','Fig','HeatherDust',4)
    t=p('Iris-Desk','Table','Open office desk with timber rails, 748 mm high.',desk,(-.383,-.219,.016,113),1.938,.861,.748,'Walnut','Cypress',0)
    q=p('Headrest','Seating','High back chair, head cushion and five caster base.',meeting,on(t,-.047,-.923,0,181),'Inkwood','Lido',5,.717,1.105)
    person(s,0,on(q),'A headset wearer greeting a remote guest.')
    person(s,1,None,'Standing host with a handheld microphone.')
    person(s,2,None,'Seated counterpart with two hands reached forward.')
    mon=p('Call-Screen','Tech','Monitor with a separately selectable geometric portrait.',monitor,on(t,-.038,.173,.748))
    p('Webcam','Tech','Separate webcam with an inset lens.',webcam,on(mon,0,0,.6685))
    p('Key-Deck','Tech','Keyboard with individually modelled keys.',keyboard,on(t,-.083,-.252,.748),13,True)
    p('Mouse-and-Pad','Tech','Mouse with wheel and stitched-looking mat.',mouse,on(t,.295,-.246,.748))
    p('Desk-Mic','Tech','A tilting-style condenser microphone on a weighted desk stand.',mic,on(t,-.647,.06,.748,19))
    p('Mix-Panel','Tech','Five-channel mixer with sliders and knobs.',mixer,on(t,.631,-.139,.748,-9))
    p('Iris-Mug','Drink','Tall teal coffee cup.',teacup,on(t,-.726,-.274,.748,-7),'Pond',-1,.126)
    p('Close-Notes','Office','Wire-free softbound pad with an elasticated spine.',notebook,on(t,.66,.203,.748,8),'Terra',.219,.179,True,'Lapis')
    p('Ring-Light','Light','Circular video light on an extending-style tripod.',softlight,(-1.33,1.054,.016,56),lights=((.036,-.271,1.534,7),))
    p('Work-Divider','Wall','Standing three panel acoustic screen, pleated front.',screen,(2.338,.19,0,90),anchor='Centre of partition, floor level')
    p('Iris-Storage','Storage','Low media console with four cupboards, 774 mm high.',shelving,(-.16,2.407),2.441,.478,.774,'Walnut','FadedFig',6,2,4,'closed',31)
    p('Notebook-Computer','Tech','Open laptop with raised keycaps and separate call graphic.',laptop,(-.27,2.387,.774,-4))
    p('Headset-Stand','Tech','Spare over-ear headphones on a timber hook.',headphones,(-.854,2.405,.774,14))
    p('Home-Hub','Tech','Wireless router with two antennas.',modem,(.749,2.487,.774,6))
    p('Studio-Computer','Tech','Small computer with upper vents and front ports.',small_pc,(.291,2.431,.774,-6))
    s.wall('Mauve-Panel','Slatted felt panel with offset bars.',absorption,(-2.82,.683,1.111,90),'Heather',0)
    s.wall('Mint-Panel','Alternating felt fins for side wall coverage.',absorption,(-2.82,-.043,1.111,90),'Cypress',2)
    s.wall('On-Call','Removable illuminated in-use sign.',signal,(-2.82,-1.296,1.88,90))
    s.wall('Iris-Art','Geometric abstract with seven figures.',backdrop,(-2.82,1.916,1.439,90))
    p('Voice-Stand','Tech','Floor boom with angled microphone.',boom,(-2.27,-.835,0,148))
    p('Device-Clock','Time','A timer in a plum coloured case.',dial,(-1.213,2.414,.774,9),.109,'Fig',3)
    l=p('Iris-Sideboard','Storage','Standing bookshelf with lower cabinet and separate contents.',shelving,(-2.458,1.055,0,90),1.389,.381,1.433,'Walnut','Fig',5,3,2,'books',26)
    p('Tablet','Tech','Vertical tablet on a desk base with geometric note lines.',tablet,on(l,-.338,0,1.433,3))
    p('Iris-Succulent','Plant','Small potted crassula.',plant,on(l,.34,-.037,1.433),2,.691,'Terra','Agave',45)
    p('Remote-Fern','Plant','Feathery upright stems in a blue pot.',plant,(2.044,2.036),6,1.331,'Canal','Vine',92)
    c=p('Tea-Break-Chair','Seating','Reading chair for breaks, with a low upholstered arm.',lounge,(-1.995,-1.99,0,37),'Fig','HeatherDust','Walnut',6,.952,.849,1.036)
    p('Stem-Table','Table','A tall drum stand with an enclosed stem at 610 mm.',roundtable,(-.983,-2.286),.534,.61,'Teak',3,'Walnut')
    p('Side-Light','Light','Light ceramic base and a flared paper lampshade.',cradlelamp,(-.983,-2.286,.61),'Tusk','Jute',.538,0,lights=((0,0,.21,4),))
    p('Audio-Tower','Sound','Slim three-driver speaker tower.',mini_speaker,(-2.357,2.237,0,33),'Walnut',.79,3)
    p('Storage-Disk','Tech','A metal drive on a short stand.',storage_disk,(-2.359,2.237,.79,12))
    p('Wireless-Charger','Tech','A phone on a low charging dock.',charger,on(t,-.432,-.248,.748,9))
    p('Light-Hood','Light','A free-standing light panel for video work.',softbox,(-1.747,-.025,.016,73),lights=((0,-.25,1.37,9),))
    p('Remote-Bag','Personal','A compact over-the-shoulder laptop bag.',pouch,(1.118,-1.384,.016,-27),'Walnut','Teak',1.143)
    return s
def charger(b):
    pad(b,'Inkwood',0,0,.016,.128,.201,.032,.026,.009)
    pad(b,'Tusk',0,0,.043,.099,.184,.022,.019,.007)
    b.box('Lido',0,0,.055,.088,.151,.004,.009)
    b.band('Foam',0,0,.057,.021,.003,17)
def storage_disk(b):
    pad(b,'Charcoal',0,0,.014,.143,.116,.028,.018,.006)
    pad(b,'Pewter',0,0,.101,.103,.052,.168,.019,.012)
    angled_disc(b,'Cypress',(0,-.025,.064),.009,.005,9)
def softbox(b):
    disc(b,'Charcoal',0,0,0,.186,.037,18)
    disc(b,'Brass',0,0,.035,.059,.02)
    b.rod('Charcoal',(0,0,.055),(0,0,1.413),.017)
    with b.at(0,0,1.463,rx=.122):
        pad(b,'Charcoal',0,0,0,.467,.084,.714,.032,.024)
        pad(b,'LightBulb',0,-.044,0,.431,.033,.661,.029,.016)
        b.box('Ironwork',0,.055,0,.217,.139,.254,-.009)
        for s in (-1,1):
            with b.at(.284*s,-.113,az=.441*s):b.box('Ironwork',0,0,0,.017,.236,.694,-.004)
office=office_set()
