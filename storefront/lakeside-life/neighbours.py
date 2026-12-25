"""Town houses, a piece of service architecture and a small park lodge."""
from joinery import *
PALETTE.update(RoseDoor='993F48',Honeysuckle='D96D5D',SpruceDoor='2B5953',SeaBoard='7FA69C',SummerPaint='E5CA8A',
    GabledCream='F4DCAE',RowHouse='CE784F',LodgeWall='B59862',BandRed='A14038',Buttermilk='F5DEA9',
    RainGreen='397771',LakeShade='224D57',GazeboGreen='1A5256',RiverBrass='CD8C39',VillageBark='6A4128',
    PottedMoss='59703A',GardenFern='47723D',FreshTip='95AC56',LightFern='8D9D4A',Sunlit='B8C665')
def planters(b,x,w,z,mat='SpruceDoor',bloom_color='Honeysuckle'):
    b.box(mat,x,.339,z,w,.341,.239,.021)
    b.box('Soil',x,.329,z+.119,w-.073,.283,.018,.01)
    b.box('Larch',x,.337,z+.062,w+.062,.376,.052,.007)
    n=round(w/.196)
    for j in range(n):
        u=x+w*(j+.5-n/2)/n;v=.283+.076*cos(1.7*j)
        b.oval('GardenFern' if j%2 else 'Moss',u,v,z+.18,.147,.131,.129,8,5)
        for t in range(2):
            b.oval(bloom_color if t else 'Cream',u+.06*t,v-.071*t,z+.251+.03*sin(j*2.6+t),.061,.056,.054,8,5)
def hinges(b,x,z=1.841,w=.392,h=1.73,paint='SpruceDoor'):
    b.box(paint,x,.484,z,w,.114,h,.006)
    for i in range(11):b.box('SeaBoard' if paint=='SpruceDoor' else 'Honeysuckle',x,.419,z+(i-5)*.081*h,w-.082,.051,.047,.004)
    for sign in (-1,1):b.box('NightWood',x,.412,z+.333*sign*h,w*.742,.047,.061,.004)
@common('Rose-Cottage','Building','Six-metre stone cottage with opening front, chimney, shutters and a rose trained over the entrance.',(6,6),
        ((2.145,2.776,2.351,110),(4.075,3.212,2.436,93)))
def rose_cottage(b):
    h=3.464
    shell(b,6,6,h,[
        [door(1.737,1.266,2.384,.237),win(3.969,1.696,.956,2.639,.16,3)],
        [win(1.825,1.383,1.162,2.599),win(4.149,1.269,1.162,2.599)],
        [win(1.773,1.481,.941,2.481,.21),door(4.351,1.286,2.453,0,True)],
        [win(2.882,1.827,1.227,2.612,0,3)]],
        ('Mortar','stone','RoseDoor','GabledCream'),'wood')
    with b.section('Front'):
        for x in (2.865,5.068):hinges(b,x)
        planters(b,3.953,1.786,.661)
        for u in (.842,2.546):b.box('Polish',u,.319,1.461,.095,.163,2.922,.008)
        b.box('Polish',1.694,.359,2.901,1.864,.389,.109,.009)
        p=[(.842+.071*sin(k*2.26),.202,.136+k*.191) for k in range(15)]+[
            (.822+.182*k,.209,2.948+.043*cos(k*1.57)) for k in range(10)]
        b.pipe('OliveLeaf',p,.033)
        for k,(x,y,z) in enumerate(p):
            sign=-1 if k%2==1 else 1
            b.oval('Moss' if k%2 else 'PottedMoss',x+.037*sign,y,z,.128,.091,.113,8,5)
            if k%4:
                b.oval('Honeysuckle' if k%3 else 'RoseDoor',x+.042,y-.061,z+.039,.091,.074,.081,9,5)
                b.oval('Gold',x+.05,y-.115,z+.068,.039,.023,.026)
        with b.at(6,0,0,pi/2):
            lamp_on_wall(b,3.11,2.273,'RoseDoor')
        with b.at(6,6,0,pi):
            for x in (.952,5.249):drain(b,x,h,'Copper')
            planters(b,1.732,1.747,.658,'RoseDoor','Daisy')
    rise=2.674;z=h+.072
    gable(b,6,6,z,rise,'GabledCream','Polish','ClayTile')
    with b.section('Gables'):
        for x,y,a in [(0,0,0),(6,6,pi)]:
            with b.at(x,y,0,a):
                for i in range(-2,3):
                    zz=z+rise-.237-abs(i)*.577
                    b.box('Polish',3+.613*i,.489,(z+zz)/2-.051,.112,.171,zz-z+.209,.008)
                b.box('Polish',3,.484,z+.648,3.914,.152,.131,.008)
                with b.at(3,.394,z+.831,rx=pi/2):
                    b.turn('RoseDoor',0,0,[(-.081,.341),(.031,.333)],16)
                    for j in range(4):
                        b.box('SummerPaint',0,(j-1.5)*.105,.032,.371,.061,.027,.006)
    with b.section('Roof'):
        chimney(b,4.443,4.157,z+.541,.755,.607,2.023,'Russet','BathStone')
        flashing(b,4.443,4.157,.771,.627,lambda x,y:z+rise*(min(x,6-x)-.149)/2.851,'Copper')
