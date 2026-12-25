"""The seating datum is 455 mm. The local front faces -Y."""
from craft import *

def lounge(b,body='SofaSage',trim='Lichen',timber='Walnut',style=0,w=.925,d=.84,top=1.035,seats=1):
    arm=.098 if w/seats>.833 else .081
    # Each silhouette has its own base, rear cap, arm profile, piping and pad pattern.
    if style in (0,2,4,6,7):
        feet(b,w-.065,d-.076,.236,timber,.041,.088,.049,True)
    elif style in (1,5):
        for side in (-1,1):
            xx=side*(w/2-.072)
            with b.at(xx,0,0):
                b.pipe(timber,[(0,-d*.439,.014),(0,-d*.401,.05),(0,-d*.381,.141),(0,-d*.262,.253),(0,d*.191,.296),(0,d*.431,.051),(0,d*.455,.017)],.029,12)
                for sy in (-1,1):disc(b,'Leather',0,sy*d*.438,0,.045,.028)
        for side in (-1,1):b.box(timber,0,d*.245*side,.22,w-.081,.041,.053,-.008)
    else:
        disc(b,timber,0,0,0,.316,.048)
        disc(b,'Bronze',0,0,.048,.065,.151)
    pad(b,body,0,.023,.26,w-.018,d-.055,.14,.099,.027,trim)
    if style in (2,5,7):
        pad(b,timber,0,0,.212,w-.021,d-.078,.075,.061,.009)
    inner=w-2*arm-.035
    for n in range(seats):
        x=inner*((n+.5)/seats-.5)
        pad(b,body,x,-.035,.388,inner/seats-.012,d-.178,.134,.096,.041,trim)
        with b.at(x,d/2-.148,.521,rx=-.095):
            H=top-.513
            if style==4:
                for j in range(5):pad(b,body,(j-2)*(inner/seats-.018)/5,0,H/2,(inner/seats-.018)/5-.003,.161,H-.04*abs(2-j),.051,.047)
            else:
                pad(b,body,0,0,H/2,inner/seats-.006,.163,H,.072,.046,trim)
                if style not in (1,6):
                    for a in (-.202,.202):
                        b.oval(trim,a*inner/seats,-.084,H*.52,.012,.005,.012,10,5)
    pad(b,body,0,d/2-.034,(top+.242)*.5-.027,w-.02,.127,top-.278,.054,.036)
    for side in (-1,1):
        x=side*(w/2-arm/2-.008)
        if style in (1,2,5):
            for a in (-.36,.24):
                b.beam(timber,(x,a*d,.265),(x,(a+.082)*d,.626),arm*.516,.054,.005)
            pad(b,timber,x,0,.629,arm+.013,d-.094,.051,.048,.013)
            if style==2:pad(b,trim,x,-.03,.665,arm,d*.66,.049,.034,.013)
            if style==5:
                for i in range(7):b.rod(timber,(x,-.18+i*.054,.318),(x,-.15+i*.054,.618),.012)
        else:
            pad(b,body,x,.007,.46,arm+.021,d-.102,.399 if style!=6 else .321,.06,.036,trim)
            if style==0:
                b.rod(body,(x,-d*.411,.63),(x,d*.35,.63),arm*.675,18)
                with b.at(x,-d*.411,.63,rx=pi/2):b.band(trim,0,0,.001,arm*.513,.0041,18)
            if style in (4,7):pad(b,trim,x,-.018,.662,arm+.025,d*.748,.029,.049,.013)
        if style in (3,7):
            with b.at(x,d*.223,top-.197,rx=-.126):
                pad(b,body,0,0,0,arm+.026,.32,.362,.061,.054,trim)

