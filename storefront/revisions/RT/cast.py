"""Direction of gaze in degrees, relative to the local forward vector."""
from framework import *
from hands import POSES,HAND_SIZE,hand
# ID, coat, lining, trousers, shoes, hair, haircut, head turn, gestures, standing, scale.
CAST=[
 ('Jo-Reception','Cypress','Cream','Storm','Leather','Chestnut',2,11,'af',False,1),
 ('Rowan-Arrival','Terra','CornSilk','SlateBlue','Maroon','BlackHair',4,-24,'dt',True,1.028),
 ('June-Waiting','Maroon','BuffRose','Inkwood','Tusk','SilverHair',3,-14,'er',False,1),
 ('Alma-Counselor','Lido','Ivory','WalnutShade','Rosewood','Chestnut',2,15,'nt',False,1),
 ('Ben-Reflecting','Turmeric','Tusk','Storm','WarmPaper','BlackHair',0,-16,'or',False,1),
 ('Alex-Tea','Fig','Petra','Inkwood','Walnut','BrownHair',5,20,'dp',True,1.052),
 ('Imani-Facilitator','Oatmilk','Cypress','Maroon','Inkwood','BlackHair',3,17,'ro',False,1),
 ('Bill-Listening','Canal','Glaze','Tweed','Cherrywood','SilverHair',1,-14,'rr',False,1),
 ('Theo-Talking','Rosewood','Twill','Lapis','Tusk','BrownHair',6,-20,'go',False,1),
 ('Mika-Parent','Pimento','Ivory','Cypress','Walnut','BlackHair',7,20,'qe',False,1),
 ('Cam-Student','DenimWash','Straw','Lapis','Ivory','BlackHair',4,-11,'fr',False,1),
 ('Anya-Host','GreenCeladon','Loam','Inkwood','Leather','Cinnamon',5,22,'wo',False,1),
 ('Chris-Guide','Cypress','Tusk','Beech','Tusk','Chestnut',0,27,'do',True,.998),
 ('Lou-Star','Butterscotch','Pimento','Lido','Cream','BrownHair',7,14,'ps',True,.715),
 ('Ada-Wave','WoolRose','Tusk','Damson','Teak','BlackHair',3,-12,'wd',True,.679),
 ('Mina-Painter','Lido','Tusk','Cherrywood','Lapis','BlackHair',2,9,'bd',True,1.006),
 ('Lee-Sketching','Honey','Maroon','WalnutShade','Cypress','BlackHair',0,-13,'nt',False,1),
 ('Sam-Making','Crocus','Cream','Lapis','BrickBlush','Chestnut',4,-20,'fe',True,.901),
 ('Mo-Story','Rosewood','CanvasRaw','Canal','Leather','Blonde',1,13,'oq',False,1),
 ('Kit-Nodding','Laurel','Oatmilk','Walnut','Pimento','BlackHair',6,-10,'ef',False,1),
 ('Vera-Turn','Damson','Peach','Storm','Maroon','SilverHair',2,15,'pr',False,1),
 ('Luca-Call','Storm','Tusk','Inkwood','Walnut','BlackHair',1,-8,'wa',False,1),
 ('Ines-Audio','Lichen','Twill','Fig','Maroon','SilverHair',5,14,'md',True,.993),
 ('Eva-Video','Petra','Tusk','BottleBlue','Leather','Cinnamon',7,-5,'aa',False,1)]
ACTORS=[]
def hue(j):return 'Skin'+(str(j%8+1) if j%8 else '')
def arm_pose(j,s,g):
    h=.279 if CAST[j][9] else 0
    k=.018*sin(j*1.39+s)
    opt={
    'o':((s*.247,-.053,.787),(s*.281,-.317,.878+k),(s*.32,-1,.24),(-s*.34,.03,1),'receive'),
    'g':((s*.238,-.066,.792),(s*.176,-.271,.989+k),(-s*.41,-1,.53),(-s,.04,.54),'offer'),
    'q':((s*.247,-.055,.781),(s*.143,-.275,.856+k),(-s*.44,-1,-.01),(-s*.37,.23,1),'offer'),
    'w':((s*.288,-.082,.828),(s*.355,-.227,1.073),(s*.12,-.218,1),(-s*.16,-1,-.18),'wave'),
    'e':((s*.246,.002,.797),(s*.161,-.247,.76+k),(-s*.64,-1,-.15),(-s,.4,-.4),'offer'),
    'r':((s*.233,.012,.794),(s*.157,-.267,.723),(-s*.32,-1,-.19),(-s*.24,.12,-1),'paper'),
    'f':((s*.251,-.05,.775),(s*.171,-.299,.76+k),(s*.01,-1,-.125),(-s*.84,0,-.47),'offer'),
    'n':((s*.263,-.044,.79),(s*.207,-.292,.921),(-s*.249,-1,.05),(-s,0,0),'basket'),
    't':((s*.225,-.024,.78),(s*.154,-.289,.788),(-s*.288,-1,.0),(0,0,1),'tray'),
    'd':((s*.261,-.009,.721),(s*.279,-.052,.461),(s*.09,-.22,-1),(-s,0,.11),'offer'),
    'b':((s*.26,-.05,.777),(s*.275,-.284,.904),(-s*.021,-1,.21),(-s,0,0),'basket'),
    's':((s*.251,-.034,.706),(s*.192,-.271,.613),(-s*.202,-1,-.189),(-s,0,0),'offer'),
    'm':((s*.249,-.019,.776),(s*.217,-.271,.872),(-s*.17,-1,.13),(-s,0,0),'basket'),
    'p':((s*.235,-.06,.8),(s*.172,-.325,.857),(-s*.245,-1,0),(0,0,1),'tray'),
    'a':((s*.22,-.031,.805),(s*.184,-.289,.842),(-s*.16,-1,-.247),(-s*.14,.18,-1),'paper')}
    e,w,v,n,p=opt[g]
    if g=='r':
        # Keep a fine clearance above the actual curved thigh, measured
        # separately for the seven hands at rest, including Bill's two hands.
        down={(2,1):.01531,(4,1):.00653,(6,-1):.01191,(7,-1):.0082,
              (7,1):.00818,(10,1):.01535,(20,1):.0065}[j,s]
        w=w[0],w[1],w[2]-down
    if g in 'arqegpt':e=(s*.284,min(-.062,e[1]),e[2])
    if g=='d':e=(s*.294,-.027,e[2]);w=(s*.315,-.073,w[2])
    return (e[0],e[1],e[2]+h),(w[0],w[1],w[2]+h),v,n,p
for j,entry in enumerate(CAST):
    ACTORS.append(entry[0])
    HAND_SIZE.append([.858,.901,.823,.887,.948,.916,.871,.924][j%8])
    POSES.append(tuple(arm_pose(j,s,entry[8][(s+1)//2]) for s in (-1,1)))