@common('Tide-House','Building','Deep teal clapboard house with a glazed bay and two entries on opposite walls.',(6,9),
        ((3.195,3.022,2.912,163),(2.822,6.002,2.903,146)))
def tide_house(b):
    h=4.137
    shell(b,6,9,h,[
        [bay(2.255,2.439,.796,2.932,3),door(4.536,1.164,2.747,.198)],
        [win(1.969,1.57,1.232,2.883,.0),win(4.451,1.713,1.232,2.883),win(6.977,1.543,1.232,2.883)],
        [win(1.75,1.738,1.201,2.691,.216),door(3.793,1.38,2.577,.196)],
        [bay(3.027,2.877,.678,2.851,4),win(6.661,1.906,1.237,2.828,.0,3)]],
        ('SeaBoard','board','LakeShade','Whitewash'),'dark')
    with b.section('Front'):
        b.box('Whitewash',4.549,.311,3.243,1.798,.481,.117,-.011)
        for u in (3.724,5.314):
            b.turn('LakeShade',u,.192,[(0,.105),(.172,.113),(.329,.07),(2.761,.057),(2.913,.081),(3.211,.062)],10)
            b.band('Brass',u,.192,2.814,.076,.013,10)
            b.beam('Whitewash',(u,.192,2.885),(4.536+(u-4.536)*.589,.211,3.209),.078,.077)
        for x,y,a,l in sides(6,9):
            with b.at(x,y,0,a):
                for i in range(int((l-1.2)/.387)+1):
                    b.box('Whitewash',.606+i*.386,.426,h-.341,.134,.213,.181,.008)
        with b.at(6,0,0,pi/2):
            for x in (1.966,4.448,6.976):planters(b,x,1.671,.951,'LakeShade','Maize')
            for x in (.704,8.232):drain(b,x,h)
        with b.at(6,9,0,pi):
            lamp_on_wall(b,4.989,2.318,'LakeShade')
        with b.at(0,9,0,-pi/2):drain(b,5.328,h)
    z=h+.068
    with b.at(6,0,0,pi/2):cap(b,9,6,z,z+2.648,'Slate','Pitch',.169,2.371)
    with b.section('Roof'):
        for x,y in ((1.734,5.765),(4.366,2.749)):
            chimney(b,x,y,z+.712,.627,.671,2.131,'Brick','Whitewash')
            flashing(b,x,y,.646,.699,lambda u,v:z+2.648*min((min(u,6-u)-.169)/2.831,(min(v,9-v)-.169)/2.202,1),'Zinc')
@common('Alder-Pair','Building','Two adjoining homes on a nine-metre frontage. Separate thresholds, rooms and rear doors.',(9,6),
        ((2.526,3.012,2.473,166),(6.475,3.047,2.491,152)))
def alder_pair(b):
    h=3.649
    shell(b,9,6,h,[[win(1.696,1.426,.899,2.642),door(3.348,1.217,2.526),
                  door(5.673,1.226,2.526),win(7.333,1.436,.899,2.642)],
               [win(2.037,1.585,1.274,2.574),win(4.161,1.158,1.282,2.578)],
               [door(1.789,1.301,2.56,0,True),win(3.481,1.413,1.209,2.5),win(5.518,1.401,1.209,2.5),door(7.216,1.316,2.561,0,True)],
               [win(3.112,1.874,1.113,2.714,.275,3)]],
        ('SummerPaint','timber','NightWood','Buttermilk'),'wood')
    with b.section('Walls'):
        b.block('GabledCream',4.424,4.576,.713,5.311,.127,h+.017)
    with b.section('Front'):
        for u in (1.702,7.321):planters(b,u,1.547,.643,'Polish','RoseDoor' if u<4 else 'Poppy')
        for u,t in ((3.372,'3'),(5.679,'5')):
            b.box('Polish',u,.385,3.189,1.636,.416,.094,.014)
            b.box('RedClay',u,.319,3.241,1.701,.527,.061,.006)
            placard(b,t,u,.51,2.916,.412,.36,'RoseDoor' if u>4 else 'SpruceDoor','Linen')
        lamp_on_wall(b,4.493,2.328,'NightWood')
        for x,y,a in [(0,6,-pi/2),(9,0,pi/2)]:
            with b.at(x,y,0,a):
                for u in (.767,5.233):drain(b,u,h,'Copper')
    with b.at(9,0,0,pi/2):gable(b,6,9,h+.069,2.054,'SummerPaint','NightWood','Slate',False,.16)
    with b.section('Gables'):
        for x,y,a in [(0,6,-pi/2),(9,0,pi/2)]:
            with b.at(x,y,0,a):
                b.box('NightWood',3,.467,h+.849,.127,.137,1.912,.004)
                for s in (-1,1):b.beam('NightWood',(3,.447,h+.123),(3+s*1.308,.447,h+.955),.092,.106)
    with b.section('Roof'):
        chimney(b,4.498,3.797,h+.877,1.063,.634,2.045,'Russet','Cornice',3)
        flashing(b,4.498,3.797,1.086,.658,lambda x,y:h+.069+2.054*(min(y,6-y)-.16)/2.84,'Zinc')
