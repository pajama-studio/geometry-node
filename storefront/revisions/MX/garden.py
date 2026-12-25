"""A working kitchen garden, potted trees and pollinators' yard."""
from furnishings import *
PALETTE.update(Elm='477540',Myrtle='41714A',Bud='9CAF49',Poplar='748B47',Willow='688B5F',
    WillowLight='95AA64',LeafFall='99A94C',FlowerHeart='76422B',RedEarth='9C644B',Juniper='366147')

def earth_tub(b,r=.461,h=.486):
    b.turn('ClayBody',0,0,[(0,r*.69),(.026,r*.76),(.84*h,r*.932),(.851*h,r),(h,r),
           (h,r*.863),(.78*h,r*.83)],14)
    b.turn('Soil',0,0,[(.751*h,r*.86),(.951*h,r*.89)],14)
    trim(b,'ClayRim',h*.887,r,.025*r,14)
    trim(b,'Peach',h*.773,r*.927,.021*r,14)

def bush(b,x,y,z,r,h,seed=1,scheme=('Myrtle','Elm','Leaf','Bud')):
    # Directed bough tips, with a nucleus behind each cluster.
    b.oval(scheme[0],x,y,z,r*.903,r*.835,h*.94,11,7,True)
    for k in range(14):
        a=k*2.399+seed*.78
        dz=(k+.5)/7-1
        u,v=cos(a)*sqrt(1-dz*dz),sin(a)*sqrt(1-dz*dz)
        cx,cy,cz=x+.808*r*u,y+.764*r*v,z+h*dz*.833
        color=scheme[(k+seed)%len(scheme)]
        b.oval(color,cx,cy,cz,r*.426,r*.431,h*.415,8,5)
        for j in range(5):
            a1=j*2.39+.711*k
            direction=Vector((u+.788*cos(a1),v+.795*sin(a1),dz+.595*sin(1.93*j+k))).normalized()
            cross=direction.orthogonal().normalized()
            base=Vector((cx,cy,cz)) + direction*(.164*r)
            tip=Vector((cx,cy,cz))+Vector((direction.x*r,direction.y*r,direction.z*h))*(.508+.022*cos(k+j))
            color2=scheme[(k+j+seed)%len(scheme)]
            with b.at(matrix=Matrix.Translation(base.lerp(tip,.534))@direction.to_track_quat('Z','Y').to_matrix().to_4x4()):
                b.oval(color2,0,0,0,r*.103,r*.072,(tip-base).length*.519,6,4,True)

def fruit_tree(b,orange=False):
    with b.section('Tub'):
        if orange:earth_tub(b,.39,.542)
        else:
            b.turn('Soil',0,0,[(0,.474),(.158,.47)],13)
            trim(b,'Sandstone',.106,.484,.086,13)
            for u,v in ring(10):b.rod('Rafter',(.481*u,.481*v,.006),(.488*u,.488*v,.17),.028,6)
    with b.section('Trunk'):
        b.pipe('PearBark',[(0,0,.118),(.046,-.031,.62),(.021,.049,1.18),(-.071,.032,1.641),(.024,.018,2.04)],
               [.127,.107,.093,.066,.037],11)
        for x,y in ([] if orange else ring(5)):
            b.pipe('OakDark',[(x*.357,y*.357,.126),(.082*x,.082*y,.236),(0,0,.514)],[.033,.068,.035],7)
    for j in range(5):
        a=j*2.4+.401
        d=(.363 if orange else .536)*(1-j*.022) if j<4 else 0
        x,y=d*cos(a),d*sin(a)
        h=(.496 if orange else .641)
        z=(1.491+.197*j if orange else 1.823+.279*j)
        with b.section('Trunk'):
            b.pipe('PearBark',[(0,0,.847+.171*j),(.51*x,.49*y,z-.531),(x,y,z-.141)],[.067,.045,.019],8)
        with b.section('Canopy'):
            bush(b,x,y,z,h,h*1.061,j,('Juniper','Myrtle','Leaf','Basil') if orange else ('Elm','Foliage','Bud','Leaf'))
        with b.section('Fruit'):
            for k in range(6):
                t=k*TAU/6+.42*j
                dx,dy=1.196*h*cos(t),1.172*h*sin(t)
                t0=z-h*(.604-.313*sin(k*4.29+j))
                b.rod('Stem',(x+dx*.684,y+dy*.681,z),(x+dx,y+dy,t0+.087),.008,6)
                with b.at(x+dx,y+dy,t0,az=t):
                    if orange:new_good(b,'Orange',k,False)
                    else:fruit(b,'Apple',k,.06,False)

