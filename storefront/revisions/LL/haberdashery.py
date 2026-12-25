"""Pattern, cut, stitch and fit. Original miniature clothes, trims and shop fixtures."""
from tailors import *
PALETTE.update(Chintz='B34454',BerryLining='722E42',VioletSilk='91698B',VelvetBlue='34556A',GoldSilk='CEA757',
    CoatCheck='354952',Basting='EAD7A3',TailorPaper='DDB782',PinkChalk='E7A490',Satin='E7A69D',
    Spool='894733',Pleat='644364',Herringbone='55626A',Boutique='8A354C',BowTie='B17136')
def base_stand(b,h=1.33):
    b.turn('Walnut',0,0,[(0,.263),(.041,.258),(.089,.126),(.18,.069),(h,.043)],12)
    b.band('Gold',0,0,.131,.084,.013)
def made_dress(b,cloth='Chintz',trim='Lace'):
    # Centre front and back darts, tucked waist, soft fluting at the hem.
    rows=[]
    for z,w,d,q in [(0,.351,.316,.019),(.039,.359,.319,.019),(.382,.276,.233,.014),(.644,.176,.136,.004),
             (.745,.171,.116,.003),(.858,.224,.157,.003),(.996,.246,.144,.009),(1.058,.204,.109,.004),(1.112,.078,.066,.001)]:
        rows.append([((w+q*cos(i*TAU/3))*cos(i*TAU/30),(d+q*cos(i*TAU/3))*sin(i*TAU/30),z) for i in range(30)])
    b.loft(cloth,rows,True)
    rib(b,trim,.683,.182,.133,.018)
    rib(b,trim,1.084,.148,.101,.023)
    for s in (-1,1):
        b.oval(cloth,.217*s,-.01,.968,.104,.139,.14,13,7)
        b.oval(trim,.047*s,-.135,.681,.06,.041,.039)
    for j in range(4):b.oval('Brass',0,-.138-.014*sin(j*.92),.781+j*.064,.012,.014,.013,8,4)
    b.oval('Brass',0,-.163,.684,.028,.018,.024)
def blazer(b,cloth='VelvetBlue',trim='Briar'):
    body(b,cloth,[(0,.226,.147),(.024,.234,.153),(.301,.211,.139),(.537,.272,.142),(.597,.251,.127),(.671,.089,.068)],19)
    for s in (-1,1):
        b.pipe(cloth,[(s*.206,0,.524),(s*.271,0,.481),(s*.333,-.024,.258),(s*.328,-.081,.027)],[.093,.098,.086,.071],12)
        b.oval('Cream',s*.327,-.08,.029,.07,.074,.038)
        b.profile('Linen',[(0,.312),(.126*s,.614),(.09*s,.638),(0,.599)],-.147,-.074)
        b.profile(trim,[(0,.292),(.114*s,.628),(.167*s,.536),(.132*s,.478),(.177*s,.431)],-.16,-.106)
        b.box('Herringbone',.141*s,-.107,.163,.119,.052,.044,.006)
        b.oval('Briar',.041*s,-.163,.568,.049,.021,.031)
    for j in range(3):b.oval('Gold',0,-.147,.099+j*.081,.013,.01,.013)
@tailor('Curtained-Fitting-Room','Structure','A corner fitting booth with a rail, tied-back curtain and built-in corner shelf.')
def booth_t(b):
    for s in (-1,1):
        b.box('Briar',s*.862,0,1.297,.083,1.634,2.594,.017)
        b.box('Linen',s*.832,0,1.297,.041,1.384,2.323,.018)
    b.box('Mahogany',0,.771,1.293,1.732,.104,2.586,.013)
    b.box('PinkChalk',0,.724,1.259,1.644,.046,2.41,.017)
    b.box('Walnut',-.521,.522,.808,.622,.391,.108,.011)
    b.rod('Brass',(-.967,-.739,2.464),(.968,-.739,2.464),.034)
    for i in range(8):
        x=-.76+.126*i
        b.pipe('SewingRed' if i%2 else 'Satin',[(x,-.737,2.477+.006*(i%2)),(x,-.694,2.208),
                (-.69+.041*i,-.716,.996),(-.73+.073*i,-.714,.233),(-.726+.09*i,-.733,.086)],
                [.081,.089,.052,.072,.091],11)
    b.box('Lace',-.55,-.703,.995,.431,.157,.073,.033)
    label_plate(b,'FITTING',0,-.767,2.504,1.152,.224,'Briar','Cream')
