"""End walls, a daylight gallery, porch modules and paving tiles."""
from house import *
PALETTE.update(Travertine='DBC9AA',FlagA='BDA98F',FlagB='C9B79B',FlagC='D5BF9B',
 StoneJoint='9B927E',Lawn='92A464',LawnEdge='AABB7A',BrickWalk='C18462',OchreTile='BC7457',LakeWater='5D9291')
def gallery_floor(b):
    b.box('Walnut',0,0,-.124,6,3,.192)
    for i in range(16):
        for j in range(8):
            x=(i-7.5)*.375;y=(j-3.5)*.375
            b.box(('Tusk' if (i+j)%2 else 'Twill') if j in (0,7) else ('Teak' if j in (1,6) else 'ReedLight' if i%2 else 'Euca'),x,y,-.0145 if j in (1,6) else -.014,.372,.372,.027 if j in (1,6) else .028,.029)
            if j in (1,6):
                with b.at(x,y,-.002,az=pi/4):b.box('Brass',0,0,0,.118,.118,.004,.008)
def gallery_roof(b):
    for s in (-1,1):
        b.box('Cypress',0,s*1.362,.136,6,.276,.272)
        b.box('Teak',0,s*1.121,.069,6,.243,.138)
        for k in range(7):
            x=(k-3)*.939
            b.beam('Cypress',(x,s*1.302,.168),(x,0,.666),.093,.081,.006)
            b.rod('Brass',(x,s*1.371,.102),(x,0,.148),.011)
        with b.at(az=pi/2):slope(b,'RoofGlass',s*1.261,.199,0,.641,-2.998,2.998,.021,False)
        b.box('Cypress',2.968*s,0,.084,.064,2.443,.168)
        for t in [-1,1]:
            b.beam('Cypress',(s*2.96,1.263*t,.186),(s*2.96,0,.671),.076,.073,.005)
    b.box('Teak',0,0,.677,5.998,.083,.081,-.006)
    for x in (-1.42,1.42):
        b.rod('Teak',(x,-1.296,.088),(x,1.296,.088),.042,12)
        b.rod('Brass',(x,0,.089),(x,0,-.164),.011)
        b.oval('Lamp',x,0,-.206,.119,.119,.129,16)
def entry(b,flag=True):
    for s in (-1,1):
        x=s*1.158
        b.box('CreamWall',x,0,1.531,.459,.269,3.062)
        b.box('Cypress',x,-.154,1.52,.321,.046,2.987,-.012)
        for j in range(3):b.box('Terra',x,-.18,.124+.169*j,.313,.041,.143,-.009)
        b.box('Cypress',s*.961,0,1.189,.079,.321,2.378,-.009)
        b.rod('Brass',(x,-.149,1.75),(x,-.32,1.75),.02)
        b.oval('Lamp',x,-.293,1.633,.093,.093,.141,14,8)
        disc(b,'Brass',x,-.293,1.49,.049,.024,16)
        disc(b,'Brass',x,-.293,1.727,.114,.032,16)
    b.box('Cypress',0,0,2.347,1.99,.291,.118,-.004)
    b.box('CreamWall',0,0,2.887,2.771,.285,.386)
    b.box('Walnut',0,-.056,2.691,2.758,.41,.074,-.008)
    b.box('Cypress',0,-.041,3.008,2.769,.353,.118,-.013)
    b.box('SmokedGlass',0,0,2.53,1.928,.033,.298)
    for i in range(9):
        b.box('Teak',(i-4)*.203,-.013,2.536,.023,.097,.291)
    if flag:
        b.box('Cypress',0,-.176,2.837,2.146,.093,.232,-.016)
        letters(b,'ROOM TO TALK',0,-.229,2.838,.139,'Tusk',.817,.066,.304)
        for i in range(13):
            x=(i-6)*.214
            m='Cypress' if i%2 else 'Lichen'
            with b.at(x,-.487,2.976,rx=.118):
                pad(b,m,0,0,0,.213,.806,.069,.024,.014)
                b.box(m,0,-.397,-.051,.211,.023,.132,-.004)
        for s in [-1,1]:
            b.beam('Walnut',(s*1.21,-.151,2.344),(s*1.21,-.789,2.897),.061,.043,.005)
    else:
        b.box('Teak',0,-.17,2.837,1.611,.076,.218,-.016)
        letters(b,'GARDEN',0,-.213,2.837,.139,'Tusk',.817,.066,.355)
        arch(b,'Twill',0,2.407,.902,.242,.037,-.124,.091,17)
