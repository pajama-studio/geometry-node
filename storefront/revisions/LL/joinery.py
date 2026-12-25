"""Cut lists and reusable joinery for individual miniature furnishings."""
from houses import *

def board(b,x,y,w,d,h,wood='Oak',frame='Walnut',skin=.073,drawer=False,braced=False):
    b.box(wood,x,y,h-skin*.5,w,d,skin,-.009)
    for s in (-1,1):
        x1=x+s*(w/2-.073)
        y1=y+s*(d/2-.071)
        for t in (-1,1):
            b.box(frame,x1,y+t*(d/2-.071),(h-skin)*.5,.082,.082,h-skin+.002,.008)
            b.box('Brass',x1,y+t*(d/2-.071),.038,.091,.091,.042,.011)
        b.box(frame,x1,y,h-skin-.069,.052,d-.131,.147,.004)
        b.box(frame,x,y1,h-skin-.069,w-.146,.043,.147,.005)
        if braced:
            b.box(frame,x1,y,.181,.043,d-.142,.069,.004)
            b.box(frame,x,y1,.181,w-.14,.042,.074,.004)
    if drawer:
        n=max(1,round(w/.649))
        for i in range(n):
            dw=(w-.245)/n
            u=x+(i+.5-n/2)*dw
            b.box(wood,u,y-d*.5+.029,h-skin-.073,dw-.008,.058,.137,-.007)
            b.rod('Brass',(u,y-d*.5+.007,h-.143),(u,y-d*.5-.048,h-.143),.017,7)
            b.oval('Brass',u,y-d*.5-.047,h-.143,.031,.018,.03,8,5)

def locker(b,w,d,h,wood='Cedar',core='Walnut',nx=2,nz=1,glaze=False):
    b.box(core,0,0,h*.5,w-.072,d-.056,h-.08,.012)
    b.box(core,0,.012,.061,w-.043,d-.028,.122,.006)
    b.box(wood,0,0,h-.039,w,d,.078,-.01)
    b.box(wood,0,0,.116,w-.02,d-.018,.064,-.007)
    for s in (-1,1):b.box(wood,s*(w/2-.052),0,h/2,.065,d-.028,h-.17,.009)
    a=(w-.176)/nx
    z=(h-.233)/nz
    for i in range(nx):
        for j in range(nz):
            u=(i+.5-nx/2)*a
            k=.149+(j+.5)*z
            b.box(wood,u,-d/2+.014,k,a-.012,.048,z-.012,-.006)
            if z>.316:
                b.box(core,u,-d/2-.014,k,a-.093,.012,z-.087)
                b.box(wood,u,-d/2-.024,k,a-.14,.014,z-.126)
            x=u+(-1 if i%2 else 1)*max(.02,(a/2-.067)) if z>.316 else u
            b.rod('Brass',(x,-d/2+.012,k),(x,-d/2-.086,k),.017,8)
            b.oval('Brass',x,-d/2-.081,k,.033,.027,.033,8,5)

def shelves(b,w=1.614,d=.487,h=1.974,n=4,wood='Walnut',trim='Oak',columns=1,back=True):
    layers=[.112+(h-.223)*j/n for j in range(n+1)]
    for j in range(columns+1):
        b.box(wood,-w/2+.033+(w-.066)*j/columns,0,(h-.009)*.5,.065,d-.037,h-.009,.005)
    if back:b.box(wood,0,d/2-.026,h/2,w-.075,.029,h-.119)
    for z in layers:
        b.box(trim,0,0,z-.028,w,d,.056,-.005)
        b.box(wood,0,-d/2-.003,z-.041,w+.024,.039,.032,.003)
    b.box(trim,0,0,h-.047,w+.036,d+.05,.094,-.009)
    return layers[:-1]

def label_plate(b,word,x,y,z,w,h,frame='Iron',ink='Cream',size=.589):
    b.box(frame,x,y,z,w,.024,h,.007)
    letters(b,word,x,y-.012,z,min(h*size,w/(.87*max(len(word),1))),ink,.632,.066,.36)