@tailor('Cheval-Mirror','Furniture','Tilting full-length mirror with blue-grey inlay and brass hinge pins.')
def cheval(b):
    for s in (-1,1):
        x=s*.566
        b.turn('Mahogany',x,0,[(0,.069),(.269,.073),(.322,.046),(1.317,.047),(1.451,.079)],11)
        b.box('Mahogany',x,0,.054,.161,.741,.108,.031)
        b.rod('Brass',(x*1.171,0,1.157),(x*.727,0,1.157),.031)
    b.box('Walnut',0,0,.217,1.272,.091,.073,.013)
    with b.at(0,0,1.163,rx=-.111):
        b.box('Mahogany',0,0,0,.938,.116,1.767,.041)
        b.box('Silver',0,-.061,0,.844,.022,1.667,.04)
        for s in (-1,1):b.box('Brass',s*.429,-.065,0,.027,.017,1.71,.006)
        for x in (-.24,-.151):
            b.beam('CloudBlue',(x,-.077,.275),(x+.301,-.077,.773),.032,.014)
@tailor('Cutting-Table','Furniture','Cutting table with a ruled leading edge, spare shelf and long scissors drawer.')
def cutting_table(b):
    board(b,0,0,2.754,1.187,.934,'Maple','Walnut',.113,True,True)
    b.box('Clinker',0,0,.211,2.593,1.012,.071,.009)
    b.box('Basting',0,-.544,.936,2.611,.081,.016,.004)
    for j in range(51):b.box('Walnut',(j-25)*.051,-.553,.944,.005,.057 if not j%5 else .034,.006)
@tailor('Fabric-Bolts','Furniture','Shop rack with seven upright bolts and four partially rolled textiles.')
def bolts(b):
    rows=shelves(b,2.032,.571,2.064,2,'Briar','Clinker',1,True)
    for k in range(7):
        x=(k-3)*.257
        h=.712+.106*cos(k)
        b.turn('Dune',x,0,[(.111,.052),(.112+h+.036,.05)],11)
        b.turn(('Briar','Satin','TailorBlue','HoneySilk','Felt','VioletSilk','CoralSilk')[k],x,0,[(.111,.118),(.111+h,.117)],13)
        for z in (.32,.39):b.band('Linen',x,0,z,.119,.006,14)
    for j in range(4):
        x=.439*(j-1.5)
        for i in range(3):
            b.box(('GoldSilk','VelvetBlue','Lace','Cherry','BerryLining')[(j+2*i)%5],
                x,-.084,rows[1]+.058+.106*i,.393,.377,.119,-.026)
        b.rod('Basting',(x,-.198,rows[1]+.438),(x,.177,rows[1]+.438),.117,12)
        b.rod('Walnut',(x,-.241,rows[1]+.438),(x,-.176,rows[1]+.438),.054,11)
PALETTE.update(CoralSilk='CF6B59')
@tailor('Bobbin-Chest','Furniture','Twenty labelled haberdashery drawers, with a brass sample on each drawer.')
def chest_t(b):
    locker(b,1.617,.513,1.297,'Walnut','Briar',5,4)
    for j in range(5):
        for i in range(4):
            u=(j-2)*.288;z=.149+(i+.5)*.266
            b.box('Basting',u,-.274,z+.068,.136,.023,.053)
            b.rod(('Briar','Felt','TailorBlue','CoralSilk','VioletSilk')[j],(u,-.285,z+.063),(u,-.309,z+.063),.023)
@tailor('Tea-Dress','Fashion','A fluted crimson tea dress on a turned window stand.')
def dress(b):
    base_stand(b,1.786)
    with b.at(z=.577):made_dress(b)
    b.oval('Brass',0,0,1.778,.053,.053,.057)
@tailor('Evening-Coat','Fashion','Velvet dinner jacket, contrast lapels and a bow on a display stand.')
def suit(b):
    base_stand(b,1.721)
    with b.at(z=.961):blazer(b)
    b.oval('Brass',0,0,1.733,.052,.052,.05)
