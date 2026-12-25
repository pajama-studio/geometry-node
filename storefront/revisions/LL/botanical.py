"""A growing collection for the winter garden. Leaf profiles are geometry, with no texture dependencies."""
from glasshouse import *
PALETTE.update(RoseLeaf='326C3F',RainLeaf='528A42',DarkLeaf='234C3E',FernGold='A3B546',SageLeaf='799F87',
               BlueLeaf='56867A',Cactus='4E8C4E',Mossy='799045',PlumLeaf='8B3956',Pepper='D8472F',
               Orchid='BE5C8C',PaleOrchid='F4ABC4',Petunia='E2605A',Dahlia='D87747',Wildflower='AB6E99',
               PetalWhite='FFF3E1',ClaySalt='C0704E',Reed='90A35A',Bamboo='CCAA5D',RiverBed='426A61')
def strapped(b,m,length,width,up,fall,curl=.0,rip=0,fold=.15,n=8):
    # A folded lamina with a narrow basal attachment. Offset the tip tangent to get hooked leaves.
    rows=[]
    spine=[]
    for i in range(n+1):
        q=i/n
        r=width*max(.031,sin(pi*q)**.61)
        x=length*q
        y=curl*q*q
        z=q*up-fall*q*q
        u=(.862 if i%3==1 else 1) if rip else 1
        v=(.723 if i%4==2 else 1) if rip else 1
        pts=[(x,y,z+.005*width),(x,y+r*u,z+fold*r),(x,y,z-.161*r-.002),(x,y-r*v,z+fold*r)]
        rows.append(pts);spine.append((x,y,z))
    b.loft(m,rows,True)
    return spine
def swiss_leaf(b,x,y,z,length,r,az,angle):
    with b.at(x,y,z,az,ry=angle):
        b.pipe('YoungLeaf',[(0,0,0),(.487*length,0,length*.056),(length,0,-length*.071)],[.015,.014,.004],6)
        for sign in (-1,1):
            for k in range(5):
                t=k/5
                a=length*(t*.809+.024*sign*sin(7*t+.019))
                h=length*(.49-.27*t)
                span=r*(.939+.161*sin(5*t)-.39*t**3)
                points=[]
                for d in range(8):
                    u=d/7
                    width=length*(.169+.012*sin(t*7))*((1.14-u)**.526)*(1 if d<7 else .107)
                    x1=a+u*u*h+(.046-.123*u)*length*(1-t)
                    x1-=.181*length*max(0,1-k)*sin(pi*u)
                    y1=span*sign*u-.0016*(k%2)
                    z1=length*(.119*min(x1/length,.479)-.249*max(.0,x1/length-.481))-.088*u**2+.016*sin(4.1*t+sign*.551)*u
                    points.append([(x1-width,y1,z1-.107*width),(x1,y1,z1),(x1+width,y1,z1-.113*width),(x1,y1,z1-.019+.013*u)])
                b.loft(('Fiddle','RoseLeaf')[k%2],points,True)
        with b.at(.861*length,0,-.036*length):
            strapped(b,'RainLeaf',length*.266,.066,.013,.074,fold=.31,n=4)
@garden('Monstera','Plants','Split leaves curl away from thick petioles in a glazed blue tub.')
def swiss(b):
    flowerpot(b,'PoolBlue',.337,.456)
    for i in range(7):
        a=i*2.398;x=(.278+.064*cos(i))*cos(a);y=.317*sin(a);z=.792+.112*i
        b.pipe('Fiddle',[(.03,0,.44),(.115*cos(a),.143*sin(a),.656),(.929*x,.94*y,z-.087),(x,y,z)],[.029,.023,.018,.017],7)
        swiss_leaf(b,x,y,z,.497-.013*i,.21,a,.26-.119*i)