def hand_wheel(b,x,y,z,r,shade='CastIron',spokes=6,t=.02):
    with b.at(x,y,z,rx=pi/2):
        b.band(shade,0,0,0,r,t,24)
        b.turn(shade,0,0,[(-t*2,t*1.9),(t*2,t*2)],10)
        for u,v in ring(spokes):
            b.rod(shade,(0,0,0),(r*u,r*v,0),t*.54,6)
PALETTE.update(CastIron='3B494C',Soot='463D39',RussetLeather='954D2F',PineWash='29725D',
    Cheddar='E49036',PaperCream='F3D99C',Pencil='CA773E',Tweed='6B8578',Spice='AD603D',
    Uniform='203A53',Tarnished='8E6433',MatteGold='C99945',LampRed='EE582F',GlassGreen='598874')
def small_case(b,w=.71,d=.277,h=.487,wood='Leather',band='Chocolate',top=.112):
    b.box(wood,0,0,h*.5,w,d,h,-.027)
    b.box(band,0,0,h*.581,w+.01,d+.012,.02,-.004)
    for s in (-1,1):
        u=(w/2-.114)*s
        b.box(band,u,0,h*.5,.044,d+.019,h+.007,-.008)
        for t in (-1,1):
            b.box(band,s*(w/2-.045),t*(d/2-.014),.049,.094,.054,.09,.013)
            b.box(band,s*(w/2-.045),t*(d/2-.014),h-.049,.094,.054,.09,.013)
        b.box('Brass',u,-d/2-.023,h*.575,.056,.035,.077,.007)
        b.box('Walnut',u,-d/2-.044,h*.575,.029,.012,.019,.003)
        b.box('Brass',s*.132,0,h,.081,.07,.031,.006)
        b.rod(band,(s*.132,0,h),(s*.084,0,h+top),.019,8)
    b.rod(band,(-.101,0,h+top),(.101,0,h+top),.021,10)
    b.box('Cornice',w*.095,-d*.5-.009,h*.772,min(w*.233,.177),.022,h*.199,.011)
    b.oval('Crimson',w*.14,-d*.5-.023,h*.79,.03,.008,.03,8,5)
def paper_package(b,w=.506,d=.361,h=.202,paper='Canvas'):
    b.box(paper,0,0,.5*h,w,d,h,-.012)
    for side in (-1,1):
        b.box('Twine',0,side*.5*d,.5*h,.012,.014,h)
        b.box('Twine',side*.5*w,0,.5*h,.013,.012,h)
    b.box('Twine',0,0,h,w,.012,.01)
    b.box('Twine',0,0,h,.012,d,.011)
    b.box('Pearl',w*.245,d*.25,h+.002,w*.356,d*.321,.007)
    for j in range(3):b.box('InkBlue',w*.223,d*(.179+j*.056),h+.006,w*(.185 if j==0 else .243),.006,.004)
    b.box('Crimson',w*.375,d*.328,h+.006,.027,.03,.007)
    for s in (-1,1):
        b.pipe('Twine',[(0,0,h+.01),(.041*s,.03,h+.037),(.057*s,.005,h+.017),(.03*s,-.023,h+.019),(0,0,h+.01)],.006,6)
    b.oval('Twine',0,0,h+.011,.014,.011,.01,9,5)
def brass_bell(b,x,y,z,r=.135,handle=True):
    b.turn('LeafGold',x,y,[(z+.033*r,1.0*r),(z+.16*r,1.0*r),(z+.28*r,r*.769),
        (z+.873*r,r*.568),(z+1.194*r,r*.396),(z+1.29*r,r*.1)],17,True)
    b.band('Brass',x,y,z+.211*r,r*.859,r*.071,16,4)
    if handle:
        b.turn('Walnut',x,y,[(z+1.193*r,.239*r),(z+r*2.584,.192*r),(z+r*2.714,.296*r)],9)
        b.oval('Oak',x,y,z+r*2.747,.341*r,.341*r,.23*r,10,6)
