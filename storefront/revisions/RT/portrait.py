"""Carved pear-shaped faces, fitted hairlines and speaking accessories."""
from cast import *
def spectacles(b,j):
    frame='WalnutShade' if j in (2,3,11,15,21) else 'Brass'
    for s in (-1,1):
        with b.at(s*.077,-.159,.003,az=s*.255):
            pts=[(x,0,z) for x,z in softrect(.133,.104,.042)]
            b.pipe(frame,pts+pts[:1],.005,7)
            angled_disc(b,'Clear',(0,.001,0),.049,.003,16)
        b.pipe(frame,[(s*.138,-.142,.017),(s*.175,-.094,.022),(s*.177,.015,.021),(s*.172,.041,-.011)],.005)
        b.oval('Gold',s*.147,-.139,.016,.006,.004,.005)
    b.rod(frame,(-.014,-.172,.011),(.014,-.172,.011),.006)
def head(b,j):
    name,c,accent,legs,shoe,hair,cut,az,gest,standing,F=CAST[j]
    skin=hue(j)
    body(b,skin,[(-.184,.05,.051,-.019),(-.168,.103,.099,-.017),(-.127,.151,.135,-.011),(-.068,.173,.16,-.006),(.002,.174,.156),(.088,.165,.148,.004),(.144,.133,.128,.005),(.183,.081,.082,.005),(.199,.033,.039)],24)
    for s in (-1,1):
        b.oval(skin,s*.173,0,-.037,.032,.026,.047,12)
        b.oval('Cheeks',s*.185,-.019,-.037,.013,.008,.024,10)
        if j in (0,3,6,9,11,17,20,22):b.oval('Gold',s*.187,-.013,-.08,.011,.011,.012,10)
        with b.at(s*.07,-.145,.001,az=s*.354):
            b.oval('Eye',0,-.001,0,.013,.009,.0195,12,6)
            b.oval('Ivory',-.004,-.009,.008,.0038,.0022,.0044,8,4)
            with b.at(0,.005,.043,ry=s*.066*((j%5)-2)):
                b.pipe(hair if hair!='SilverHair' else 'WalnutShade',[(-.026,.003,-.004),(-.012,0,.002),(.007,0,.005),(.024,.002,.001)],[.003,.005,.005,.003],6)
            b.oval('Cheeks',s*.019,-.005,-.051,.027,.004,.009,14,6)
    b.oval(skin,0,-.158,-.04,.023,.022,.027,15,8)
    smile=.006 if j in (4,7,9,16,18) else .011
    b.pipe('Chocolate' if j%8 in (1,2,6,7) else 'Toffee',[(-.029,-.154,-.078+smile),(-.015,-.157,-.078),(0,-.157,-.079),(.016,-.157,-.076),(.029,-.154,-.078+smile+.002)],[.0028,.004,.0042,.004,.0028],7)
    if j in (2,3,7,8,11,15,18,21):spectacles(b,j)
    if j in (4,7,8,12,18,21):
        b.pipe(hair,[(-.165,-.028,-.066),(-.14,-.092,-.118),(-.095,-.127,-.149),(0,-.136,-.166),(.095,-.127,-.149),(.14,-.092,-.118),(.165,-.028,-.066)],[.013,.02,.025,.034,.025,.02,.013],13)
    if j in (7,18):
        for s in (-1,1):b.oval(hair,s*.021,-.165,-.063,.026,.008,.009,12)
    outline3=[]
    for i in range(9):
        ring0=[]
        for k in range(32):
            t=TAU*k/32
            line=-.118+.204*max(0,min(1,(-sin(t)+.051)/.574))+.018*cos(t*3+j)
            a=math.asin(line/.226)
            v=a+(1.511-a)*i/8
            ring0.append((.192*cos(t)*cos(v),.017+.194*sin(t)*cos(v),.226*sin(v)))
        outline3.append(ring0)
    b.loft(hair,outline3,True)
    if cut in (0,3):
        for m in range(2 if cut==3 else 1):
            n=16-4*m
            for i in range(n):
                t=TAU*(i+.5*m)/n
                r=(.057 if cut==3 else .042)+.008*sin(i*4+j)
                b.oval(hair,(.151-.054*m)*cos(t),.016+(.145-.048*m)*sin(t),.112+.067*m+.04*sin(t)+.016*cos(i+j),r,r*.96,r*1.09,12,7)
        if cut==3:
            for s in (-1,1):b.oval(hair,s*.103,.094,.172,.119,.114,.128,16,9)
    else:
        for i in range(4):
            with b.at(-.082+i*.043,-.113,.127+.016*sin(.15+i*1.18),ry=-.24+i*.076):
                b.oval(hair,0,0,0,.094,.052,.056,15,7)
        for s in (-1,1):b.oval(hair,s*.157,-.046,.059,.031,.047,.075,12)
        if cut==2:
            b.oval(hair,.015,.14,.16,.116,.109,.115,18,9)
            with b.at(.015,.124,.116,rx=-.746):b.band(accent,0,0,0,.095,.012,20)
        if cut in (4,5,7):
            for s in (-1,1):
                b.oval(hair,s*.15,.054,-.012,.049,.117,.163,15,8)
                if cut==7:b.oval(hair,s*.157,.069,-.116,.057,.088,.094)
            b.oval(hair,0,.121,-.042,.169,.085,.168,18,9)
        if cut==5:
            for i in range(4):b.oval(hair,0,.158,-.116-.057*i,.08-.008*i,.06,.059)
        if cut==6:
            with b.at(0,.0,.111,ry=.091):
                body(b,'Cypress',[(0,.19,.18),(.06,.191,.182),(.128,.154,.137),(.165,.1,.09),(.192,.043,.039)],20)
                rib(b,'Lichen',.058,.19,.18,.01)
    if j in (21,22):
        for s in (-1,1):
            b.oval('Inkwood',s*.207,.005,-.027,.034,.066,.089,17,8)
            b.oval('Brass',s*.236,.005,-.027,.008,.042,.055,12)
        b.pipe('Inkwood',[(.221*cos(i*pi/20),.015,.283*sin(i*pi/20)) for i in range(21)],.017,10)
        b.pipe('Ironwork',[(.235,0,-.05),(.208,-.128,-.084),(.119,-.192,-.092)],.005)
        b.oval('Ironwork',.11,-.196,-.092,.025,.011,.012)
