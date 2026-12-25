"""A small hotel, from its folded linen and music room to its landing on the water."""
from innhouse import *
PALETTE.update(Flint='ACC5C2',Prairie='C99747',Clover='708F6D',QuiltAqua='529193',Towel='F8EADD',Ruffle='E7D4B0',Candle='F2BD65',
    Wallpaper='A4B393',BlueQuilt='4C6E85',Velour='975445',NightLake='4E8793',NightWood='603630',
    Check='B6573C',Plaid='E3A553',Cove='418481',Seafoam='88B8AA',Sunrise='E79158',MilkPitcher='F9F2DD',
    MistedBlue='86ABB8',Dock='966044',LakeSide='34797B',LakeDepth='306973',Shallow='5D9995',Ripple='A3CBBB')
def padded(b,color,w,d,h):
    # Four bulging seams, piping and tucked corners. Coordinates start at the resting face.
    b.loft(color,[[(u,v,t*h) for u,v in rect(w*q,d*q,min(.086,d*.22))] for t,q in
        [(0,.68),(.112,.901),(.432,.989),(.5,1.),(.671,.963),(.922,.82),(1.,.576)]],True)
    ends=rect(w*.996,d*.996,min(.086,d*.22))
    b.pipe('Ruffle',[(x,y,h*.47) for x,y in list(ends)+[ends[0]]],.008,6)
def guest_bed(b,w,quilt,split=False):
    for s in (-1,1):
        for y,h in [(-1.027,.768 if not split else .944),(1.027,1.304)]:
            x=s*(w/2-.038)
            b.turn('HotelTimber',x,y,[(0,.051),(.108,.047),(.195,.061),(.254,.046),(h-.168,.048),
                (h-.096,.026),(h-.089,.061),(h-.047,.055)],10)
            b.oval('Brass',x,y,h-.014,.058,.058,.06,11,6)
        b.box('NightWood',s*w/2,0,.326,.088,2.076,.183,.016)
    b.box('Larch',0,0,.356,w,2.113,.109,-.018)
    if split:
        for s in (-1,1):
            for j in range(8):
                b.rod('HotelTimber',((j-3.5)*w*.119,s*1.024,.36),((j-3.5)*w*.119,s*1.024,.775+s*.018+.216*(s>0)),.019)
            b.box('HotelTimber',0,s*1.024,.764+s*.018+.216*(s>0),w,.061,.056,.01)
        b.box('NightWood',-.509,0,.865,.073,2.101,.078,.013)
        for i in range(9):b.box('HotelTimber',-.511,(i-4)*.224,.576,.038,.037,.606,.008)
    else:
        b.box('HotelTimber',0,-1.031,.481,w,.086,.434,.017)
        b.box('Cedar',0,-1.078,.493,w-.224,.022,.273,.008)
        b.box('HotelTimber',0,1.032,.706,w,.094,.873,.018)
        b.box('Harbour',0,.986,.884,w-.21,.062,.424,.046)
        for i in range(7):
            b.oval('Brass',(i-3)*.204,.949,.906,.027,.021,.026,8,5)
    b.box('Towel',0,0,.516,w-.082,1.974,.246,-.048)
    b.box(quilt,0,-.227,.646,w-.044,1.508,.136,-.033)
    cols=4 if split else 6
    for i in range(cols):
        for j in range(5):
            x=((i+.5)/cols-.5)*(w-.066);y=-.851+j*.272
            shade=(quilt,'QuiltAqua' if not split else 'Prairie')[(i+j)%2]
            b.box(shade,x,y,.705,(w-.078)/cols-.004,.268,.036,-.009)
            if (i+j)%2:
                with b.at(x,y,.724,pi/4):
                    b.box('Silk',0,0,0,.095,.095,.009,.01)
                    b.box('Cream',0,0,.004,.031,.031,.007)
    b.box('Towel',0,.458,.718,w-.068,.163,.069,-.017)
    for x in ([0] if split else [-.411,.411]):
        with b.at(x,.739,.607,-.043 if x<0 else .059,rx=.151):
            padded(b,'Milk',.731,.433,.214)
@inn('Quilted-Double','Furniture','Carved double bed with two piped pillows, a buttoned headboard and a patchwork quilt.')
def large_bed(b):guest_bed(b,1.836,'InnBlue')
@inn('Spindle-Daybed','Furniture','Single daybed with a high spindle side, box spring and a diamond-patterned coverlet.')
def small_bed(b):guest_bed(b,1.052,'Velour',True)
@inn('Bedside-Table','Furniture','Small night table with a drawer, shelf and brass foot caps.')
def bedside(b):
    board(b,0,0,.583,.498,.71,'Cedar','HotelTimber',.062,True)
    b.box('Polish',0,0,.166,.516,.466,.059,.008)
