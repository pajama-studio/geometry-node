"""Lakeside Inn. A two-level hotel with a stairwell, gallery landing and two bedrooms."""
from joinery import *
PALETTE.update(InnBlue='255163',Harbour='366F76',Lemon='F0C781',HotelTimber='653529',LakeBrass='C09045',
    Silk='EBD8A8',Quilt='4E8784',RaspberryRed='AD3E38',MustardGold='D89743',PoolTile='588C8B')
INN_LEVEL=3.713
STEPS=20
STAIR_START=1.414
STAIR_STEP=.272
STAIR_END=STAIR_START+STAIR_STEP*STEPS
STAIR_X=9.947
STAIR_OPEN=STAIR_START+5*STAIR_STEP
def inn_stair(b,h=INN_LEVEL):
    x=STAIR_X
    x2=11.208
    rise=(h-.129)/STEPS
    y=STAIR_START;step=STAIR_STEP
    z=.129
    with b.section('Staircase'):
        for i in range(STEPS):
            y1=y+i*step
            top=z+rise*(i+1)
            b.block('HotelTimber',x,x2,y1,y1+step,z,top-.023)
            b.block('Cedar',x-.023,x2+.004,y1-.017,y1+step+.003,top-.036,top,-.004)
            b.box('Brass',x+.63,y1+.019,top-.002,1.117,.026,.006)
            if i in (0,19) or i%2==1:
                b.turn('HotelTimber',x+.052,y1+.047,[(top-.026,.046),(top+.115,.057),(top+.213,.035),
                    (top+.704,.035),(top+.761,.046),(top+.946,.043)],9)
                b.band('Brass',x+.052,y1+.047,top+.768,.043,.012,8,4)
                if i in (0,19):b.oval('Brass',x+.052,y1+.047,top+.981,.062,.062,.065,10,6)
        b.rod('HotelTimber',(x+.052,y+.047,z+rise+.9),(x+.052,STAIR_END-step+.047,h+.9),.056,10)
    with b.batch('Upper floor'):
        # Clear stairwell. The opening starts just above the fifth step.
        for a,c,u,v in [(F,9.746,F,9-F),(9.746,12-F,F,STAIR_OPEN),(9.746,12-F,STAIR_END,9-F)]:
            b.block( 'Walnut',a+.005,c-.005,u+.005,v-.005,h-.154,h-.013)
            strips=max(1,round((v-u)/.291))
            for i in range(strips):
                b.block(('Ash','Larch','Birch','Ash','Maple')[i%5],a+.001,c-.001,u+(v-u)*i/strips+.001,u+(v-u)*(i+1)/strips-.001,h-.029,h)
        for a,c in [((9.641,STAIR_OPEN-.052),(11.249,STAIR_OPEN-.052)),((9.641,STAIR_OPEN-.052),(9.641,STAIR_END-.05))]:
            u,v=a;l,m=c
            n=round(hypot(l-u,m-v)/.186)
            for j in range(n+1):
                if j==0 and u==l:continue
                x0=u+(l-u)*j/n;y0=v+(m-v)*j/n
                b.turn('HotelTimber',x0,y0,[(h-.029,.032),(h+.196,.032),(h+.28,.021),(h+.713,.023),(h+.756,.029),(h+.936,.029)],8)
            b.rod('HotelTimber',(u,v,h+.937),(l,m,h+.937),.052,9)
            b.rod('Brass',(u,v,h+.146),(l,m,h+.146),.016,7)

