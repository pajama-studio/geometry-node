"""Silverlight. Art Moderne portrait studio with paired north lights."""
from joinery import *
PALETTE.update(Silver='B4B5AA',FilmBlack='252A32',PewterBlue='436477',CameraBellows='44353A',
    CameraRed='7B3534',Brownstone='A45137',Ebony='423131',Celadon='99C7BB',Lyric='367674',Portrait='A86E55',
    Lens='204C5A',Burgundy='7F3230',LensBlue='69A4AD',Sepia='73452E',ChemGrey='7D8B8B',Safelight='F54A2B')
def lens(b,x,y,z,r,ring='Brass',glass='Lens'):
    with b.at(x,y,z,rx=pi/2):
        b.turn('FilmBlack',0,0,[(-.067*r,r),(.19*r,r),(.26*r,.884*r),(.487*r,.89*r)],18)
        b.band(ring,0,0,.177*r,.95*r,r*.073,18,5)
        b.band(ring,0,0,.463*r,.869*r,r*.086,18,6)
        b.oval(glass,0,0,.448*r,.713*r,.713*r,.162*r,16,7)
        b.oval('LensBlue',-r*.257,r*.275,r*.585,r*.174,r*.106,r*.039,9,5)
def deco_lamp(b,x,z):
    b.box('PewterBlue',x,.455,z,.257,.259,1.114,.028)
    b.box('Candle',x,.302,z,.213,.237,.876,.066)
    for s in (-1,1):
        b.box('Brass',x,.33,z+.441*s,.289,.314,.079,.033)
        b.box('PewterBlue',x,.321,z+.549*s,.19,.234,.188,.024)
    b.rod('PewterBlue',(x,.183,z-.455),(x,.183,z+.455),.023,7)
def northlight(b,w,d,h,n=2):
    with b.section('Roof'):
        z=h+.061
        step=(d-.574)/n
        rise=step*.41
        for i in range(n):
            front=.287+i*step
            mid=front+step*.883
            back=front+step
            for x in (.507,w-.507):
                with b.at(x,0,0,pi/2):
                    b.profile('Celadon',[(front,z-.085),(back,z-.085),(mid,z+rise)],-.091,.091)
                    for i1 in range(1,6):
                        yy=front+(mid-front)*i1/6
                        b.box('Lyric',yy,0,z+rise*i1/12,.072,.215,rise*i1/6+.153)
                    b.beam('PewterBlue',(front,0,z-.076),(mid,0,z+rise),.259,.136)
            b.box('PewterBlue',w/2,front,z-.056,w-.43,.177,.188,.006)
            b.box('PewterBlue',w/2,mid,z+rise-.035,w-.43,.188,.153,.013)
            b.box('Silver',w/2,mid,z+rise+.049,w-.352,.235,.094,.036)
            panel(b,'PetrolBlue',w/2,w-.498,front,mid,z,z+rise,.127)
            panel(b,'LeafGlass',w/2,w-1.013,mid,back,z+rise-.03,z-.04,.044)
            for j in range(16):
                x=.496+j*(w-.992)/15
                b.beam('Lyric',(x,front,z-.023),(x,mid,z+rise-.016),.061,.099)
                b.beam('PewterBlue',(x,mid,z+rise-.022),(x,back,z-.069),.066,.109)
            for f in (.325,.669):
                b.box('Celadon',w/2,mid+(back-mid)*f,z+rise*(1-f)-.036,w-.994,.082,.054)
            for x in (.97,w*.5,w-.97):b.box('PewterBlue',x,front+step*.5,z-.083,.078,step+.052,.124,.005)
        for x in (.494,w-.494):
            b.box('PewterBlue',x,d/2,z-.064,.293,d-.563,.173,.007)
        b.box('PewterBlue',w/2,d-.287,z-.052,w-.422,.192,.222,.01)
@photo('Silverlight','Building','A portrait studio with two glazed north lights, an asymmetrical entrance and an independent rear service door.',(9,9),
       ((3.693,3.628,3.123,189),(6.069,5.681,2.762,231),(2.942,6.326,2.668,122)))
