"""Mill and Oven. A stone mill with a timber gantry and independent wheel, leat and sluice."""
from joinery import *
PALETTE.update(Wheat='DD9D3C',Chaff='EFC473',Rye='965328',Miller='76361F',Butter='F3CD78',HoneyLoaf='C06F2C',
               Crust='A54B25',MilkPaint='E4CB92',Weathered='895739',MillWood='663B2B',Hops='AB993A',
               CanalBed='28726E',Current='74C2B8',Foam='BFDED1',WeirStone='93866F',SiltStone='AC9E81')
def wheatsheaf(b,x,y,z,a=0,f=.9):
    with b.at(x,y,z,0,0,a):
        b.rod('Wheat',(0,0,-.348*f),(0,0,.343*f),.016,6)
        for i in range(4):
            for sign in (-1,1):
                b.beam('Chaff',(.007*sign,0,(.002+i*.066)*f),(.087*sign,0,(.129+i*.066)*f),.047*f,.044*f)
                b.rod('Wheat',(.074*sign,0,(.097+i*.066)*f),(.113*sign,0,(.183+i*.066)*f),.008,5)
@mill('Mill-and-Oven','Building','Grist mill and bakery with a hoist beam, working-height bearing and a vented gable. Add the wheel on its east side.',(9,9),
      ((2.587,3.2,2.779,185),(6.153,3.152,2.826,189),(4.65,6.326,3.,245)))
def mill_building(b):
    w=d=9;h=4.031
    fx=[win(1.946,1.807,.798,2.807,.212,3),door(4.5,1.73,2.773,.336),bay(6.994,2.06,.873,2.8,3)]
    right=[win(1.7,1.224,1.263,2.782,.197),win(7.303,1.286,1.166,2.791,.197)]
    back=[win(2.02,1.836,1.201,2.947,.189,3),gap(4.518,2.215,2.958,.196),win(7.134,1.514,1.306,2.914,.198)]
    left=[win(1.843,1.63,1.451,2.77,.218),win(4.432,1.857,1.183,2.753,.235,3),door(7.164,1.427,2.689,0,True)]
    shell(b,w,d,h,[fx,right,back,left],('Mortar','stone','MillWood','Clinker'),'dark')
    with b.section('Front'):
        for x in (3.217,5.772):lamp_on_wall(b,x,2.478,'MillWood')
        for x in (.896,8.104):drain(b,x,h,'Copper')
        for x,y,a,l in sides(w,d)[1::2]:
            with b.at(x,y,0,a):
                for j in range(10):
                    u=.954+.788*j
                    b.box('MillWood',u,.317,3.874,.118,.517,.122,.013)
                    b.beam('Weathered',(u,.511,3.52),(u,.19,3.871),.086,.079)
                b.box('MillWood',4.5,.421,3.593,8.253,.286,.116,.013)
        sash_sign(b,'MILL AND OVEN',4.5,5.386,3.571,'MillWood','Chaff','Gilt',.287,.546)
        with b.at(9,9,0,pi):
            sash_sign(b,'GRAIN',4.518,1.991,3.589,'MillWood','Cornice','Brass')
            for x in (3.156,5.827):lamp_on_wall(b,x,2.536,'MillWood')
        with b.at(9,0,0,pi/2):
            for x in (3.149,5.851):
                b.box('MillWood',x,.446,1.958,.191,.276,3.661,.008)
                b.beam('MillWood',(x,.454,1.289),(4.5,.454,2.018),.171,.18)
            b.box('Weathered',4.5,.363,1.855,2.984,.249,.249,.016)
            b.box('MillWood',4.5,.367,2.345,.833,.504,.883,.041)
            b.rod('Iron',(4.5,.546,2.347),(4.5,.038,2.347),.324,16)
            b.rod('Brass',(4.5,.123,2.347),(4.5,0,2.347),.207,15)
    z=h+.048;pitch=3.694
    gable(b,w,d,z,pitch,'MilkPaint','MillWood','Slate',False,.153)
    with b.section('Gables'):
        for x,y,a,l in sides(w,d)[::2]:
            with b.at(x,y,0,a):
                for j in range(-4,5):
                    u=4.5+j*.763
                    top=z+pitch*(1-abs(u-4.5)/(4.5-.153))-.123
                    b.box('MillWood',u,.497,(top+h)/2,.127,.143,top-h+.137,.011)
                for j in (-1,1):
                    b.beam('MillWood',(4.5+j*.771,.483,z+.028),(4.5+j*2.527,.483,z+1.391),.148,.138)
                    b.beam('MillWood',(4.5+j*3.01,.483,z+.012),(4.5+j*1.471,.483,z+1.743),.143,.142)
                b.box('MillWood',4.5,.474,z+1.829,4.205,.157,.143,.011)
                if not y:
                    b.box('MillWood',4.5,.319,z+1.009,1.391,.358,1.514,.042)
                    b.box('Claret',4.5,.143,z+1.009,1.196,.073,1.326,.032)
                    for j in (-1,0,1):wheatsheaf(b,4.5+j*.216,.091,z+1.053,.41*j,1.209)
                    b.box('Chaff',4.5,.069,z+.679,.476,.074,.064,.014)
                else:
                    b.box('DeepStone',4.5,.359,z+.878,1.482,.309,1.478,.021)
                    for j in range(7):b.box('Cedar',4.5+(j-3)*.189,.201,z+.861,.173,.066,1.365,.001)
                    for q in (-1,1):b.box('MillWood',4.5,.139,z+.875+q*.491,1.388,.118,.152,.006)
                    b.box('Weathered',4.5,.341,z+2.12,.194,.613,.18,.006)
                    with b.at(4.5,.153,z+1.975,pi/2):
                        hand_wheel(b,0,0,0,.124,'Iron',4,.023)
                    b.rod('Twine',(4.5,.03,z+1.98),(4.5,.03,z-.031),.016)
    with b.section('Roof'):
        surface=lambda x,y:z+pitch*(min(x,9-x)-.153)/(4.5-.153)
        chimney(b,2.763,6.364,z+1.409,1.121,.849,2.618,'Russet','Portland')
        flashing(b,2.763,6.364,1.133,.861,surface,'Zinc')
        for y in (1.931,3.279,4.627,5.975,7.323):
            x=1.841
            with b.at(x,y,surface(x,y),0,0,-atan(pitch/(4.5-.153))):
                b.box('Pitch',0,0,.028,.638,.811,.146,.023)
                for i in range(5):b.box('Tin',-.213+.108*i,0,.108,.076,.678,.024,.007)