@inn('Guest-Wardrobe','Furniture','Panelled two-door oak wardrobe with three overhanging crown mouldings.')
def wardrobe(b):
    locker(b,1.436,.688,2.209,'Cedar','HotelTimber',2,1)
    for i in range(3):b.box('HotelTimber' if i!=1 else 'WaxOak',0,0,2.203+i*.053,1.48+i*.051,.716+i*.054,.062,-.008)
    for x in (-.318,.318):
        b.box('NightWood',x,-.379,1.663,.425,.018,.654,.022)
        b.box('Polish',x,-.391,1.661,.351,.017,.573,.026)
        b.box('NightWood',x,-.379,.718,.409,.018,.757,.023)
        b.box('Polish',x,-.391,.718,.343,.017,.685,.022)
@inn('Linen-Stack','Supplies','Bath linen with folded edges, woven blue bands and a small hand towel.')
def linen(b):
    for j,c in enumerate(('Ruffle','Towel','MilkPitcher','Towel')):
        d=.354 if j<3 else .264
        with b.at(.016*sin(j*2.3),0,.088*j,.104*sin(j*3.46)):
            b.box(c,0,0,.045,.512 if j<3 else .427,d,.09,-.021)
            for y in (-.019,.019):
                b.box('Harbour',y+.129,0,.048,.017,d+.009,.091,-.003)
@inn('Embroidered-Pillow','Textiles','Spare teal guest cushion with cream piping and a stitched sun motif.')
def spare_pillow(b):
    padded(b,'Harbour',.558,.483,.222)
    for j in range(8):
        with b.at(z=.222,az=j*pi/4):
            b.oval('Ruffle',.079,0,.001,.051,.016,.005,8,4)
    b.oval('Prairie',0,0,.221,.044,.044,.009)
@inn('Hurricane-Lamp','Lighting','Portable lamp with an oval oil reservoir, brass cage and a glass chimney.',lights=((0,0,.278,4.2),))
def hurricane(b):
    b.turn('Brass',0,0,[(0,.111),(.019,.12),(.047,.07),(.069,.064),(.091,.104),(.143,.098),(.189,.056),(.204,.05)],14)
    b.turn('Flint',0,0,[(.184,.058),(.216,.064),(.257,.083),(.295,.084),(.369,.043),(.471,.04)],16,True)
    b.turn('Candle',0,0,[(.177,.03),(.257,.028),(.341,.004)],9,True)
    b.turn('Copper',0,0,[(.453,.043),(.488,.046),(.511,.023)],12)
    for u,v in ring(4):
        b.pipe('Brass',[(.045*u,.045*v,.19),(.089*u,.089*v,.276),(.052*u,.052*v,.422),(.04*u,.04*v,.479)],.005,5)
    with b.at(z=.553,rx=pi/2):b.band('Brass',0,0,0,.055,.008,14,5)
@inn('Marble-Washstand','Furniture','Stone-topped washstand with tile splashback and side towel bars.')
def washstand(b):
    board(b,0,0,1.122,.628,.858,'BathStone','HotelTimber',.085,True)
    b.box('Harbour',0,.264,1.053,1.101,.081,.437,.012)
    for i in range(8):
        for j in range(3):
            b.box(('Milk','MistedBlue')[(i+j)%2],(i-3.5)*.133,.217,.923+.133*j,.129,.019,.129,.004)
    for s in (-1,1):
        b.pipe('Brass',[(s*.481,-.212,.758),(s*.673,-.214,.765),(s*.673,.219,.765),(s*.481,.212,.758)],.021)
    b.box('Cedar',0,0,.21,1.046,.594,.071,.006)
@inn('Jug-and-Basin','Housewares','Blue-rimmed porcelain wash basin with a matching ewer, lip and handle.')
def jug_set(b):
    b.turn('MilkPitcher',0,0,[(0,.124),(.041,.162),(.111,.219),(.143,.232),(.151,.221),(.12,.193),(.034,.122)],17)
    b.band('InnBlue',0,0,.147,.223,.009,19,5)
    b.turn('MilkPitcher',.012,0,[(.031,.07),(.058,.095),(.156,.126),(.216,.1),(.289,.062),(.374,.076),(.374,.066),(.289,.051),(.221,.075),(.131,.085)],16,True)
    b.turn('MistedBlue',.012,0,[(.123,.077),(.202,.083)],11)
    b.band('Harbour',.012,0,.316,.067,.009)
    b.band('Harbour',.012,0,.376,.072,.008)
    b.pipe('MilkPitcher',[(.071,0,.312),(.149,0,.343),(.177,0,.308),(.165,0,.261),(.096,0,.189)],.016)
    b.profile('MilkPitcher',[(-.052,.283),(-.103,.381),(-.044,.372)],-.041,.041)
@inn('Painted-Screen','Furniture','Three folding panels with an inlaid mountain landscape and small raised feet.')
def painted_screen(b):
    for j,(x,y,a) in enumerate(((-.627,-.116,.351),(0,0,0),(.627,-.116,-.351))):
        with b.at(x,y,0,a):
            b.box('HotelTimber',0,0,1.028,.648,.084,1.876,.022)
            b.box('QuiltAqua',0,-.036,1.019,.563,.036,1.715,.009)
            b.box('Lemon',0,-.054,1.441,.562,.012,.865)
            b.profile('MistedBlue',[(-.278,.825),(-.278,1.17),(-.074,1.452+j*.111),(.263,1.095),(.279,1.114),(.279,.825)],-.069,-.057)
            b.profile('Harbour',[(-.272,.852),(-.272,1.012),(.091,1.251-j*.037),(.273,1.162),(.273,.852)],-.077,-.063)
            if j==1:b.oval('Sunrise',-.134,-.067,1.702,.094,.015,.091,13,6)
            for side in (-1,1):b.box('Walnut',side*.262,0,.076,.066,.088,.15,.008)
            for h in (.182,1.012,1.806):
                b.box('Brass',-.307,0,h,.079,.103,.077,-.007)