def end_wall(b,var):
    # Anchored at the outside plane of a side wall. Back plane lies at y=0.
    p='Cypress' if var==0 else 'Teak'
    b.box('CreamWall',0,-.031,1.534,5.957,.062,3.068)
    b.box('Teak',0,-.085,.274,5.931,.062,.548)
    for i in range(3):
        for j in range(12):
            x=(j-5.5)*.488
            b.box(('Terracotta','Terra','Tweed','Teak')[(j*7+i)%4],x,-.112,.09+.167*i,.477,.046,.154,-.006)
    b.box(p,0,-.085,2.973,5.951,.137,.185,-.009)
    for sx in (-1,1):
        b.box(p,sx*2.861,-.084,1.508,.169,.081,2.988,-.006)
        for z in (.113,.663,2.722):b.box('Teak',sx*2.859,-.15,z,.211,.099,.177,-.007)
    if var==0:
        for s in (-1,1):
            for i in range(6):
                b.box('Walnut',s*(2.023+i*.111),-.086,1.666,.057,.089,2.211,-.006)
        b.box('Cypress',0,-.099,1.604,3.228,.117,1.328,-.028)
        letters(b,'ROOM TO TALK',0,-.164,1.627,.214,'Tusk',.806,.074,.312)
        letters(b,'WILLOW HOUSE',0,-.161,1.262,.099,'Straw',.799,.071,.424)
        for s in (-1,1):
            b.pipe('ReedLight',[(s*.031,-.174,1.851),(s*.03,-.174,2.034),(s*.177,-.174,2.172)],.012,7)
            for i in (0,1):
                with b.at(s*(.136+.064*i),-.179,1.976+.109*i,ry=-s*.407):
                    b.oval('Straw' if i else 'Haze',0,0,0,.134,.026,.054,14)
    else:
        for x in (-1.832,0,1.832):
            for s in (-1,1):b.box('Teak',x+.681*s,-.095,1.318,.083,.105,1.526,-.008)
            arch(b,p,x,2.078,.721,.712,.082,-.145,.121,25)
            b.box('Teak',x,-.095,.603,1.444,.123,.157,-.011)
            for i in range(7):b.box('Tweed',x+.168*(i-3),-.096,1.479,.037,.052,1.675-.086*abs(i-3),-.003)
            for i in range(7):b.box('Teak',x,-.131,.834+i*.178,1.312,.042,.032,-.002)
def tile(b,var):
    b.box('StoneJoint' if var!=2 else 'Lawn',0,0,-.121,3,3,.198)
    if var==0:
        for i in range(5):
            for j in range(5):
                b.box(('FlagA','Travertine','FlagB','FlagC')[(i*i+j*3+i*j//2)%4],(i-2)*.6,(j-2)*.6,-.011,.596,.596,.022,.011)
    elif var==1:
        for j in range(12):
            y=(j-5.5)*.25
            x=-1.5
            for i in range(6+(j%2)):
                w=.25 if j%2 and i in (0,6) else .5
                b.box(('BrickWalk','Terra','OchreTile','BrickWalk')[(i+2*j+i*j)%4],x+w/2,y,-.011,w-.004,.245,.022,.011)
                x+=w
    elif var==2:
        b.box('Lawn',0,0,-.011,3,3,.022)
    elif var in (3,4):
        b.box('FlagB',0,0,-.011,3,3,.021)
        for s in ([-1,1] if var==3 else [-1]):
            for j in range(12):b.box('Tweed' if j%2 else 'BrickWalk',(j-5.5)*.25,s*1.375,-.012,.246,.246,.024)
        if var==4:
            for i in range(11):b.box('Tweed' if i%2 else 'BrickWalk',1.375,(i-4.5)*.25,-.012,.246,.246,.024)
    elif var==5:
        for i in range(15):
            b.box(('Teak','Rattan','Beech')[i%3],.2*(i-7),0,-.011,.196,3,.022,.006)
    else:
        b.box('Lawn',0,0,-.014,3,3,.028)
        for i in range(4):
            pad(b,'Travertine',.054*sin(i*2),.75*(i-1.5),.016,1.649,.655,.032,.116,.013)
def garden_ramp(b):
    with b.at(az=pi/2):
        b.profile('StoneJoint',[(-1.5,-.22),(1.5,-.22),(1.5,-.024),(-1.5,-.208)],-1.5,1.5)
        slope(b,'Travertine',-1.5,-.209,1.5,-.024,-1.499,1.499,.024,False)
        for k in range(16):
            x=(k-7.5)*.178
            b.box('Tweed',x,0,-.0925+.061667*x,.02,2.843,.003)
LANE=putkit('Willow-Gallery','Ground','A striped six by three metre corridor tile.',gallery_floor,lot=(6,3),anchor='Tile centre at finished floor')
LANELID=putkit('Gallery-Lantern','Roof','Double pitched light over a six metre gallery module.',gallery_roof,lot=(6,3),anchor='Gallery centre at Z 3.08 m')
PORT=putkit('Welcome-Arch','Portal','Covered entrance with open passage, lamps and building sign.',entry,True,anchor='Centre of portal at floor level',lights=((-1.15,-.351,1.65,11),(1.15,-.351,1.65,11)))
REAR=putkit('Garden-Gate','Portal','Rear entrance with an arched fanlight.',entry,False,anchor='Centre of portal at floor level')
SIGN=putkit('Willow-Facade','Cladding','Exterior cladding with timber sign and stone plinth.',end_wall,0,anchor='Outer wall face at floor')
LATTICE=putkit('Arch-Trellis','Cladding','Three arch trellis to cover an exposed end wall.',end_wall,1,anchor='Outer wall face at floor')
TILES=['Flag-Court','Brick-Court','Garden-Lawn','Twin-Edging','Corner-Edging','Boardwalk','Stepping-Lawn']
for i,code in enumerate(TILES):
    putkit(code,'Ground',['Square stone paving.','Running bond brick court.','Level lawn for planting.','Straight double border.','L-shaped corner border.','Timber decking.','Raised stepping-stones across grass.'][i],tile,i,lot=(3,3),anchor='Tile centre at finished floor')
RAMP=putkit('Low-Ramp','Ground','Small transition from outside ground toward the court. High edge at +Y.',garden_ramp,lot=(3,3),anchor='Tile centre at upper level')