@garden('Banana-Plant','Plants','Banana with a striped pseudostem, rolled spear and broad ribbed leaves.')
def banana_plant(b):
    flowerpot(b,'Clay',.384,.558)
    b.pipe('Fennel',[(0,0,.524),(.046,0,1.083),(-.036,.044,1.71),(.006,.013,1.898)],[.103,.088,.079,.054],11)
    for i in range(9):
        with b.at(-.029,.02,1.454+.049*i,i*2.398):
            b.rod('RainLeaf',(0,0,0),(.031,0,.084),.064)
            spine=strapped(b,('RoseLeaf','Jungle','RainLeaf','YoungLeaf')[i%4],1.191-.074*i,.179,.925+.09*i,1.248-.056*i,.106*sin(i),.15,-.324,12)
            b.pipe('Fennel',spine,[.023-.0017*j for j in range(13)],5)
    b.pipe('YoungLeaf',[(.002,.021,1.832),(.047,.01,2.302),(-.033,0,2.901)],[.052,.031,.006],7)
@garden('Sword-Fern','Plants','Pinnate fern with a crown of drooping fronds in a low urn.')
def fern(b):
    flowerpot(b,'Clay',.233,.302)
    for i in range(8):
        with b.at(0,0,.296,i*2.398):
            with b.at(matrix=Matrix.Scale(.437,4)):
                frond(b,(.0,0,.01),1.172-.061*i,.336,.943+.096*i,1.261-.11*i,('Fern','RainLeaf','Mossy')[i%3],.074)
@garden('Aloe','Plants','Aloe with pointed upright leaves and a short flower spike.')
def aloe(b):
    flowerpot(b,'Limewash',.211,.316)
    for i in range(15):
        with b.at(0,0,.302,i*2.399):
            strapped(b,('SageLeaf','BlueLeaf','Cactus')[i%3],.417-.024*i,.058,.387+.041*i,.366-.014*i,.042*sin(i),0,.39,6)
    b.pipe('Reed',[(0,0,.301),(.03,-.07,.687),(.209,-.027,1.279)],.014)
    for i in range(7):
        b.oval('Marmalade',.152+i*.008,-.04,1.111+.026*i,.037,.034,.019,8,4)
@garden('Echeveria','Plants','Small tiered rosette in a squat stone bowl.')
def rosette(b):
    flowerpot(b,'Stone',.171,.163)
    for i in range(18):
        with b.at(0,0,.156,2.399*i):
            strapped(b,'BlueLeaf' if i<7 else 'SageLeaf' if i<13 else 'YoungLeaf',.21-.009*i,.071-.0017*i,.048+i*.008,.027,.006,0,.416,6)
@garden('Barrel-Cactus','Plants','Ribbed cactus with small ochre areoles and a single coral flower.')
def barrel(b):
    flowerpot(b,'Clay',.174,.254)
    b.oval('Fiddle',0,0,.446,.151,.152,.241,13,8)
    for i,(u,v) in enumerate(ring(10)):
        b.oval('Cactus',u*.116,v*.116,.467,.061,.061,.217,8,6)
        for k in range(4):
            r=.179-.006*abs(k-1.5)
            b.oval('Oat',r*u,r*v,.363+.059*k,.01,.009,.012,7,4)
    bloom(b,(0,0,.64),(-.039,.013,.723),'Petunia',.073)
@garden('Orchids','Plants','Curved stems of pink moth orchids on a support cane.')
def orchid(b):
    flowerpot(b,'Celadon',.183,.269)
    for i in range(6):
        with b.at(0,0,.255,i*2.389):
            strapped(b,'Fiddle',.29+.112*cos(i),.087,.303,.217,.038,fold=-.113,n=7)
    b.rod('Bamboo',(.026,.013,.255),(.026,.011,.897),.008)
    for j in range(2):
        end=.891+.126*j
        a=(-1 if j else 1)
        b.pipe('OliveLeaf',[(0,0,.243),(.017,.016,.711),(a*.183,.021,end),(a*.337,-.019,end-.076)],.011,7)
        for i in range(4):
            u=.178+.051*i
            origin=(a*u,.021-.013*i,end-.025*i)
            dest=(a*(u+.044),-.071-.026*i,end+.106-.067*i)
            bloom(b,origin,dest,('Orchid','PaleOrchid','Daisy')[i%3],.061)