@inn('Sunset-Frame','Decor','Small oil painting of a sail at sunset with its own hinged desk support.')
def frame_inn(b):
    with b.at(z=.221,rx=-.159):
        frame_board(b,0,0,0,.574,.372,'HotelTimber','Lemon',.063)
        b.oval('Sunrise',.122,-.044,.053,.061,.011,.059,11,6)
        b.box('NightLake',0,-.05,-.075,.471,.026,.129)
        b.profile('Towel',[(-.111,-.03),(-.063,.132),(-.059,-.028)],-.071,-.037)
        b.profile('Towel',[(-.049,-.03),(-.05,.097),(.028,-.03)],-.068,-.038)
        b.profile('HotelTimber',[(-.143,-.036),(.042,-.036),(.009,-.07),(-.112,-.07)],-.071,-.047)
    b.beam('Walnut',(0,.032,.254),(0,.156,.0052),.066,.034)

def club(b,w,seat,back,high=False):
    for s in (-1,1):
        for t in (-1,1):
            b.turn('HotelTimber',(w/2-.118)*s,.341*t,[(0,.046),(.054,.038),(.152,.051),(.244,.046)],9)
        b.box('HotelTimber',(w/2-.083)*s,0,.454,.121,.778,.521,-.026)
        b.box(back,(w/2-.097)*s,.003,.552,.192,.803,.419,-.081)
        b.oval(back,(w/2-.091)*s,-.369,.688,.105,.121,.11,11,6)
    b.box('NightWood',0,0,.212,w-.108,.816,.164,-.026)
    b.box(seat,0,-.03,.306,w-.088,.848,.156,-.031)
    n=round(w/.934)
    for j in range(n):
        u=(w-.333)/n
        with b.at(u*(j+.5-n*.5),-.084,.337):padded(b,seat,u,.722,.181)
    h=1.265 if high else 1.079
    with b.at(0,.289,.309,rx=-.142):
        b.box(back,0,0,(h-.309)/2,w-.061,.237,h-.309,-.052)
        for i in range(n*3):
            x=(i+.5-n*1.5)*(w-.231)/(n*3)
            for z in (.339,.541):
                b.oval('Prairie',x,-.116,z,.023,.016,.021,8,4)
@inn('Fireside-Chair','Furniture','High-backed club chair with rolled arms, tufting and a piped seat.')
def firechair(b):club(b,.963,'Quilt','Harbour',True)
@inn('Drawing-Room-Sofa','Furniture','Low ochre settee for two with a folded throw over one arm.')
def couch(b):
    club(b,1.87,'Plaid','Prairie')
    b.box('Velour',-.837,0,.788,.244,.523,.056,-.012)
    b.box('Velour',-.945,.004,.535,.054,.532,.514,-.012)
    for i in range(15):b.rod('Towel',(-.95,(i-7)*.033,.293),(-.962,(i-7)*.033,.191),.009)
    b.box('Velour',-.714,0,.66,.049,.514,.281,-.01)
@inn('Writing-Desk','Furniture','Maple desk with three letter drawers, raised ledge and a green writing inset.')
def writing(b):
    board(b,0,0,1.726,.831,.806,'Maple','NightWood',.066,True)
    b.box('Harbour',-.051,-.079,.808,.969,.537,.01,.026)
    b.box('NightWood',0,.364,.886,1.723,.066,.177,.006)
    for s in (-1,1):
        b.profile('NightWood',[(s*.794,.806),(s*.86,.806),(s*.86,.931),(s*.794,.931)],.117,.417)
@inn('Cane-Chair','Furniture','Dining chair with a woven rush seat and a bentwood hoop.')
def chair_inn(b):
    for s in (-1,1):
        for t in (-1,1):
            b.beam('Cedar',(.252*s,.24*t,.009),(.219*s,.198*t,.47),.047,.047,.005)
        b.beam('Cedar',(.217*s,.195,.377),(.226*s,.267,.893),.051,.052,.005)
    b.box('HotelTimber',0,0,.426,.551,.531,.098,-.017)
    for j in range(10):b.box('Rush',0,(j-4.5)*.046,.471,.492,.042,.042,-.009)
    for j in range(7):b.box('Basting',.068*(j-3),0,.49,.027,.434,.009,.003)
    arch(b,'Cedar',0,.881,.254,.206,.051,.241,.054,14)
    for i in range(7):b.beam('Polish',((i-3)*.051,.209,.451),((i-3)*.056,.264,1.047-.008*(i-3)**2),.023,.023)