def meeting(b,wood='Beech',textile='Petra',style=0,w=.65,high=.905):
    if style==3:
        for s in (-1,1):
            with b.at(x=s*.257):
                b.pipe('Ironwork',[(0,.292,.023),(0,-.207,.023),(0,-.261,.065),(0,-.278,.305),(0,-.274,.334),(0,-.261,.351),(0,-.239,.363),(0,-.186,.365),(0,.219,.367),(0,.265,.416),(0,.304,high-.12)],.023)
    elif style==5:
        disc(b,'Ironwork',0,0,.092,.036,.301)
        for u,v in ring(5):
            b.pipe('Ironwork',[(0,0,.132),(.24*u,.24*v,.097),(.28*u,.28*v,.073)],.022)
            with b.at(.28*u,.28*v,.041,az=atan2(v,u)):b.rod('Charcoal',(-.022,0,0),(.022,0,0),.041,12)
    else:
        feet(b,w,.59,.381,wood,.029,.084,.049,True)
        if style in (0,4):footbar(b,w-.122,.478,.194,wood,.023)
    pad(b,wood,0,0,.369,w,.59,.053,.083,.012)
    pad(b,textile,0,0,.423,w-.024,.561,.064,.086,.021,'Twill')
    for s in (-1,1):
        b.rod(wood,(s*(w*.5-.064),.226,.35),(s*(w*.5-.069),.319,high-.029),.024,10)
    if style in (0,4):
        for j in range(7):b.rod(wood,((j-3)*.062,.242,.39),((j-3)*.071,.317,high-.022),.011,9)
        if style==4:
            for j in range(4):pad(b,wood,0,.255+j*.016,.518+j*.074,w*.845,.046,.028,.018,.004)
    elif style in (1,3,5):
        H=high-.598
        with b.at(0,.281,.604+H/2,rx=-.119):pad(b,textile,0,0,0,w-.028,.098,H,.048,.028,'Twill')
        if style==5:pad(b,textile,0,.32,high+.064,w*.51,.11,.128,.046,.019)
    else:
        for j in range(2):pad(b,wood,0,.29+j*.02,high-.196+j*.125,w-.012,.061,.092,.024,.009)
    pad(b,wood,0,.311,high-.032,w,.072,.069,.036,.014)
def ottoman(b,m='Terra',line='Cream',d=.658,h=.415,style=0):
    if style==0:
        b.turn(m,0,0,[(0,d*.36),(.034,d*.435),(.133,d*.491),(h*.644,d*.5),(h*.91,d*.469),(h,d*.383)],32,True)
        for f,r in [(.16,.46),(.81,.48)]:b.band(line,0,0,h*f,d*r,.007,32)
        for j in range(13):
            with b.at(az=j*TAU/13):b.pipe(line,[(d*.467,0,h*.17),(d*.499,0,h*.59),(d*.479,0,h*.807)],.004,6)
    elif style==1:
        feet(b,d*.9,d*.773,h-.121,'Walnut',.034,.061,.039)
        pad(b,m,0,0,h-.073,d,d*.8,.146,.117,.038,line)
    else:
        disc(b,'Teak',0,0,0,d*.427,.075)
        disc(b,m,0,0,.052,d*.492,h-.052,32,.035)
        b.band(line,0,0,h-.041,d*.492,.007,34)

def desk(b,w=1.42,d=.711,h=.762,timber='Beech',paint='Cypress',style=0):
    if style in (0,1,4,7):
        feet(b,w-.032,d-.03,h-.035,timber,.037,.069,.028,True)
        footbar(b,w-.169,d-.17,h-.089,timber,.059)
    elif style in (2,5):
        for s in (-1,1):
            u=s*(w*.5-.126)
            for f in (-1,1):
                disc(b,'Brass',u,d*f*.419,0,.036,.032,15)
                b.beam(timber,(u,d*f*.419,.021),(u,.013*f,h-.031),.062,.058,.005)
            b.box(paint,u,0,h*.327,.048,d*.527,.064,-.005)
        b.box(timber,0,0,h*.346,w-.211,.076,.072,-.006)
    else:
        for s in [-1,1]:
            x=s*(w/2-.07)
            pad(b,paint,x,0,(h-.047)/2,.081,d*.904,h-.047,.022,.011)
        pad(b,paint,0,d*.4,h*.6,w-.174,.048,h*.569,.013,.006)
    if style in (1,5,6):
        pad(b,paint,0,0,h-.11,w-.169,d-.112,.126,.018,.014)
        for s in (-1,1):
            b.box(timber,w*.201*s,.046-d/2,h-.111,(w-.196)*.49,.022,.104,-.005)
            pull(b,w*.201*s,.036-d/2,h-.11)
    if style==4:
        pad(b,paint,0,-d/2+.072,h*.495,w-.095,.065,h*.945,.011,.008)
        for j in range(20):
            x=(j-9.5)*(w-.16)/20
            b.box(timber,x,-d*.5+.034,h*.486,.026,.017,h*.883,-.004)
        pad(b,timber,0,-d*.333,h+.099,w-.01,.174,.2,.037,.012)
        pad(b,paint,0,-d*.336,h+.222,w+.004,.257,.052,.032,.01)
    pad(b,timber,0,0,h-.029,w,d,.058,.051,.011)