@common('Coach-House','Building','Open carriage entrance, sliding door, service gate and an exposed timber gable.',(6,6),
        ((3.203,3.21,2.361,153),))
def cart_house(b):
    h=3.577
    shell(b,6,6,h,[[gap(2.526,3.482,2.943)],[win(3.03,2.823,1.633,2.782,.0,4)],
           [door(2.031,1.473,2.659),win(4.17,1.686,1.512,2.603)],[win(3.113,2.127,1.528,2.619,0,3)]],
           ('LodgeWall','board','LakeShade','GabledCream'),'terra')
    with b.section('Doors'):
        b.rod('Iron',(.599,.246,3.167),(5.809,.246,3.167),.053,9)
        for u in (.747,3.239,5.237):b.rod('Iron',(u,.211,3.169),(u,.551,3.169),.041)
        for j in range(9):
            b.box('SpruceDoor',3.927+j*.203,.246,1.596,.197,.096,2.813,.004)
        for u in (3.926,5.547):
            b.rod('Iron',(u,.247,2.867),(u,.247,3.218),.033)
            b.rod('Brass',(u,.186,3.157),(u,.281,3.157),.071)
        for z in (.351,2.892):b.box('RainGreen',4.739,.187,z,1.877,.071,.134,.009)
        b.beam('RainGreen',(3.92,.187,.415),(5.514,.187,2.833),.149,.085)
        b.pipe('Brass',[(3.979,.206,1.206),(3.979,.111,1.21),(3.979,.111,1.511),(3.979,.211,1.511)],.022)
    with b.section('Front'):
        with b.at(6,6,0,pi):lamp_on_wall(b,3.09,2.375,'LakeShade')
    gable(b,6,6,h+.062,1.731,'GabledCream','NightWood','CopperRoof',True)
    with b.section('Gables'):
        for x,y,a in [(0,0,0),(6,6,pi)]:
            with b.at(x,y,0,a):
                b.box('NightWood',3,.473,h+.747,.107,.142,1.593,.005)
                for s in (-1,1):
                    b.beam('NightWood',(3,.483,h+.036),(3+s*1.123,.483,h+.883),.112,.111)
@common('Park-Lodge','Building','Narrow park cabin with a ticket window, work shelf and gabled copper canopy.',(3,6),
        ((1.489,3.566,2.621,124),))
def park_lodge(b):
    h=3.207
    shell(b,3,6,h,[[win(1.498,1.477,1.007,2.613,.073,2)],[door(1.712,1.211,2.399,.212),win(4.107,1.731,.924,2.343)],
        [win(1.501,1.466,1.286,2.551)], [win(2.012,1.416,1.219,2.517),win(4.204,1.49,1.219,2.517)]],
        ('Honeysuckle','board','SpruceDoor','Buttermilk'),'dark')
    with b.section('Front'):
        b.box('Cedar',1.497,.474,.942,1.854,.741,.082,.009)
        for u in (.749,2.251):b.beam('SpruceDoor',(u,.486,.638),(u,.214,.932),.069,.069)
        b.box('Cedar',1.498,.817,.934,1.462,.469,.103,.009)
        b.box('SpruceDoor',1.5,.319,2.824,2.364,.584,.097,.012)
        b.box('CopperRoof',1.5,.299,2.881,2.416,.591,.061,.009)
    gable(b,3,6,h+.063,1.403,'Buttermilk','SpruceDoor','CopperRoof',True)
    with b.section('Gables'):
        placard(b,'PARK',1.499,.5,3.528,1.392,.426,'SpruceDoor','Cream','Brass')
        for y in (.261,5.729):spire(b,1.5,y,h+1.435)