@inn('Morning-Tea','Housewares','Painted tray with two cups, saucers, tea and a lidded breakfast pot.')
def tea_inn(b):
    b.box('Harbour',0,0,.018,.682,.491,.036,.077)
    b.box('Lemon',0,0,.037,.639,.446,.009,.057)
    for s in (-1,1):
        b.pipe('Brass',[(.302*s,-.103,.03),(.367*s,-.089,.074),(.367*s,.089,.074),(.302*s,.103,.03)],.013)
        with b.at(.154*s,-.111,.04,0 if s==1 else pi):
            b.turn('Cream',0,0,[(0,.068),(.012,.091),(.022,.096),(.028,.094),(.019,.057)],14)
            with b.at(z=.016):small_cup(b,.065,.102,'Towel','CoffeeBrown')
    b.turn('MilkPitcher',0,.102,[(.041,.057),(.071,.098),(.194,.108),(.236,.082),(.247,.058)],13)
    b.turn('Harbour',0,.102,[(.241,.08),(.263,.065),(.279,.032),(.294,.016)],12)
    b.oval('Brass',0,.102,.299,.023,.021,.018)
    b.pipe('MilkPitcher',[(-.086,.107,.127),(-.139,.105,.146),(-.184,.106,.206),(-.219,.106,.224)],[.046,.036,.023,.025],11)
    with b.at(.113,.107,.157,rx=pi/2):b.band('Gold',0,0,0,.068,.014,13,6)
@inn('Luggage-Rack','Furniture','Folding oak rack with four crossed legs, webbing and brass hinges.')
def guest_rack(b):
    for x in (-.389,.389):
        for s in (-1,1):
            b.beam('Cedar',(x,.269*s,.021),(x,-.241*s,.521),.052,.049,.009)
            b.box('HotelTimber',x,s*.273,.021,.07,.088,.042,.008)
        b.rod('Brass',(x*.848,0,.282),(x*1.126,0,.282),.039,9)
    for y in (-.239,.239):b.box('Polish',0,y,.506,.944,.062,.063,.009)
    for i in range(5):
        b.box('Leather',.186*(i-2),0,.526,.081,.57,.039,.007)
        for y in (-.231,.231):b.oval('Brass',.186*(i-2),y,.545,.013,.012,.007,8,4)
@inn('Travelling-Valise','Luggage','Soft-sided overnight valise with dark gussets and a folded luggage ticket.')
def valise(b):
    body(b,'Leather',[(0,.339,.171),(.088,.385,.188),(.267,.387,.164),(.394,.302,.053),(.438,.281,.028)])
    b.box('HotelTimber',0,0,.434,.598,.065,.037,-.009)
    handles(b,.283,.445,.133,'RussetLeather',.023)
    for x in (-.209,.209):
        b.pipe('HotelTimber',[(x,-.135,.016),(x,-.166,.096),(x,-.142,.271),(x,-.041,.432),(x,.045,.432),(x,.137,.224),(x,.149,.059)],.023)
        b.box('Brass',x,-.151,.267,.043,.042,.069,.004)
    with b.at(.108,-.101,.413,rx=-.496):
        b.box('Lemon',0,0,0,.091,.014,.146,.012)
        b.box('Harbour',0,-.009,-.021,.066,.006,.062,.003)
    b.rod('Loop',(.105,-.071,.47),(.121,0,.52),.008)
def room_key(b,tag='InnBlue'):
    b.band('Brass',-.061,0,.012,.031,.008,14,5)
    b.rod('Brass',(-.033,0,.012),(.106,0,.012),.009,9)
    for x in (.069,.092):b.box('Brass',x,-.012,.012,.011,.024,.013,.002)
    b.band('Gold',-.096,.011,.012,.02,.004,12,4)
    b.oval(tag,-.137,.01,.012,.046,.032,.012,12,6)
    b.box('Cream',-.137,.01,.023,.031,.011,.004,.002)
@inn('Key-Cabinet','Display','Tall lobby cabinet with letter slots, key pegs and a single missing key.')
def keywall(b):
    locker(b,1.498,.443,.919,'HotelTimber','Cedar',2,2)
    b.box('NightWood',0,.153,1.603,1.472,.094,1.483,.012)
    b.box('Harbour',0,.101,1.591,1.359,.041,1.309,.011)
    for s in (-1,1):
        b.box('Polish',s*.721,.061,1.586,.069,.263,1.444,.011)
    for i in range(5):
        u=(i-2)*.257
        b.box('Lemon',u,.068,1.947,.169,.029,.081,.009)
        for j in range(2):
            z=1.811-.368*j
            b.rod('Brass',(u,.103,z),(u,-.043,z),.017)
            b.oval('Brass',u,-.041,z,.024,.022,.024)
            if (i,j)!=(3,1):
                with b.at(u,.021,z-.01,rx=pi/2):
                    b.band('Brass',0,0,.012,.032,.008,14,5)
                    b.rod('Brass',(0,-.031,.012),(0,-.216,.012),.009,8)
                    for y in (-.179,-.207):b.box('Brass',.018,y,.012,.033,.014,.015,.003)
                    b.oval(('Briar','Lemon','Plum')[i%3],0,-.085,.019,.035,.054,.016)
        b.box('Cedar',u,.052,1.04,.213,.213,.167,.004)
        b.box('Basting',u,-.048,1.055,.131,.041,.089,.014)
    label_plate(b,'KEYS',0,.021,2.189,1.262,.283,'HotelTimber','Lemon')
    b.box('Cedar',0,.039,2.354,1.624,.399,.089,.011)