def roundtable(b,d=.773,h=.515,m='Teak',style=0,leg='Walnut'):
    r=d/2
    if style in (0,3):
        disc(b,leg,0,0,0,r*.719,.045)
        b.turn(leg,0,0,[(.045,r*.54),(.094,r*.22),(.11,r*.234),(h*.69,.041),(h-.085,.12),(h-.043,.156)],18)
        b.band('Brass',0,0,.102,r*.23,.006,20)
    elif style==1:
        for x,y in ring(3):
            b.pipe(leg,[(x*r*.822,y*r*.822,0),(x*r*.822,y*r*.822,.016),(x*r*.791,y*r*.791,.033),(x*r*.55,y*r*.55,h-.026)],[.02,.022,.026,.036])
        disc(b,leg,0,0,h*.32,r*.692,.033)
    else:
        for x,y in ring(4):
            b.rod(leg,(x*r*.78,y*r*.78,0),(x*r*.78,y*r*.78,h-.017),.025)
        b.band('Brass',0,0,h*.28,r*.78,.013,26)
        disc(b,m,0,0,.068,r*.808,.026)
    disc(b,m,0,0,h-.051,r,.051,40,.011)
    if style==3:b.band('Brass',0,0,h-.026,r,.004,42)
def shelving(b,w=1.339,d=.385,h=1.96,m='Walnut',p='Lichen',style=0,rows=4,cols=2,fill='books',seed=0):
    """Open bays have exact shelf levels and a separately selectable stock layer."""
    base=.125 if style in (0,2,5) else .072
    pitch=(h-base-.04)/rows
    wide=(w-.082)/cols
    if base>.1:feet(b,w-.017,d-.026,base+.022,m,.032,.044,.011)
    else:b.box(m,0,0,base*.5,w-.111,d-.033,base,.01)
    pad(b,m,0,0,h-.022,w+.021,d+.012,.044,.025,.007)
    for s in (-1,1):
        b.box(m,s*(w-.04)/2,0,(h+base-.032)/2,.04,d,h-base-.032,-.004)
    b.box(p,0,d/2-.016,(h+base-.03)*.5,w-.056,.031,h-base-.031)
    for j in range(rows):
        z=base+pitch*j
        b.box(m,0,0,z+.016,w-.067,d,.032,-.004)
        for k in range(cols):
            x=(k+.5-cols/2)*wide
            if k:b.box(m,x-wide*.5,0,z+pitch/2,.029,d-.023,pitch)
            if (style in (2,3,4,5) and j==0) or fill=='closed' or (style==7 and j<rows-1):
                b.box(p,x,-d/2-.004,z+pitch/2+.013,wide-.029,.031,pitch-.045,-.006)
                for st in (.25,.753):b.box(m,x-wide*.5+.018,-d/2+.018,z+st*pitch,.044,.043,.066,-.004)
                if style%2:pull(b,x,-d/2-.018,z+pitch*.705)
                else:small_button(b,'Brass',x+.106,-d/2-.018,z+pitch*.59)
                if style==4:
                    for q in range(3):b.box(m,x,-d/2-.021,z+pitch*.485+.022*q,wide*.5,.005,.007)
                continue
            if fill=='empty':continue
            with b.section('Shelf contents'),b.at(x,-.014,z+.032):
                tag=(seed+j*5+k*7)%6
                if tag<3 or (fill=='books' and tag==5):
                    bw=wide-.084
                    bookrow(b,0,0,0,bw,min(.33,pitch-.079),min(.211,d*.7),seed+19*j+k)
                elif tag==3:
                    for num in range(2):
                        with b.at((num-.5)*wide*.424,0):
                            pad(b,'Jute' if num else 'Oat',0,0,pitch*.267,wide*.403,d*.69,pitch*.535,.024,.009)
                            pad(b,'Teak',0,0,pitch*.52,wide*.424,d*.697,.024,.019,.005)
                            b.box('Cream',0,-d*.35,pitch*.326,wide*.23,.013,.064,-.003)
                            b.box('Walnut',0,-d*.35-.007,pitch*.33,wide*.118,.009,.017)
                elif tag==4:
                    with b.at(wide*.155,0):stack(b,('BlueInk','Cameo','Vine'),min(.276,wide*.462),d*.54)
                    with b.at(-wide*.245,0): vase(b,'Glaze',min(.25,pitch*.652),2)
                else:plant(b,2,.526,'Tusk','Agave',seed)
