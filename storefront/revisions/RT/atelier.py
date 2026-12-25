"""Art Studio | a painting easel, clay station and print-making supplies."""
from robin import *
def easel(b):
    for s in [-1,1]:
        b.beam('Teak',(.483*s,-.091,.012),(.271*s,.178,1.838),.052,.077,.009)
        pad(b,'Cork',.484*s,-.09,.014,.088,.092,.028,.02,.007)
    b.beam('Maple',(0,.613,.012),(0,.176,1.777),.062,.083,.007)
    pad(b,'Cork',0,.612,.014,.099,.11,.028,.02,.007)
    b.beam('Teak',(0,-.071,.416),(0,.215,2.201),.081,.056,.006)
    with b.at(0,-.11,.675,rx=-.151):
        b.box('Teak',0,.046,0,1.15,.248,.068,-.009)
        b.box('Maple',0,-.069,.042,1.164,.017,.066,-.004)
        b.box('Maple',0,.034,1.086,.326,.143,.061,-.004)
        angled_disc(b,'Brass',(0,-.034,1.086),.024,.024)
        for i,c in enumerate(('Terra','Glaze','Saffron','Cypress')):
            b.oval(c,-.389+.26*i,-.082,.057,.022,.006,.008,9)
        with b.section('Painting'):
            with b.at(y=.067,z=.035):wall_art(b,1.114,1.029,0,'Twill','Cream')
def sink(b):
    p='DenimWash'; w=1.382
    pad(b,p,0,0,.402,w-.081,.571,.804,.023,.014)
    for s in [-1,1]:
        pad(b,'Pool',s*.307,-.28,.427,.593,.048,.709,.017,.008)
        pull(b,.112*s,-.302,.697)
        b.box('Tusk',.221*s,-.304,.559,.175,.009,.056,-.004)
    pad(b,'Oatmilk',0,0,.806,w,.647,.077,.067,.017)
    for s in [-1,1]:
        pad(b,'Tusk',s*.487,0,.888,.389,.639,.132,.039,.015)
        pad(b,'Tusk',0,.259*s,.888,.617,.122,.132,.026,.011)
        for j in range(4):b.box('Dove',s*(.398+.057*j),-.068,.954,.016,.377,.008,-.003)
        disc(b,'Pewter',s*.124,.247,.951,.047,.047,17)
        b.rod('Pimento' if s<0 else 'Lido',(s*.092,.249,.998),(s*.174,.248,.998),.012)
    disc(b,'Pewter',0,0,.843,.071,.006,16)
    disc(b,'Charcoal',0,0,.849,.052,.003,13)
    b.pipe('Pewter',[(0,.237,.935),(0,.237,1.195),(0,.209,1.259),(0,.153,1.283),(0,.02,1.283),(0,-.021,1.239),(0,-.021,1.183)],.023,13)
    b.box('Tusk',0,.309,.992,1.34,.026,.175,-.009)
def palette(b):
    ell(b,'Teak',0,0,0,.212,.125,.021,29)
    for i,c in enumerate(('Pimento','Honey','Cream','Canal','Cypress','Damson')):
        a=i*.77-.216
        b.oval(c,.163*cos(a),.089*sin(a),.022,.026,.023,.011,11,5)
    disc(b,'Walnut',.112,-.061,.0205,.024,.004,16)
    with b.at(-.009,-.021,.029,az=-.383):
        b.rod('Glaze',(-.12,0,0),(.034,0,0),.006)
        b.rod('Pewter',(.032,0,0),(.066,0,0),.007)
        b.pipe('Beech',[(.062,0,0),(.081,0,0),(.104,0,.003)],[.009,.011,.002],8)
def brush_jar(b):
    b.turn('SeaGlass',0,0,[(0,.069),(.012,.077),(.144,.076),(.159,.064),(.179,.071),(.18,.064),(.159,.057),(.144,.069),(.013,.069),(.008,.060)],22)
    disc(b,'Pond',0,0,.012,.061,.081,20)
    for i,(u,v) in enumerate(ring(7)):
        with b.at(.019*u,.019*v,.012,az=i*TAU/7,ry=.121+.096*sin(i*3.7)):
            z=.261+.028*cos(i*1.4)
            b.rod(('Walnut','Pimento','Teak')[i%3],(0,0,0),(0,0,z),.007)
            disc(b,'Pewter',0,0,z-.0004,.009,.032,10)
            b.turn('WalnutShade' if i%2 else 'Tweed',0,0,[(z+.031,.009),(z+.051,.013),(z+.078,.0019)],11)