@inn('Lobby-Handbell','Desk','Solid brass handbell with a turned walnut grip and brass finial.')
def lobby_bell(b):
    brass_bell(b,0,0,0,.11)
    b.turn('Brass',0,0,[(.302,.039),(.318,.045),(.334,.023),(.35,.014)],10)
@inn('Reception-Desk','Furniture','Front desk with three raised panels, key ledge and a guest sign.')
def reception(b):
    b.box('HotelTimber',0,0,.076,2.957,.903,.152,-.018)
    b.box('Harbour',0,0,.596,2.842,.829,.97,.012)
    for u in (-.931,0,.931):
        b.box('InnBlue',u,-.426,.551,.823,.057,.678,.021)
        b.box('Harbour',u,-.459,.551,.721,.035,.552,.027)
        b.box('Walnut',u,.387,.941,.788,.118,.123,.005)
        b.oval('Brass',u,.453,.921,.029,.028,.032,8,4)
    b.box('Brass',0,0,1.069,2.947,.86,.059,-.008)
    b.box('Cedar',0,0,1.134,3.084,.966,.112,-.021)
    label_plate(b,'RECEPTION',0,-.488,.565,1.881,.368,'HotelTimber','Lemon')
@inn('Guest-Register','Desk','An open registration book on a leather desk pad with its own fountain pen.')
def register(b):
    b.box('Leather',0,0,.019,.636,.418,.038,.019)
    with b.at(-.028,0,.037):open_book(b,'Harbour',.516,.32)
    with b.at(.273,.013,.0515,.076):
        b.rod('Iron',(0,-.124,0),(0,.116,0),.013)
        b.rod('Brass',(0,.087,0),(0,.119,0),.014)
        b.rod('Brass',(0,-.149,0),(0,-.117,0),.009)
@inn('Brass-Room-Key','Supplies','Separate guest room key and oval enamel fob on a jump ring.')
def guest_key(b):room_key(b)

@inn('Upright-Piano','Furniture','Upright drawing-room piano with a full keyboard, music ledge and three pedals.')
def upright(b):
    b.box('NightWood',0,.145,.701,1.712,.353,1.392,-.021)
    b.box('HotelTimber',0,.137,1.403,1.798,.43,.076,-.013)
    b.box('Polish',0,-.066,1.143,1.593,.131,.414,.026)
    b.box('NightWood',0,-.139,1.153,1.427,.022,.263,.021)
    b.box('HotelTimber',0,-.186,.763,1.728,.386,.157,-.013)
    b.box('Walnut',0,-.21,.958,1.073,.18,.036,.006)
    b.box('Brass',0,-.288,.97,1.063,.017,.057,.005)
    b.box('Polish',0,-.039,.362,1.491,.066,.437,.021)
    b.box('NightWood',0,-.081,.351,1.321,.027,.329,.014)
    for s in (-1,1):
        b.box('HotelTimber',.829*s,-.046,.061,.139,.718,.121,.014)
        b.box('HotelTimber',.831*s,-.217,.853,.08,.371,.193,.014)
        b.turn('Cedar',s*.818,-.279,[(.102,.063),(.172,.066),(.255,.042),(.485,.031),(.612,.069),(.728,.059)],10)
    for i in range(52):
        x=(i-25.5)*.0299
        b.box('Towel',x,-.242,.844,.0289,.267,.031,-.003)
        if i!=51 and i%7 not in (1,4):
            b.box('Ink',x+.01495,-.182,.869,.0176,.147,.041,-.003)
    for j in (-1,0,1):
        b.rod('Brass',(.121*j,.011,.114),(.137*j,-.227,.069),.018)
        b.oval('Brass',.139*j,-.236,.072,.042,.061,.019)
    b.oval('Brass',0,-.151,1.18,.194,.017,.065)
    letters(b,'ARIA',0,-.169,1.187,.074,'NightWood')
@inn('Piano-Stool','Furniture','Padded piano stool with an adjustable screw and three turned legs.')
def piano_stool(b):
    for j in range(3):
        with b.at(az=TAU*j/3):
            b.pipe('NightWood',[(.028,0,.351),(.104,0,.247),(.203,0,.092),(.254,0,.025)],[.051,.039,.037,.026],8)
            b.oval('Brass',.251,0,.025,.051,.036,.025,9,5)
    b.turn('HotelTimber',0,0,[(.218,.049),(.251,.071),(.363,.074),(.442,.029),(.475,.131),(.484,.285),(.523,.281)],13)
    for i in range(4):b.band('Brass',0,0,.37+i*.017,.07-.01*i,.009,11,4)
    b.oval('Velour',0,0,.551,.284,.283,.079,16,7)
    b.band('Lemon',0,0,.557,.279,.008)