@garden('Pelargonium','Plants','Ceramic window trough with round leaves and red flower heads.')
def red_planter(b):
    b.box('Clay',0,0,.141,1.126,.388,.282,.049)
    b.box('ClayRim',0,0,.253,1.191,.441,.087,.046)
    b.box('Soil',0,0,.292,1.085,.36,.027,.033)
    for j in range(5):
        x=(j-2)*.211
        for i in range(4):
            dy=(1-2*(i%2))*.156
            b.rod('Chive',(x,0,.288),(x+.074*cos(i*3.4),dy,.396+.023*i),.013)
            b.oval('RoseLeaf' if i%2 else 'Fiddle',x+.082*cos(i*3.4),dy,.39+.029*i,.127,.095,.049,8,5)
        q=(x+.054*sin(j*3),.058*sin(j*2),.571+.089*cos(j*2))
        b.rod('Chive',(x,0,.304),q,.014)
        for i,(u,v) in enumerate(ring(7)):b.oval('Poppy' if i%2 else 'Blush',q[0]+.067*u+.0015*(i%2),q[1]+.067*v,q[2]+.002*(i%2),.064,.072,.051,7,5)
        b.oval('PostRed',*q,.083,.086,.071)
@garden('Citrus-Tree','Plants','Grafted citrus with two growth tiers, loose branches and a small crop.')
def citrus(b):
    flowerpot(b,'Clay',.422,.634)
    b.pipe('Walnut',[(0,0,.623),(-.035,.035,1.281),(.065,.018,2.212)],[.095,.069,.047],8)
    for i in range(9):
        with b.at(.002,.025,1.231+i*.109,2.399*i):
            span=.589+.139*cos(i*2)-.014*i
            b.pipe('OliveLeaf',[(0,0,.0),(.25,0,.242),(span,0,.331)],[.052,.038,.023],7)
            for j in range(6):
                p=(span,0,.324)
                q=(span+.243*cos(j*2.4),.316*sin(j*2.4),.464+.166*sin(j*1.37))
                b.rod('OliveLeaf',p,q,.011,7)
                for f in (-1,1):blade(b,'Jungle' if f>0 and i%2 else 'Fern',Vector(q).lerp(Vector(p),.42),Vector(q)+Vector((.146*f,.119,.052)),.111,j*.532)
                if j in (0,4) and i%3:b.oval('Marmalade',q[0],q[1],q[2]-.036,.078,.081,.085,10,6)
@garden('Bird-of-Paradise','Plants','Upright fan of leaves and two orange flowers with violet throats.')
def bird(b):
    flowerpot(b,'Peacock',.273,.422)
    for i in range(9):
        with b.at(0,0,.413,2.397*i):
            strap=strapped(b,('Fiddle','Frond','Fennel')[i%3],.67-.052*i,.103,1.117+.058*i,.698-.041*i,.103*sin(i),fold=-.294)
            b.pipe('Fiddle',strap,.008,6)
    for s in (-1,1):
        p=(.229*s,.0,1.669+.066*s)
        b.rod('Jungle',(0,0,.409),p,.023)
        b.oval('RoseLeaf',*p,.036,.037,.044,8,6)
        blade(b,'Briar',p,Vector(p)+Vector((.269*s,0,.088)),.071,.204)
        blade(b,'Violet',p,Vector(p)+Vector((.116*s,.008,.19)),.051)
        for j in range(3):blade(b,'Marigold',p,Vector(p)+Vector((.163*s-.112*j,.036,.16+.069*j)),.066,j)
@garden('Climbing-Rose','Plants','Trainable rose on a timber trellis with a planted trough.')
def trellis(b):
    b.box('Clay',0,0,.238,1.738,.662,.476,.046)
    b.box('ClayRim',0,0,.431,1.813,.741,.139,.057)
    b.box('Soil',0,0,.498,1.702,.639,.029,.049)
    for x in (-.708,0,.708):b.box('Cedar',x,.208,1.437,.072,.076,2.113,.013)
    for j in range(7):b.box('Bamboo',0,.188,.711+j*.274,1.632,.059,.056,.006)
    for i in range(3):
        x=(i-1)*.536
        path=[(x+.157*sin(j*1.124+i),.123,.484+j*.217) for j in range(10)]
        b.pipe('Jungle',path,.027)
        for j,v in enumerate(path[1:]):
            b.oval('Jungle',*v,.037,.036,.036,7,4)
            blade(b,'Leaf',v,Vector(v)+Vector((.225*(-1)**j,-.217,.211)),.119,.5*j)
            if (i+2*j)%4<2:bloom(b,v,Vector(v)+Vector((.104*sin(j),-.239,.118)),'Rose' if j%2 else 'Petunia',.086)