def study_rug(b,w,d,field,edge,accent,pattern=0):
    thick=.016
    if pattern in (1,4,7):
        ell(b,field,0,0,0,w*.5,d*.5,.009,64)
        for i,m in enumerate([edge,accent,field,accent,field]):
            r=.5-[.013,.022,.036,.065,.072][i]
            ell(b,m,0,0,.009+.001*i,w*r,d*r,.001,64)
        if pattern==1:
            for j in range(23):
                a=j*TAU/23
                with b.at(cos(a)*w*.39,sin(a)*d*.39,.014,az=a):b.box(edge,0,0,.001,.075,.022,.002,.007)
        elif pattern==4:
            for j in range(10):
                with b.at(0,0,.014,az=j*pi/5):
                    ell(b,accent,w*.198,0,0,w*.125,d*.046,.001,26)
            ell(b,edge,0,0,.015,w*.092,d*.092,.001,26)
        else:
            for j in range(3):
                b.pipe(edge,[(w*.3*u,d*.3*v,.014) for u,v in ring(36)[12*j:12*j+9]],.002,6)
        # The small central pile establishes the seating datum.
        if pattern!=4:ell(b,field,0,0,.014,w*.272,d*.272,.002,58)
        return
    pad(b,field,0,0,.006,w,d,.012,.057,.003)
    for side in (-1,1):
        for i in range(int(w/.057)):
            x=(i-(int(w/.057)-1)/2)*.057
            b.box(edge,x,side*(d/2+.027),.005,.022,.067+.009*cos(i*5),.009,-.002)
    for i,m in enumerate((edge,accent,field)):
        t=[.039,.068,.14][i]
        pad(b,m,0,0,.0125+i*.001,w-t,d-t,.001,.045,.00025)
    if pattern in (0,3):
        for side in (-1,1):
            for j in range(16):
                x=(j-7.5)*(w-.37)/16
                with b.at(x,(d/2-.178)*side,.015,az=pi/4):b.box(edge if j%2 else accent,0,0,.0005,.079,.079,.001,.012)
            for j in (0,1):b.box(edge,side*(w/2-.149-.035*j),0,.0155,.009,d-.414,.001)
    elif pattern==2:
        for i in range(9):b.box(edge if i%2 else accent,(i-4)*w*.091,0,.0155,.026 if i%3 else .057,d-.212,.001)
    elif pattern==6:
        for j in range(6):
            with b.at(-w*.304+j*w*.125,0,.0155):
                for sign in (-1,1):b.slab(edge if j%2 else accent,[(-.018,0),(.018,0),(.135,sign*d*.37),(.099,sign*d*.37)],-.0005,.0005)
    if pattern==5:pad(b,accent,0,0,.0155,w-.466,d-.527,.001,.066,.0002)