@inn('Music-Stand','Furniture','Tripod music stand with an open two-page score and raised notes.')
def score(b):
    for x,y in ring(3):b.beam('Iron',(0,0,.231),(.353*x,.353*y,.019),.046,.045,.005)
    b.turn('Iron',0,0,[(.181,.043),(.651,.041),(.67,.054),(.731,.051),(.75,.027),(1.282,.026)],9)
    with b.at(0,0,1.276,rx=-.39):
        b.box('NightWood',0,0,0,.74,.062,.518,.012)
        b.box('HotelTimber',0,-.051,-.231,.786,.158,.061,.012)
        for s in (-1,1):
            x=s*.161
            b.box('Towel',x,-.051,.015,.319,.042,.421,.008)
            for line in range(3):
                z=(line-1)*.121
                for i in range(5):b.box('Steel',x,-.073,z+i*.014,.284,.005,.003)
                for j in range(6):
                    u=x+(j-2.5)*.045;h=z+.026+.023*sin(1.6*j+line*s)
                    b.oval('Ink',u,-.076,h,.013,.005,.009,7,4)
                    b.rod('Ink',(u+.01,-.076,h),(u+.01,-.076,h+.056),.0033,5)
@inn('Tea-Trolley','Vehicle','Two-tier brass tea trolley with a raised handle and racks for clean cups.')
def tea_trolley(b):
    for x in (-.478,.478):
        for y in (-.297,.297):
            trolley_wheel(b,x,y,.107,.107,'Iron','Brass',6,.019)
            b.rod('Brass',(x,y,.094),(x,y,.956),.024)
            b.oval('Gold',x,y,.951,.036,.036,.036)
    for h in (.257,.894):
        b.box('Walnut',0,0,h,1.046,.672,.058,-.012)
        b.box('Maple',0,0,h+.029,.988,.637,.011,.027)
        b.box('Brass',0,.307,h+.078,.984,.021,.069,.008)
    b.pipe('Brass',[(.479,-.296,.829),(.596,-.288,1.063),(.596,.289,1.063),(.478,.296,.834)],.021)
    b.rod('Polish',(.593,-.203,1.063),(.593,.203,1.063),.033)
    for i in range(3):
        with b.at((i-1)*.251,0,.29):small_cup(b,.07,.139,'Milk','Ruffle')
@inn('Tiled-Hearth','Furniture','Deep tiled fireplace with a timber mantel, brick firebox and stacked birch logs.')
def hearth(b):
    b.box('BathStone',0,0,.049,2.303,.942,.098,-.014)
    b.box('NightWood',0,.329,.795,2.161,.149,1.416,.014)
    for s in (-1,1):
        x=s*.884
        b.box('Harbour',x,.063,.787,.337,.613,1.417,.016)
        for i in range(8):
            b.box(('MistedBlue','Quilt')[i%2],x,-.249,.198+.151*i,.29,.033,.142,.011)
            b.oval('Lemon',x,-.268,.198+.151*i,.029,.008,.027,7,4)
        b.box('NightWood',x*1.211,.077,.763,.08,.811,1.391,.011)
        b.rod('Iron',(.555*s,-.317,.098),(.555*s,-.317,.473),.033)
        b.oval('Brass',s*.555,-.314,.474,.054,.052,.062)
    for j in range(8):
        for k in range(4):
            b.box(('Russet','Clinker','NightWood')[(j+k)%3],(k-1.5)*.355,.245,.157+.131*j,.351,.068,.127,.006)
    b.box('Walnut',0,.025,1.323,2.142,.681,.319,.014)
    b.box('HotelTimber',0,.031,1.524,2.336,.871,.148,-.017)
    b.box('Harbour',0,-.329,1.321,1.873,.067,.196,.017)
    for i in range(5):
        y=.03-.138*(i%3)
        z=.184+i//3*.161
        b.rod('Bark',(-.49,y,z),(.49,y,z),.092,9)
        b.rod('Birch',(-.499,y,z),(.499,y,z),.069,10)
    b.rod('Iron',(-.56,-.318,.301),(.56,-.318,.301),.026)
    for i in range(7):b.rod('Iron',((i-3)*.152,-.315,.084),((i-3)*.152,-.315,.304),.017)