@garden('Potting-Lodge','Building','Cedar potting lodge with top lighting, glazed windows and a back door.',(6,3),
        ((2.972,1.539,2.303,91),))
def lodge(b):
    shell(b,6,3,2.867,[[win(1.953,1.774,.891,2.486,0,3),gap(4.106,1.428,2.487)],
         [win(1.5,1.234,1.098,2.46)],[win(1.936,1.534,1.083,2.46),door(4.233,1.192,2.437,0,True)],
         [win(1.5,1.132,.91,2.462)]],('Sage','board','Cream','Forest'),'wood',False)
    with b.at(6,0,0,pi/2):
        gable(b,3,6,2.939,.918,'Limewash','SteelFir','RoofGlass',True,.167)
    lamp_on_wall(b,3.061,2.14)
    sash_sign(b,'GROW',1.964,1.213,2.686,'SteelFir','Cornice','Brass',.33,.282)

def lily(b):
    n=19
    angle=6.01
    pts=[(0.,0.)]+[(.22*cos(.121+angle*i/n),.192*sin(.121+angle*i/n)) for i in range(n+1)]
    b.slab('Fern',pts,0,.023)
    for k in range(12):
        with b.at(0,0,.017,az=2.399*k):
            blade(b,'Daisy' if k%3 else 'PaleOrchid',(0,0,0),(.128-.007*k,0,.052+.006*k),.049,pi/2)
    b.oval('Pollen',0,0,.054,.041,.047,.054)
@garden('Water-Lily','Plants','Pale water lily on a folded pad with a V notch.')
def lotus(b):lily(b)
@garden('Koi','Animals','Orange and ivory koi with paired fins, a split tail and a raised dorsal.')
def koi(b):
    b.loft('Cream',[[(x,y+r*u,z+h*v) for u,v in ring(10)] for x,y,z,r,h in [
        (-.272,.0,.091,.018,.017),(-.197,0,.094,.077,.061),(-.019,-.01,.096,.089,.077),
        (.136,.017,.096,.059,.056),(.207,.055,.096,.023,.026)]],True)
    for s in (-1,1):
        b.oval('Ink',-.208,.061*s,.121,.011,.013,.011,8,5)
        blade(b,'Dahlia',(-.121,.045*s,.09),(-.041,.157*s,.028),.056,pi*.33)
        blade(b,'Dahlia',(.176,.041,.094),(.316,.073+.087*s,.071),.053,pi*.32)
    for x,y,z in [(-.117,.016,.127),(.026,-.041,.122),(.111,.044,.11)]:
        b.oval('Dahlia',x,y,z,.072,.054,.055)
    b.profile('Petunia',[(-.076,.131),(.115,.121),(-.026,.203)],-.017,.014)
@garden('Lily-Pool','Furniture','Raised oval pool with brass rim, water, inset koi reliefs and lily pads. Water and plants can be hidden together.')
def basin(b):
    with b.at(matrix=Matrix.Diagonal((1.,.649,1.,1.))):
        b.turn('Portland',0,0,[(0,1.548),(.082,1.565),(.184,1.482),(.474,1.481),(.51,1.579),(.613,1.592),(.647,1.536),(.647,1.302),(.572,1.257),(.257,1.229),(.147,.214),(.146,.01)],32)
        b.turn('PoolBlue',0,0,[(.222,1.252),(.328,1.26)],28)
        b.band('Copper',0,0,.552,1.586,.021,32)
        with b.section('Water and lilies'):
            b.turn('PoolWater',0,0,[(.319,1.249),(.555,1.281)],32)
    with b.section('Stone fish'):
        for x,y,a in [(.261,-.308,.246),(-.531,.247,3.44)]:
            with b.at(x,y,.283,a):koi(b)
    with b.section('Water and lilies'):
        for x,y,a in [(-.831,-.266,-1.224),(-.442,-.46,.166),(.62,.298,2.459)]:
            with b.at(x,y,.553,a):lily(b)