@tailor('Garment-Rail','Furniture','Brass garment rail with a dress, jacket and spare hanger.')
def rail_t(b):
    for s in (-1,1):
        x=1.174*s
        b.turn('Mahogany',x,0,[(0,.062),(.176,.063),(.266,.041),(2.245,.039),(2.326,.056)],10)
        b.box('Mahogany',x,0,.102,.109,.732,.114,.009)
    for z in (.177,2.203):b.rod('Brass',(-1.214,0,z),(1.214,0,z),.048)
    for u in (-.693,.247,.823):
        with b.at(u,0,2.251,.42 if u<.641 else 1.211):
            b.pipe('Brass',[(-.093,0,-.084),(-.059,0,.046),(.033,0,.061),(.077,0,-.027),(0,0,-.147),(0,0,-.227)],.016,7)
            b.pipe('Polish',[(0,0,-.354),(-.271,0,-.354),(-.296,0,-.346),(-.301,0,-.329),(-.284,0,-.311),
                (-.057,0,-.2),(0,0,-.185),(.057,0,-.2),(.284,0,-.311),(.301,0,-.329),
                (.296,0,-.346),(.271,0,-.354),(0,0,-.354)],.017,8)
            if u<0:
                with b.at(z=-1.326):made_dress(b,'VioletSilk','Satin')
            if .1<u<.6:
                with b.at(z=-.9):blazer(b,'Felt','Herringbone')
@tailor('Fabric-Wagon','Vehicle','Wheeled carrier with turned ends and upright rolls of furnishing cloth.')
def cloth_cart(b):
    for s in (-1,1):
        for q in (-1,1):
            trolley_wheel(b,s*.601,q*.341,.126,.126,'Iron','Brass',6,.021)
            b.box('Mahogany',s*.601,q*.341,.592,.081,.069,.928,.006)
        b.box('Walnut',s*.601,0,.988,.078,.719,.074,.007)
        b.box('Briar',0,s*.311,.718,1.306,.077,.113,.011)
    b.box('Walnut',0,0,.286,1.388,.733,.116,.02)
    for j in range(4):
        x=(j-1.5)*.276;h=1.178+.171*sin(2*j)
        b.turn(('Chintz','Basting','TailorBlue','Felt')[j],x,0,[(.328,.133),(h,.133)],12)
        b.turn('Dune',x,0,[(h-.029,.047),(h+.044,.047)],11)
@tailor('Folding-Counter','Furniture','Polished counter with low display cubbies for folded orders.')
def tailor_counter(b):
    shelves(b,1.947,.695,1.042,2,'Briar','Cedar',3)
    for x in (-.613,0,.613):
        b.box('TailorPaper',x,0,.664,.497,.427,.287,.027)
        b.box('Walnut',x,-.222,.664,.216,.026,.083)
        b.box('Basting',x,-.237,.664,.164,.007,.052)
@tailor('Ironing-Board','Furniture','Narrow tapered ironing board on a jointed scissor frame.')
def ironing(b):
    for y in (-.136,.136):
        for s in (-1,1):b.beam('Walnut',(.504*s,y,.024),(-.521*s,y,.991),.062,.059)
        b.rod('Brass',(0,y*.67,.506),(0,y*1.449,.506),.044,9)
    b.slab('Lace',[(-.79,-.069),(-.524,-.237),(.776,-.237),(.776,.237),(-.524,.237),(-.79,.069)],.93,1.029)
@tailor('Foot-Pouf','Furniture','Low tufted stool for the fitting room.')
def pouf(b):
    for x,y in ring(4):b.rod('Walnut',(.301*x,.301*y,.019),(.243*x,.243*y,.246),.034)
    b.turn('Walnut',0,0,[(.139,.293),(.204,.334)],14)
    b.turn('Briar',0,0,[(.194,.331),(.268,.346),(.436,.335)],17)
    b.oval('OldVelvet',0,0,.421,.351,.345,.097,17,7)
    b.band('TailorGold',0,0,.39,.345,.012,17)
    b.oval('Briar',0,0,.507,.025,.024,.016)
@tailor('Measurement-Stand','Equipment','Full-height measuring stick with a sliding square and marked increments.')
def measure_t(b):
    b.turn('Walnut',0,0,[(0,.215),(.056,.207),(.084,.116)],10)
    b.box('Maple',0,0,1.079,.121,.072,2.141,.013)
    for j in range(39):b.box('Walnut',-.021,-.036,.133+j*.051,.078 if not j%5 else .041,.012,.007)
    b.box('Brass',0,0,1.717,.169,.113,.121,.013)
    b.box('Polish',.223,0,1.708,.619,.129,.056,.011)