@floor_tile
@mill('Leat-3x3','Ground','Mill race with a 1.92 m open channel. Water flows in local Y. Match the two stone banks.',(3,3))
def millrace(b):
    b.box('Bed',1.5,1.5,-.249,3,3,.192)
    b.box('Bed',1.5,1.5,-.157,2.811,2.93,.076)
    b.block('CanalBed',.54,2.46,0,3,-.153,-.058)
    b.box('PoolWater',1.5,1.5,-.029,1.92,3,.058)
    for x in (.27,2.73):
        b.box('WeirStone',x,1.5,-.094,.537,3,.118)
        for j in range(6):
            b.box(('SiltStone','Portland','Stone','SiltStone','LakeStone','Stone')[j],x,.25+j*.5,-.042,.54,.497,.084,.011)
    for j in range(8):
        x=.704+((j+1)*.617%1.489);y=.289+((j+1)*.599%2.433)
        b.oval('Current',x,y,-.004,.029,.115+.036*(j%3),.006,7,4)
        b.oval('Foam',x+.04,y+.066,-.002,.008,.046,.003,7,4)

@mill('Leat-Wheel','Machinery','Wheel with twenty-four buckets and a braced cradle. Align its southwest origin with the first of three consecutive leat tiles.',(3,9))
def wheel(b):
    with b.at(0,1.5,0):wheel_centre(b)
def wheel_centre(b):
    # Axle runs along X at 2.347 m, centred on Y = 3 m.
    z=2.347
    for x in (.301,2.707):
        for s in (-1,1):
            b.beam('MillWood',(x,3+s*1.169,.168),(x,3+s*.076,z+.042),.173,.182)
            b.box('Weathered',x,3+s*1.209,.168,.404,.399,.336,.027)
        b.box('Weathered',x,3,.153,.293,2.89,.217,.017)
        b.box('MillWood',x,3,1.778,.242,1.611,.189,.014)
        b.box('MillWood',x,3,z-.162,.359,.614,.253,.017)
        b.box('Iron',x,3,z,.372,.414,.293,.049)
    b.rod('Weathered',(0,3,z),(2.958,3,z),.178,12)
    for s in (-1,1):
        x=1.5+s*.622
        with b.at(x,3,z,pi/2):
            for a in range(8):
                phi=TAU*a/8
                b.beam('Weathered',(0,0,0),(1.999*cos(phi),0,1.999*sin(phi)),.151,.164)
            with b.at(0,0,0,rx=pi/2):
                b.turn('MillWood',0,0,[(-.142,.339),(.142,.339)],12)
                b.turn('Iron',0,0,[(-.102,.359),(.102,.359)],12)
                for i in range(24):
                    with b.at(0,0,0,(i-.5)*TAU/24):
                        for r,t,k in [(1.941,.273,'MillWood'),(2.057,.061,'Iron')]:
                            a=pi/24
                            b.slab(k,[(q*cos(u),q*sin(u)) for q,u in [(r-t/2,-a),(r+t/2,-a),(r+t/2,a),(r-t/2,a)]],-.089 if k=='MillWood' else -.105,.089 if k=='MillWood' else .105)
                        b.turn('Brass',1.941,0,[(-.111,.037),(.111,.037)],7)
    with b.at(1.5,3,z,pi/2,pi/2):
        for i in range(24):
            with b.at(0,0,0,TAU*i/24):
                b.box('Oak' if i%3 else 'Weathered',2.145,0,0,.404,.079,1.452,.009)
                b.box('Clinker',2.313,.085,0,.058,.174,1.439,.012)
                b.box('RussetLeather',1.918,.251,0,.063,.528,1.329,.009)
@mill('Sluice-Gate','Structure','Pair of gateposts, rising spindle and wheel. The channel and banks are separate parts.',(3,3))
def sluice(b):
    for x in (.287,2.713):
        b.box('MillWood',x,1.481,1.162,.223,.288,2.324,.017)
        b.box('WeirStone',x,1.5,.263,.449,.576,.526,.041)
        b.box('Iron',x,1.482,2.112,.259,.327,.117,.021)
    b.box('Weathered',1.5,1.484,2.248,2.933,.289,.216,.017)
    for i in range(5):b.box('Clinker',1.5,1.5,i*.197+.297,2.278,.105,.193,.013)
    for x in (.639,2.361):b.box('MillWood',x,1.427,.695,.085,.101,.968,.007)
    b.rod('Iron',(1.5,1.5,1.018),(1.5,1.5,2.62),.041,9)
    for j in range(12):b.band('Zinc',1.5,1.501,1.218+j*.078,.046,.009,7,4)
    with b.at(1.5,1.5,2.58,rx=pi/2):hand_wheel(b,0,0,0,.333,'PostRed',7,.037)