def tube(b,c='Pimento',s=.175):
    with b.at(0,0,.023,ry=-pi/2):
        b.turn('Ivory',0,0,[(-s*.436,.013),(-s*.361,.022),(s*.31,.023),(s*.37,.014)],16)
        disc(b,c,0,0,-s*.086,.0236,s*.346,16)
        disc(b,'WalnutShade',0,0,.365*s,.014,s*.16,12)
        b.box('Pewter',0,0,-.439*s,.009,.053,.013,-.003)
def trolley(b):
    for x,y in [(-.326,-.197),(-.326,.197),(.326,-.197),(.326,.197)]:
        b.rod('Ironwork',(x-.016,y,.047),(x+.016,y,.047),.047,14)
        b.rod('Brass',(x,y,.054),(x,y,.828),.014,9)
    for i in range(3):
        pad(b,'Lido',0,0,.123+.331*i,.669,.392,.05,.054,.013)
        outline(b,'Lido',0,0,.159+.331*i,.659,.377,.048,.014,4)
    b.pipe('Brass',[(.326,-.196,.804),(.326,-.196,.895),(.326,.194,.895),(.326,.194,.804)],.015)
    with b.section('Cart supplies'):
        with b.at(-.134,0,.148):stack(b,('Teak','Ivory','Terra'),.239,.205,.049)
        for j in range(3):
            with b.at(.192*j-.189,0,.479):bottle(b,['Cayenne','Saffron','Cypress'][j],'Tusk',.202,.061)
def artist_stool(b):
    feet(b,.43,.43,.416,'Maple',.029,.065,.079,True)
    footbar(b,.321,.321,.206,'Teak',.026)
    disc(b,'Maple',0,0,.399,.268,.056,26,.012)
def printline(b):
    pts=[(x*.181,-.052,.151+.109*(x/6)**2+.371) for x in range(-6,7)]
    b.pipe('Twine',pts,.006)
    for s in [-1,1]:angled_disc(b,'Brass',(s*1.086,0,.631),.029,.066)
    for j in range(5):
        x=(j-2)*.404;z=.523+.107*(x/1.086)**2
        with b.at(x,-.053,z-.431,ry=.056*sin(j*2.8)):
            wall_art(b,.337,.438,j,'Ivory','Ivory')
            b.box('Teak',0,-.029,.443,.034,.151,.097,-.005)
def clay_head(b):
    pad(b,'Walnut',0,0,.034,.352,.351,.068,.027,.009)
    body(b,'Terra',[(.066,.146,.121),(.123,.161,.114),(.224,.059,.063),(.284,.056,.059)],12,False)
    with b.at(z=.356,az=-.29,ry=.144):
        b.oval('Terra',0,0,0,.133,.124,.161,13,8,False)
        b.profile('Terra',[(-.022,-.036),(.03,-.04),(.014,.064)],-.153,-.089)
        for s in [-1,1]:
            b.oval('Loam',.06*s,-.115,.027,.031,.008,.009,8)
            b.oval('Terra',.126*s,0,-.007,.021,.023,.047)
        b.oval('Loam',0,-.108,-.069,.034,.009,.006,10)
def bowls(b):
    for j,c in enumerate(('Tusk','Glaze','Terra')):
        x=.026*sin(j)
        z=.046*j
        b.turn(c,x,0,[(z,.065),(z+.039,.103),(z+.098,.128),(z+.115,.132),(z+.115,.117),(z+.041,.088),(z+.017,.052)],22)
        b.band('Teak',x,0,z+.105,.13,.004,23)