@inn('Chess-Table','Furniture','A mid-game position on an inlaid chessboard with two captured pieces on the rim.')
def chess(b):
    b.turn('HotelTimber',0,0,[(0,.317),(.07,.312),(.118,.166),(.241,.076),(.313,.124),(.417,.077),(.609,.092),(.697,.196)],14)
    b.box('Cedar',0,0,.71,.996,.866,.077,-.011)
    d=.089
    for j in range(8):
        for i in range(8):
            b.box(('Basting','HotelTimber')[(i+j)%2],(i-3.5)*d,(j-3.5)*d,.75,d,d,.014)
    for c,s,layout in [('Cream',1,[(0,0,1),(1,2,2),(3,0,3),(6,0,4),(5,0,1),(0,1,0),(1,1,0),(3,3,0),(5,1,0),(6,1,0),(7,1,0)]),
                     ('Ink',-1,[(0,0,1),(2,0,2),(3,0,4),(4,0,3),(5,3,2),(7,0,1),(1,1,0),(2,1,0),(3,2,0),(4,3,0),(6,2,0),(7,1,0)])]:
        for u,v,j in layout+[(8.28,4,0)]:
            x=(u-3.5)*d*s;y=(v-3.5)*d*s
            z=.757 if u<=7 else .7485
            h=z+.074+j*.014
            b.turn(c,x,y,[(z,.028),(z+.018,.03),(z+.031,.018),(h-.022,.013),(h-.014,.022)],9)
            if j==1:b.box(c,x,y,h,.049,.049,.033,.004)
            else:b.oval(c,x,y,h,.024,.024,.027,8,4)
            if j==4:b.rod('Brass',(x,y,h+.02),(x,y,h+.043),.007)
@inn('Runner-Rug','Textiles','Long entrance runner with a diamond border, fringes and woven centre stripes.')
def rug(b):
    b.box('Velour',0,0,.009,1.138,3.834,.018,.021)
    b.box('Silk',0,0,.018,1.003,3.677,.005,.014)
    b.box('Briar',0,0,.021,.956,3.62,.005,.011)
    b.box('Velour',0,0,.024,.777,3.394,.004,.011)
    for i in range(9):
        with b.at(0,(i-4)*.369,.026,pi/4):
            b.box('Plaid',0,0,0,.231,.231,.005)
            b.box('Briar',0,0,.002,.169,.169,.006)
            b.box('Ruffle',0,0,.005,.079,.079,.005)
    for s in (-1,1):
        for j in range(32):b.rod('Ruffle',((j-15.5)*.034,1.9*s,.011),((j-15.5)*.034,1.986*s,.011),.008,5)


def lake_surface(b):
    b.block('LakeDepth',0,3,0,3,-.345,-.187)
    b.block('LakeSide',.001,2.999,.001,2.999,-.189,-.139)
    b.block('PoolWater',0,3,0,3,-.14,-.118)
    for x,y,d in [(.43,.87,.17),(1.502,1.414,.144),(1.266,2.674,.217),(2.612,.584,.154),(2.22,2.034,.231),(.179,2.253,.089)]:
        b.oval('Shallow',x,y,-.124,d,.037,.008,8,4)
        b.oval('Ripple',x+.101,y+.034,-.119,.085,.013,.003,9,4)
@floor_tile
@inn('Cove-3x3','Ground','Small cove tile. The waterline and boat support are 118 mm below the paving.',(3,3))
def cove(b):lake_surface(b)
@floor_tile
@inn('Jetty-3x3','Ground','Wooden landing on the matching water tile, paved height along the centreline. Run along local Y.',(3,3))
def jetty(b):
    lake_surface(b)
    for x in (.789,2.211):
        b.block('NightWood',x-.081,x+.081,.004,2.996,-.202,-.041)
        for y in (.291,2.709):
            b.turn('Dock',x,y,[(-.223,.13),(.061,.122),(.313,.101)],11)
            b.band('Tarnished',x,y,.234,.11,.012,11)
            b.turn('Maple',x,y,[(.311,.096),(.32,.098)],11)
            for j in range(3):b.band('Loop',x,y,.091+j*.024,.117,.014,12,5)
    for i in range(14):
        y=(i+.5)*3/14
        b.box(('Cedar','Larch','Oak','Dock','Cedar','Dock')[i%6],1.5,y,-.036,1.763,.208,.072,.008)
        for u in (.855,2.145):b.oval('NightWood',u,y,-.003,.017,.017,.004,7,4)
@inn('Rowing-Skiff','Vehicle','Four-metre rowing skiff at the waterline with gunwales, thwarts, a bow seat and two oars.')
def skiff(b):
    pts=[(-1.882,.401,.393),(-1.443,.563,.347),(-.895,.698,.323),(-.283,.756,.312),
        (.449,.747,.309),(.981,.639,.352),(1.56,.413,.419),(1.991,.041,.527)]
    for s in (-1,1):
        b.loft('Cove',[[(x,y*s,t) for y,t in [(w*.644,0),(w*.847,h*.357),(w,.953*h),(w*.943,.959*h),(w*.765,.32*h),(w*.532,.044)]]
                  for x,w,h in stations_between(pts,9)])
        b.pipe('Cream',[(x,w*s,h*.932) for x,w,h in pts],.034,8)
        b.pipe('Ruffle',[(x,w*.918*s,h*.594) for x,w,h in pts],.012,7)
        b.pipe('NightWood',[(x,w*s,h*1.037) for x,w,h in pts],.021,8)
    b.slab('Dock',[(x,-w*.688) for x,w,h in pts]+[(x,w*.688) for x,w,h in pts[::-1]],0,.06)
    for x,w,h in pts[1:-1]:
        b.pipe('Maple',[(x,-w*.964,h*.961),(x,-w*.809,h*.311),(x,-w*.53,.062),(x,w*.53,.062),
             (x,w*.809,h*.311),(x,w*.964,h*.961)],.026,7)
    b.box('HotelTimber',-1.862,0,.181,.086,.779,.357,.014)
    b.box('Ruffle',-1.854,0,.357,.086,.838,.061,.007)
    b.turn('Polish',1.972,0,[(.018,.051),(.364,.069),(.579,.05)],10)
    for x,w in ((-1.363,.99),(-.119,1.39),(1.013,1.112)):b.box('Maple',x,0,.224,.301,w,.073,.009)
    for s in (-1,1):
        with b.at(-.041,.198*s,.28,-s*.064):
            b.rod('Polish',(-1.363,0,0),(1.286,0,0),.026)
            b.slab('Cream',[(.803,-.027),(1.091,-.108),(1.564,-.102),(1.621,-.071),(1.62,.069),(1.543,.102),(1.029,.102),(.84,.032)],-.018,.018)
            b.rod('Cove',(-1.387,0,0),(-1.111,0,0),.034)
        b.turn('Brass',-.388,.741*s,[(.301,.051),(.373,.05),(.404,.023)],9)