@tailor('Charcoal-Iron','Tools','Hinged, vented pressing iron with a wooden handle and a brass catch.')
def press_t(b):
    sole=[(-.158,0),(-.088,-.061),(.016,-.081),(.125,-.071),(.136,.07),(.014,.081),(-.087,.061)]
    b.slab('Steel',sole,0,.021)
    b.slab('Iron',[(x*.93,y*.93) for x,y in sole],.016,.103)
    b.slab('CastIron',sole,.101,.123)
    for s in (-1,1):
        for j in range(5):
            b.oval('Black',-.055+.038*j,s*(.063+.01*sin(.79*j)),.077,.01,.006,.014,7,4)
    b.pipe('Brass',[(-.086,0,.114),(-.069,0,.198),(.087,0,.198),(.103,0,.114)],.011,8)
    b.rod('Walnut',(-.072,0,.198),(.088,0,.198),.023,11)
    b.oval('Brass',-.14,0,.108,.02,.015,.03,9,5)
@tailor('Hand-Crank-Machine','Equipment','Compact seam machine in a wood carrying base with a side crank and top reel.')
def handcrank(b):
    b.box('Walnut',0,0,.043,.496,.279,.086,-.015)
    b.box('Polish',0,0,.083,.518,.287,.021,.022)
    b.box('Felt',0,0,.097,.427,.215,.015,.029)
    b.profile('Felt',[(-.171,.193),(-.094,.193),(-.073,.247),(.039,.247),(.064,.216),(.074,.151),
        (.029,.099),(.195,.099),(.172,.183),(.166,.295),(.122,.331),(-.146,.331),(-.171,.304)],-.048,.048)
    b.rod('Brass',(-.117,-.048,.276),(.093,-.048,.276),.009)
    b.rod('Pewter',(-.133,0,.104),(-.133,0,.364),.009)
    b.box('Silver',-.124,0,.107,.117,.109,.011,.009)
    spool(b,.075,0,.328,.026,.067,'Briar')
    b.rod('Briar',(.074,-.019,.383),(-.133,-.009,.351),.003)
    b.rod('Bronze',(.111,0,.261),(.241,0,.261),.014)
    with b.at(.223,0,.261,pi/2):
        hand_wheel(b,0,0,0,.081,'CastIron',5,.011)
    b.rod('Brass',(.239,0,.261),(.252,-.063,.249),.008)
    b.rod('Walnut',(.249,-.064,.249),(.309,-.064,.249),.015)
@tailor('Unrolled-Tweed','Textiles','A half-unrolled bolt with narrow gold stripes and a cut selvedge.')
def bolt_t(b):
    b.box('TailorBlue',.023,0,.006,.925,.913,.012,.005)
    b.rod('TailorBlue',(-.396,-.457,.102),(-.396,.457,.102),.101,17)
    b.rod('TailorPaper',(-.396,-.474,.102),(-.396,.474,.102),.046,12)
    for j in range(4):
        y=(-.421,-.386,.386,.421)[j]
        b.box('HoneySilk',.023,y,.012,.915,.013,.005)
        with b.at(-.396,y,.102,rx=pi/2):
            b.band('HoneySilk',0,0,0,.099,.003,20,4)
@tailor('Silk-Rack','Display','Three ascending steps of coloured thread, one reel missing.')
def silk_t(b):
    shades=['Briar','Chintz','Cherry','TailorBlue','Satin','VioletSilk','Delft','Felt','Basil','Mint','Maize','TailorGold','Cream','Claret']
    for j in range(3):
        y=(j-1)*.154; h=.057+.107*j
        b.box('Cedar',0,y,h/2,.732,.156,h,.009)
        for i in range(5):
            x=(i-2)*.135
            b.rod('Birch',(x,y,h-.024),(x,y,h+.126),.016)
            if i!=3 or j!=1:spool(b,x,y,h,.058,.159,shades.pop(0))