def room_dividers(b,h):
    base=INN_LEVEL
    top=base+h-.023
    b.block('Silk',5.073,5.217,.733,6.037,base-.004,top)
    b.block('Silk',9.292,9.448,.733,6.037,base-.004,top)
    last=.747
    for q,room in ((3.759,'1'),(7.751,'2')):
        a=q-.622;e=q+.622
        b.block('Whitewash',last,a,5.881,6.028,base,top)
        b.block('Whitewash',a,e,5.881,6.028,base+2.346,top)
        for u in (a,e):
            b.box('HotelTimber',u,5.961,base+1.174,.091,.207,2.364,.007)
        b.box('HotelTimber',q,5.961,base+2.33,1.355,.231,.121,.007)
        with b.at(q,6.041,base+2.676,pi):placard(b,room,0,0,0,.543,.349,'InnBlue','Cream','Brass')
        b.box('Harbour',a+.055,5.348,base+1.137,.089,1.108,2.26,.007)
        for s in (-1,1):
            for t in (-1,1):
                b.box('InnBlue',a+.055+s*.048,5.348,base+1.139+t*.531,.029,.893,.88,.023)
            b.oval('Brass',a+.055+s*.078,4.924,base+1.086,.069,.039,.037)
        last=e
    b.block('Whitewash',last,9.443,5.881,6.028,base,top)
    for x in (3.125,7.274):hanging(b,x,3.39,top+.043,.657)

def balcony(b,x,w,h):
    b.box('Portland',x,.338,h,w+.161,.538,.117,-.017)
    for t in (-1,1):
        u=x+t*w/2
        b.beam('InnBlue',(u,.165,h-.056),(u,.467,h-.399),.079,.082)
        b.box('InnBlue',u,.312,h+.491,.041,.376,.069)
        b.box('InnBlue',u,.312,h+.972,.064,.41,.067)
        b.box('InnBlue',u,.466,h+.494,.058,.069,.978)
    for i in range(13):
        u=x+(i-6)*w/12
        b.rod('InnBlue',(u,.143,h+.041),(u,.143,h+.98),.023,7)
        if not i%2:b.oval('LeafGold',u,.143,h+.744,.041,.04,.053,8,5)
    b.box('InnBlue',x,.143,h+.252,w+.049,.047,.052,.007)
    b.box('InnBlue',x,.143,h+.981,w+.086,.082,.064,-.008)
def inn_drain(b,x,h):
    # A socket at the bottom of the guest storey makes each length leave with
    # its own floor in a cutaway. Neither section hangs past the storey below.
    seat=INN_LEVEL-.12
    with b.batch('Front'):
        b.pipe('Copper',[(x,.239,.086),(x,.406,.211),(x,.406,seat-.022)],.067,9)
        b.turn('Copper',x,.406,[(seat-.093,.066),(seat-.074,.078),(seat-.021,.078),(seat,.085)],12)
        for z in (.438,seat-.457):
            b.box('Iron',x,.498,z,.165,.158,.043,.006)
            b.band('Copper',x,.406,z,.081,.018,10)
    b.pipe('Copper',[(x,.406,seat-.001),(x,.406,h-.334),(x,.245,h-.167),(x,.245,h+.01)],.067,9)
    for z in (h*.586,h-.462):
        b.box('Iron',x,.498,z,.165,.158,.043,.006)
        b.band('Copper',x,.406,z,.081,.018,10)

@inn('Lakeside-Inn','Building','Two-level hotel with twenty steps, a landing, two guest rooms and a through lobby. Separate upper-floor and roof layers.',(12,9),
      ((3.14,3.111,2.624,157),(6.083,3.287,2.448,171),(6.093,6.677,2.462,174),
       (3.127,3.391,6.297,191),(7.276,3.391,6.295,193),(7.298,7.083,6.233,124)))