@garden('Heron-Statue','Street','A verdigris heron cast on a turned pedestal with reeds.')
def heron(b):
    b.turn('Portland',0,0,[(0,.363),(.064,.371),(.133,.286),(.348,.231),(.431,.316),(.494,.313)],13)
    for x in (-.076,.076):
        b.pipe('Bronze',[(x,0,.476),(x,.073,.775),(x,-.019,1.047)],.027,7)
        b.oval('Patina',x,.12,1.084,.126,.289,.156,11,7)
    b.oval('CopperRoof',0,0,1.086,.167,.412,.187,12,7)
    b.pipe('Aqueduct',[(0,-.163,1.119),(0,-.311,1.326),(0,-.253,1.479),(0,-.14,1.627),(0,-.247,1.792)],[.097,.084,.069,.049,.052],10)
    b.oval('Patina',0,-.277,1.816,.081,.131,.094)
    b.pipe('Brass',[(0,-.334,1.821),(0,-.656,1.74)],[.062,.005],8)
    for s in (-1,1):
        b.oval('Bronze',s*.064,-.314,1.849,.016,.017,.019)
        for j in range(3):blade(b,'Verdigris',(s*.184,.097,.471),(s*(.306-.043*j),.124*j,.679+.117*j),.058,1.02*j)
@garden('Potting-Bench','Furniture','Zinc work surface with timber upstand and slatted shelf.')
def potting(b):
    board(b,0,0,2.184,.779,.931,'Zinc','Polish',.068,False,True)
    for j in range(6):b.box('Cedar',0,(j-2.5)*.109,.213,2.021,.096,.052,.009)
    b.box('Polish',0,.346,1.09,2.111,.073,.381,.011)
    b.box('Maple',0,.301,1.283,2.171,.237,.041,.007)
@garden('Plant-Staging','Furniture','A three-tier stepped staging for individual potted plants.')
def garden_steps(b):
    for j in range(3):
        h=.438+j*.338
        y=.487*(j-1)
        for s in (-1,1):b.box('SteelFir',s*1.114,y,(h-.008)/2,.076,.383,h-.008,.009)
        b.box('Maple',0,y,h-.031,2.421,.488,.062,.009)
    for x in (-1.118,1.118):b.beam('SteelFir',(x,-.487,.227),(x,.496,.874),.082,.105)
@garden('Cold-Frame','Structure','Low garden bed under two pitched glazed lids, with brass lift handles.')
def cold_frame(b):
    b.box('Polish',0,0,.13,2.413,1.36,.26,.022)
    b.box('Soil',0,0,.258,2.328,1.256,.092,.026)
    for x,y in [(u*.419,v*.371) for u in range(-2,3) for v in (-1,0,1)]:
        for j in range(5):
            with b.at(x,y,.295,j*2.398):strapped(b,'Frond' if j%2 else 'YoungLeaf',.136,.059,.207,.077,n=4)
    for s in (-1,1):
        b.box('LeafGlass',0,s*.623,.388,2.36,.029,.331)
        b.box('GreenBeam',0,s*.623,.566,2.405,.084,.061)
        panel(b,'LeafGlass',0,2.345,0,.624*s,.854,.559,.031)
        b.box('GreenBeam',0,0,.853,2.377,.103,.062)
        for x in (-1.171,-.581,.0,.581,1.171):
            b.box('GreenBeam',x,s*.62,.397,.049,.049,.373)
            b.beam('GreenBeam',(x,s*.624,.56),(x,0,.841),.049,.067)
        b.rod('Brass',(-.229,s*.652,.577),(.229,s*.652,.577),.029)
        with b.at(s*1.164,0,0,pi/2):b.profile('LeafGlass',[(-.629,.256),(.625,.256),(.625,.561),(0,.841),(-.625,.56)],-.016,.016)