@tailor('Cloche-Hat','Fashion','Felt cloche with a triple silk rosette on a millinery stand.')
def hat_t(b):
    b.turn('Polish',0,0,[(0,.137),(.026,.143),(.067,.052),(.337,.031),(.384,.081),(.397,.106)],11)
    body(b,'Plum',[(.342,.215,.246),(.374,.197,.227),(.389,.156,.18),(.517,.153,.163),(.571,.107,.112),(.594,.035,.048)])
    rib(b,'Briar',.412,.151,.18,.024)
    for j in range(3):
        x=.118+.031*cos(j*2.095);y=-.128+.024*cos(j*2.095);z=.42+.032*sin(j*2.095)
        b.oval(('Rose','Cream','Satin')[j],x,y,z,.044,.046,.045,11,6)
        b.oval('Gold',x+.022,y-.026,z,.014,.015,.016)
@tailor('Straw-Bonnet','Fashion','A woven summer bonnet with broad brim, braid and tied ribbons.')
def bonnet(b):
    body(b,'Basting',[(0,.234,.211),(.026,.271,.249),(.039,.269,.246),(.05,.151,.139),
       (.108,.15,.138),(.16,.134,.124),(.184,.086,.069),(.186,.018,.02)],23)
    for u in (.16,.189,.218,.25):
        rib(b,'GoldSilk',.047,u,u*.919,.005)
    rib(b,'Chintz',.081,.149,.138,.019)
    for s in (-1,1):
        b.oval('Chintz',s*.041,-.157,.08,.046,.026,.031)
        b.slab('SewingRed',[(0,-.15),(s*.047,-.15),(s*.129,-.229),(s*.079,-.214)],.036,.06)
    b.oval('Briar',0,-.166,.077,.022,.021,.024)
def button_t(b,x,y,z,r,col):
    b.turn(col,x,y,[(z,r),(z+.009,r),(z+.011,r*.946)],10)
    b.band(col,x,y,z+.01,r*.816,.0026,11,4)
    for s in (-1,1):b.oval('Walnut',x+s*r*.254,y,z+.011,.0021,.0021,.001,6,4)
@tailor('Button-Card','Supplies','Card of coordinated coat buttons, with a vacant spot and printed rule.')
def buttons_t(b):
    b.box('Linen',0,0,.004,.159,.217,.008,.007)
    b.box('Briar',0,.082,.008,.142,.022,.003,.002)
    for i in range(3):
        for j in range(4):
            if (i,j)!=(2,0):
                button_t(b,(i-1)*.047,j*.042-.081,.008,.017,('Briar','SewingRed','ShellPink')[i])
@tailor('Tailor-Shears','Tools','Large brass-handled shears in a partly open pose with a central screw.')
def shears_t(b):
    for i in range(2):
        with b.at(-.043,0,.014+i*.005,.154 if i else -.154):
            b.slab('Steel',[(-.066,-.011),(.171,-.011),(.202,.004),(-.049,.023)],-.006,.001)
            b.rod('Brass',(-.066,0,0),(-.035,0,0),.011)
            b.band('Brass',-.098,.017 if i else -.017,0,.034,.009,15,6)
    b.turn('Brass',-.042,0,[(.004,.012),(.023,.012),(.026,.018),(.031,.016)],10)
def cushion_t(b):
    for i,(x,y) in enumerate(ring(6)):
        b.oval('Chintz',.036*x,.036*y,.043,.045,.044,.04,10,6)
        b.oval('Olive',.02*x,.02*y,.08,.023,.021,.009,8,4)
        b.rod('Silver',(.04*x,.04*y,.052),(.071*x,.071*y,.107),.0019,5)
        b.oval(('Gold','Cream','TailorBlue')[i%3],.071*x,.071*y,.107,.006,.006,.006,8,4)
    b.turn('Basil',0,0,[(.071,.008),(.103,.005)],8)
@tailor('Tomato-Pincushion','Tools','Six-lobed tomato cushion with coloured glass pinheads.')
def tomato(b):
    cushion_t(b)
@tailor('Marking-Chalk','Tools','Three pieces of dressmaking chalk in a shallow wooden tray.')
def chalk_t(b):
    b.box('Walnut',0,0,.013,.271,.149,.026,.021)
    b.box('Cedar',0,0,.026,.254,.131,.005,.018)
    for i in range(3):
        with b.at((i-1)*.079,0,.028,.214*i-.308):
            b.slab(('PinkChalk','Cream','CloudBlue')[i],[(-.032,-.041),(.029,-.043),(.036,-.032),(.011,.044),(-.018,.041)],0,.019)