@item('Apple-tree','Bearing apple tree in a ring of sandstone.')
def apple_tree(b):fruit_tree(b)
@item('Orange-tree','Potted citrus tree for a café or courtyard.')
def orange_tree(b):fruit_tree(b,True)

@item('Lombardy-poplar','A narrow tree for the edge of a court.')
def poplar(b):
    b.turn('LakeStone',0,0,[(0,.401),(.124,.401),(.149,.374),(.149,.316),(.067,.31)],12)
    b.turn('Soil',0,0,[(.051,.347),(.122,.339)],12)
    b.pipe('Bark',[(0,0,.112),(.012,.032,1.187),(.026,-.06,2.501),(-.031,.017,3.972),(-.032,.026,4.482)],
           [.143,.089,.062,.041,.013],11)
    for j in range(5):
        r=(.404,.536,.557,.438,.272)[j]
        bush(b,.04*cos(j*2.4),.041*sin(j*2.4),1.68+.72*j,r,.711,j,('Poplar','Leaf','Olive','Bud'))

@item('Weeping-willow','Long flexible shoots hanging from a forked trunk.')
def willow(b):
    b.turn('Soil',0,0,[(0,.557),(.119,.544)],16)
    trim(b,'LakeStone',.09,.542,.086,16)
    b.pipe('Bark',[(-.124,0,.119),(-.251,.021,.627),(-.064,.029,1.402),(.131,.034,1.894),(.051,-.052,2.79)],
           [.281,.192,.157,.126,.04],11)
    for j in range(7):
        a=2.4*j
        x,y=1.03*cos(a),1.063*sin(a)
        z=2.906+.379*sin(j*2.1)
        b.pipe('PearBark',[(-.063,.044,1.443),(.45*x,.423*y,2.109),(.733*x,.681*y,z-.125),(.861*x,.822*y,z-.022),(x,y,z+.007)],
               [.105,.072,.046,.028,.014],8)
        b.oval('Myrtle',x*.775,y*.793,z-.104,.639,.668,.519,9,6)
        for k in range(11):
            ang=a+(k-5)*.107
            dx,dy=cos(ang),sin(ang)
            r=1.375+.217*sin(k*2.32+a)+.118*cos(j*2.857)
            low=.536+.892*(.53+.47*cos(k*1.822+.72*j))+.227*sin(j*2.87)
            colour=('Willow','Elm','WillowLight','Foliage')[k%4]
            line=[(x*.84,y*.84,z),(.77*r*dx,.77*r*dy,z+.19),(.938*r*dx,.93*r*dy,z+.089),
                  (r*dx,r*dy,z-.147),(r*1.047*dx,r*1.047*dy,(z+low)/2),(r*dx+.143+.107*sin(a),r*dy-.074,low)]
            b.pipe(colour,line,[.047,.063,.069,.064,.04,.006],7)
            for i in range(8):
                a0=Vector(line[3+i//4]);v=Vector(line[4+i//4])
                p=a0.lerp(v,(.52+i%4)/4)
                tip=p+Vector((dx*.104+.066*cos(k),dy*.13+.046*sin(i),-.304))
                with b.at(matrix=Matrix.Translation(p.lerp(tip,.428))@(tip-p).to_track_quat('Z','Y').to_matrix().to_4x4()):
                    b.oval(colour if i%2 else 'WillowLight',0,0,0,.057,.051,.194,5,4)
    bush(b,.064,0,3.103,.853,.655,2,('Willow','WillowLight','Myrtle','Leaf'))

def planter(b,w,d,h):
    for u in (-1,1):
        for j in range(3):
            b.box(('Oiled','Grain','Cut')[j],0,(d/2-.026)*u,h*(j+.5)/3,w,.053,h/3-.004,.003)
            b.box('Cut',u*(w/2-.026),0,h*(j+.5)/3,.053,d-.107,h/3-.004,.003)
        for v in (-1,1):
            b.box('Oak',u*(w/2-.065),v*(d/2-.065),h*.5,.076,.076,h,.005)
            for z in (.03,h-.039):
                b.rod('Iron',(u*(w/2-.068),v*(d/2-.036),z),(u*(w/2-.068),v*(d/2+.003),z),.009,7)
    b.box('Soil',0,0,h*.422,w-.089,d-.089,h*.84,.023)

@item('Rose-trellis','Arch with climbing roses. A 1.6 m path fits between the planters.')
def garden_gate(b):
    for s in (-1,1):
        with b.at(s*1.031,0,0):planter(b,.431,.767,.342)
        for y in (-.276,.276):
            b.box('PineGreen',1.031*s,y,1.195,.072,.069,2.276,.009)
            arch(b,'PineGreen',0,2.312,1.067,.729,.072,y-.034,.068,20) if s==1 else None
        for i in range(8):
            h=.39+i*.262
            b.box('Moss',s*1.031,0,h,.048,.604,.053,.003)
            b.beam('Moss',(1.029*s,.253,h),(1.029*s,-.253,h+.266),.026)
        for j in range(3):
            path=[(1.028*s+.115*sin(i*1.475+j),-.218+j*.195+.086*cos(i*1.139+j),.24+.152*i) for i in range(15)]
            path += [(s*1.032*cos(k*pi/14),-.291+j*.232,2.321+.704*sin(k*pi/14)) for k in range(1,6-j)]
            b.pipe('Basil',path,.019,6)
            for i,(x,y,z) in enumerate(path[:-1]):
                blade(b,'Leaf',(x,y,z),(x+.163*cos(i*3.69),y+.161*sin(i*3.69),z+.112),.073,i*.668)
                if (i+j)%3==1:bloom(b,(x,y,z),(x+.068*s,y-.083,z+.062),'Berry' if j!=1 else 'Rose',.069,False)
    for a in [pi*i/9 for i in range(1,9)]:b.box('PineGreen',1.035*cos(a),0,2.313+.69*sin(a),.061,.651,.059)

@item('Box-hedge','Clipped 2.9 m hedge with a low masonry planter.')
def hedge(b):
    b.box('Limestone',0,0,.126,2.88,.581,.252,.058)
    b.box('LakeStone',0,0,.271,2.913,.597,.061,.036)
    b.box('Myrtle',0,0,.548,2.771,.517,.564,-.069)
    for j in range(16):
        x=(j-7.5)*.167+.013*cos(j*1.724)
        for s in (-1,1):
            b.oval(('Leaf','Basil','Elm')[j%3],x,s*(.132+.031*sin(j*2.64)),.746+.039*sin(j*2.71),.179,.163,.15+.026*cos(j*2.61),7,5)
            for i in range(3):
                h=.411+.148*i+.047*cos(j*2.47+i*1.472)
                b.oval('Myrtle' if i!=1 else 'Leaf',x+.029*sin(i*2.72+3.61*j),s*(.203+.021*sin(i*2.54)),h,.136,.092,.151,6,4)

@item('Herb-trough','Three planted herbs with a slate marker in a long stone box.')
def herbs(b):
    b.box('Stone',0,0,.14,1.32,.435,.28,-.016)
    b.box('Calcite',0,0,.256,1.357,.462,.073,-.008)
    b.box('Soil',0,0,.291,1.256,.36,.025,.024)
    for i in range(3):
        with b.at(.399*(i-1),0,.299):
            for j in range(7):
                a=j*2.39
                h=.192+.113*cos(j*2.68+i)
                b.rod('Chive',(.067*cos(a),.067*sin(a),0),(.131*cos(a),.131*sin(a),h),.008,6)
                for k in range(4):
                    t=.371+.201*k
                    x,y=(.067+.064*t)*cos(a),(.067+.064*t)*sin(a)
                    blade(b,('Basil','Sprig','Olive')[i],(x,y,t*h),(x+.076*cos(a+k),y+.076*sin(a+k),t*h+.088),.036,k*.3)
    b.rod('Oak',(0,-.132,.264),(0,-.173,.504),.012)
    b.box('Ink',0,-.181,.508,.196,.027,.097,.007)
    letters(b,'MINT',0,-.197,.504,.049)


@item('Vegetable-bed','Raised rows of brassicas and root vegetables with a small cane support.')
def veg_bed(b):
    planter(b,2.507,1.231,.307)
    for j in range(4):
        for k in range(9):
            if j==3 and k in (1,4,5):continue
            with b.at((k-4)*.268,(j-1.5)*.27,.239,az=j*.42+k*2.373):
                if j==2:
                    b.oval('Leaf',0,0,.096,.098,.097,.099,9,5)
                    leaves(b,.048,.124,.05,.149,9)
                elif j==1:root_crop(b,k,.91)
                elif j==3:
                    b.rod('Chive',(0,0,0),(0,0,.432),.012,6)
                    for t in range(3):
                        blade(b,'Thyme',(0,0,.111*t+.066),(.096*cos(t*2.4),.101*sin(t*2.4),.111*t+.219),.039,t)
                    b.oval('Poppy',.036,0,.345,.051,.051,.048)
                else:
                    b.turn('Beet',0,0,[(0,.043),(.047,.045),(.086,.021)],8)
                    leaves(b,.069,.096,.026,.214,6,('Olive','Sprig'))
    for s in (-1,1):b.rod('Grain',(s*1.126,.451,.237),(s*1.113,.477,.972),.021)
    for h in (.47,.62,.829):
        b.rod('Loop',(-1.121,.471,h),(1.121,.471,h),.007)

@item('Pumpkin-patch','Broad winding vines with seven pumpkins of different sizes.')
def pumpkins(b):
    planter(b,2.631,1.079,.217)
    for j in range(2):
        path=[((k-6)*.202,(j-.5)*.443+.124*sin(k*1.333+j*2.1),.194+.024*sin(k*1.631)) for k in range(13)]
        b.pipe('Basil',path,.019,7)
        for i,(x,y,z) in enumerate(path):
            with b.at(x,y,z-.013,az=i*1.34):
                leaves(b,0,.169,.065,.097,5)
        for k in range(3+j):
            x,y,z=path[2+k*(4-j)]
            with b.at(matrix=pose(x,y,.175,k*2.4)@Matrix.Scale(1.44+.403*sin(1.87*k+j),4)):
                new_good(b,'Pumpkin',k)

@item('Sunflower-tub','A big zinc planter with five bent sunflower heads.')
def sunflower(b):
    flower_pail(b,'Pewter',.287,.392)
    for i in range(5):
        a=2.4*i
        x,y=(.307 if i<4 else .037)*cos(a),(.316 if i<4 else .034)*sin(a)
        h=(1.511,1.093,1.223,1.731,1.282)[i]
        line=[(x*.39,y*.39,.29),(x*.68,y*.79,.794),(x,y,h-.227),(x,y-.029,h-.073),(x,y-.102,h)]
        b.pipe('Leaf',line,.016,7)
        for j in range(3):
            start=Vector(line[1]).lerp(Vector(line[2]),j*.379)
            blade(b,'Olive' if j%2 else 'Leaf',start,start+Vector((.165*cos(j*2.4),.211*sin(j*2.4),.154)),.086,j+a)
        with b.at(x,y-.102,h,a*.091-.254,rx=1.084+.215*cos(i)):
            for j in range(13):
                with b.at(az=TAU*j/13,ry=-.173):
                    b.oval('Maize' if j%2 else 'Pollen',.092,0,.002,.065,.029,.017,7,4)
            b.oval('FlowerHeart',0,0,.007,.071,.071,.037,12,6)
            for k in range(15):
                r=.058*sqrt(k/15)
                b.oval('Mustard',r*cos(2.4*k),r*sin(2.4*k),.007+.037*sqrt(1-(r/.071)**2),.005,.005,.006,5,3)

@item('Nursery-frame','A three-tier growing rack with an angled glass rain hood.')
def nursery(b):
    for s in (-1,1):
        for j in (-1,1):
            h=1.719+.104*j
            b.box('Kelp',s*.882,j*.332,h/2,.062,.069,h,.005)
        b.beam('Kelp',(s*.88,-.42,1.588),(s*.88,.417,1.862),.055,.061)
    for h in (.168,.722,1.278):
        b.box('Cut',0,0,h,1.865,.729,.06,.007)
        for k in range(6 if h<1 else 4):
            with b.at(.271*(k-2.5),-.103 if k%2 else .099,h+.03):
                earth_tub(b,.116,.17)
                if h<.7 and k==1:continue
                leaves(b,.149,.138,.041,.182+.063*sin(k*1.23),8)
    with b.at(0,0,1.759,rx=.316):
        b.box('Pane',0,0,0,1.849,.858,.031)
        for k in (-1,0,1):b.box('Rail',.892*k,0,0,.058,.909,.069)
        for s in (-1,1):b.box('Rail',0,.432*s,0,1.877,.053,.068)

@item('Bee-hive','Two stacked supers, landing board and removable gabled cap.')
def hive(b):
    legs(b,'Oiled',.509,.471,.278,.037,.031)
    b.box('Oak',0,-.065,.26,.682,.762,.078,.009)
    for j in range(3):
        h=.429+.29*j
        col=('HoneyCake','Cloud','Beeswax')[j]
        b.box(col,0,0,h,.627,.589,.294,.01)
        for s in (-1,1):
            b.box('Grain',s*.311,0,h+.034,.052,.18,.039,.008)
            b.box('Oak',0,s*.297,h+.03,.164,.01,.034,.017)
        b.box('Cut',0,0,h-.131,.636,.603,.022,.005)
    b.box('Shadow',0,-.3,.327,.353,.012,.037)
    b.box('Birch',0,-.38,.309,.61,.175,.021,.004)
    with b.section('Roof'):
        b.profile('Ash',[(-.353,1.137),(.353,1.137),(0,1.332)],-.33,.33)
        for s in (-1,1):
            b.profile('Wader',[(0,1.321),(.403*s,1.103),(.403*s,1.149),(0,1.369)],-.378,.378)
        b.box('Kelp',0,0,1.368,.084,.764,.043,.007)

@item('Potters-wheel','Kick wheel with a seat and freshly thrown bowl.')
def potters_wheel(b):
    legs(b,'Oak',.721,.694,.683,.035,.037)
    b.box('Grain',0,.258,.623,.822,.231,.088,.006)
    b.box('Oiled',0,0,.2,.8,.108,.098,.007)
    b.rod('Iron',(0,-.094,.203),(0,-.094,.697),.046)
    b.box('Oiled',0,0,.631,.775,.869,.111,.057)
    b.turn('Oak',0,-.096,[(.263,.312),(.306,.32),(.329,.32)],18)
    b.turn('Pewter',0,-.096,[(.652,.238),(.691,.262),(.716,.261)],18)
    b.turn('ClayBody',0,-.095,[(.715,.093),(.747,.071),(.834,.155),(.847,.151),(.841,.14),(.744,.054)],19,True)
    for z in (.787,.805,.826):b.band('ClayRim',0,-.095,z,.071+(z-.747)*.963,.003,19)
    b.beam('Grain',(0,.331,.596),(0,.57,.468),.091,.117)
    b.turn('Grain',0,.597,[(.459,.207),(.52,.211)],15)

@item('Cold-frame','Low timber hotbed with one of two glass lids tilted open.')
def coldframe(b):
    planter(b,2.492,1.133,.271)
    for s in (-1,1):
        with b.at(1.212*s,0,0,az=pi/2):
            b.profile('Cut',[(-.548,.252),(.548,.252),(.548,.702),(-.548,.387)],-.032,.032)
        h=.447+.157*s
        b.box('Grain',0,s*.527,(.25+h)/2,2.392,.061,h-.25,.006)
        b.box('Cut',0,s*.526,h,2.481,.076,.146,.005)
        with b.at(.604*s,.534,.681,rx=.29 if s==1 else -.254):
            with b.section('Lids'):
                b.box('Pane',0,-.564,0,1.156,1.128,.028)
                for k in (-1,1):
                    b.box('Sash',.584*k,-.564,0,.054,1.179,.061,.003)
                    b.box('Sash',0,-.561+k*.559,0,1.169,.057,.06,.003)
                b.box('Sash',0,-.564,0,.029,1.126,.054)
                b.box('Brass',0,-1.116,.053,.154,.048,.054,.006)
    b.rod('Steel',(-1.183,-.423,.359),(-1.18,-.427,.926),.016)
    for j in range(4):
        for i in range(10):
            with b.at(.223*(i-4.5),.219*(j-1.5),.218):
                leaves(b,0,.115,.038,.114+.026*j,6)

@item('Seed-rack','Printed seed packets on four raked ledges.')
def seedrack(b):
    for s in (-1,1):
        b.box('Forest',s*.454,0,.678,.043,.067,1.356,.005)
        b.box('Forest',s*.454,0,.036,.074,.532,.072,.005)
    b.box('Grain',0,.058,.776,.926,.052,1.057,.005)
    for j in range(4):
        h=.274+.24*j
        b.box('Cut',0,-.034,h,.937,.173,.038,.004)
        b.box('Leaf',0,-.106,h+.029,.951,.031,.074,.004)
        for i in range(5 if j!=1 else 4):
            with b.at(.169*(i-2),-.04,h+.117,rx=-.121):
                b.box('Linen',0,0,0,.139,.029,.206,.008)
                b.box(('Peel','Poppy','Delft','ClayRim')[j],0,-.018,.073,.135,.009,.029,.002)
                b.oval(('Poppy','Berry','Pollen','Leaf')[(i+j)%4],0,-.019,-.015,.041,.006,.039,9,5)
                b.rod('Basil',(0,-.019,.016),(.016,-.019,.041),.005)
    placard(b,'SEEDS',0,0,1.364,1.037,.224,'Kelp')
