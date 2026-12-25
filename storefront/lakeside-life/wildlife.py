"""The lake, the orchard and two companions, posed as independent sculptures."""
from green import *
PALETTE.update(DuckDown='B28B5D',Bill='E89936',Drake='224F42',DuckBrown='7C4128',MallardBlue='3C5672',Swan='F4F1DA',
    Feather='D9CDB3',Tabby='B7632A',Butter='F5D09D',MousePink='DC8982',PetEye='402820',PetWhite='F6EBD1',
    Liver='78452E',LiverShade='643425',GullBack='9BADA9',Fur='987A5F',FurTip='B79064',Squirrel='AF572C',
    SquirrelTail='A45122',RobinRed='D36134',Pinecone='654127')
def pupil(b,x,y,z,r):
    b.oval('PetEye',x,y,z,r,r,r,10,6)
    b.oval('PetWhite',x-r*.216,y-.744*r,z+.451*r,r*.258,r*.243,r*.26,7,4)
def wing(b,c,side,x,y,z,w,d,h,angle):
    with b.at(x*side,y,z,rx=angle):
        b.oval(c,0,0,0,w,d,h,13,7)
        for i in range(3):
            b.oval(c,side*.487*w,d*(.429+i*.139),h*(.137*i-.468),.47*w,.573*d,.239*h,10,6)
@common('Mallard','Wildlife','Swimming drake with a narrow white collar, green head and blue speculum.')
def mallard(b):
    body(b,'DuckDown',[(0,.134,.244),(.083,.171,.301),(.143,.162,.297),(.198,.111,.199),(.217,.061,.107)],16)
    b.oval('DuckBrown',0,-.197,.147,.119,.141,.116)
    b.turn('Drake',0,-.204,[(.18,.09),(.295,.064),(.373,.066)],14)
    b.band('Swan',0,-.204,.241,.082,.012,14)
    with b.at(0,-.214,.356,az=-.226):
        b.oval('Drake',0,0,0,.116,.131,.117,14,8)
        for s in (-1,1):pupil(b,.097*s,-.047,.017,.015)
        b.oval('Bill',0,-.148,-.035,.077,.114,.032)
        b.oval('DuckBrown',0,-.247,-.038,.024,.018,.016)
    for s in (-1,1):
        wing(b,'Feather',s,.133,.029,.127,.061,.206,.091,.157)
        b.oval('MallardBlue',.172*s,.13,.131,.024,.094,.043)
        b.oval('Ink',.031*s,.289,.182,.042,.123,.051,9,5)
@common('Mute-Swan','Wildlife','A floating swan with an S-shaped neck and raised wing tips.')
def swan(b):
    body(b,'Swan',[(0,.264,.413),(.109,.317,.556),(.263,.303,.536),(.366,.208,.343),(.431,.098,.119)],20)
    for s in (-1,1):
        wing(b,'Swan',s,.233,.122,.298,.127,.453,.214,.381)
        for j in range(5):
            with b.at(s*.231,.251+.053*j,.389+.028*j,rx=.535):
                b.oval('PetWhite' if j%2 else 'Swan',s*.074,0,0,.061,.242,.074)
    b.pipe('Swan',[(0,-.321,.21),(.016,-.417,.384),(.068,-.376,.591),(.083,-.277,.729),
           (.074,-.294,.893),(.061,-.393,.986),(.029,-.537,1.009)],
           [.169,.109,.088,.073,.072,.079,.09],16)
    with b.at(.016,-.561,.986,az=-.389,rx=.296):
        b.oval('Swan',0,0,0,.115,.161,.116,16,8)
        b.pipe('Bill',[(0,-.107,-.032),(0,-.201,-.056),(0,-.298,-.073)],[.063,.056,.028],11)
        b.oval('PetEye',0,-.159,.007,.062,.054,.049)
        for s in (-1,1):pupil(b,s*.085,-.089,.021,.017)
def ear_cat(b,x,sg):
    b.loft('Tabby',[[(x+u*w,y+v*d,z) for u,v in ring(8)] for w,d,y,z in
      [(.061,.042,.009,.036),(.047,.033,.004,.09),(.008,.011,.019,.173)]],True)
    b.profile('MousePink',[(x-.029*sg,.079),(x+.041*sg,.084),(x+.011*sg,.144)],-.027,.011)