def bench_seat(b,w=1.821,wood='Cedar',support='DeepFir',arms=True):
    for side in (-1,1):
        x=side*(w*.5-.171)
        for t in (-1,1):
            b.box(support,x,t*.197,.032,.118,.137,.064,.012)
            b.beam(support,(x,t*.197,.051),(x,t*.147,.42),.068,.067,.008)
        b.box(support,x,0,.405,.079,.526,.098,.007)
        b.beam(support,(x,.157,.266),(x,.331,1.016),.072,.074,.006)
        if arms:
            b.rod(support,(x,-.192,.418),(x,-.16,.714),.025,8)
            b.box(wood,x,.009,.706,.095,.557,.066,-.016)
    for j in range(5):b.box(wood,0,(j-2)*.103,.464,w,.098,.048,-.008)
    for j in range(3):
        with b.at(0,.212+j*.028,.645+.136*j,rx=-.2):
            b.box(wood,0,0,0,w,.056,.122,-.008)
            for s in (-1,1):b.rod('Brass',(s*(w*.5-.171),-.033,0),(s*(w*.5-.171),0,0),.012,6)

def open_book(b,cover='Claret',w=.234,d=.156):
    for s in (-1,1):
        with b.at(ry=-s*.173):
            b.box(cover,s*w*.25,0,.006,w*.52,d,.012,.004)
            b.box('Pearl',s*w*.25,0,.024,w*.484,d-.009,.025,.003)
            for i in range(6):
                b.box('Portland',s*w*.25,d*(i-2.5)*.119,.037,w*(.309 if i%5 else .233),.0034,.003)
    b.box(cover,0,0,.013,.019,d,.025,.005)

def stack_letters(b,x,y,z,width,depth,h,n=4,stamp=True,shade='Cream'):
    high=h/n
    for j in range(n):
        w=width*.958+.009*sin(j)
        with b.at(x,y,z+high*(j+.5),sin(2*j+.3)*.059):
            b.box(shade if j%2==1 else 'Linen',0,0,0,w,depth,high+.0007,.007)
            if j==n-1:
                for i in range(3):
                    b.box('InkBlue',-.023,-i*depth*.097,high*.502,w*(.331 if i==2 else .463),.006,.004)
                if stamp:b.box('Crimson',w*.346,depth*.265,high*.5,w*.189,.223*depth,.003)
def round_dial(b,x,y,z,r=.22,face='Cream',bodymat='Iron',a=.391):
    with b.at(x,y,z,rx=pi/2):
        b.turn(bodymat,0,0,[(-r*.41,r),(.0,r),(.14*r,r*.91)],16)
        b.turn(face,0,0,[(r*.124,r*.811),(r*.166,r*.83)],17)
        b.band('Brass',0,0,r*.133,r*.877,.076*r,17,5)
        for j in range(11):
            phi=-1.99+j*.398
            b.rod(bodymat,(.581*r*sin(phi),.581*r*cos(phi),r*.166),(.74*r*sin(phi),.74*r*cos(phi),r*.166),r*.018,5)
        b.rod('Crimson',(0,-.21*r,r*.197),(.727*r*sin(a),.727*r*cos(a),r*.197),.036*r,6)
        b.turn('Brass',0,0,[(.155*r,.095*r),(.249*r,.092*r)],8)
def trolley_wheel(b,x,y,z,r,tyre='Soot',rim='Zinc',n=12,t=.037):
    hand_wheel(b,x,y,z,r-t*1.508,rim,n,t*.446)
    with b.at(x,y,z,rx=pi/2):
        b.band(tyre,0,0,0,r-t,t,24,7)
        b.rod('Iron',(0,0,-t*1.63),(0,0,t*1.63),r*.151,9)
def ladder(b,w,h,n,wood='Cedar',depth=.082):
    for u in (-1,1):b.box(wood,u*w/2,0,h/2,.066,depth,h,.011)
    for j in range(n):
        z=h*(j+.5)/n
        b.rod('WaxOak',(-w/2,0,z),(w/2,0,z),.032,8)