@tailor('Sewing-Box','Equipment','Open compartmented workbox stocked with reels, pins and a pocket for needles.')
def kit_t(b):
    w=.518;d=.321
    b.box('Cedar',0,0,.023,w,d,.046,.015)
    for s in (-1,1):
        b.box('Walnut',0,s*.149,.098,w-.005,.021,.136,.004)
        b.box('Polish',s*.246,0,.096,.025,d-.005,.142,.007)
    b.box('Maple',-.011,0,.089,.021,.296,.115)
    b.box('Brass',0,-.164,.126,.057,.014,.052,.004)
    for j,c in enumerate(('Lace','VioletSilk','Briar','GoldSilk')):
        spool(b,-.169+.098*(j%2),-.056+.108*(j//2),.046,.046,.142,c)
    with b.at(.119,-.011,.043):cushion_t(b)
    with b.at(0,.149,.158,rx=-.217):
        b.box('Walnut',0,0,.155,w,.041,.324,.012)
        b.box('Chintz',0,-.021,.16,.471,.013,.279,.024)
        b.box('Briar',0,-.032,.116,.381,.016,.094,.012)
        for i in range(7):b.rod('Steel',(-.144+i*.048,-.031,.108),(-.152+i*.049,-.031,.24),.003,5)
@tailor('Darning-Mushroom','Tools','Turned maple support for sock mending, with a painted cap.')
def darn_t(b):
    b.turn('Maple',0,0,[(0,.031),(.021,.035),(.057,.026),(.131,.019),(.152,.054)],12)
    b.turn('Chintz',0,0,[(.146,.064),(.164,.077),(.181,.069),(.2,.038),(.203,.018)],15,True)
    for i,(u,v) in enumerate(ring(6)):
        b.oval('Lace',u*.05,v*.05,.19,.01,.011,.007,8,4)
@tailor('Embroidery-Hoop','Tools','Linen in a tightening hoop with a sprig of cross-stitched flowers.')
def hoop(b):
    b.turn('Maple',0,0,[(0,.173),(.031,.172)],24)
    b.turn('Linen',0,0,[(.024,.168),(.033,.164)],24)
    b.box('Brass',.013,.176,.019,.078,.026,.022,.004)
    b.rod('Pewter',(-.041,.19,.018),(.061,.19,.018),.007)
    for i in range(8):
        for s in (-1,1):b.rod('Felt',(-.006+s*.007,-.116+i*.023,.034),(-.006-s*.007,-.095+i*.023,.034),.0037,5)
    for x,y in ((-.005,.078),(-.049,.026),(.042,-.019)):
        for u,v in ring(6):b.oval('Chintz',x+.025*u,y+.025*v,.034,.012,.013,.006,7,4)
        b.oval('Gold',x,y,.035,.016,.015,.009,8,5)
        if abs(x)>.02:b.rod('Felt',(x,y,.034),(0,y-.048,.034),.005,6)

@tailor('Swatch-Fan','Supplies','Fan of upholstery swatches with a brass eyelet and woven edging.')
def swatch_fan(b):
    for i,c in enumerate(('Briar','Chintz','Maize','Basil','TailorBlue','VioletSilk','Satin')):
        with b.at(-.129,0,.009*i,(i-3)*.226):
            b.box(c,.103,0,.005,.287,.097,.01,.009)
            b.box('Lace',.224,0,.009,.023,.095,.004)
    b.turn('Brass',-.129,0,[(0,.011),(.072,.012),(.073,.02),(.079,.019)],12)
@tailor('Paper-Pattern','Supplies','Bodice front paper pattern with darts, seam marks and two small brass weights.')
def pattern_t(b):
    shape=[(-.229,-.281),(.231,-.274),(.186,.091),(.132,.144),(.116,.249),(.027,.28),
           (.016,.231),(-.047,.196),(-.127,.214),(-.162,.254),(-.229,.244)]
    b.slab('TailorPaper',shape,.0,.007)
    for i in (0,1,8,9):
        p=Vector(shape[i]);q=Vector(shape[(i+1)%len(shape)])
        for j in range(6):
            start=p.lerp(q,(j+.1)/6)*.951;end=p.lerp(q,(j+.66)/6)*.951
            b.rod('Briar',(*start,.007),(*end,.007),.002,5)
    for u in (-.129,.106):
        b.pipe('Walnut',[(u-.021,-.241,.007),(u,-.039,.007),(u+.021,-.241,.007)],.0028,5)
    for x,y in ((-.164,.091),(.157,-.19)):
        b.turn('Brass',x,y,[(.007,.039),(.018,.042),(.033,.022),(.043,.019)],10)
def folded_shirt(b,c='Lace'):
    b.box(c,0,0,.039,.37,.416,.078,-.021)
    b.box(c,0,0,.078,.037,.375,.009,.003)
    for i in range(4):b.oval('Pearl',0,.043-i*.066,.084,.01,.009,.005,7,4)
    b.box(c,-.086,.029,.079,.087,.082,.012,.009)
    for s in (-1,1):
        b.slab(c,[(s*.015,.114),(s*.073,.034),(s*.109,.131),(s*.082,.174)],.077,.118)
        b.rod('Basting',(s*.017,.116,.115),(s*.071,.038,.115),.004,5)
@tailor('Folded-Shirts','Fashion','Three laundered shirts with soft collars, buttons and breast pockets.')
def shirts_t(b):
    for i,c in enumerate(('TailorBlue','Satin','Lace')):
        with b.at(.021*cos(i*2.1),0,.102*i,.117*sin(i*3.71)):folded_shirt(b,c)
@tailor('Seam-Gauge','Tools','Bevelled beech gauge with opposing red sliding stops.')
def seam_gauge(b):
    b.box('Maple',0,0,.014,.369,.046,.021,-.003)
    for i in range(31):
        b.box('Walnut',-.15+.01*i,-.009,.024,.002,.025 if i%5==0 else .012,.002)
    for x in (-.096,.116):
        b.box('Chintz',x,0,.015,.021,.072,.03,-.003)
        b.oval('Brass',x,.014,.03,.006,.006,.004,8,4)
@tailor('Notions-Display','Display','Glass-topped notions case with divided trays of fastenings, lace and fittings.')
def notions(b):
    b.box('Walnut',0,0,.031,.841,.411,.062,.022)
    b.box('Chintz',0,0,.062,.808,.395,.008)
    for s in (-1,1):
        b.box('Polish',0,s*.19,.09,.837,.023,.147,.007)
        b.box('Polish',s*.407,0,.09,.026,.39,.146,.005)
    for j in (-.177,.038,.184):b.box('Maple',j,0,.107,.019,.381,.091,.002)
    for i in range(3):
        for j in range(5):button_t(b,-.348+.061*i,-.129+.064*j,.066,.027,('Maple','Briar','Basting')[i])
    for j in range(4):
        y=(j-1.5)*.081
        b.rod('Lace' if j%2 else 'Basting',(-.15,y,.102),(.018,y,.102),.037,11)
        b.box('Brass',.112,y,.078,.091,.054,.024,.012)
        b.box('Claret',.111,y,.089,.062,.027,.009,.008)
    for j in range(3):
        y=(j-1)*.106
        b.band('Brass',.279,y,.074,.039,.01,12,5)
        b.rod('Brass',(.315,y,.076),(.365,y,.079),.008)
    b.box('Pane',0,0,.156,.799,.371,.013,.005)
    b.box('Brass',0,-.204,.106,.121,.021,.042,.01)
@tailor('Frame-Handbag','Fashion','Structured leather handbag with a twin clasp and contrasting gusset.')
def handbag_t(b):
    body(b,'Leather',[(0,.185,.081),(.037,.204,.096),(.136,.211,.088),(.225,.155,.034),(.243,.144,.026)])
    for s in (-1,1):
        b.oval('RussetLeather',s*.163,0,.089,.049,.058,.086)
        b.oval('Brass',s*.021,0,.266,.016,.019,.018)
    b.box('Brass',0,0,.243,.309,.067,.03,.008)
    handles(b,.247,.249,.127,'Leather',.015)
@tailor('Oxford-Shoes','Fashion','A pair of polished, laced shoes on a raised presentation mat.')
def shoes_t(b):
    b.box('Briar',0,0,.015,.422,.421,.03,.053)
    for s in (-1,1):
        with b.at(.092*s,0,.03,s*.157):
            b.box('Chocolate',0,.092,.022,.108,.108,.044,.024)
            body(b,'Walnut',[(.0,.072,.167,-.024),(.028,.075,.173,-.024),(.032,.072,.163,-.024)])
            body(b,'RussetLeather',[(.031,.069,.161,-.021),(.067,.072,.159,-.022),(.11,.063,.099,.042),
                        (.143,.06,.078,.068),(.15,.059,.073,.068)])
            b.oval('Chocolate',0,.069,.148,.045,.06,.006,11,4)
            for j in range(4):
                b.rod('Basting',(-.032,-.061+j*.02,.109+j*.012),(.032,-.061+j*.02,.109+j*.012),.006,6)
@tailor('Washing-Hamper','Furniture','Low willow hamper with loop handles and folded work aprons.')
def laundry_t(b):
    body(b,'Rush',[(.0,.371,.263),(.04,.379,.271),(.477,.468,.327)],18)
    for i in range(11):
        q=i*.1
        rib(b,'Birch',.037+.441*q,.378+.091*q,.269+.062*q,.014)
    for u,v in ring(16):
        b.rod('Grain',(.38*u,.267*v,.023),(.463*u,.329*v,.481),.019)
    for s in (-1,1):
        with b.at(.443*s,0,.482,ry=pi/2):
            b.band('Oak',0,0,0,.096,.021)
    for j,c in enumerate(('Lace','Chintz','Satin')):
        with b.at(.018*j,0,.511+j*.081,.152*cos(2*j)):
            b.box(c,0,0,0,.651,.368,.104,-.044)
            b.box('Basting',0,-.151,.052,.623,.024,.011,.004)
@tailor('Tailor-Tricycle','Vehicle','Three-wheel work cycle with a delivery box, tied order and rolled fabric.')
def tailor_bike(b):
    for x,y in [(-.824,0),(.811,-.493),(.811,.493)]:
        trolley_wheel(b,x,y,.373,.373,'Soot','Tin',14,.032)
        arch(b,'Pewter',x,.373,.431,.431,.029,y-.039,.078,20,.34,pi-.34)
    for p,q in [((-.824,.364),(-.618,1.072)),((-.626,.887),(.118,.679)),((.119,.367),(-.612,.74)),
                ((.113,.328),(.138,.911)),((.101,.373),(.838,.374)),((.138,.659),(.899,.383))]:
        b.rod('Briar',(p[0],0,p[1]),(q[0],0,q[1]),.035,9)
    b.rod('Pewter',(-.64,0,.998),(-.591,0,1.226),.027)
    b.pipe('Pewter',[(-.382,-.31,1.17),(-.569,-.319,1.228),(-.593,0,1.207),(-.569,.319,1.228),(-.382,.31,1.17)],.029)
    b.oval('Walnut',.127,0,.931,.214,.124,.061,12,6)
    hand_wheel(b,.112,-.077,.374,.139,'Iron',6,.017)
    b.rod('Iron',(.114,-.149,.375),(.114,.146,.375),.023)
    b.rod('Iron',(.811,-.52,.374),(.811,.52,.374),.04)
    for s in (-1,1):
        b.rod('Steel',(.111,.134*s,.371),(.117,.141*s,.371+.128*s),.018)
        b.box('Soot',.119,.165*s,.371+.129*s,.093,.161,.045,.011)
        b.rod('Brass',(.818,.492*s,.364),(.865,.377*s,.678),.018)
        b.rod('Steel',(.811,.493*s,.791),(.811,.316*s,.799),.019)
        b.box('Brass',.848,.343*s,.93,.072,.083,.593,.021)
    b.box('Walnut',.892,0,.517,.961,.791,.239,.033)
    b.box('Briar',.892,0,.91,.917,.774,.584,.027)
    b.box('Polish',.895,0,1.217,.963,.826,.081,.028)
    for j in (-1,1):
        with b.at(.891,j*.385,.969,0 if j==-1 else pi):
            label_plate(b,'TAILOR',0,-.003,0,.801,.238,'Cream','Briar')
    with b.at(.843,-.141,1.257,.164):paper_package(b,.533,.326,.234,'TailorPaper')
    for j,c in enumerate(('Satin','Lace')):
        y=.119+.17*j
        b.rod(c,(.369,y,1.339),(1.361,y,1.339),.083,11)
        b.rod('Dune',(.346,y,1.339),(1.382,y,1.339),.039,10)
    for x in (.61,1.113):
        b.pipe('Briar',[(x,.077,1.247),(x,.081,1.421),(x,.373,1.422),(x,.372,1.25)],.021)