def paintbox(b):
    pad(b,'Inkwood',0,0,.019,.304,.182,.038,.023,.006)
    with b.at(y=.089,z=.012,rx=-.514):
        b.box('Lido',0,0,.085,.303,.017,.171,-.005)
        for i in (-1,0,1):b.box('Ivory',i*.092,-.011,.092,.078,.009,.117,-.004)
    for j,c in enumerate(('Tusk','Saffron','Pimento','Cayenne','Plum','Crocus','Canal','Dill','Pond','Walnut')):
        b.box(c,(j%5-2)*.055,-.036+.074*(j//5),.04,.046,.059,.023,-.005)
def paper_rolls(b):
    b.turn('Jute',0,0,[(0,.14),(.071,.137),(.421,.164),(.43,.151),(.028,.124)],24)
    for h in (.073,.395):b.band('Terra',0,0,h,.135+h*.061,.009,24)
    for i,(u,v) in enumerate(ring(5)):
        with b.at(.067*u,.067*v,.048,az=i*TAU/5,ry=.118):
            h=.638+.116*cos(i*8.4)
            b.turn(('Oatmilk','Twill','Cameo')[i%3],0,0,[(0,.039),(h,.041),(h,.034),(.003,.034)],14)
            b.band('Terra',0,0,h*.721,.041,.007)
def canvas_rack(b):
    pad(b,'Teak',0,0,.044,1.014,.438,.088,.045,.013)
    for i in range(6):
        x=-.425+.17*i
        b.box('Teak',x,0,.318,.022,.423,.576,-.004)
        if i<5:
            with b.at(x+.061,0,.087,ry=.041):
                pad(b,('Tusk','Ivory','Teal')[i%3],0,0,.342-.023*(i%3),.068,.389,.718-.046*(i%3),.014,.008)
                b.box('Tweed',-.008,-.196,.233,.064,.005,.079,-.002)
def potter_wheel(b):
    disc(b,'Walnut',0,0,0,.172,.048)
    disc(b,'Charcoal',0,0,.048,.05,.094)
    disc(b,'Pewter',0,0,.137,.228,.026)
    for i in range(4):b.band('Ironwork',0,0,.163,.087+.037*i,.0013,28)
def toolset(b):
    for j in (-1,0,1):
        x=.037*j
        b.rod('Beech',(x,-.106,.01),(x,.058,.01),.01,10)
        b.rod('Pewter',(x,.056,.01),(x,.091,.01),.006)
        if j==0:b.oval('Pewter',x,.112,.01,.015,.035,.005)
        else:bow(b,'Pewter',x,.103,.01,.014,.003,0,TAU,15)


def art_set():
    s=room_set(5)
    p=s.piece;on=s.on
    p('Gallery-Easel','Activity','A-frame easel with a separately selectable painting.',easel,(.056,1.161,0,17))
    person(s,0,(.956,.518,0,-99),'Standing painter in a clay apron, lifting a brush.')
    stool=p('Beech-Stool','Seating','Splayed legs, square foot bar and a 455 mm seat.',artist_stool,(-2.144,-.893,0,79))
    person(s,1,on(stool),'Seated sketcher holding a pencil and drawing pad.')
    person(s,2,(.883,-1.319,0,-52),'Studio visitor in a lilac smock.')
    a=p('Draft-Table','Table','Open trestle drawing table with a fixed top at 725 mm.',desk,(-.633,-1.013),1.738,.937,.725,'Beech','CreamWall',2)
    p('Half-Pans','Activity','Ten watercolours and three mixing wells.',paintbox,on(a,-.071,-.247,.725,-23))
    p('Palette-and-Brush','Activity','Paint palette, six swatches and brush.',palette,on(a,.346,.222,.725,14))
    p('Jar-of-Brushes','Activity','Seven brushes in a glass pot.',brush_jar,on(a,-.485,.276,.725))
    p('Red-Paint','Activity','A large artist tube with a red band.',tube,on(a,.628,-.242,.725,17),'Cayenne',.195)
    p('Loose-Charcoals','Activity','Seven pastel sticks in their paper wrappers.',crayons,on(a,.378,-.247,.725,0),'Inkwood',7)
    p('Postcard-Book','Books','Small notebook for watercolour studies.',notebook_open,on(a,-.492,-.157,.725,88),.421,.287,'Cayenne',0)
    p('Wash-Bowl','Drink','A glass of blue-grey rinse water.',tumbler,on(a,-.166,.257,.725),.173,.079,'Flint',True)
    p('Paint-Cart','Storage','Three trays on casters with a removable stock layer.',trolley,(1.742,1.413,0,-51))
    p('Utility-Sink','Storage','Double tap, upper bowl and under-counter cupboard.',sink,(-2.405,1.297,0,90))
    p('Brush-Soap','Activity','Bar soap in a cobalt dish.',soap,(-2.293,.796,.958,90))
    p('Rag-Bin','Storage','Large open tub for used cloths.',woven_bin,(-2.385,.092,0,91),.536,.453,.496,False,'Teak','Jute')
    p('Rolls-of-Paper','Office','Rolled art papers in a woven container.',paper_rolls,(-1.542,1.985))
    p('Canvas-Rack','Storage','Five shallow bins holding prepared canvases.',canvas_rack,(-.362,2.426))
    p('Drawing-Cabinet','Storage','Short print drying cabinet.',shelving,(1.417,2.395),1.739,.418,.849,'Beech','Storm',4,2,3,'closed',41)
    p('Lemon-Posy','Plant','A still life of six yellow flowers.',bouquet,(1.874,2.413,.849),'Canal',['Saffron','Ivory'],.297,6,2)
    p('Still-Life-Book','Books','Oversized art reference books.',stack,(.989,2.393,.849,-6),('Petra','Tusk','Glaze'),.436,.288,.061)
    s.wall('Pinned-Prints','Five distinct miniature paintings clipped to a line.',printline,(-2.82,.201,1.537,90))
    s.wall('Atelier-Time','Golden wall clock.',timepiece,(2.411,2.82,1.898),'Saffron',.216)
    p('Work-Light','Light','Tripod studio lamp near the easel.',talllamp,(-.948,1.156),2,'Iron','CornSilk',1.816,.237,lights=((0,0,1.523,13),))
    p('Gallery-Fern','Plant','A long-leaved plant in a tall stoneware planter.',plant,(-2.149,-2.148),1,1.159,'Cypress','Vine',215)
    p('Fired-Sample','Art','A narrow-necked unglazed model vase.',vase,(.978,2.418,1.032),'Terra',.198,1)
    p('Painted-Stars','Art','Three irregularly rotated ceramic stars.',paint_stars,(1.784,1.352,.81,-28))
    p('Pencils-and-Ink','Office','Fine pencils in a speckled ink pot.',pen_cup,(1.585,1.59,.81),'WarmPaper',6,.113)
    p('Poster-Tubes','Office','Three large covered mailing tubes in a low crate.',poster_tubes,(-.1,-2.278,0,-5))
    d=p('Potting-Bench','Table','A slim workshop console for clay modelling at 810 mm.',desk,(2.362,-.368,0,-90),1.766,.538,.81,'Teak','Lido',7)
    p('Manual-Turntable','Activity','Metal turntable with concentric guides, 163 mm high.',potter_wheel,on(d,-.518,0,.81))
    p('Sculpted-Study','Art','Low-poly clay portrait with a wood mounting block.',clay_head,on(d,-.518,0,.9743,14))
    p('Kiln-Bowls','Art','Three nested hand-coloured bowls.',bowls,on(d,.529,.033,.81,17))
    p('Clay-Tools','Activity','Three tools for shaping clay.',toolset,on(d,.16,-.042,.81,9))
    p('Glaze-Test','Art','A striped colour test tile.',swatch,on(d,-.091,.027,.81,-9))
    p('Bristle-Mat','Rug','Washable droplet mat at the sink.',study_rug,(-1.62,.641,0,90),1.37,.699,'Pool','Canal','Tusk',5)
    p('Studio-Chest','Storage','Tool chest for set dressing, with raised brass pulls.',tool_chest,(-1.006,-2.267,0,3))
    p('Patch-Cloth','Textile','A folded cloth with orange woven stripes.',blanket,(-1.007,-2.259,.379,3),'Oatmilk','Loquat',.44,.323,2)
    return s
def paint_stars(b):
    for i,c in enumerate(('Petra','Lido','Honey')):
        with b.at(x=.076*(i-1),y=.031*sin(i*2),az=i*2):
            pts=[(r*cos(j*pi/5),r*sin(j*pi/5)) for j,r in enumerate([.042,.023]*5)]
            b.slab(c,pts,0,.013)
            disc(b,'Tusk',0,0,.013,.009,.003,12)
def soap(b):
    pad(b,'Lapis',0,0,.011,.183,.117,.022,.044,.01)
    pad(b,'Tusk',0,0,.042,.142,.089,.041,.034,.012)
    ell(b,'Saffron',0,0,.062,.026,.014,.003)
def swatch(b):
    pad(b,'Tusk',0,0,.011,.166,.26,.022,.026,.007)
    for j,c in enumerate(('Canal','Cypress','Agave','Dill','Saffron','Terra')):
        b.box(c,0,.034*(j-2.5),.024,.126,.03,.005,-.001)
def tool_chest(b):
    pad(b,'Teak',0,0,.1895,.77,.433,.379,.053,.019)
    for k in range(3):
        pad(b,'Cherrywood' if k==2 else 'Beech',0,-.223,.084+.108*k,.699,.033,.095,.017,.011)
        for s in (-1,1):pull(b,s*.153,-.237,.084+.108*k,w=.082)
        for s in (-1,1):b.box('Brass',s*.372,0,.084+.108*k,.031,.381,.048,-.006)
def poster_tubes(b):
    pad(b,'Teak',0,0,.092,.446,.198,.184,.041,.009)
    for j in [-1,0,1]:
        h=.714+.122*cos(1.77*j+.8)
        with b.at(.124*j,0,.176,ry=.064*j):
            disc(b,'Jute',0,0,0,.054,h,14)
            disc(b,'Tusk',0,0,h,.057,.024,15)
            disc(b,('Lido','Saffron','Terra')[j],0,0,h-.127,.0548,.076,15)
atelier=art_set()