@common('Window-Cat','Wildlife','Ginger cat perched on its haunches with striped tail curled around two pale paws.')
def kitten(b):
    body(b,'Tabby',[(0,.109,.106,.039),(.077,.121,.142,.024),(.147,.111,.123,.011),(.301,.091,.084,-.063),(.373,.062,.067,-.081)])
    b.oval('Butter',0,-.133,.224,.076,.042,.109)
    for s in (-1,1):
        b.oval('Tabby',s*.091,.026,.089,.069,.089,.089)
        b.oval('Tabby',s*.056,-.109,.134,.046,.044,.129)
        b.oval('Butter',s*.055,-.137,.028,.047,.063,.028)
    tail=[(.048,.099,.086),(.147,.153,.066),(.194,.06,.036),(.185,-.081,.034),(.154,-.211,.037),(.068,-.247,.039)]
    b.pipe('Tabby',tail,[.034,.038,.031,.032,.034,.029],10)
    for i in range(2,6):
        a=Vector(tail[i]);c=Vector(tail[i-1]);b.rod('Liver',a.lerp(c,.325),a.lerp(c,.586),.034,10)
    b.oval('Butter',*tail[-1],.036,.036,.033)
    with b.at(0,-.097,.423,az=.472,rx=-.156,ry=.081):
        b.oval('Tabby',0,0,0,.137,.119,.127,16,9)
        for s in (-1,1):
            ear_cat(b,s*.083,s)
            b.oval('Butter',s*.028,-.103,-.041,.047,.032,.042)
            pupil(b,s*.072,-.096,.005,.016)
            b.oval('Liver',.103*s,-.058,.031,.026,.016,.043,8,5)
            for j in range(2):b.rod('Butter',(s*.05,-.129,-.034),(s*.176,-.148,-.037+j*.024),.0022,5)
        b.oval('MousePink',0,-.133,-.022,.018,.015,.014)
        for j in range(3):b.oval('Liver',(j-1)*.033,-.072,.085,.011,.019,.036)
@common('Shop-Spaniel','Wildlife','A liver-and-white spaniel mid-step, with a collar, gold tag and lifted tail.')
def spaniel(b):
    b.oval('PetWhite',0,0,.369,.146,.309,.162,14,8)
    b.oval('Liver',.016,.167,.414,.161,.189,.127)
    b.oval('Liver',-.095,-.051,.394,.066,.093,.112)
    for s in (-1,1):
        for j in (-1,1):
            y=j*.208
            p=y-.073*s*j
            b.pipe('PetWhite',[(s*.086,y,.361),(s*.107,p+.031*j,.221),(s*.113,p,.063)],[.078,.051,.037],10)
            b.oval('PetWhite',s*.113,p-.026,.04,.056,.076,.04)
            if s==j:b.oval('Liver',.104*s,y,.277,.06,.074,.093)
    b.pipe('Liver',[(0,.214,.419),(.069,.357,.516),(.11,.464,.641),(.134,.529,.679)],[.067,.055,.038,.013],11)
    b.oval('PetWhite',.124,.511,.665,.038,.042,.041)
    b.pipe('PetWhite',[(0,-.176,.347),(.011,-.231,.462),(.014,-.271,.634)],[.144,.125,.113],11)
    with b.at(.007,-.253,.553,rx=.211):
        b.turn('RoseDoor',0,0,[(-.021,.129),(.024,.13)],16)
        b.oval('Brass',0,-.138,-.039,.034,.017,.048)
    with b.at(.013,-.291,.669,az=-.424,rx=-.123):
        b.oval('Liver',0,0,.012,.167,.169,.157,15,9)
        b.oval('PetWhite',0,-.108,.031,.049,.067,.119)
        b.oval('PetWhite',0,-.151,-.029,.098,.124,.072)
        b.oval('PetEye',0,-.264,-.006,.049,.032,.034)
        b.oval('MousePink',.018,-.207,-.094,.036,.037,.052)
        for s in (-1,1):
            pupil(b,s*.084,-.137,.031,.019)
            with b.at(.17*s,0,-.037,rx=.179):b.oval('LiverShade',0,0,-.026,.076,.109,.172,12,7)
@common('Robin-Perch','Wildlife','A red-breasted robin on a short fork of mossy wood.')
def robin(b):
    b.turn('VillageBark',0,0,[(0,.111),(.097,.089),(.149,.068)],9)
    b.rod('VillageBark',(.011,0,.076),(.14,.051,.151),.032)
    b.oval('GardenFern',-.071,.054,.072,.051,.046,.067,8,5)
    for s in (-1,1):
        b.rod('Pinecone',(.031*s,-.009,.137),(.036*s,.014,.201),.008,6)
        b.rod('Pinecone',(.031*s,-.058,.151),(.031*s,.035,.151),.008,5)
    b.oval('Fur',0,0,.26,.09,.12,.104,12,8)
    b.oval('RobinRed',0,-.061,.247,.073,.079,.081)
    b.oval('Fur',0,-.053,.35,.078,.097,.081)
    for s in (-1,1):
        wing(b,'LiverShade',s,.069,.034,.266,.031,.109,.069,-.12)
        pupil(b,s*.059,-.104,.359,.011)
    b.pipe('PetEye',[(0,-.132,.342),(0,-.186,.345)],[.019,.004],7)
    b.pipe('Pinecone',[(0,.072,.247),(.042,.222,.319)],[.041,.022],8)