def pole(b,h=1.4,m='Iron',r=.055):
    b.turn(m,0,0,[(0,r*2.848),(.046,r*2.848),(.091,r*1.721),(.164,r),(h-.118,r*.703),(h-.102,r*1.131),(h-.023,r*1.201)],10)
    b.oval('Brass',0,0,h,r*1.213,r*1.236,r*1.237)
def frame_board(b,x,y,z,w,h,m='Walnut',panel='Ink',th=.052):
    b.box(panel,x,y,z,w,.079,h,.015)
    for s in (-1,1):
        b.box(m,x+s*w/2,y-.019,z,th,.077,h+.039,.006)
        b.box(m,x,y-.019,z+s*h/2,w,.076,th,.006)
def crate(b,w,d,h,m='Larch',trim='Oak',lid=False,n=3):
    b.box(m,0,0,.035,w,d,.07,.007)
    for i in (-1,1):
        for j in (-1,1):b.box(trim,i*(w/2-.042),j*(d/2-.041),(h+.008)/2,.082,.081,h-.008,.008)
        for j in range(n):
            z=(j+.5)*h/n
            b.box(m,0,i*(d/2-.012),z,w,.036,h/n-.026,.006)
            b.box(m,i*(w/2-.013),0,z,.036,d,h/n-.026,.006)
        b.box(trim,i*(w/2-.025),0,h-.031,.063,d-.006,.062,.004)
    if lid:
        for j in range(6):b.box(m,0,(-2.5+j)*d/6,h+.025,w,d/6-.005,.05,.003)
        for u in (-1,1):
            b.beam(trim,(-w*.463,u*d/2,.042),(w*.455,u*d/2,h-.039),.072,.034)
def box_dial(b,wood='Walnut',shade='Iron',w=.487,d=.269,h=.474):
    b.box(wood,0,0,h*.5,w,d,h,-.014)
    round_dial(b,0,-d/2-.03,h*.609,min(w,h)*.343,'Cream',shade)
    for x in (-.119,.119):b.rod('Brass',(x,-d/2+.01,.07),(x,-d/2-.044,.07),.028,9)
def handles(b,w,z,depth=.06,m='Leather',r=.018):
    for u in (-1,1):
        b.box('Brass',u*w/2,0,z,.053,.062,.036,-.005)
    b.pipe(m,[(-w/2,0,z),(-w*.411,0,z+depth*.813),(-w*.338,0,z+depth),(w*.347,0,z+depth),(w*.412,0,z+depth*.81),(w*.5,0,z)],r,8)
def small_cup(b,r=.066,h=.129,m='Cream',fill='CoffeeBrown',handle=True):
    b.turn(m,0,0,[(0,r*.71),(.13*h,r*.793),(.615*h,r),(.951*h,r*1.03),(h,r*1.012)],13)
    b.band('Brass',0,0,h*.83,r*1.016,r*.059,14,4)
    b.turn(fill,0,0,[(h*.949,r*.847),(h*1.017,r*.837)],13)
    if handle:
        with b.at(r*.994,0,h*.558,rx=pi/2):b.band(m,0,0,0,r*.475,r*.127,11,5)
def ledgers(b,x,y,z,n=4,depth=.216,w=.063,h=.286):
    for j in range(n):
        t=('Briar','InkTeal','Leather','Cedar','BookBlue','Claret')[j%6]
        v=x+w*(j+.5-n/2)
        high=h*(.916+.091*cos(j*2))
        d=depth*(.934+.065*sin(j*3))
        b.box(t,v,y,z+high/2,w-.004,d,high,.004)
        b.box('Oat',v,y+.019,z+high-.003,w-.022,d-.059,.009,.004)
        b.box('Gold',v,y-d/2,z+high*.814,w-.009,.007,.009)
        b.box('Brass',v,y-d/2,z+high*.156,w-.009,.008,.005)
        if j%3:b.box('Bone',v,y-d/2-.003,z+high*.617,w-.018,.012,.042)