@garden('Bell-Cloche','Equipment','Glass bell on a terracotta saucer sheltering a new cutting.')
def cloche(b):
    b.turn('Clay',0,0,[(0,.243),(.034,.262),(.073,.258)],14)
    b.turn('Soil',0,0,[(.054,.191),(.082,.199)],15)
    for j in range(6):
        with b.at(0,0,.076,2.37*j):strapped(b,'Frond',.166-j*.015,.053,.229+.027*j,.138,fold=.32,n=6)
    with b.section('Glass'):
        b.turn('Clear',0,0,[(.063,.229),(.143,.227),(.358,.211),(.481,.164),(.539,.069)],18,True)
        b.oval('LeafGlass',0,0,.572,.071,.071,.067)
        b.band('Brass',0,0,.076,.227,.015,17)
@garden('Propagation-Tray','Plants','Twelve soil cells with nine seedlings and three empty spaces.')
def seed_tray(b):
    b.box('CopperRoof',0,0,.072,.735,.45,.144,.022)
    for i in range(4):
        for j in range(3):
            x=(i-1.5)*.176;y=(j-1)*.143
            b.box('Soil',x,y,.146,.163,.129,.021,.012)
            if (j,i) in ((1,2),(0,3),(2,0)):continue
            for k in range(4):
                with b.at(x,y,.15,2.399*k+.442*i):
                    strapped(b,'Frond' if k%2 else 'YoungLeaf',.068-.005*k,.029,.122+.007*k,.089-.011*k,n=4)
@garden('Barrow','Vehicle','Single-wheel garden barrow with a flared tray, stays and two grips.')
def barrow(b):
    with b.at(-.659,0,.313,pi/2):trolley_wheel(b,0,0,0,.313,'Iron','Steel',9,.041)
    for s in (-1,1):
        b.beam('Cedar',(-.731,s*.118,.311),(.92,s*.294,.794),.069,.08)
        b.rod('Polish',(.821,s*.287,.773),(1.251,s*.321,.874),.049)
        b.beam('GreenBeam',(.262,s*.212,.532),(.33,s*.218,.029),.08,.061)
        b.beam('GreenBeam',(-.183,s*.122,.47),(.33,s*.218,.029),.067,.052)
        b.box('Steel',.33,s*.218,.029,.109,.129,.058,.017)
    b.rod('Iron',(-.659,-.178,.313),(-.659,.178,.313),.043)
    b.loft('Patina',[[(x+offset,y,z) for x,y in rect(w,d,.063)] for z,w,d,offset in [
        (.526,.926,.594,.078),(.933,1.356,.966,-.056),(.954,1.327,.943,-.056),(.574,.873,.516,.067)]])
@garden('Watering-Can','Equipment','Enamel watering can with a high loop grip and perforated brass rose.')
def g_watering(b):
    b.turn('SteelFir',0,0,[(0,.189),(.031,.209),(.337,.204),(.391,.152)],14)
    for j in (.051,.267):b.band('Brass',0,0,j,.206,.009,14)
    b.turn('Iron',0,0,[(.381,.113),(.396,.104)],12)
    b.pipe('GreenBeam',[(-.149,0,.081),(-.271,0,.13),(-.587,0,.54)],[.071,.066,.031],9)
    b.rod('Brass',(-.56,0,.5),(-.636,0,.588),.088,13)
    b.pipe('Iron',[(0,-.168,.309),(0,-.157,.611),(0,-.114,.653),(0,.117,.653),(0,.163,.593),(0,.169,.319)],.019,8)
    b.rod('Oak',(0,-.111,.649),(0,.111,.649),.034,9)
    b.pipe('GreenBeam',[(.135,0,.329),(.306,0,.398),(.361,0,.332),(.29,0,.073),(.194,0,.053)],.022,8)


@garden('Clay-Pots','Equipment','A nested stack of three unplanted pots.')
def pot_stack(b):
    for j in range(3):
        k=.089*j
        b.turn('Clay',0,0,[(k,.116),(k+.219,.182),(k+.224,.198),(k+.261,.198),(k+.261,.164),(k+.036,.093)],12)
        b.band('ClayRim',0,0,k+.233,.198,.011,12)
@garden('Compost','Equipment','Open sack of fine compost with a folded paper lip.')
def soilbag(b):
    body(b,'Dune',[(0,.261,.142),(.053,.329,.183),(.521,.293,.147),(.671,.262,.141)],12)
    rib(b,'Oat',.631,.267,.146,.029)
    b.oval('Soil',0,0,.672,.245,.133,.061)
    label_plate(b,'LOAM',0,-.158,.322,.373,.166,'SteelFir','Cream')