@inn('Mooring-Cleat','Waterfront','Quay bollard with a coiled line and copper cap.')
def mooring(b):
    b.box('InnBlue',0,0,.041,.707,.526,.082,.046)
    b.turn('Iron',0,0,[(.067,.209),(.114,.187),(.153,.125),(.333,.129),(.39,.215),(.421,.219)],12)
    b.turn('Copper',0,0,[(.414,.208),(.445,.212),(.463,.159)],12)
    for i in range(4):b.band('Loop',0,0,.139+i*.054,.149,.029,15,6)
    b.pipe('Loop',[(0,-.151,.194),(.223,-.192,.107),(.459,-.116,.028),(.543,.203,.027),(.421,.461,.028)],.027,7)
    for i in range(3):b.band('Loop',.216,.586,.027,.179+.051*i,.027,15,6)
@inn('Life-Ring','Waterfront','Red and white ring buoy with a grab rope mounted on a weatherproof sign board.')
def ring_buoy(b):
    for x in (-.291,.291):
        b.box('DeepFir',x,0,.803,.108,.141,1.606,.011)
        b.box('Copper',x,0,.056,.183,.205,.112,.023)
    b.box('Harbour',0,-.077,1.107,1.057,.089,1.168,.026)
    with b.at(0,-.19,1.084,rx=pi/2):
        b.band('Poppy',0,0,0,.369,.092,28,9)
        b.band('Loop',0,0,0,.497,.019,24,6)
        for j in range(4):
            with b.at(az=j*pi/2+.28):
                b.pipe('Linen',[(.369*cos(i*.079),.369*sin(i*.079),0) for i in range(-2,3)],.098,9)
                b.rod('Linen',(.414,0,0),(.503,0,0),.022)
                b.rod('Brass',(.356,0,-.141),(.356,0,-.059),.032)
@inn('Inn-Lantern','Sign','Double-sided lodging sign with a suspended lantern and carved post.',lights=((.296,0,2.492,6.4),))
def sign_inn(b):
    b.turn('InnBlue',-.419,0,[(0,.221),(.081,.211),(.143,.127),(.821,.079),(.937,.064),(3.123,.063),(3.213,.081)],12)
    b.oval('Brass',-.419,0,3.276,.101,.097,.102)
    b.box('HotelTimber',.014,0,3.025,1.109,.128,.119,.009)
    b.beam('Brass',(-.421,0,2.558),(-.026,0,3.023),.051)
    b.rod('Brass',(.296,0,3.047),(.296,0,2.789),.024)
    b.turn('InnBlue',.296,0,[(2.247,.121),(2.314,.181),(2.354,.174)],8)
    b.turn('Lemon',.296,0,[(2.347,.155),(2.668,.199)],8)
    b.turn('Harbour',.296,0,[(2.661,.217),(2.706,.223),(2.814,.063)],8)
    for x,y in ring(8):b.rod('Brass',(.296+x*.15,y*.15,2.332),(.296+.206*x,.206*y,2.672),.013)
    for a in (0,pi):
        with b.at(.027,0,1.776,a):
            placard(b,'INN',0,-.037,0,1.114,.651,'InnBlue','Lemon','Brass',.56)
@inn('Veranda-Table','Furniture','Round terrace table with painted stretcher legs, a border and alternating slats.')
def bistro_inn(b):
    for x,y in ring(4):
        b.pipe('InnBlue',[(.476*x,.476*y,.029),(.388*x,.388*y,.066),(.107*x,.107*y,.392),(.326*x,.326*y,.769)],.034,8)
        b.oval('Harbour',.473*x,.473*y,.031,.057,.055,.031)
    b.band('Brass',0,0,.376,.132,.019)
    b.turn('Harbour',0,0,[(.731,.627),(.8,.624)],24)
    b.band('Lemon',0,0,.793,.591,.013,24,6)
    for j in range(-5,6):
        a=j*.103;width=2*sqrt(.572**2-(abs(a)+.046)**2)
        b.box('MilkPitcher' if j%2 else 'Towel',0,a,.799,width,.097,.026,.016)