def portrait_house(b):
    w=d=9;h=4.455
    a=[door(2.209,1.802,2.794),win(5.977,3.861,.717,2.799,0,5)]
    e=[win(2.576,2.91,1.017,3.163,.0,4),win(6.319,2.864,1.644,3.163,0,4)]
    r=[door(1.832,1.437,2.631,0,True),win(4.471,2.267,2.223,3.273,0,3),win(7.182,1.62,2.223,3.273)]
    l=[win(4.343,1.873,2.181,3.131,0,3),win(7.016,2.133,1.091,3.131,0,3)]
    shell(b,w,d,h,[a,e,r,l],('Whitewash','plain','PewterBlue','Celadon'),'green')
    with b.section('Front'):
        for u in (.987,3.618,8.121):
            b.box('Celadon',u,.479,2.239,.334,.225,4.212,.014)
            b.box('Lyric',u,.407,.637,.386,.261,1.04,.022)
            b.box('Brass',u,.389,1.118,.411,.286,.114,.019)
            deco_lamp(b,u,2.151)
        b.box('PewterBlue',4.5,.345,3.026,8.317,.569,.193,-.028)
        b.box('Cornice',4.5,.33,3.114,8.374,.629,.092,.021)
        for i in (0,1):
            b.box('Lyric',5.971,.434,3.312+.637*i,4.812,.247,.103,.011)
        sash_sign(b,'SILVERLIGHT',5.993,4.757,3.647,'PewterBlue','Cream','Brass',.311,.632)
        for j in range(3):
            b.box(('Celadon','Lyric','PewterBlue')[j],2.281,.412-.093*j,3.966,2.589-.394*j,.228-.016*j,1.811-.092*j,.022)
        b.box('PewterBlue',2.281,.273,4.774,1.131,.27,.496,.032)
        b.box('Brass',2.281,.194,4.814,.77,.164,.133,.017)
        with b.at(matrix=pose(2.281,.132,4.188)@Matrix.Diagonal((1.,.354,1.,1.))):
            lens(b,0,0,0,.499)
        letters(b,'PHOTO',2.283,.127,3.451,.232,'Cream')
        for j in range(5):
            b.box('Celadon',4.423+j*.777,.496,.408,.697,.143,.313,.014)
        for x,y,a,l in sides(w,d)[1::2]:
            with b.at(x,y,0,a):
                for u in (.891,8.109):drain(b,u,h,'PewterBlue')
                for k in (3.55,3.713,3.876):b.box('Lyric',4.5,.513,k,7.946,.128,.056,.016)
                b.box('Celadon',4.5,.488,.377,8.003,.184,.226,.011)
        with b.at(w,d,0,pi):
            lamp_on_wall(b,2.988,2.397,'PewterBlue')
            b.box('PewterBlue',2.408,.452,2.979,3.22,.527,.162,.028)
            sash_sign(b,'PLATES',2.358,1.695,3.451,'Lyric','Cream','Brass')
    northlight(b,w,d,h)
def bellows(b,width=.346,height=.359,depth=.543,material='CameraBellows'):
    w=width;h=height;d=depth
    for end in (-1,1):
        y=d*.5*end
        b.box('Walnut',0,y,0,w,.051,h,-.006)
        b.box('Mahogany',0,y+.028*end,0,w-.045,.026,h-.049,.013)
        for s in (-1,1):b.box('Brass',s*(w/2-.016),y,0,.042,.079,h*.981,.004)
    rows=[]
    for i in range(21):
        t=i/20
        f=.796+.103*t-(i%2)*.101
        rows.append([(x,(t-.5)*(d-.037),v) for x,v in rect(f*w,f*h,.009)])
    b.loft(material,rows)
    lens(b,0,-d*.5-.046,.014,w*.242)
    b.box('FilmBlack',0,d*.5+.033,0,w*.764,.024,h*.789,.005)
    b.box('GlassBlue',0,d*.5+.05,.012,w*.661,.016,h*.646,.009)
    b.box('Brass',0,-d/2-.029,-h*.358,w*.889,.039,.026,.007)
    b.pipe('Boot',[(-w*.287,d/2,h/2-.014),(-w*.187,d/2,h/2+.053),(w*.187,d/2,h/2+.053),(w*.287,d/2,h/2-.014)],.013,7)
PALETTE.update(Mahogany='8E4229')
def tripod(b,height,radius,w=.041):
    for i in range(3):
        with b.at(0,0,0,i*TAU/3):
            for k in (-1,1):
                b.beam('Cedar',(.024*k,radius,.073),(.039*k,.047,height-.025),w*.692,w)
            b.beam('Brass',(0,radius,.009),(0,radius*.941,.131),w*1.53,w*1.386)
            b.box('FilmBlack',0,radius,.025,w*2.14,w*1.693,.05,.012)
            for t in (.27,.844):
                b.box('Iron',0,(1-t)*radius+.047*t,height*t+.043,.116,.078,.041,.004)
    b.turn('Iron',0,0,[(height-.087,.117),(height,.127),(height+.023,.127)],12)
@photo('Portrait-Camera','Equipment','Large format bellows camera with brass lens, geared base plate and ash tripod.')
def portrait_camera(b):
    tripod(b,1.278,.535)
    b.box('Walnut',0,0,1.328,.356,.711,.065,-.012)
    for s in (-1,1):
        b.box('Brass',s*.149,0,1.362,.032,.691,.026,.007)
    with b.at(0,0,1.551):bellows(b,.397,.385,.532)
    b.rod('Brass',(.11,-.232,1.322),(.235,-.232,1.322),.021,8)
    with b.at(.214,-.232,1.322,pi/2):hand_wheel(b,0,0,0,.055,'Iron',5,.012)