@garden('Hose-Reel','Equipment','Coiled garden hose with a winding crank and brass connector.')
def hose(b):
    for y in (-.283,.283):
        hand_wheel(b,0,y,.427,.271,'GreenBeam',7,.028)
        for s in (-1,1):b.beam('SteelFir',(.239*s,y*1.22,.031),(0,y*1.22,.429),.052,.062)
        b.box('Iron',0,y*1.22,.026,.561,.093,.052,.014)
    b.rod('Iron',(0,-.249,.427),(0,.249,.427),.194,24)
    for j in range(8):
        with b.at(0,.059*(j-3.5),.427,rx=pi/2):b.band('Leaf',0,0,0,.211,.034,18,6)
    b.rod('Iron',(0,-.414,.427),(0,.38,.427),.048)
    b.rod('Oak',(0,-.403,.427),(.173,-.403,.512),.025)
    b.rod('Brass',(.17,-.395,.51),(.17,-.561,.51),.037)
    b.pipe('Leaf',[(-.211,-.183,.451),(-.31,-.197,.13),(-.42,-.246,.036),(-.682,-.33,.033)],.029)
    b.rod('Brass',(-.681,-.331,.037),(-.763,-.355,.037),.036)
@garden('Garden-Tap','Street','Brass water tap on a painted standpipe with a slotted drain.')
def tap(b):
    b.box('Portland',0,-.174,.072,.657,.737,.144,.029)
    b.box('Iron',0,-.276,.142,.47,.381,.049,.024)
    for i in range(7):b.box('Zinc',.059*(i-3),-.276,.167,.031,.336,.017,.004)
    b.turn('SteelFir',0,.082,[(.112,.098),(.241,.139),(.307,.093),(1.086,.083),(1.161,.128),(1.21,.094)],11)
    b.pipe('Brass',[(0,.087,.936),(0,-.254,.936),(0,-.293,.879),(0,-.293,.789)],.039)
    b.rod('Brass',(0,-.165,.901),(0,-.165,1.093),.021)
    with b.at(0,-.165,1.084,rx=pi/2):hand_wheel(b,0,0,0,.072,'PostRed',4,.014)
def gfork(b):
    for i in range(4):b.rod('Steel',(.086*(i-1.5),0,.013),(.086*(i-1.5),0,.361),.017,7)
    b.box('Steel',0,0,.344,.311,.047,.061,-.009)
    b.rod('Oak',(0,0,.34),(0,0,1.326),.033,9)
    b.pipe('Oak',[(0,0,1.285),(-.119,0,1.41),(-.124,0,1.517),(.124,0,1.517),(.117,0,1.41),(0,0,1.285)],.026,7)
@garden('Digging-Fork','Tools','Four tines and a closed D handle. Stand it against a wall or rack.')
def fork(b):gfork(b)
@garden('Trowel','Tools','Small potting trowel with a turned grip and a shallow steel scoop.')
def trowel(b):
    sections=[]
    for x,u,rim in [(-.231,.007,.013),(-.215,.032,.018),(-.19,.059,.042),(-.148,.072,.058),(-.058,.072,.064),(-.019,.069,.052),(.036,.026,.023)]:
        sections.append([(x,u*t,.007+rim*t*t+h) for h in (.009,0) for t in ([ -1,-.5,0,.5,1] if h else [1,.5,0,-.5,-1])])
    b.skin('Zinc',sections,True)
    b.rod('Steel',(-.047,0,.019),(.114,0,.052),.018)
    b.rod('Oak',(.079,0,.052),(.274,0,.044),.041,10)
@garden('Hand-Rake','Tools','Hand cultivator with hooked tines and a green wooden handle.')
def rake(b):
    b.rod('Steel',(-.109,-.106,.109),(-.109,.106,.109),.014)
    for j in range(5):b.pipe('Steel',[(-.104,.047*(j-2),.109),(-.193,.047*(j-2),.069),(-.191,.047*(j-2),.012)],.011,7)
    b.rod('Zinc',(-.119,0,.109),(.119,0,.036),.016,7)
    b.rod('GreenBeam',(.098,0,.042),(.253,0,.037),.037)