def inn_building(b):
    w=12;d=9;h=3.587;second=3.249;level=INN_LEVEL
    front=[win(2.717,3.038,.64,2.504,.285,4),door(6.004,1.934,2.438,.373),win(9.283,3.038,.64,2.504,.285,4)]
    east=[win(1.854,1.433,1.244,2.721,0),win(7.392,1.061,1.249,2.794)]
    rear=[win(2.164,1.648,1.089,2.678,.14),gap(5.973,1.718,2.498,.267),win(8.17,1.512,.959,2.748),win(10.096,1.366,.959,2.748)]
    west=[win(u,1.366,1.112,2.711,.151) for u in (1.682,3.549,5.47,7.346)]
    shell(b,w,d,h,[front,east,rear,west],('Mortar','stone','InnBlue','Cornice'),'terra',False)
    with b.section('Ceiling lights'):
        for x in (3.139,6.083):
            for y in (3.071,6.616):hanging(b,x,y,level-.13,.613)
    with b.section('Front'):
        for u in (4.614,7.394):
            with b.at(u+(.225 if u<6 else -.225),-.027,0):lamp_on_wall(b,0,2.091,'InnBlue')
            b.turn('InnBlue',u,.237,[(0,.136),(.122,.136),(.162,.104),(.521,.095),(.603,.061),(2.853,.062),(2.934,.101),(3.093,.112)],10)
            b.band('Brass',u,.237,.549,.091,.014,10)
        b.box('Harbour',6,.357,3.051,3.482,.581,.118,.014)
        sash_sign(b,'LAKESIDE INN',6,3.57,3.31,'InnBlue','Cream','Brass',.139,.394)
        with b.at(12,9,0,pi):
            for u in (4.883,7.106):lamp_on_wall(b,u,2.179,'InnBlue')
            sash_sign(b,'GARDEN',5.976,2.001,3.044,'InnBlue','Linen','Brass')
    inn_stair(b)
    with b.batch('Upper floor'):
        room_dividers(b,second)
        with b.at(z=level):
            front=[win(1.934,1.665,.222,2.458,.207,2),win(3.981,1.368,.947,2.519,.13),win(6.496,1.65,.222,2.458,.207,2),
                win(8.396,1.161,.947,2.518,.13),win(10.337,1.357,.886,2.518,.13)]
            east=[win(x,1.556,1.04,2.513,.133) for x in (1.805,4.459,7.173)]
            rear=[win(x,1.793,.941,2.49,.155,3) for x in (2.243,4.742,7.271,9.734)]
            west=[win(2.038,1.667,.958,2.472,.133),win(4.813,1.68,1.058,2.53,.116),win(7.16,1.563,.962,2.469,.13)]
            for (x,y,a,l),slots in zip(sides(w,d),[front,east,rear,west]):
                with b.at(x,y,0,a):
                    wall_run(b,l,slots,second,'Lemon','board','Harbour','Whitewash',-.042)
                    for u in (F,l-F):b.box('Harbour',u,.484,1.49,.177,.164,3.017,.011)
                    for j in range(round((l-1.551)/.432)+1):
                        u=.761+.432*j
                        b.box('InnBlue',u,.391,second-.226,.087,.213,.201,.011)
            for x in (1.934,6.496):balcony(b,x,2.092,.021)
            for x in (.862,11.175):
                with b.at(z=-level):inn_drain(b,x,level+second)
            with b.at(12,9,0,pi):
                for x in (.862,11.175):
                    with b.at(z=-level):inn_drain(b,x,level+second)
    z=level+second+.074
    cap(b,12,9,z,z+2.283,'CopperRoof','Aqueduct',.179,3.693)
    with b.section('Roof'):
        surface=lambda x,y:z+min(1,(min(x,w-x)-.179)/(3.693-.179),(min(y,d-y)-.179)/(4.5-.179))*2.283
        for x in (2.541,9.427):
            y=5.741
            chimney(b,x,y,z+.931,.936,.748,1.775,'Russet','BathStone')
            flashing(b,x,y,.937,.753,surface,'Zinc')
        for x in (3.694,8.306):
            b.oval('Brass',x,4.5,z+2.277,.131,.127,.159)
            spire(b,x,4.5,z+2.328)
        # A glazed lantern sits over a flashing on the hip.
        x=6
        y=4.494
        b.box('Whitewash',x,y,z+2.218,1.656,1.648,.706,.019)
        flashing(b,x,y,1.671,1.672,surface,'Zinc')
        for j in range(4):
            with b.at(x,y,z+2.452,j*pi/2):
                b.box('InnBlue',0,-.777,.069,1.756,.173,.145,.021)
                b.box('Harbour',0,-.777,.89,1.746,.154,.196,.012)
                for j1 in range(8):b.box('InnBlue',-.784+j1*.224,-.774,.492,.061,.111,.816,.006)
                b.box('Pane',0,-.762,.459,1.611,.029,.743)
        pyramid(b,x,y,z+3.424,2.014,2.014,1.138,'CopperRoof','Aqueduct',.151,.12)