@common('Quay-Gull','Wildlife','Standing gull with folded grey wings, black primaries and yellow webbed feet.')
def gull(b):
    for s in (-1,1):
        b.rod('Bill',(.044*s,0,.018),(.057*s,.014,.213),.013,7)
        with b.at(.048*s,0,0,az=.164*s):
            b.slab('Bill',[(-.044,-.081),(-.034,.024),(.021,.028),(.045,-.079)],0,.018)
    b.oval('Swan',0,0,.254,.117,.228,.139,15,8)
    for s in (-1,1):
        wing(b,'GullBack',s,.087,.053,.264,.047,.177,.081,.138)
        b.oval('Ink',s*.081,.21,.279,.034,.127,.036)
    b.oval('Swan',0,-.137,.343,.099,.114,.148)
    b.oval('Swan',0,-.169,.439,.104,.134,.089,14,7)
    for s in (-1,1):pupil(b,s*.084,-.216,.456,.014)
    b.pipe('Bill',[(0,-.244,.433),(0,-.342,.43),(0,-.411,.409)],[.042,.031,.014],10)
@common('Hazelnut-Squirrel','Wildlife','Rust-red squirrel holding a nut between its front paws, with a high curling brush.')
def squirrel(b):
    body(b,'Squirrel',[(0,.068,.077,.011),(.098,.111,.126),(.161,.107,.101),(.267,.076,.06,-.037)])
    b.oval('Butter',0,-.077,.151,.071,.068,.114)
    for s in (-1,1):
        b.oval('Squirrel',.068*s,0,.095,.067,.081,.089)
        b.oval('Squirrel',.071*s,-.069,.028,.048,.119,.028)
        b.pipe('Squirrel',[(s*.071,-.039,.218),(s*.072,-.098,.172),(s*.048,-.175,.183)],[.038,.033,.029],9)
    b.oval('Pinecone',0,-.171,.18,.054,.056,.054)
    b.pipe('SquirrelTail',[(0,.062,.062),(.016,.201,.124),(.069,.261,.293),(.062,.211,.41),(.076,.109,.431),(.047,.076,.394)],
           [.058,.079,.119,.118,.091,.051],13)
    with b.at(0,-.079,.311,az=.337):
        b.oval('Squirrel',0,0,0,.093,.113,.1)
        for s in (-1,1):
            pupil(b,s*.063,-.071,.011,.016)
            b.oval('SquirrelTail',s*.051,-.011,.084,.031,.029,.057)
        b.oval('Butter',0,-.079,-.026,.062,.064,.046)
        b.oval('PetEye',0,-.139,-.01,.018,.015,.011)
@common('Clover-Rabbit','Wildlife','Sitting rabbit with a soft cottontail and two differently cocked ears.')
def rabbit(b):
    b.oval('FurTip',0,.027,.169,.159,.206,.161)
    b.oval('PetWhite',0,.224,.165,.079,.081,.074)
    for s in (-1,1):
        b.oval('FurTip',s*.119,.041,.124,.092,.127,.118)
        b.oval('Butter',s*.109,-.081,.046,.072,.128,.046)
        b.oval('FurTip',s*.06,-.143,.141,.057,.069,.123)
        b.oval('PetWhite',s*.06,-.171,.039,.048,.071,.039)
    with b.at(0,-.138,.302,az=-.273,ry=.121):
        b.oval('FurTip',0,0,0,.143,.159,.146,14,8)
        for s in (-1,1):
            pupil(b,.112*s,-.081,.019,.019)
            b.oval('PetWhite',.031*s,-.136,-.041,.051,.055,.047)
            with b.at(.057*s,.009,.091,rx=-.227 if s==1 else -.719,ry=.316*s):
                b.oval('FurTip',0,0,.151,.062,.039,.184)
                b.oval('MousePink',0,-.028,.146,.039,.018,.147)
        b.oval('MousePink',0,-.181,-.022,.023,.022,.018)