@garden('Specimen-Label','Street','Enamel stake with a head angled toward visitors.')
def card(b):
    b.turn('Iron',0,0,[(0,.101),(.027,.103),(.058,.019),(.598,.016)],9)
    with b.at(0,-.019,.6,rx=-.576):
        b.box('Cream',0,0,0,.411,.034,.193,-.008)
        letters(b,'PALM',0,-.018,.028,.061,'SteelFir')
        for i in (-1,1):b.box('Fennel',.081*i,-.018,-.036,.142,.012,.012)
@garden('Herbarium','Desk','Framed pressed leaf and translucent protective cover.')
def pressed_leaf(b):
    b.box('Walnut',0,0,.017,.394,.521,.034,.009)
    b.box('Oat',0,0,.036,.364,.489,.016,.006)
    b.rod('OliveLeaf',(-.034,-.187,.045),(.039,.191,.045),.008)
    for j in range(5):
        for s in (-1,1):
            with b.at((j-2)*.012,(j-2)*.069,.046,az=pi/2-s*.836):
                b.oval('Mossy' if j%2 else 'OliveLeaf',.052,0,0,.071,.021,.005,8,4)
    b.box('Clear',0,0,.052,.367,.491,.009,.008)
@garden('Garden-Rack','Furniture','Rack for tools with a spade and a fork. Separate pockets along the base.')
def garden_rack(b):
    for u in (-.692,.692):
        b.box('Walnut',u,0,.922,.088,.094,1.844,.01)
        b.box('Walnut',u,0,.044,.133,.652,.088,.006)
    for z in (.178,1.189,1.611):b.box('Cedar',0,0,z,1.426,.066,.177,.008)
    b.box('Polish',0,-.116,.097,1.394,.343,.082,.008)
    with b.at(-.361,-.082,.126,ry=.074):gfork(b)
    b.profile('Steel',[(.083,.698),(.139,.289),(.241,.131),(.364,.206),(.424,.331),(.443,.698)],-.138,-.063)
    b.rod('Oak',(.245,-.087,.633),(.306,-.094,1.779),.044)
    for x in (-.429,-.107,.141,.442):
        b.box('Iron',x,-.126,1.194,.036,.233,.037,.006)
    b.rod('Iron',(-.506,-.214,1.194),(.51,-.214,1.194),.018)
@garden('Garden-Settee','Furniture','Painted slatted settee with curled cast iron arms and an open back.')
def settee(b):
    bench_seat(b,1.649,'Mint','SteelFir',False)
    for s in (-1,1):
        with b.at(.704*s,0,.637,az=pi/2):
            arch(b,'SteelFir',0,0,.262,.146,.042,-.025,.054,15)
            for x in (-.241,.241):b.rod('SteelFir',(x,0,-.253),(x,0,.036),.021)
@garden('Bay-Topiary','Plants','Double bay topiary pruned into two loose spheres on a central stem.')
def baytree(b):
    flowerpot(b,'Portland',.348,.516)
    b.rod('Walnut',(0,0,.485),(0,0,1.957),.059,10)
    for z,r in ((1.229,.479),(2.013,.337)):
        b.oval('RoseLeaf',0,0,z,r*.94,r*.94,r*.95,14,8)
        for j in range(19):
            k=-.91+j*.101
            a=j*2.399
            b.oval(('RoseLeaf','OliveLeaf','Fiddle')[j%3],r*.764*sqrt(1-k*k)*cos(a),r*.764*sqrt(1-k*k)*sin(a),z+.746*r*k,.31*r,.33*r,.303*r,8,5)
@garden('Orchid-Pedestal','Furniture','Fluted limestone pedestal. Its top is 0.928 m above its base.')
def pedestal(b):
    b.turn('BathStone',0,0,[(0,.312),(.067,.314),(.139,.226),(.211,.203),(.781,.171),(.826,.262),(.91,.296)],13)
    for u,v in ring(10):b.rod('Cornice',(.203*u,.203*v,.177),(.17*u,.171*v,.819),.019,7)
    b.turn('MintTile',0,0,[(.899,.284),(.928,.285)],15)
